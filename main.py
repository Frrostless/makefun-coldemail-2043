"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA — peer proof + small pilot. Fill 7 brackets; keep every claim checkable.
SUBJECTS (pick 1): 1) how [peer] cut [pain] 2) [Company] vs [current way] 3) 14-day test, [Name]? 4) [result] in [timeframe]
EMAIL:
Hi [First name] — [peer company] handled [pain] the way [Company] does now, until it cost [X hours/$] a week. They switched to [Product] for [mechanism] and got [result] in [timeframe], beside their current setup — no rip-and-replace.
Test it likewise: 14 days, real workload, success = [one measurable target] or we walk away. Reply 'pilot' for the 5-line setup plan — no contract, no call first.
[Your name]
FOLLOW-UP (Day 4, send as written):
Floating the pilot back up — 14 days, one target, walk away if it misses. Worth a try, or check back later? One word settles it.
RULES: peer real, similar size/industry. Body ≤90 words, 1 ask, 0 links. Never name a competitor you can't prove they use. Target unmeasurable in 14 days? Shrink the target, not the honesty."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
