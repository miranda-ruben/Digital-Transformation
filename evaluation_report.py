"""Print the evaluation tables for the README from the saved result files (no API calls).

Usage:  python evaluation_report.py
Reads <name>.json (answers) and <name>_scores.json (key-point scores, from score_key_points.py)
for the three runs below, so every number in the README comes straight from the data files.
"""
import json
import statistics as st
from pathlib import Path

RUNS = [  # (label, answers file, scores file)
    ("Initial version", "evaluation_before.json", "evaluation_before_scores.json"),
    ("Baseline (Gemini, no sources)", "baseline_results.json", "baseline_results_scores.json"),
    ("Final version (UniGuideAI)", "experiment_results.json", "experiment_results_scores.json"),
]
NON_ANSWER = ("I couldn't find this in the official", "I couldn't verify this answer")


def load(name):
    return json.loads(Path(name).read_text(encoding="utf-8-sig"))


def run_stats(answers_file, scores_file):
    answers = load(answers_file)
    summary = load(scores_file)["summary"]
    latency = [a["latency_ms"] / 1000 for a in answers]
    errors = [i for i, a in enumerate(answers, 1) if a["answer"].startswith("ERROR")]
    refused = [i for i, a in enumerate(answers, 1) if a["answer"].startswith(NON_ANSWER)]
    return {
        **summary,
        "median_s": st.median(latency),
        "worst_s": max(latency),
        "errors": errors,
        "refused": refused,
    }


def main():
    stats = {label: run_stats(a, s) for label, a, s in RUNS}
    labels = list(stats)
    print("| Metric | " + " | ".join(labels) + " |")
    print("|---|" + "---:|" * len(labels))
    rows = [
        ("Evaluation questions", lambda s: s["questions"]),
        ("Key points covered", lambda s: f"{s['key_points_covered']}/{s['key_points_total']}"),
        ("Overall key-point coverage", lambda s: f"{s['overall_percent']}%"),
        ("Questions with zero points", lambda s: s["questions_with_zero"]),
        ("API errors (question numbers)", lambda s: len(s["errors"]) or "0"),
        ("Rejected by link check (question numbers)", lambda s: ", ".join(f"Q{i}" for i in s["refused"]) or "0"),
        ("Median latency", lambda s: f"{s['median_s']:.1f} s"),
        ("Worst latency", lambda s: f"{s['worst_s']:.1f} s"),
    ]
    for name, fn in rows:
        print(f"| {name} | " + " | ".join(str(fn(stats[l])) for l in labels) + " |")

    # like-for-like: only questions where no run had an API error or a failed judge call
    data = {label: (load(a), load(sc)["questions"]) for label, a, sc in RUNS}
    ok = [
        i for i in range(len(data[labels[0]][0]))
        if all(not data[l][0][i]["answer"].startswith("ERROR") and "judge failed" not in data[l][1][i].get("note", "")
               for l in labels)
    ]
    cells = []
    for l in labels:
        sc = data[l][1]
        cov = sum(sc[i]["covered"] for i in ok); tot = sum(sc[i]["total"] for i in ok)
        cells.append(f"{cov}/{tot} = {100 * cov / tot:.1f}%")
    print(f"| Same {len(ok)} questions (no API error, no failed judge call in any run) | " + " | ".join(cells) + " |")

    # judge failures make a question score 0 for the wrong reason
    for label, a, sc in RUNS:
        failed = [i for i, q in enumerate(load(sc)["questions"], 1) if "judge failed" in q.get("note", "")]
        if failed:
            print(f"\nWARNING {label}: the judge call failed for questions {failed} (scored 0 by mistake). "
                  f"Run: python score_key_points.py --fix {sc.replace('_scores', '')}")

    # consistency check: a refused/error answer must score 0, otherwise the scores belong to another run
    for label, a, s in RUNS:
        answers, scores = load(a), load(s)["questions"]
        bad = [i for i, (x, y) in enumerate(zip(answers, scores), 1)
               if (x["answer"].startswith(NON_ANSWER) or x["answer"].startswith("ERROR")) and y["covered"] > 0]
        if bad or len(answers) != len(scores):
            print(f"\nWARNING {label}: scores do not match the answers file (questions {bad}). "
                  f"Re-run experiment and scoring so both files come from the same run.")

    print("\nFailure candidates in the final version (verbatim, copy into the README):")
    answers = load(RUNS[2][1]); scores = load(RUNS[2][2])["questions"]
    for i, (a, s) in enumerate(zip(answers, scores), 1):
        if a["answer"].startswith(NON_ANSWER) or a["answer"].startswith("ERROR") or s["score"] < 0.5:
            missed = [p["key_point"] for p in s["points"] if not p["found"]]
            print(f"\nQ{i} ({s['covered']}/{s['total']}): {a['question']}")
            print(f"  ANSWER: {a['answer'][:300]!r}")
            for m in missed:
                print(f"  MISSED: {m}")


if __name__ == "__main__":
    main()