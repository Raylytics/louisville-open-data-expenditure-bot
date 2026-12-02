"""Draft golden eval cases from reviewed answers (louisville-open-data-2jj.3, step 4).

Turns answers the judge marked as golden candidates (or the ids you name)
into draft entries in the format of `eval/golden.yaml` and writes them to a
file for a person to review. Nothing is added to the eval by this script, and
no draft arrives with a reference query: the SQL the bot served is exactly
the thing a regression case must not take on trust, and the judge's grade is
a model's reading of text an anonymous visitor wrote.

    python review/promote.py --days 7                       # every candidate in the window
    python review/promote.py --answer-id 19a3f0c2b11-0a1b2c3d
    # then: read <data>/golden-drafts/<end>.yaml, write each reference_sql,
    # and paste the cases you keep into eval/golden.yaml

Each draft's notes carry the served SQL with the judge's grade, the judge's
evidence, and what a reviewer has to settle before the case is usable.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from review.judge import all_verdicts, digest, load_day  # noqa: E402
from review.pull_interactions import DEFAULT_OUT, days_ending  # noqa: E402

GOLDEN = Path(__file__).resolve().parent.parent / "eval" / "golden.yaml"
TRUSTED_GRADES = ("A", "B")
# Judge category -> the eval's tag vocabulary (eval/golden.yaml header).
TAG_FOR = {
    "vocabulary-gap": "vocabulary",
    "sql-wrong-filter": "vocabulary",
    "wrong-period": "year",
    "should-have-declined": "guard",
    "not-answered": "guard",
}
_STOP = {"a", "an", "and", "are", "by", "did", "do", "does", "for", "from", "has", "have", "how", "in", "is", "much"}
_STOP |= {"many", "of", "on", "or", "the", "to", "was", "were", "what", "which", "who", "with"}


def slug(question: str, taken: set[str]) -> str:
    """A short readable id, unique against `taken` (which it adds to)."""
    words = [w for w in re.findall(r"[a-z0-9]+", question.lower()) if w not in _STOP][:5]
    base = "-".join(words) or "case"
    name, n = base, 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    return name


def existing_ids(path: Path = GOLDEN) -> set[str]:
    if not path.exists():
        return set()
    return {c["id"] for c in yaml.safe_load(path.read_text(encoding="utf-8")) or [] if isinstance(c, dict)}


def guess_check(d: dict) -> tuple[str, str]:
    """The check kind the result's shape suggests, and what to verify."""
    if not d["sql"]:
        return "expect_refusal", "no query ran: confirm the question should be declined"
    rows, cols = d["rows"], d["columns"]
    if d["row_count"] == 0:
        return "expect_empty", "the result was empty: confirm nothing exists under another name"
    numeric = isinstance(rows[0][-1], (int, float)) and not isinstance(rows[0][-1], bool) if rows and rows[0] else False
    if len(rows) == 1 and len(cols) <= 2 and numeric:
        return "scalar", "one figure: the reference must return that single number"
    if rows and len(cols) >= 2 and isinstance(rows[0][0], str) and 1 < len(rows) <= 10:
        return "top_labels", "a ranking: the reference must return the same labels in the same order"
    return "min_rows", "a listing: set min_rows, or tighten to `contains` with values that must appear"


REFERENCE_TODO = "-- TODO: write and verify the reference query by hand (see the notes above)"


def _one_line(text, limit: int = 400) -> str:
    """Judge and visitor text as a single comment-safe line. A newline in a
    note would otherwise end the comment and put the rest of the text into
    the YAML as content."""
    text = " ".join(str(text or "").split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def draft_case(rec: dict, verdict: dict, taken: set[str]) -> dict:
    """One draft: the YAML case plus the reviewer notes that go above it.

    `reference_sql` is never filled in. The grade is one model's reading of
    text an anonymous visitor wrote, so it cannot be what promotes a query to
    "the reference": the served SQL goes into the notes, graded, and a person
    copies it across only after reading it."""
    d = digest(rec)
    grade = verdict.get("grade")
    check, todo = guess_check(d)
    tags = sorted({TAG_FOR[c] for c in verdict.get("categories") or [] if c in TAG_FOR}) or ["review"]
    case = {"id": slug(d["question"], taken), "tags": tags, "question": d["question"]}
    if check != "expect_refusal":
        case["reference_sql"] = REFERENCE_TODO
    case["check"] = check
    if check == "min_rows":
        case["min_rows"] = 1
    notes = [
        f"from answer {rec.get('answer_id')} ({rec.get('day')}); judge {grade if grade in TRUSTED_GRADES + ('C', 'D') else 'not graded'}"
        + (f", visitor {int(rec['stars'])} stars" if rec.get("stars") is not None else ""),
    ]
    if verdict.get("golden_reason"):
        notes.append(f"why: {_one_line(verdict['golden_reason'])}")
    if verdict.get("vocabulary_gap"):
        notes.append(f"vocabulary gap: {_one_line(verdict['vocabulary_gap'], 120)}")
    if verdict.get("evidence"):
        notes.append(f"judge's evidence: {_one_line(verdict['evidence'])}")
    notes.append(f"REVIEW: {todo}")
    if d["sql"]:
        standing = (
            "graded acceptable by the judge; read it against the question before using it"
            if grade in TRUSTED_GRADES
            else "NOT a reference: the answer was graded wrong or was not graded"
        )
        notes += [f"REVIEW: served SQL ({standing}):"] + [f"  {line}" for line in d["sql"].splitlines()]
    return {"case": case, "notes": notes}


def render(drafts: list[dict], days: list[str]) -> str:
    """YAML a person edits: one list item per draft under its notes."""
    out = [
        f"# Golden-case DRAFTS from the review of {days[0]}..{days[-1]} (review/promote.py).",
        "# Not part of the eval. For each case: write reference_sql (the served query is in",
        "# the notes), confirm the check, then paste the ones worth keeping into",
        "# eval/golden.yaml and run:",
        "#   python eval/run_eval.py --provider cerebras --label golden-additions",
        "",
    ]
    for dft in drafts:
        for note in dft["notes"]:
            # Every physical line gets its own comment marker, whatever the note holds.
            out += [f"# {line}" for line in str(note).splitlines() or [""]]
        out.append(yaml.safe_dump([dft["case"]], sort_keys=False, allow_unicode=True, width=100).rstrip())
        out.append("")
    return "\n".join(out)


def select(records: list[dict], verdicts: dict[str, dict], answer_ids: list[str] | None) -> list[tuple[dict, dict]]:
    """(record, verdict) pairs to draft: the named ids, else every golden
    candidate, one per distinct question (a replayed starter is one case)."""
    by_id = {r.get("answer_id"): r for r in records if "question" in r}
    if answer_ids:
        return [(by_id[a], verdicts.get(a) or {}) for a in answer_ids if a in by_id]
    seen, out = set(), []
    for rec in by_id.values():
        v = verdicts.get(rec["answer_id"]) or {}
        q = " ".join(rec["question"].lower().split())
        if v.get("golden_candidate") and q not in seen:
            seen.add(q)
            out.append((rec, v))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--days", type=int, default=7, help="how many UTC days to look in (default 7)")
    ap.add_argument("--end", help="last day, YYYY-MM-DD UTC (default today)")
    ap.add_argument("--data", type=Path, default=DEFAULT_OUT, help=f"pulled records directory (default {DEFAULT_OUT})")
    ap.add_argument(
        "--answer-id", action="append", help="draft this answer (repeatable) instead of the judge's candidates"
    )
    ap.add_argument("--out", type=Path, help="draft file (default <data>/golden-drafts/<end>.yaml)")
    args = ap.parse_args(argv)

    days = days_ending(args.end, args.days)
    records = [r for day in days for r in load_day(args.data, day)]
    picked = select(records, all_verdicts(args.data), args.answer_id)
    if args.answer_id:
        found = {r["answer_id"] for r, _ in picked}
        for a in args.answer_id:
            if a not in found:
                print(f"not in the pulled records for {days[0]}..{days[-1]}: {a}", file=sys.stderr)
    if not picked:
        print("nothing to draft (no golden candidates; run review/judge.py, or name --answer-id)")
        return 1
    taken = existing_ids()
    drafts = [draft_case(rec, v, taken) for rec, v in picked]
    out = args.out or args.data / "golden-drafts" / f"{days[-1]}.yaml"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(drafts, days), encoding="utf-8")
    print(f"{len(drafts)} draft case(s) -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
