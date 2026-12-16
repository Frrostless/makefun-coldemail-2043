"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA — send within 14 days of a real trigger: funding, hiring, launch, expansion. Fill 7 brackets, 2 minutes per prospect.
SUBJECTS (pick 1): 1) congrats on [trigger] 2) [Company]'s next [number] hires 3) after the [launch/raise] 4) [Name] — scaling [team]?
EMAIL:
Hi [First name] — congrats on [trigger + date] at [Company]. That growth usually breaks [process] first: [bottleneck] starts costing [hours/$] weekly. [Product] removes that step by [one mechanism]; [similar company] handled [X% more volume] with the same team.
Want the 3-bullet version for [Company]? Reply 'yes' — 60 seconds to read, no call attached.
[Your name]
FOLLOW-UP (Day 4, same thread, send as written):
Still happy to send those 3 bullets, or has the rush settled? Yes or no both work — no reply and I'll assume the timing is wrong, not the idea.
RULES: verify trigger and date publicly; never guess. Subject ≤5 words, body ≤80 words, 1 ask, 0 links. No trigger, no email — that rule is the personalization."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
