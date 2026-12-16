"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA — fill 6 brackets, send in 90 seconds, any product.
SUBJECTS (pick 1, ≤4 words): 1) [Company] + [outcome]? 2) quick idea for [team] 3) [Name], saw [trigger] 4) cut [pain] by [X]%?
EMAIL:
Hi [First name] — saw [trigger: launch, hire, post] at [Company]. Teams at that stage usually lose [X hours/$] a week to [pain]. [Product] fixes it by [one mechanism]; [similar company] got [result] in [timeframe] without [usual cost/effort].
Worth a look? Reply 'send' for a 2-minute teardown for [Company] — no call needed, and a no is fine.
[Your name], [role]
P.S. Not your area? Reply with the right name — that one word helps more than silence.
FOLLOW-UP (Day 3, same thread, send as written):
Floating this up — close the loop, or is cutting that weekly cost worth 2 minutes? Either works; a clear no saves us both another follow-up.
RULES: Tue–Thu, 8–10am their time. Body ≤75 words, 1 question, 0 links, 0 attachments. Every bracket must be true; if the trigger isn't real, don't send."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
