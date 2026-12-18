"""An Agent Skills runtime: discover, validate, select, activate, execute.

Implements the module 11 curriculum as running code, against the five
skills in skills/. All stages are keyless and deterministic; script
execution goes through an explicit policy that denies by default.

Run:
    python examples/skill_runtime_demo.py

Environment:
    none. The runtime never calls a model; selection is keyword-based
    so the whole lifecycle runs offline.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = REPO_ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
SELECTION_THRESHOLD = 2  # tokens of overlap required to select


class SkillFormatError(ValueError):
    """A skill directory failed spec validation; message names the rule."""


@dataclass(frozen=True)
class SkillIndexEntry:
    """Stage 1: metadata only. The body is deliberately not loaded."""

    name: str
    description: str
    path: Path
    version: str


@dataclass
class ExecPolicy:
    """Which skills may run scripts through this runtime. Deny by default."""

    allow_scripts_for: set[str] = field(default_factory=set)


@dataclass
class SkillRuntime:
    """The whole lifecycle with an append-only trace."""

    skills_root: Path = SKILLS_ROOT
    index: list[SkillIndexEntry] = field(default_factory=list)
    trace: list[dict[str, str]] = field(default_factory=list)
    policy: ExecPolicy = field(default_factory=ExecPolicy)

    # --- stage 1: discovery + validation -------------------------------

    def discover(self) -> list[SkillIndexEntry]:
        self.index = []
        if not self.skills_root.is_dir():
            raise SkillFormatError(f"skills root not found: {self.skills_root}")
        for path in sorted(self.skills_root.iterdir()):
            if not path.is_dir() or path.name.startswith((".", "-")):
                continue
            skill_md = path / "SKILL.md"
            if not skill_md.is_file():
                self.trace.append({"event": "skipped", "detail":
                                   f"{path.name}: no SKILL.md"})
                continue
            try:
                meta, _body = parse_skill_md(skill_md.read_text(encoding="utf-8"))
                validate_skill_meta(meta, path.name)
            except SkillFormatError as exc:
                self.trace.append({"event": "rejected", "detail": str(exc)})
                continue
            metadata = meta.get("metadata")
            version = ""
            if isinstance(metadata, dict) and isinstance(
                metadata.get("version"), str
            ):
                version = _strip_quotes(str(metadata["version"]))
            self.index.append(SkillIndexEntry(
                name=str(meta["name"]),
                description=str(meta["description"]),
                path=path,
                version=version,
            ))
        self.trace.append({"event": "discovered",
                           "detail": f"{len(self.index)} valid skills"})
        return self.index

    # --- selection ------------------------------------------------------

    def select(self, request: str) -> tuple[str | None, str]:
        """Keyword-overlap selection with the three-outcome protocol."""
        if not self.index:
            raise SkillFormatError("empty index; run discover() first")
        scores = {entry.name: _overlap(request, entry.description)
                  for entry in self.index}
        best = max(scores.values())
        if best < SELECTION_THRESHOLD:
            return None, "no-match"
        winners = sorted(name for name, s in scores.items() if s == best)
        if len(winners) > 1:
            return None, f"ambiguous: {', '.join(winners)}"
        self.trace.append({"event": "selected",
                           "detail": f"{winners[0]} (score {best})"})
        return winners[0], "match"

    # --- stage 2: activation --------------------------------------------

    def activate(self, name: str) -> str:
        """Load the body; record the event with a content fingerprint."""
        entry = self._entry(name)
        body = (entry.path / "SKILL.md").read_text(encoding="utf-8")
        fingerprint = hashlib.sha256(body.encode()).hexdigest()[:12]
        self.trace.append({"event": "activated",
                           "detail": f"{name} v{entry.version} fp={fingerprint}"})
        return body

    # --- stage 3: guarded script execution -------------------------------

    def execute_script(
        self, name: str, script: str, args: list[str]
    ) -> dict[str, object]:
        """Run a skill's bundled script. Policy denies by default."""
        entry = self._entry(name)
        if entry.name not in self.policy.allow_scripts_for:
            self.trace.append({"event": "violation", "detail":
                               f"{name} denied script execution by policy"})
            return {"ok": False,
                    "error": f"denied by policy: {name} may not run scripts"}
        script_path = (entry.path / script).resolve()
        try:
            script_path.relative_to(entry.path.resolve())
        except ValueError:
            self.trace.append({"event": "violation", "detail":
                               f"{name} script escapes its directory"})
            return {"ok": False, "error": "script path escapes skill directory"}
        if not script_path.is_file():
            return {"ok": False, "error": f"script not found: {script}"}
        result = subprocess.run(
            [sys.executable, str(script_path), *args],
            capture_output=True, text=True, check=False, timeout=60,
        )
        self.trace.append({"event": "executed", "detail":
                           f"{name} ran {script} (exit {result.returncode})"})
        return {"ok": result.returncode == 0,
                "exit_code": result.returncode,
                "stdout": result.stdout[:2000]}

    def _entry(self, name: str) -> SkillIndexEntry:
        for entry in self.index:
            if entry.name == name:
                return entry
        raise SkillFormatError(f"unknown skill: {name}")


# --- frontmatter parsing (minimal, spec-scoped) --------------------------

def parse_skill_md(text: str) -> tuple[dict[str, object], str]:
    """Split SKILL.md into frontmatter fields and the Markdown body."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise SkillFormatError("SKILL.md must start with a frontmatter block")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise SkillFormatError("frontmatter not closed with ---") from None
    meta: dict[str, object] = {}
    current: str | None = None
    for line in lines[1:end]:
        if not line.strip():
            continue
        if line[0] not in " \t" and ":" in line:
            key, _, value = line.partition(":")
            current = key.strip()
            value = value.strip()
            if value == "":
                meta[current] = {}
            else:
                meta[current] = _strip_quotes(value)
        elif current is not None and isinstance(meta.get(current), dict):
            key, _, value = line.strip().partition(":")
            nested = meta[current]
            assert isinstance(nested, dict)
            nested[key.strip()] = value.strip()  # raw; validate quotes/types later
        elif current is not None:
            meta[current] = f"{meta[current]} {line.strip()}"
    return meta, "\n".join(lines[end + 1:])


def validate_skill_meta(meta: dict[str, object], directory: str) -> None:
    """Spec validation with named errors. Raises SkillFormatError."""
    name = meta.get("name")
    if not isinstance(name, str) or not name:
        raise SkillFormatError(f"{directory}: missing name")
    if len(name) > MAX_NAME:
        raise SkillFormatError(f"{directory}: name exceeds {MAX_NAME} characters")
    if not NAME_RE.match(name):
        raise SkillFormatError(
            f"{directory}: name '{name}' uses invalid characters or hyphens")
    if name != directory:
        raise SkillFormatError(
            f"{directory}: name '{name}' must match the directory name")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        raise SkillFormatError(f"{directory}: missing description")
    if len(description) > MAX_DESCRIPTION:
        raise SkillFormatError(
            f"{directory}: description exceeds {MAX_DESCRIPTION} characters")
    metadata = meta.get("metadata")
    if metadata is not None:
        if not isinstance(metadata, dict):
            raise SkillFormatError(f"{directory}: metadata must be a map")
        for key, raw in metadata.items():
            assert isinstance(raw, str)
            if _is_yaml_scalar(raw):
                raise SkillFormatError(
                    f"{directory}: metadata value for '{key}' must be a "
                    "string (quote it)")


def _strip_quotes(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


_NUMBER_RE = re.compile(r"^-?\d+(\.\d+)?$")


def _is_yaml_scalar(raw: str) -> bool:
    """True when YAML would parse the raw value as a non-string."""
    if raw in ("true", "false", "null", ""):
        return True
    return bool(_NUMBER_RE.match(raw))


def _overlap(request: str, description: str) -> int:
    """Count shared tokens, with naive plural folding."""
    req = set(_tokens(request))
    desc = set(_tokens(description))
    return len(req & desc)


def _tokens(text: str) -> list[str]:
    raw = re.findall(r"[a-z0-9]+", text.lower())
    return [t[:-1] if len(t) > 3 and t.endswith("s") else t for t in raw]


def main() -> None:
    print("=== Agent Skills runtime ===\n")

    rt = SkillRuntime(policy=ExecPolicy(
        allow_scripts_for={"dataset-quality-auditor"}))

    print("--- Stage 1: discovery (metadata only) ---")
    for entry in rt.discover():
        print(f"  {entry.name} v{entry.version}: {entry.description[:60]}...")

    print("\n--- Selection: the three outcomes ---")
    for request in (
        "Please check this CSV for problems",
        "Organize my research sources by topic",
        "Fix my broken code",
    ):
        skill, outcome = rt.select(request)
        print(f"  '{request}' -> {skill} ({outcome})")

    print("\n--- Stage 2: activation (body + fingerprint) ---")
    body = rt.activate("dataset-quality-auditor")
    print(f"  body loaded: {len(body)} characters")
    print(f"  first line: {body.splitlines()[0][:60]}")

    print("\n--- Stage 3: guarded execution ---")
    with tempfile.TemporaryDirectory() as tmp:
        csv_path = Path(tmp) / "orders.csv"
        csv_path.write_text(
            "order_id,status,total\n1,shipped,10.5\n2,processing,20\n"
            "1,shipped,10.5\n3,,30\n", encoding="utf-8")
        result = rt.execute_script(
            "dataset-quality-auditor", "scripts/audit_dataset.py",
            [str(csv_path)])
        report = json.loads(str(result["stdout"]))
        print(f"  authorized audit run -> severity: {report['severity']}")

    denied = rt.execute_script(
        "technical-documentation-generator", "scripts/nothing.py", [])
    print(f"  unauthorized script run -> {denied['error']}")

    print("\n--- Trace ---")
    for event in rt.trace:
        print(f"  [{event['event']}] {event['detail']}")


if __name__ == "__main__":
    main()
