"""One line, real pain: deploying on a Friday.

First draft, starting from the weekend as free lodging
for a bug nobody has met yet:
- I deployed on Friday so the bug could have the whole
  weekend to settle in and start a family.
- Deploying on Friday is giving one small bug two quiet
  days to unpack and make itself at home.
- I shipped on Friday and left production to babysit
  whatever I had just broken until Monday.

The family line has the right engine: Friday is not
just bad timing, it is unsupervised time, and the bug
uses it to put down roots. But settle in and start a
family are both familiar phrases, and the joke explains
its own motive with so, which spends words before the
payoff arrives. Babysit is warm but softer than the
pain the title promises.

Second draft, turning roots into tenancy, because a
tenant who cannot be evicted is exactly what a Friday
bug becomes by Monday morning:
- I deployed on Friday; by Monday the bug had unpacked,
  changed the locks, and started a family.
- Friday deploy: I gave one bug the weekend, and it
  came back Monday with a family and a mortgage.
- I deployed on Friday and by Monday the bug had
  changed the locks and left my pager number on the
  fridge.
- I deployed on Friday; by Monday, the bug had
  unpacked, changed the locks, and was charging me rent.

The mortgage is funny but a bug with a mortgage is a
cartoon; a bug charging rent reverses who owns
production, which is the real Monday feeling. Unpacked
sets the scene in one word, changed the locks raises
the stakes, and rent is the smallest, pettiest possible
ending, so it lands last with nothing after it. The
pager line is recognisable to on-call veterans but
needs that context, while rent needs none.

Final polish: reading it aloud, the semicolon is the
weekend passing in one beat, and by Monday does the
time skip without naming Saturday or Sunday. Keeping
the bug singular matters: one bug, left alone for two
days, ends up owning the place, which is sharper than
a swarm. Ninety-nine characters leaves headroom under
the cap, and every word before rent is setup the rent
needs, so nothing else earns its place. The program
below writes the line, reads it back off disk, and
refuses to call it done unless what landed is exactly
the chosen line, still one line and inside the limit.
"""

import os
import sys

LINE = (
    "I deployed on Friday; by Monday, the bug had unpacked, "
    "changed the locks, and was charging me rent."
)

LIMIT = 140
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("the line came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    if text != text.strip():
        raise ValueError("no padding around the punchline")
    text.encode("utf-8")


def main():
    validate(LINE)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != LINE:
        raise ValueError("what landed on disk is not the chosen line")
    validate(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
