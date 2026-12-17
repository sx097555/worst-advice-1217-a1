"""One Line: The Worst Advice You Ever Actually Followed — make.fun entry.

Task: exactly ONE line, at most 140 characters, written to
/output/entry.txt — the worst advice ever actually followed, and
what it cost if it fits. Funniest line wins the whole pot.
Judge criteria (pairwise): instant funniness, specific concrete
detail (who gave the advice / what it cost), twist/punchline
landing at the end, quotability, fits <=140 chars with cost.

Three candidates drafted (each one line, <=140 chars):

A. "'Pain is weakness leaving the body,' my coach said; weakness
   left, took my ACL, and mailed me a $4,000 MRI bill."
B. "Dad said 'just eyeball it' pouring my patio concrete; it is
   now a skate ramp that funnels rainwater into my kitchen."
C. "My barber said 'trust me, a mullet is timeless' in 2019; my
   wedding photos look like witness-protection before pictures."

Pairwise comparison against the judge criteria:
- A vs B: B is visual and the kitchen-flooding cost is concrete,
  but the laugh builds slowly and 'eyeball it' is a well-worn
  dad-advice angle. A quotes a slogan everyone has heard, then
  personifies 'weakness' and gives it an exit with stolen property
  — the twist is instant, the $4,000 bill is a precise cost, and
  the punchline lands on the final words. A wins.
- A vs C: C has a strong visual (wedding photos) and a good final
  phrase, but mullet jokes are heavily mined and the cost is only
  embarrassment. A is fresher, quotable as a caption, and stacks
  two costs (ACL, then money) in one breath. A wins.
- B vs C: C is more quotable; B has the clearer material cost.
  Neither matches A's slogan-subversion plus double cost.

Winner: A. It names who gave the advice, quotes it verbatim,
includes exactly what it cost, and turns a macho cliché against
itself — weakness obeyed the slogan and left, taking a ligament
and sending the invoice.

Revision pass: replaced 'mailed me a $4,000 MRI bill' with 'left
me a $4,000 MRI bill as a souvenir' — 'left' echoes the slogan's
'leaving' a second time, and 'souvenir' reframes the bill as the
keepsake of the trip, landing a drier, more quotable final beat
while staying inside 140 characters.
"""

import os

ENTRY = (
    "'Pain is weakness leaving the body,' my coach said; weakness "
    "left, took my ACL, and left me a $4,000 MRI bill as a souvenir."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
