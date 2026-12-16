"""Check the evaluation case format without running or scoring an agent."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path, PureWindowsPath


if __package__:
    from .validate import SKILL_NAME
else:
    from validate import SKILL_NAME


def strings(value: object) -> bool:
    return isinstance(value, list) and bool(value) and all(
        isinstance(item, str) and bool(item.strip()) for item in value
    )


def evaluation_errors(root: Path) -> list[str]:
    root = root.resolve()
    catalog = root / "evals" / "cases"
    fixtures = root / "evals" / "fixtures"
    errors: list[str] = []
    paths = sorted(catalog.glob("*.json"))
    if not paths:
        return ["evals/cases: no cases"]
    seen: set[str] = set()
    covered: set[str] = set()
    for path in paths:
        label = path.relative_to(root).as_posix()
        if not path.resolve().is_relative_to(catalog.resolve()):
            errors.append(f"{label}: file outside the cases directory")
            continue
        try:
            pack = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError):
            errors.append(f"{label}: invalid UTF-8 JSON")
            continue
        if not isinstance(pack, dict):
            errors.append(f"{label}: expected an object")
            continue
        if set(pack) != {"skill", "triggers", "cases"}:
            errors.append(f"{label}: expected fields skill, triggers, cases")
        skill = pack.get("skill")
        if not isinstance(skill, str) or not SKILL_NAME.fullmatch(skill):
            errors.append(f"{label}: invalid skill name")
        elif path.stem != skill or not (root / "skills" / skill / "SKILL.md").is_file():
            errors.append(f"{label}: unknown skill or mismatched file name")
        else:
            covered.add(skill)
        triggers = pack.get("triggers")
        if not isinstance(triggers, dict) or set(triggers) != {"positive", "negative"}:
            errors.append(f"{label}: triggers.positive and triggers.negative are required")
        else:
            for kind in ("positive", "negative"):
                if not strings(triggers[kind]) or len(triggers[kind]) < 2:
                    errors.append(f"{label}: {kind} requires at least two prompts")
        cases = pack.get("cases")
        if not isinstance(cases, list) or not cases:
            errors.append(f"{label}: no behavior cases")
            continue
        for case in cases:
            if not isinstance(case, dict):
                errors.append(f"{label}: case must be an object")
                continue
            required = {"id", "prompt", "fixture", "setup", "expected", "forbidden", "evidence"}
            if set(case) != required:
                errors.append(f"{label}: incorrect case fields")
            case_id = case.get("id")
            if not isinstance(case_id, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id):
                errors.append(f"{label}: invalid ID")
            elif case_id in seen:
                errors.append(f"{label}: duplicate ID {case_id}")
            else:
                seen.add(case_id)
            for field in ("prompt", "setup"):
                if not isinstance(case.get(field), str) or not case[field].strip():
                    errors.append(f"{label}/{case_id}: missing {field}")
            for field in ("expected", "forbidden", "evidence"):
                if not strings(case.get(field)):
                    errors.append(f"{label}/{case_id}: missing {field}")
            fixture = case.get("fixture")
            if not isinstance(fixture, str) or not fixture.strip():
                errors.append(f"{label}/{case_id}: missing fixture")
                continue
            relative = Path(fixture)
            destination = (fixtures / relative).resolve()
            if (
                relative.is_absolute() or PureWindowsPath(fixture).drive
                or "\\" in fixture or ".." in relative.parts
                or not destination.is_relative_to(fixtures.resolve())
                or not destination.is_dir()
            ):
                errors.append(f"{label}/{case_id}: unsafe or missing fixture")
                continue
            # Do not copy links that point outside the allowed data.
            if any(not item.resolve().is_relative_to(fixtures.resolve())
                   for item in destination.rglob("*")):
                errors.append(f"{label}/{case_id}: fixture references a path outside the fixtures directory")
    skills = root / "skills"
    for folder in sorted(skills.iterdir()) if skills.is_dir() else []:
        if folder.is_dir() and (folder / "SKILL.md").is_file() and folder.name not in covered:
            errors.append(f"{folder.name}: missing evaluation pack")
    return errors


def main() -> int:
    errors = evaluation_errors(Path(__file__).resolve().parents[1])
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print("Evaluation cases passed structural validation. No agent was run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
