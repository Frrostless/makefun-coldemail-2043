"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA: 1 observation + 1 cost + 1 proof + 1 yes/no ask = the whole email. Fill 8 brackets, delete nothing else.
SUBJECTS (pick 1): 1) [observation] at [Company] 2) [X hrs] back weekly? 3) how [peer] fixed [pain] 4) [Name], one idea
EMAIL:
Hi [First name] — [observation: what, where, when] suggests [Company] loses about [X hours/$] a week to [pain]. [Product] fixes it by [mechanism, ≤6 words]. [Peer, same size/industry] cut that cost [X%] in [timeframe], with no [extra hires/migration].
Should I send the 1-page breakdown of their setup, mapped to [Company]? Reply 'send' — 2 minutes to read, and a no costs nothing.
[Your name], [role]
FOLLOW-UP (Day 3, send as written):
Quick check on the breakdown — want it sent over, or is that cost already handled? Either answer closes this out cleanly.
QA BEFORE SEND: opener 100% verifiable; numbers real or removed; body ≤85 words; exactly 1 ask; 0 links/attachments/jargon. Tue–Thu, 8–10am their time. Any bracket unfilled = do not send."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
