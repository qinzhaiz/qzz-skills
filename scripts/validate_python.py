#!/usr/bin/env python3
"""Validate qzz-python-exam SKILL.md frontmatter and assets/*.json consistency."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1] / "skills" / "qzz-python-exam"
SKILL_MD = SKILL_DIR / "SKILL.md"
TOPICS_FILE = SKILL_DIR / "assets" / "topics-python.json"
ATOMS_FILE = SKILL_DIR / "assets" / "atoms-python.json"

TOPIC_REQUIRED = {
    "topic_id",
    "subject",
    "name",
    "frequency",
    "core_rules",
    "classic_traps",
    "recommended_types",
}
ATOM_REQUIRED = {
    "id",
    "subject",
    "topic",
    "frequency",
    "type",
    "stem",
    "answer_steps",
    "common_mistake",
    "score_points",
}
VALID_FREQUENCIES = {"high", "medium", "low"}
VALID_TYPES = {
    "single_choice",
    "multi_choice",
    "true_false",
    "blank_fill",
    "matching",
    "code_trace",
    "debug",
    "hand_trace",
    "calculation",
    "short_answer",
    "coding_template",
}


def is_nonempty_str(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def is_str_list(value: object, min_items: int = 1) -> bool:
    return (
        isinstance(value, list)
        and len(value) >= min_items
        and all(is_nonempty_str(item) for item in value)
    )


def check_frontmatter() -> list[str]:
    errors: list[str] = []
    if not SKILL_MD.exists():
        return [f"Missing {SKILL_MD.name}"]
    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return ["SKILL.md is missing valid YAML frontmatter (--- ... ---)"]
    fm = match.group(1)
    name_match = re.search(r"^name:\s*(\S+)\s*$", fm, re.MULTILINE)
    if not name_match:
        errors.append("frontmatter is missing 'name' field")
    else:
        name = name_match.group(1).strip("'\"")
        if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?", name) or "--" in name:
            errors.append(f"name '{name}' does not follow agentskills.io naming rules")
        if name != SKILL_DIR.name:
            errors.append(f"name '{name}' does not match directory name '{SKILL_DIR.name}'")
    if "description:" not in fm:
        errors.append("frontmatter is missing 'description' field")
    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md has {lines} lines; consider keeping it under 500")
    return errors


def load_json_list(path: Path, label: str) -> tuple[list[object], list[str]]:
    if not path.exists():
        return [], [f"Missing {label}: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [], [f"Failed to parse {label} JSON: {exc}"]
    if not isinstance(data, list):
        return [], [f"{label} top-level value must be an array"]
    return data, []


def main() -> int:
    errors: list[str] = []
    errors.extend(check_frontmatter())

    topics, t_errs = load_json_list(TOPICS_FILE, "topics-python.json")
    atoms, a_errs = load_json_list(ATOMS_FILE, "atoms-python.json")
    errors.extend(t_errs)
    errors.extend(a_errs)

    topic_map: dict[str, dict] = {}
    for idx, item in enumerate(topics):
        if not isinstance(item, dict):
            errors.append(f"topics-python.json[{idx}] entry must be an object")
            continue
        missing = TOPIC_REQUIRED - set(item.keys())
        if missing:
            errors.append(f"topics-python.json[{idx}] missing fields: {sorted(missing)}")
            continue
        tid = item["topic_id"]
        if not is_nonempty_str(tid):
            errors.append(f"topics-python.json[{idx}] topic_id must be a non-empty string")
            continue
        if tid in topic_map:
            errors.append(f"topics-python.json has duplicate topic_id: {tid}")
        topic_map[tid] = item
        if not is_nonempty_str(item["name"]):
            errors.append(f"topics-python.json[{tid}] name must be a non-empty string")
        if item["subject"] != "python":
            errors.append(f"topics-python.json[{tid}] invalid subject: {item['subject']!r}")
        if not isinstance(item["frequency"], str) or item["frequency"] not in VALID_FREQUENCIES:
            errors.append(f"topics-python.json[{tid}] invalid frequency: {item['frequency']!r}")
        if not is_str_list(item["core_rules"], min_items=2) or len(item["core_rules"]) > 4:
            errors.append(f"topics-python.json[{tid}] core_rules must contain 2-4 non-empty strings")
        if not is_str_list(item["classic_traps"]):
            errors.append(f"topics-python.json[{tid}] classic_traps must be a non-empty string array")
        if not is_str_list(item["recommended_types"]):
            errors.append(f"topics-python.json[{tid}] recommended_types must be a non-empty string array")
        else:
            unknown = sorted(set(item["recommended_types"]) - VALID_TYPES)
            if unknown:
                errors.append(f"topics-python.json[{tid}] unknown recommended_types: {unknown}")

    seen_atom_ids: set[str] = set()
    covered_types: dict[str, set[str]] = defaultdict(set)
    for idx, item in enumerate(atoms):
        if not isinstance(item, dict):
            errors.append(f"atoms-python.json[{idx}] entry must be an object")
            continue
        missing = ATOM_REQUIRED - set(item.keys())
        if missing:
            errors.append(f"atoms-python.json[{idx}] missing fields: {sorted(missing)}")
            continue
        aid = item["id"]
        if not is_nonempty_str(aid):
            errors.append(f"atoms-python.json[{idx}] id must be a non-empty string")
            continue
        if aid in seen_atom_ids:
            errors.append(f"atoms-python.json has duplicate id: {aid}")
        seen_atom_ids.add(aid)
        for field in ("stem", "answer_steps", "common_mistake"):
            if not is_nonempty_str(item[field]):
                errors.append(f"atoms-python.json[{aid}] {field} must be a non-empty string")
        if not is_str_list(item["score_points"]):
            errors.append(f"atoms-python.json[{aid}] score_points must be a non-empty string array")
        if item["subject"] != "python":
            errors.append(f"atoms-python.json[{aid}] invalid subject: {item['subject']!r}")
        topic_key = item["topic"]
        if not isinstance(topic_key, str) or topic_key not in topic_map:
            errors.append(f"atoms-python.json[{aid}] topic '{topic_key}' is not defined in topics-python.json")
        else:
            topic = topic_map[topic_key]
            if item["subject"] != topic["subject"]:
                errors.append(f"atoms-python.json[{aid}] subject does not match topic '{topic_key}'")
            if item["frequency"] != topic["frequency"]:
                errors.append(
                    f"atoms-python.json[{aid}] frequency '{item['frequency']}' does not match "
                    f"topic '{topic_key}' frequency '{topic['frequency']}'"
                )
        if not isinstance(item["type"], str) or item["type"] not in VALID_TYPES:
            errors.append(f"atoms-python.json[{aid}] invalid type: {item['type']!r}")
        elif isinstance(topic_key, str):
            covered_types[topic_key].add(item["type"])

    for tid, topic in topic_map.items():
        raw_recommended = topic.get("recommended_types", [])
        if isinstance(raw_recommended, list) and all(isinstance(x, str) for x in raw_recommended):
            recommended = set(raw_recommended)
        else:
            recommended = set()
        covered = covered_types[tid]
        if recommended != covered:
            details = []
            undeclared = sorted(covered - recommended)
            extra = sorted(recommended - covered)
            if undeclared:
                details.append(f"missing from recommended_types: {', '.join(undeclared)}")
            if extra:
                details.append(f"unused in recommended_types: {', '.join(extra)}")
            errors.append(f"topics-python.json[{tid}] recommended_types mismatch ({'; '.join(details)})")

    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation passed: {len(topics)} topics, {len(atoms)} atoms.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
