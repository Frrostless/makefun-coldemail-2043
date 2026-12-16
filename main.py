"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA — 3 sentences, 1 question, breakup follow-up. Fill 6 brackets; any bracket over 30 seconds means the prospect isn't researched enough.
SUBJECTS (pick 1): 1) [Company] + [outcome] 2) quick question, [Name] 3) [pain] at [Company]? 4) worth 60 seconds?
EMAIL:
Hi [First name] — noticed [one verifiable detail] at [Company], which usually means [pain] eats [X hours/$] a week. [Product] cuts that by [mechanism]; [similar company] saw [result] in [timeframe]. Open to a 2-line summary for your team?
[Your name]
P.S. Wrong person? A name to try instead helps.
FOLLOW-UP (Day 5, last one, send as written):
I'll close the loop after this. Reply 1 and I send the summary, 2 and I check back next quarter, or 3 and I never email again. Any number takes two seconds — silence leaves us both guessing.
RULES: body ≤60 words, one question mark total. Subjects ≤4 words, lowercase, no punctuation tricks. Stop after the follow-up; a third email halves trust and adds nothing."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
