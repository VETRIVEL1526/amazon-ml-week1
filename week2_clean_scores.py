"""Use raw_scores.csv from the Week 2 submission beside this script.

The expected CSV header is quiz_id,topic,score. Run this file first, then
run week2_verify.py with the supplied 20-row practice dataset.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOPICS = {"python": "Python", "sql": "SQL", "logic": "Logic"}


def clean(rows):
    kept, rejected = [], []
    seen = {}
    for line, row in enumerate(rows, start=2):
        key = row["quiz_id"].strip().upper()
        topic = TOPICS.get(row["topic"].strip().lower())
        text = row["score"].strip()
        reason = ""
        if not key or not topic:
            reason = "invalid ID or topic"
        elif not text:
            reason = "missing score"
        else:
            try:
                score = int(text)
            except ValueError:
                reason = "non-numeric score"
            else:
                if not 0 <= score <= 100:
                    reason = "out of range"
                elif key in seen:
                    if seen[key] == (topic, score):
                        reason = "duplicate"
                    else:
                        reason = "conflicting ID"
        if reason:
            rejected.append([line, row["quiz_id"], row["topic"], row["score"], reason])
            continue
        seen[key] = (topic, score)
        result = "Pass" if score >= 50 else "Fail"
        kept.append([key, topic, score, result])
    return kept, rejected


def write_csv(name, columns, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)


def main():
    with (HERE / "raw_scores.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    kept, rejected = clean(rows)
    write_csv("cleaned_scores.csv", ["quiz_id", "topic", "score", "result"], kept)
    write_csv("excluded.csv", ["line", "quiz_id", "topic", "score", "reason"], rejected)
    print("Rows read      ", len(rows))
    print("Rows kept      ", len(kept))
    print("Rows excluded  ", len(rejected))
    for reason in sorted({row[-1] for row in rejected}):
        print(f"  {reason:20} {sum(row[-1] == reason for row in rejected)}")
    if kept:
        print(f"Mean score      {sum(row[2] for row in kept)/len(kept):.2f}")
        print("Pass count     ", sum(row[3] == "Pass" for row in kept))


if __name__ == "__main__":
    main()
