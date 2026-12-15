"""Recount the recorded JSON A/B offline (no model calls)."""

import argparse
import json
from collections import Counter
from pathlib import Path


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def invalid_number(token):
    raise ValueError(f"not a JSON number: {token}")


def same_shape(expected, actual):
    # Compare the tested instance, not a schema for every possible input.
    if type(expected) is not type(actual):
        return False
    if isinstance(expected, dict):
        return expected.keys() == actual.keys() and all(
            same_shape(value, actual[key]) for key, value in expected.items())
    if isinstance(expected, list):
        return len(expected) == len(actual) and all(
            same_shape(a, b) for a, b in zip(expected, actual))
    return True


def grade(expected, answer):
    try:
        actual = json.loads(answer, object_pairs_hook=unique_object, parse_constant=invalid_number)
    except (ValueError, RecursionError):
        return "invalid JSON"
    if not same_shape(expected, actual):
        return "wrong shape"
    return "exact" if expected == actual else "wrong value"


def check_turn(case, variant, turn):
    outcome = grade(case["expected"], turn["output"]) if turn["completed"] else "unscored"
    if outcome != turn["grade"]:
        raise SystemExit(f"Recorded grade differs: {case['id']} {variant}")
    return outcome


def recount(data):
    totals = {variant: Counter() for variant in ("A", "B")}
    seen = set()
    if not data["cases"]:
        raise ValueError("no cases to score")
    for case in data["cases"]:
        case_id = case["id"]
        if case_id in seen or case["turns"].keys() != totals.keys():
            raise ValueError(f"duplicate case or incomplete A/B pair: {case_id}")
        seen.add(case_id)
        for variant, counts in totals.items():
            outcome = check_turn(case, variant, case["turns"][variant])
            counts[outcome] += 1
            print(f"{case['id']} {variant}: {outcome}")
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", nargs="?", type=Path, default=Path(__file__).with_name("schema-pilot-luna.json"))
    args = parser.parse_args()
    data = json.loads(args.record.read_text(encoding="utf-8"))
    totals = recount(data)
    for variant, counts in totals.items():
        print(f"{variant}: {counts['exact']}/{len(data['cases'])} exact; {dict(sorted(counts.items()))}")
    unscored = any(counts["unscored"] for counts in totals.values())
    if "diagnostic" in data:
        diagnostic = data["diagnostic"]
        case = next(c for c in data["cases"] if c["id"] == diagnostic["case_id"])
        for variant, turn in diagnostic["turns"].items():
            outcome = check_turn(case, variant, turn)
            print(f"diagnostic {case['id']} {variant}: {outcome}")
            unscored |= outcome == "unscored"
    return int(unscored)


if __name__ == "__main__":
    raise SystemExit(main())
