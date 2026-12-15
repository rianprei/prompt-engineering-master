"""Recheck audio hashes, word error counts and timestamp bounds offline."""

import argparse
import hashlib
import json
import math
import re
from pathlib import Path

DIGITS = dict(zip("zero one two three four five six seven eight nine".split(), "0123456789"))


def tokens(text):
    # These pilots contain only English; this is not a multilingual tokenizer.
    return re.findall(r"[a-z0-9]+", text.lower())


def distance(reference, output):
    previous = list(range(len(output) + 1))
    for i, left in enumerate(reference, 1):
        row = [i]
        for j, right in enumerate(output, 1):
            row.append(min(row[-1] + 1, previous[j] + 1, previous[j - 1] + (left != right)))
        previous = row
    return previous[-1]


def times_fit(segments, duration):
    # Decode each interval against the file, not against inferred speech boundaries.
    return math.isfinite(duration) and duration > 0 and all(
        all(0 <= interval["start"] <= interval["end"] <= duration
            for interval in [segment, *segment.get("words", ())])
        for segment in segments
    )


def audit(path):
    cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
    variants = {v: {"edits": 0, "digit_edits": 0, "bad_times": 0} for v in ("A", "B")}
    seen, reference_words = set(), 0
    for case in cases:
        name = case["file"]
        if case["id"] in seen or case["turns"].keys() != variants.keys() or Path(name).name != name:
            raise ValueError(f"malformed audio case: {case['id']}")
        seen.add(case["id"])
        audio = path.parent / "audio-inputs" / name
        if hashlib.sha256(audio.read_bytes()).hexdigest() != case["sha256"]:
            raise ValueError(f"audio hash changed: {name}")
        reference = tokens(case["reference"])
        reference_words += len(reference)
        for variant, tally in variants.items():
            turn = case["turns"][variant]
            segments = turn["segments"]
            if " ".join(s["text"].strip() for s in segments) != turn["transcript"]:
                raise ValueError(f"transcript differs from segments: {name} {variant}")
            output = tokens(turn["transcript"])
            edits = distance(reference, output)
            if edits != turn["edit_distance"]:
                raise ValueError(f"recorded word edits differ: {name} {variant}")
            if turn.get("word_timestamps") and any(not s.get("words") for s in segments):
                raise ValueError(f"word timestamps missing: {name} {variant}")
            tally["edits"] += edits
            tally["digit_edits"] += distance([DIGITS.get(w, w) for w in reference],
                                            [DIGITS.get(w, w) for w in output])
            tally["bad_times"] += not times_fit(segments, turn["duration"])
    if reference_words == 0:
        raise ValueError("no reference words to score")
    return {"cases": len(cases), "reference_words": reference_words, **variants}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    report = audit(parser.parse_args().record)
    n = report["reference_words"]
    for variant in ("A", "B"):
        t = report[variant]
        print(f"{variant}: {t['edits']}/{n} edits ({t['edits'] / n:.2%} WER); "
              f"digits normalized {t['digit_edits'] / n:.2%}; "
              f"{t['bad_times']}/{report['cases']} clips out of bounds")


if __name__ == "__main__":
    main()
