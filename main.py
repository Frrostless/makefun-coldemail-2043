"""Cold Email Formula Any Sales Team Can Send.

Filled-example + swap-table revision: the previous fill-6-brackets
champion scored 49.59% in rounds 1-2; this orthogonal version is the
final-window draft: copy the filled example, swap 5 facts, send.
"""

import os

ENTRY = """FORMULA — copy the filled example, swap 5 facts, send.
SUBJECTS (pick 1, ≤4 words): 1) [Company] onboarding leak 2) saw the [trigger] 3) 6 hrs back weekly?
FILLED EXAMPLE (send as written after swaps):
Hi Maya — saw Northwind hired 12 support reps in March. Teams growing that fast lose 6 hrs a week re-answering the same 20 questions. HelpdeskAI drafts those replies from your own docs; a similar 40-person team cut first-response time 38% in 3 weeks, no new hires.
Want the 3 drafts it would write for Northwind? Reply 1 and I send them, 2 for next quarter, 3 and I never email again.
SWAP TABLE: Maya→[first name] · Northwind→[company] · hired 12 reps→[dated trigger] · 6 hrs→[defensible cost] · 38%→[peer result].
FOLLOW-UP (Day 4, same thread): Floating this up — 1, 2, or 3? Any number closes it, and a 3 costs you nothing.
RULES: trigger public and dated; every number true or deleted; body ≤80 words; 1 ask; 0 links. Cannot fill the swap table in 2 minutes? Do not send."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
