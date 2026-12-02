"""Weekly review report (louisville-open-data-2jj.3, step 3).

Joins the pulled records with the judge's verdicts and writes one markdown
page a person can read in ten minutes: what visitors asked, what they rated
low, where the judge and the visitor disagree, what was slow, which words the
bot failed to map onto the data, and which questions are worth a regression
case.

    python review/pull_interactions.py --days 7   # see its docstring for the MFA credentials step
    python review/judge.py --days 7
    python review/report.py --days 7        # writes <data>/reports/<end>-weekly.md

It makes no model calls and works without verdicts (the judge sections then
say so). The report quotes visitors' questions, so it is written under the
gitignored data directory, never into the repository.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from review.judge import all_verdicts, digest, load_day  # noqa: E402
from review.pull_interactions import DEFAULT_OUT, days_ending, percentile, summarize  # noqa: E402

LOW_STARS = 2
HIGH_STARS = 4
BAD_GRADES = ("C", "D")
GOOD_GRADES = ("A", "B")
MAX_LIST = 25  # a section longer than this is a table to query, not a page to read


def _q(text: str, limit: int = 140) -> str:
    """A question as one table-safe line."""
    text = " ".join(str(text or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _stars(rec: dict):
    return int(rec["stars"]) if rec.get("stars") is not None else None


def _ms(v) -> str:
    return "—" if v is None else f"{v / 1000:.1f}s"


def _table(headers: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return out


def _more(n: int) -> list[str]:
    return ["", f"…and {n - MAX_LIST} more."] if n > MAX_LIST else []


def join(records: list[dict], verdicts: dict[str, dict]) -> list[dict]:
    """One row per answer record (rating-only stubs kept, flagged), with the
    judge's verdict beside it when there is one."""
    rows = []
    for rec in records:
        v = verdicts.get(rec.get("answer_id")) or {}
        rows.append(
            {
                "rec": rec,
                "stub": "question" not in rec,
                "stars": _stars(rec),
                "reasons": list(rec.get("reasons") or []),
                "comment": rec.get("comment") or "",
                "grade": v.get("grade"),
                "categories": list(v.get("categories") or []),
                "verdict": v,
            }
        )
    return rows


def disagreements(rows: list[dict]) -> list[dict]:
    """The visitor and the judge on opposite sides. Either one may be wrong;
    that is the point of reading them."""
    return [
        r
        for r in rows
        if r["stars"] is not None
        and r["grade"]
        and (
            (r["stars"] >= HIGH_STARS and r["grade"] in BAD_GRADES)
            or (r["stars"] <= LOW_STARS and r["grade"] in GOOD_GRADES)
        )
    ]


def vocabulary_gaps(rows: list[dict]) -> list[dict]:
    """Words that did not reach a data value, from two independent signals:
    the judge naming one, and the pipeline's own repair step (the first query
    came back empty and was regenerated with the real values)."""
    out = []
    for r in rows:
        if r["stub"]:
            continue
        term = (r["verdict"].get("vocabulary_gap") or "").strip()
        d = digest(r["rec"])
        empty = d["row_count"] == 0
        if term or d["repaired"] or empty:
            signal = [s for s, on in (("judge", term), ("repaired", d["repaired"]), ("empty result", empty)) if on]
            out.append({**r, "term": term, "signal": ", ".join(signal)})
    return out


def golden_candidates(rows: list[dict]) -> list[dict]:
    return [r for r in rows if r["verdict"].get("golden_candidate")]


def build_report(records: list[dict], verdicts: dict[str, dict], days: list[str]) -> str:
    rows = join(records, verdicts)
    answers = [r for r in rows if not r["stub"]]
    s = summarize(records)
    graded = [r for r in answers if r["grade"]]
    out = [f"# Lou review — {days[0]} to {days[-1]}", ""]

    out += ["## At a glance", ""]
    stars = ", ".join(f"{k}★ × {v}" for k, v in s["stars"].items()) or "none"
    grades = {g: sum(1 for r in graded if r["grade"] == g) for g in ("A", "B", "C", "D")}
    out += [
        f"- **{len(answers)} answers** in {s['sessions']} sittings; {s['cache_hits']} were cached replays.",
        f"- Outcomes: {', '.join(f'{k} {v}' for k, v in sorted(s['outcomes'].items())) or 'none'}.",
        f"- **Rated: {s['rated']}** ({stars}); {s['low_rated']} at {LOW_STARS}★ or below.",
        (
            f"- **Judged: {len(graded)}** of {len(answers)} — " + ", ".join(f"{g} {n}" for g, n in grades.items()) + "."
            if graded
            else "- Judged: none. Run `python review/judge.py` for the judge sections below."
        ),
        f"- Latency: p50 {_ms(s['total_ms']['p50'])}, p95 {_ms(s['total_ms']['p95'])}.",
        "",
    ]

    low = sorted((r for r in rows if r["stars"] is not None and r["stars"] <= LOW_STARS), key=lambda r: r["stars"])
    out += [f"## Low-rated answers ({len(low)})", ""]
    if low:
        out += _table(
            ["★", "Judge", "Question", "Visitor's reasons", "Comment", "Answer ID"],
            [
                [
                    r["stars"],
                    r["grade"] or "—",
                    _q(r["rec"].get("question")) if not r["stub"] else "_(rating only: the record was not stored)_",
                    ", ".join(r["reasons"]) or "—",
                    _q(r["comment"], 200) or "—",
                    f"`{r['rec'].get('answer_id')}`",
                ]
                for r in low[:MAX_LIST]
            ],
        ) + _more(len(low))
    else:
        out += ["None."]
    out += [""]

    dis = disagreements(rows)
    out += [f"## Visitor and judge disagree ({len(dis)})", ""]
    if dis:
        out += _table(
            ["★", "Judge", "Question", "Judge's summary", "Answer ID"],
            [
                [
                    r["stars"],
                    r["grade"],
                    _q(r["rec"].get("question")),
                    _q(r["verdict"].get("summary"), 240),
                    f"`{r['rec'].get('answer_id')}`",
                ]
                for r in dis[:MAX_LIST]
            ],
        ) + _more(len(dis))
    else:
        out += ["None." if graded else "No verdicts yet."]
    out += [""]

    bad = [r for r in graded if r["grade"] in BAD_GRADES and r["stars"] is None]
    out += [f"## Judged C or D, not rated by the visitor ({len(bad)})", ""]
    if bad:
        out += _table(
            ["Judge", "Categories", "Question", "Evidence", "Answer ID"],
            [
                [
                    r["grade"],
                    ", ".join(r["categories"]) or "—",
                    _q(r["rec"].get("question")),
                    _q(r["verdict"].get("evidence"), 240),
                    f"`{r['rec'].get('answer_id')}`",
                ]
                for r in sorted(bad, key=lambda r: r["grade"], reverse=True)[:MAX_LIST]
            ],
        ) + _more(len(bad))
    else:
        out += ["None." if graded else "No verdicts yet."]
    out += [""]

    cats: dict[str, int] = {}
    for r in graded:
        for c in r["categories"]:
            cats[c] = cats.get(c, 0) + 1
    reasons: dict[str, int] = {}
    for r in rows:
        for c in r["reasons"]:
            reasons[c] = reasons.get(c, 0) + 1
    out += ["## What goes wrong", ""]
    if cats or reasons:
        names = sorted(set(cats) | set(reasons), key=lambda c: -(cats.get(c, 0) + reasons.get(c, 0)))
        out += _table(["Category", "Judge", "Visitors"], [[c, cats.get(c, 0), reasons.get(c, 0)] for c in names])
    else:
        out += ["Nothing flagged."]
    out += [""]

    broken = [r for r in answers if r["rec"].get("outcome") not in ("ok", None)]
    out += [f"## Answers that did not finish ({len(broken)})", ""]
    if broken:
        out += _table(
            ["Outcome", "Question", "Shown to the visitor", "Answer ID"],
            [
                [
                    r["rec"].get("outcome"),
                    _q(r["rec"].get("question")),
                    _q("; ".join(digest(r["rec"])["errors"]), 160) or "—",
                    f"`{r['rec'].get('answer_id')}`",
                ]
                for r in broken[:MAX_LIST]
            ],
        ) + _more(len(broken))
    else:
        out += ["None."]
    out += [""]

    out += ["## Latency", ""]
    if s["stage_p95_ms"]:
        out += _table(
            ["Stage", "p95"],
            [[k, _ms(v)] for k, v in sorted(s["stage_p95_ms"].items(), key=lambda kv: -(kv[1] or 0))],
        )
        out += [""]
        out += _table(
            ["Provider tier", "Calls", "p95"],
            [
                [k, s["tier_calls"][k], _ms(v)]
                for k, v in sorted(s["tier_p95_ms"].items(), key=lambda kv: -(kv[1] or 0))
            ],
        )
        live = [r for r in answers if not r["rec"].get("cache_hit") and r["rec"].get("total_ms") is not None]
        slow = sorted(live, key=lambda r: -r["rec"]["total_ms"])[:5]
        if slow:
            p95_live = percentile([r["rec"]["total_ms"] for r in live], 0.95)
            out += ["", f"Slowest live answers (live p95 {_ms(p95_live)}):", ""]
            out += _table(
                ["Total", "Question", "Answer ID"],
                [[_ms(r["rec"]["total_ms"]), _q(r["rec"].get("question")), f"`{r['rec']['answer_id']}`"] for r in slow],
            )
    else:
        out += ["No step timings in these records."]
    out += [""]

    gaps = vocabulary_gaps(rows)
    out += [f"## Vocabulary gaps ({len(gaps)})", ""]
    if gaps:
        out += [
            "Words that did not reach a data value. A term here is a candidate synonym for",
            "`grounding:` in the city pack.",
            "",
        ]
        out += _table(
            ["Term", "Signal", "Question", "Answer ID"],
            [
                [r["term"] or "—", r["signal"], _q(r["rec"].get("question")), f"`{r['rec'].get('answer_id')}`"]
                for r in gaps[:MAX_LIST]
            ],
        ) + _more(len(gaps))
    else:
        out += ["None."]
    out += [""]

    gold = golden_candidates(rows)
    out += [f"## Candidate golden cases ({len(gold)})", ""]
    if gold:
        out += _table(
            ["Judge", "Question", "Why", "Answer ID"],
            [
                [
                    r["grade"] or "—",
                    _q(r["rec"].get("question")),
                    _q(r["verdict"].get("golden_reason"), 200),
                    f"`{r['rec'].get('answer_id')}`",
                ]
                for r in gold[:MAX_LIST]
            ],
        ) + _more(len(gold))
        out += [
            "",
            "Draft them with `python review/promote.py` and review each before it goes into `eval/golden.yaml`.",
        ]
    else:
        out += ["None." if graded else "No verdicts yet."]
    out += [""]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--days", type=int, default=7, help="how many UTC days to report on (default 7)")
    ap.add_argument("--end", help="last day, YYYY-MM-DD UTC (default today)")
    ap.add_argument("--data", type=Path, default=DEFAULT_OUT, help=f"pulled records directory (default {DEFAULT_OUT})")
    ap.add_argument("--out", type=Path, help="report file (default <data>/reports/<end>-weekly.md)")
    args = ap.parse_args(argv)

    days = days_ending(args.end, args.days)
    records = [r for day in days for r in load_day(args.data, day)]
    if not records:
        print(f"no pulled records for {days[0]}..{days[-1]} under {args.data}; run review/pull_interactions.py first")
        return 1
    text = build_report(records, all_verdicts(args.data), days)
    out = args.out or args.data / "reports" / f"{days[-1]}-weekly.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"{len(records)} records -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
