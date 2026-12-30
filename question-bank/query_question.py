"""Search the consolidated question bank without loading the whole JSON into chat."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


BANK_PATH = Path(__file__).with_name("question_bank.json")


def normalize(value):
    """Make mixed Chinese/English queries tolerant of spaces and punctuation."""
    value = str(value or "").casefold()
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", value)


def load_bank():
    return json.loads(BANK_PATH.read_text(encoding="utf-8"))


def search(query="", *, question_id=None, kind=None, tag=None, limit=5, include_code=False):
    if limit <= 0:
        raise ValueError("limit must be a positive integer")
    bank = load_bank()
    query_text = normalize(query)
    tag_text = normalize(tag)
    results = []
    for item in bank["items"]:
        if question_id is not None and str(item.get("id")) != str(question_id):
            continue
        if kind and item.get("type") != kind:
            continue
        if tag_text and not any(tag_text == normalize(item_tag) for item_tag in item.get("tags", [])):
            continue
        haystack_raw = " ".join(
            [
                str(item.get("id", "")),
                str(item.get("title", "")),
                str(item.get("slug", "")),
                str(item.get("type", "")),
                str(item.get("category", "")),
                " ".join(item.get("tags", [])),
                str(item.get("focus", "")),
                str(item.get("prompt", "")),
            ]
        )
        haystack = normalize(haystack_raw)
        if query_text and query_text not in haystack:
            continue
        score = 0
        if query_text:
            if query_text == normalize(item.get("id", "")):
                score += 100
            if query_text in normalize(item.get("title", "")):
                score += 50
            if any(query_text == normalize(tag) for tag in item.get("tags", [])):
                score += 30
            if query_text in haystack:
                score += 1
        score += int(item.get("weight", 1))
        results.append((score, item))
    results.sort(key=lambda pair: (-pair[0], str(pair[1].get("id"))))
    output = []
    for _, item in results[:limit]:
        selected = {
            "id": item.get("id"),
            "type": item.get("type"),
            "title": item.get("title"),
            "difficulty": item.get("difficulty"),
            "category": item.get("category"),
            "tags": item.get("tags", []),
            "weight": item.get("weight"),
            "prompt": item.get("prompt"),
            "oral_answer": item.get("oral_answer"),
            "answer_levels": item.get("answer_levels", []),
            "follow_up_questions": item.get("follow_up_questions", []),
            "industry_extensions": item.get("industry_extensions", []),
            "common_traps": item.get("common_traps", []),
            "difficulty_ladder": item.get("difficulty_ladder"),
            "has_python_reference": bool(item.get("python_reference")),
            "has_cpp_reference": bool(item.get("cpp_reference")),
        }
        if include_code:
            selected["python_reference"] = item.get("python_reference")
            selected["cpp_reference"] = item.get("cpp_reference")
        output.append(selected)
    return output


def main():
    parser = argparse.ArgumentParser(description="Search Mock Interviewer questions")
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--id")
    parser.add_argument("--type", choices=["leetcode_hot100", "machine_learning", "ai_adapted"])
    parser.add_argument("--tag")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--include-code", action="store_true")
    args = parser.parse_args()
    if args.limit <= 0:
        parser.error("--limit must be a positive integer")
    print(json.dumps(search(args.query, question_id=args.id, kind=args.type, tag=args.tag, limit=args.limit, include_code=args.include_code), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
