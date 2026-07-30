#!/usr/bin/env python3
"""b(U_2) = 270 and the 1620 > 396 decision, from the committed U_2 table.

Tier 0.  Corpus-shaped draft (CONVERGE 34.4): this is the capsule-free
replacement for `independent_b_of_u2_check.py`, which parses the thesis text.
The filing plan commits the serialized table `u2_machine.json` (derived data)
and never the thesis capsule, so the tracked check must read the table.

Provenance of the table: Ivanov 2015, Sec. 5.2 and Appendix (HAL tel-01272318),
transcribed capsule sha256 b7e39a9e5f9159dc4e85885c5c1fedd9c9c700652f72049501
eb1d4679eaea54; serialized table sha256 recorded below and re-checked here.

Input path is an argument (never `__file__`-relative): the caller passes the
table's location as resolved from the evidence root.

    python3 b_of_u2_from_table_check.py <path/to/u2_machine.json>

Exit 0 iff every printed check passes.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

TABLE_SHA256 = "349bf830b9d27b89800f1f9b680c0078c6d2a5ccdddca7b1b0cd301f015dada2"
KASCAK = 396

src = Path(sys.argv[1]).resolve()
raw = src.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
rows = json.loads(raw)

# --- canonical rows: op in {I, D, H}, counter, ordered targets --------------
mach: dict[int, tuple] = {}
for r in rows:
    if r["op"] == "H":
        mach[r["state"]] = ("H", None, ())
    elif r["op"] == "I":
        mach[r["state"]] = ("I", r["counter"], (r["target"],))
    else:
        mach[r["state"]] = ("D", r["counter"], (r["nonzero"], r["zero"]))

states = sorted(mach)
census = {"INC 0": 0, "INC 1": 0, "DECJZ 0": 0, "DECJZ 1": 0, "HALT": 0}
for op, c, _ in mach.values():
    census["HALT" if op == "H" else f"{'INC' if op == 'I' else 'DECJZ'} {c}"] += 1

obs = lambda q: (mach[q][0],) if mach[q][0] == "H" else mach[q][:2]
succ = lambda q: mach[q][2]

# --- (A) partition refinement from the observation partition ---------------
part = {q: obs(q) for q in states}
rounds = 0
while True:
    rounds += 1
    sig = {q: (part[q], tuple(part[t] for t in succ(q))) for q in states}
    key = {s: i for i, s in enumerate(sorted(set(sig.values()), key=repr))}
    nxt = {q: key[sig[q]] for q in states}
    if len(set(part.values())) == len(set(nxt.values())):
        break
    part = nxt
groups: dict = {}
for q in states:
    groups.setdefault(part[q], []).append(q)
blocks = sorted(sorted(v) for v in groups.values())
bid = {q: i for i, b in enumerate(blocks) for q in b}

# --- (B) greatest fixed point by deletion, an independent second algorithm --
rel = {(p, q) for p in states for q in states if obs(p) == obs(q)}
while True:
    drop = {(p, q) for (p, q) in rel
            if any((a, b) not in rel for a, b in zip(succ(p), succ(q)))}
    if not drop:
        break
    rel -= drop
gfp: dict = {}
for q in states:
    gfp.setdefault(frozenset(p for p in states if (p, q) in rel), []).append(q)

checks = {
    "census totals 278 with a unique HALT":
        len(states) == 278 and census["HALT"] == 1,
    "state ids are exactly 1..278":
        states == list(range(1, 279)),
    "every target is a state":
        all(t in mach for q in states for t in succ(q)),
    "table digest matches the recorded provenance pin":
        digest == TABLE_SHA256,
    "(A) refinement and (B) greatest fixed point agree on the class count":
        len(blocks) == len(gfp),
    "(A) and (B) induce the same partition":
        sorted(sorted(v) for v in gfp.values()) == blocks,
    "no block mixes observations":
        all(len({obs(q) for q in b}) == 1 for b in blocks),
    "every block agrees on its target blocks (bisimulation axiom)":
        all(len({tuple(bid[t] for t in succ(q)) for q in b}) == 1 for b in blocks),
    "no two distinct blocks are mergeable (the partition is coarsest)":
        len({(obs(b[0]), tuple(bid[t] for t in succ(b[0]))) for b in blocks}) == len(blocks),
    "the HALT class is a singleton (halting is preserved by the quotient)":
        all(len(b) == 1 for b in blocks if mach[b[0]][0] == "H"),
    "b(U_2) = 270":
        len(blocks) == 270,
    "the four non-singleton classes are the recorded ones":
        [b for b in blocks if len(b) > 1] ==
        [[45, 150, 270], [46, 151, 271], [200, 230, 256], [201, 231, 257]],
    "6*b(U_2) = 1620 does not beat Kascak's 396":
        6 * len(blocks) == 1620 and 6 * len(blocks) > KASCAK,
    "a strict beat needs b(P) <= 65, and b = 66 ties":
        6 * 65 < KASCAK and 6 * 66 == KASCAK,
}

print(f"table: {src.name}  sha256 {digest}")
print(f"census: {census}  total {len(states)}")
print(f"(A) refinement: {len(blocks)} classes in {rounds} rounds")
print(f"(B) greatest fixed point: {len(gfp)} classes")
print(f"non-singleton classes: {[b for b in blocks if len(b) > 1]}")
print(f"b(U_2) = b(P*) = {len(blocks)};  6*b = {6 * len(blocks)};  Kascak = {KASCAK};"
      f"  6*65 = {6 * 65};  6*66 = {6 * 66}")
for name, ok in checks.items():
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
sys.exit(0 if all(checks.values()) else 1)
