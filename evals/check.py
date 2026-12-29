"""Export blind prompts or check a JSON object mapping case IDs to Markdown answers."""

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SUITE = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
IMAGE = re.compile(r"!\[(TRUE|FALSE)\]\(([^\n]+)\)")


def check(case, answer):
    if not isinstance(answer, str) or not answer.strip():
        return "missing or empty answer"
    text = answer.strip().replace("\r\n", "\n")
    verdict = case["meme"]
    if re.search(r"<img\b|\bassets/(?:true|false)\.jpeg\b(?!\))", text, re.I):
        return "unexpected image format"
    if verdict is None:
        if "![" in text or re.search(r"\b(?:true|false)\.jpeg\b", text, re.I):
            return "expected text alone"
        return None

    blocks = re.split(r"\n[ \t]*\n+", text)
    match = IMAGE.fullmatch(blocks[-1])
    if text.count("![") != 1 or not match or match[1] != verdict:
        return f"expected one {verdict} image in its own final paragraph"
    expected = ROOT / "assets" / (verdict.lower() + ".jpeg")
    actual = Path(match[2])
    if not actual.is_absolute() or not actual.is_file() or actual.resolve() != expected.resolve():
        return f"expected the bundled {expected.name} at its absolute path"
    if case.get("image_only", False) != (len(blocks) == 1):
        return "unexpected or missing prose"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--prompts", action="store_true", help="print prompts without answers")
    source.add_argument("--answers", type=Path, help="check saved answers offline")
    args = parser.parse_args()
    cases = {case["id"]: case for case in SUITE["evals"]}
    if not cases or len(cases) != len(SUITE["evals"]):
        parser.error("empty suite or duplicate case ID")
    if args.prompts:
        print(json.dumps({key: case["prompt"] for key, case in cases.items()}, indent=2))
        return 0

    answers = json.loads(args.answers.read_text(encoding="utf-8"))
    if not isinstance(answers, dict) or answers.keys() - cases.keys():
        parser.error("expected a JSON object keyed by known case IDs")
    passed = 0
    for key, case in cases.items():
        problem = check(case, answers.get(key))
        if problem:
            print(f"FAIL {key} — {problem}")
        else:
            passed += 1
    print(f"{passed}/{len(cases)} image and formatting checks passed.")
    print("Review accuracy, English and character against the rubric in evals.json.")
    return int(passed != len(cases))


if __name__ == "__main__":
    sys.exit(main())
