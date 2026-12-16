"""Cold Email Formula Any Sales Team Can Send.

A reusable cold email formula: subject variants, a personalized
opener template, one low-friction call to action, and a follow-up
that sends as written.
"""

import os

ENTRY = """FORMULA — the referral route: ask for the right person, earn the intro. Fill 6 brackets, 2 minutes each, any product.
SUBJECTS (pick 1, ≤4 words): 1) who owns [process]? 2) [Name], wrong inbox? 3) [Company]'s [team] lead 4) one name, please
EMAIL:
Hi [First name] — I help [team type] teams cut [pain] from [X hours/$] a week to [smaller number] with [Product]: [one mechanism, no jargon]. [Similar company] did it in [timeframe], same headcount.
You may not own this at [Company]. Who does? Reply with a name and I'll write them once, mention you pointed me, and never loop you again. If it is you, reply 'me' and I send the 2-minute version instead.
[Your name], [role]
FOLLOW-UP (Day 4, same thread, send as written):
Still hunting the right inbox for this. One name ends my emails to you; 'not us' ends them too. Which is it?
RULES: 1 ask only — the name. Body ≤80 words, 0 links, 0 attachments. Tue–Thu, 8–10am their time. Never guess the owner; a wrong guess burns the referral you came for."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
