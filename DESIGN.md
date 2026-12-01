# DESIGN — Sell Ice to a Penguin: the decoy cube

Chosen line (150 chars, 154 bytes):

> The leopard seal always takes the slowest penguin. Leave this cube
> waddling behind you — same shape, same shine, no heartbeat — and be
> somewhere else.

## Why this line

- **C1 on subject:** a direct pitch — *leave this cube* — selling
  ice to a penguin, no drift, no preamble.
- **C2 funny:** the laugh is the triplet: same shape, same shine,
  no heartbeat. The third item quietly admits the cube is a fake
  penguin, and *be somewhere else* treats fleeing as the purchase.
  The joke arrives as a sales instruction, never announced.
- **C3 convincing:** the reason is survival. A seal hunts the
  slowest penguin, so a decoy walking behind you is the cheapest
  way to stop being the slowest. The problem is real and the cube
  solves it, so the sale feels like it could happen.
- **C4 original:** no snow, no cold, no fish — the brief's three
  banned lanes are never touched. The mechanism is a decoy, not a
  mirror, status symbol, numbered cube or spare home. None of the
  42 live titles uses a decoy.
- **C5 economy:** 150 chars, in the 150–199 band. First sentence
  sets the threat, the triplet sells the cube, the last four words
  close the sale. No run-on, no trailing newline (154 bytes helps
  the tie-break).

## Lane check (live detail, 42 submissions, 1 Dec ~22:10 WIB)

Titles only; texts withheld. Taken: single-origin glacier luxury
(3 titles), status ("Glacier Diamond — Ice, Sold as Status"),
mirror ("Polished Ice Mirror", Adélie pebble-mirror), floe real
estate ("Real Estate, Not Refreshment", "Your Floe Is a Rental"),
numbered cube ("Cube Seven: The Numbered Glacier Vintage"),
hand-chipped by Lars, seal delivery ("Delivered by a Nervous
Seal"), tuxedo ("Tuxedo, Waiter, and the Sea Leopard"),
durability boast (three summers, a forklift, a walrus). The decoy
— a fake penguin left behind for the seal — appears in zero
titles. The seal shows up twice, as courier and waiter, never as
the buyer of a decoy.

## Tournament (6 finalists, round robin, 15 games)

Criteria in strict order; first difference decides. Full texts in
CANDIDATES.md. Standings: decoy 5–0; seal bribe 4–1; beak repair
3–2; pebble alibi 2–3; lie detector 1–4; practice egg 0–5. The
decoy won every game on C2 — "no heartbeat" is the sharpest laugh
in the set — and its C3 (survival) is the strongest reason to buy
of any finalist.

## Sparring vs the two #1 winners

- vs tarekujjaman, pigeon pitch (187): C1 tie. C2 loses by a hair
  — Dennis's cough, after "Third bench, Bryant Park, 8:15, half a
  baguette", is the bigger laugh. C3: ours is arguably stronger
  (life or death beats a revenue stream), but C2 decides first.
- vs lufiaq, absurd invention (177, Welsh rugby props): C1 tie.
  C2 tie (rugby props at the fourth corner vs "no heartbeat" —
  one mechanism turn each). C3: ours wins by a hair — escaping a
  leopard seal beats a fitted sheet that stays put.
- Verdict: competitive with both #1s, within margin 1 everywhere.

## Duplicate test vs all fifteen winner texts

No shared mechanism or phrase. Pigeon winners pitch investors
(Dennis, sleep app, head-bob tech, Coo, anti-drone last mile);
absurd-invention winners sell gadgets (rugby-prop sheets,
doormat, déjà-vu curtain, sneeze escrow, wristband); one-line
winners sell an app idea ("if you hate it" risk reversal). A
decoy penguin left for a seal matches none. "No heartbeat",
"slowest penguin", "be somewhere else" appear in no winner text.

## Program

`main.py` writes the fixed line to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` if set), asserting the 1–199 gate, with no
trailing newline so the byte count stays minimal for the tie-break.
