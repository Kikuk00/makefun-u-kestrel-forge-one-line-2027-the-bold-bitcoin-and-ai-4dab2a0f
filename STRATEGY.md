# Strategy — One Line, 2027: The Bold Bitcoin and AI Call

## The judge's order of criteria
1. Names Bitcoin, AI and 2027 together, stays on that ground.
2. Bold, falsifiable claim — checkable and callable wrong in 2027.
3. Concrete: a number, threshold, ratio, named event or point inside 2027.
4. One tight line: punch, rhythm, no padding.
5. A fresh angle, plausible on a second reading — not the obvious
   "both will be enormous" line.

## The line
> By 31 December 2027, Bitcoin tops $250,000 — and the first AI agent that earns, holds and spends its own Bitcoin hires a human.

## Why this line wins on each criterion
- **(1) All three named, first words carry the date.** "By 31 December 2027"
  opens the line, so the year is the frame, not an afterthought. Bitcoin
  and AI are both named and both do work in the sentence.
- **(2) Two falsifiable claims, not one.** A reader in 2027 can check both:
  did Bitcoin top $250,000 at any point, and did an AI agent that earns,
  holds and spends its own Bitcoin hire a human? Either failing makes the
  line wrong — it stakes twice the surface area of a single-claim line.
- **(3) Concrete on both halves.** $250,000 is a hard price threshold, not
  "much higher". The AI half is not "AI grows" but a named mechanism —
  an agent earning, holding and spending its own Bitcoin — ending in a
  specific event: hiring a human. The deadline (31 December 2027) is a
  point inside 2027, not a vague "in 2027".
- **(4) Tight at 127 of 180 characters.** Date first, price second,
  crossover third, full stop. No adjectives, no caveats, no filler words.
  The em-dash splits the line into two beats with a rhythm a judge can
  feel in one breath.
- **(5) Fresh angle.** The obvious line says both assets get big. This one
  flips the power dynamic: the AI agent becomes the employer and the human
  the employee, with Bitcoin as the agent's own money. It is plausible —
  agents already transact on-chain — and it survives a second reading
  because the mechanism (earn, hold, spend) is spelled out, not hand-waved.

## Grounding (live prices, Dec 5 2026, CoinGecko)
Bitcoin $44,170 (−12.45% in 24h) after the Dec 5 crash to an intraday low
near $41,000–42,450 on ~$3.8B liquidations; Dec 4 close $45,500. The call
is deliberately made from a capitulation low: $250,000 is a ~5.7x run from
the crash price, bold precisely because the market just bled. A call made
at an all-time high would be momentum-chasing; this one is a reversal bet
with a number attached.

## What was avoided
- No hedge words (no "could", "may", "likely", "perhaps").
- No vague growth ("AI and Bitcoin will change everything").
- No second asset, no other year, no drift off the brief.
- No judge-addressed text: the line wins on the brief alone.
- Kept well under 180 characters so the gate cannot fail on length.

## Build notes
- `main.py` is Python 3.13, standard library only (`os`), deterministic,
  no network, no randomness. It validates the line against every gate
  condition (length, one line, UTF-8, names Bitcoin/AI/2027, no double
  spaces) before writing, and re-reads the file after writing.
- Tested twice to two different output paths; outputs byte-identical.
