"""Tests for the Agent Skills runtime: validation, selection, execution."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest

from examples.skill_runtime_demo import (
    SKILLS_ROOT,
    ExecPolicy,
    SkillFormatError,
    SkillRuntime,
    parse_skill_md,
    validate_skill_meta,
)

VALID_FRONTMATTER = """---
name: demo-skill
description: Does one thing well. Use when the user asks for that thing.
metadata:
  version: "1.0.0"
---
# Body
"""


def _skill_dir(tmp_path: Path, name: str, frontmatter: str) -> Path:
    d = tmp_path / name
    d.mkdir()
    (d / "SKILL.md").write_text(frontmatter, encoding="utf-8")
    return d


def _runtime() -> SkillRuntime:
    rt = SkillRuntime(policy=ExecPolicy(
        allow_scripts_for={"dataset-quality-auditor"}))
    rt.discover()
    return rt


# --- the committed registry is valid -------------------------------------

def test_all_five_skills_discover_and_validate():
    rt = _runtime()
    names = {e.name for e in rt.index}
    assert names == {
        "dataset-quality-auditor", "research-source-organizer",
        "repository-quality-reviewer", "structured-report-validator",
        "technical-documentation-generator",
    }
    assert all(e.version == "1.0.0" for e in rt.index)
    assert not [e for e in rt.trace if e["event"] == "rejected"]


# --- spec validation rejects with named errors ---------------------------

def test_validation_rejects_name_directory_mismatch(tmp_path):
    meta, _ = parse_skill_md(VALID_FRONTMATTER)
    with pytest.raises(SkillFormatError, match="directory name"):
        validate_skill_meta(meta, "other-name")


def test_validation_rejects_uppercase_name(tmp_path):
    front = VALID_FRONTMATTER.replace("demo-skill", "DemoSkill")
    meta, _ = parse_skill_md(front)
    with pytest.raises(SkillFormatError, match="invalid characters"):
        validate_skill_meta(meta, "DemoSkill")


def test_validation_rejects_missing_description():
    front = "---\nname: demo-skill\n---\nbody\n"
    meta, _ = parse_skill_md(front)
    with pytest.raises(SkillFormatError, match="description"):
        validate_skill_meta(meta, "demo-skill")


def test_validation_rejects_overlong_description():
    long = "x" * 1025
    front = f"---\nname: demo-skill\ndescription: {long}\n---\n"
    meta, _ = parse_skill_md(front)
    with pytest.raises(SkillFormatError, match="1024"):
        validate_skill_meta(meta, "demo-skill")


def test_validation_rejects_non_string_metadata_value():
    front = (
        "---\nname: demo-skill\ndescription: d\nmetadata:\n  version: 1.0\n---\n"
    )
    meta, _ = parse_skill_md(front)
    with pytest.raises(SkillFormatError, match="string"):
        validate_skill_meta(meta, "demo-skill")


def test_discovery_rejects_malformed_skill_but_keeps_others(tmp_path):
    _skill_dir(
        tmp_path, "good-skill",
        VALID_FRONTMATTER.replace("demo-skill", "good-skill"))
    _skill_dir(
        tmp_path, "bad-skill",
        VALID_FRONTMATTER.replace("demo-skill", "wrong-name"),
    )
    rt = SkillRuntime(skills_root=tmp_path)
    rt.discover()
    assert [e.name for e in rt.index] == ["good-skill"]
    rejected = [e for e in rt.trace if e["event"] == "rejected"]
    assert len(rejected) == 1
    assert "directory name" in rejected[0]["detail"]


# --- selection: the three outcomes ---------------------------------------

def test_selection_matches_the_auditor_request():
    skill, outcome = _runtime().select("Please check this CSV for problems")
    assert (skill, outcome) == ("dataset-quality-auditor", "match")


def test_selection_matches_the_organizer_request():
    skill, outcome = _runtime().select("Organize my research sources")
    assert (skill, outcome) == ("research-source-organizer", "match")


def test_selection_returns_no_match_below_threshold():
    skill, outcome = _runtime().select("Fix my broken code")
    assert skill is None
    assert outcome == "no-match"


def test_selection_reports_ambiguity_on_ties(tmp_path):
    description = "Audit and validate dataset files and CSVs for problems."
    for name in ("first-auditor", "second-auditor"):
        _skill_dir(
            tmp_path, name,
            VALID_FRONTMATTER.replace("demo-skill", name).replace(
                "Does one thing well. Use when the user asks for that thing.",
                description),
        )
    rt = SkillRuntime(skills_root=tmp_path)
    rt.discover()
    skill, outcome = rt.select("validate this CSV dataset")
    assert skill is None
    assert outcome.startswith("ambiguous: ")


# --- activation ------------------------------------------------------------

def test_activation_returns_body_and_records_event():
    rt = _runtime()
    body = rt.activate("structured-report-validator")
    assert "validate_report.py" in body
    events = [e for e in rt.trace if e["event"] == "activated"]
    assert len(events) == 1
    assert "fp=" in events[0]["detail"]
    assert "1.0.0" in events[0]["detail"]


def test_activation_fingerprint_changes_with_content():
    rt = _runtime()
    rt.activate("dataset-quality-auditor")
    first_fp = [e for e in rt.trace if e["event"] == "activated"][0]["detail"]
    # Tamper with the skill, rediscover, re-activate: fingerprint must move.
    skill_md = SKILLS_ROOT / "dataset-quality-auditor" / "SKILL.md"
    original = skill_md.read_text(encoding="utf-8")
    try:
        skill_md.write_text(original + "\n<!-- edited -->\n", encoding="utf-8")
        rt2 = _runtime()
        rt2.activate("dataset-quality-auditor")
        second_fp = [
            e for e in rt2.trace if e["event"] == "activated"
        ][0]["detail"]
        assert first_fp != second_fp
    finally:
        skill_md.write_text(original, encoding="utf-8")


# --- guarded execution: fail closed ---------------------------------------

def test_authorized_script_runs_and_reports():
    import json
    import tempfile

    rt = _runtime()
    with tempfile.TemporaryDirectory() as tmp:
        csv_path = Path(tmp) / "data.csv"
        csv_path.write_text("a,b\n1,2\n1,2\n", encoding="utf-8")
        result = rt.execute_script(
            "dataset-quality-auditor", "scripts/audit_dataset.py",
            [str(csv_path)])
        assert result["ok"] is True
        report = json.loads(str(result["stdout"]))
        assert report["severity"] == "warning"
        assert report["rows"] == 2


def test_unauthorized_skill_is_denied_and_logged():
    rt = _runtime()
    result = rt.execute_script(
        "structured-report-validator", "scripts/validate_report.py", [])
    assert result["ok"] is False
    assert "denied by policy" in str(result["error"])
    violations = [e for e in rt.trace if e["event"] == "violation"]
    assert len(violations) == 1


def test_script_path_escape_is_refused():
    rt = SkillRuntime(
        policy=ExecPolicy(allow_scripts_for={"dataset-quality-auditor"}))
    rt.discover()
    result = rt.execute_script(
        "dataset-quality-auditor", "../research-source-organizer/SKILL.md", [])
    assert result["ok"] is False
    assert "escapes" in str(result["error"])
