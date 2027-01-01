"""Check the saved outputs and the handling of boundary cases."""
import csv
from collections import Counter
from week2_clean_scores import HERE, clean


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def verify():
    raw = read("raw_scores.csv")
    kept = read("cleaned_scores.csv")
    excluded = read("excluded.csv")
    scores = {r["quiz_id"]: int(r["score"]) for r in kept}
    reasons = Counter(r["reason"] for r in excluded)
    expected = {"duplicate": 2, "missing score": 1, "out of range": 1,
                "non-numeric score": 1}
    rows, bad = clean(kept)
    copy = dict(raw[0], score="40")
    _, conflicts = clean([raw[0], copy])
    checks = [
        ("Row balance", len(raw) == 20 and len(kept) == 15 and len(excluded) == 5),
        ("Unique nonempty IDs", len(scores) == 15 and "" not in scores),
        ("Topic spelling", {r["topic"] for r in kept} == {"SQL", "Python", "Logic"}),
        ("Score boundaries", min(scores.values()) == 0 and max(scores.values()) == 100),
        ("Pass mark of 50", all((r["result"] == ("Pass" if int(r["score"]) >= 50 else "Fail"))
                                for r in kept) and scores["Q04"] == 50),
        ("Exclusion reasons", reasons == expected),
        ("Conflicting ID flagged", len(conflicts) == 1 and conflicts[0][-1] == "conflicting ID"),
        ("Repeat cleaning unchanged", not bad and [[str(v) for v in r] for r in rows]
         == [list(r.values()) for r in kept]),
    ]
    for label, ok in checks:
        print(f"{label:30} {'PASS' if ok else 'FAIL'}")
    passed = sum(ok for _, ok in checks)
    print(f"Total: {passed}/{len(checks)} passed")
    if passed != len(checks):
        raise SystemExit(1)


if __name__ == "__main__":
    verify()
