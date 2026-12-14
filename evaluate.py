"""Run the fixed question set and report answer, decline, and citation results."""

import argparse
import json
from pathlib import Path

from assistant import answer


def check(case, result):
    if not case["answerable"]:
        if result["answerable"]:
            return False, "WRONG ANSWER GIVEN (should have declined)"
        return True, ""

    if not result["answerable"]:
        return False, "MISSED (declined an answerable question)"

    if not set(case["sections"]) <= set(result["sections"]):
        return False, f"WRONG SECTION: {result['sections']}"

    text = result["answer"].lower()
    if not any(keyword.lower() in text for keyword in case["any"]):
        return False, f"WRONG CONTENT: missing one of {case['any']}"

    return True, ""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()

    cases = json.loads(Path("test_questions.json").read_text(encoding="utf-8"))
    rows = []
    wrong_answers = 0
    missed = 0
    other = 0

    for case in cases:
        result = answer(case["q"], offline=args.offline)
        passed, problem = check(case, result)
        if not passed:
            if problem.startswith("WRONG ANSWER"):
                wrong_answers += 1
            elif problem.startswith("MISSED"):
                missed += 1
            else:
                other += 1
        rows.append((passed, case, result, problem))

    lines = []
    for passed, case, result, problem in rows:
        expected = "answer" if case["answerable"] else "decline"
        got = "answered" if result["answerable"] else "declined"
        mark = "PASS" if passed else "FAIL"
        line = f"{mark}: {case['q']} (expected {expected}, got {got})"
        if problem:
            line += f"\n  -> {problem}"
        lines.append(line)

    correct = sum(row[0] for row in rows)
    answerable = [row for row in rows if row[1]["answerable"]]
    unanswerable = [row for row in rows if not row[1]["answerable"]]

    lines += [
        "",
        f"Overall: {correct}/{len(rows)} correct",
        f"Answerable: {sum(row[0] for row in answerable)}/{len(answerable)}",
        f"Declined: {sum(row[0] for row in unanswerable)}/{len(unanswerable)}",
        f"Wrong answers given (worst kind): {wrong_answers}",
        f"Missed answers (declined too much): {missed}",
        f"Other errors (wrong section or wrong content): {other}",
    ]

    report = "\n".join(lines)
    print(report)
    Path("eval_results.txt").write_text(report + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
