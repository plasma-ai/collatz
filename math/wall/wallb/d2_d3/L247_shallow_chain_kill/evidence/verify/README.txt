# L247 verification harness

Independent attack and verification harness for the whole-row
verification of L247 (`math/wall/wallb/d2_d3/L247_shallow_chain_kill`)
at pin `9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`, run by verify steward
`presail.collatz.wallb.verify_l247`. The report consuming these legs is
`../report/REPORT.md`.

## Rerun

```sh
bash run_all.sh        # runs every leg; exit 0 iff all pass
```

`../scripts/test.sh` invokes `run_all.sh` automatically. The Python
interpreter defaults to the repo's plasma env
(`/Users/aturner/.pyenv/versions/plasma/bin/python`, override with
`PLASMA_PY=...`); legs B and C are stdlib-only and run on any
Python >= 3.11. Leg A extracts committed bytes fresh from the pin on
every run (into `../tmp/leg_a_work/`, wiped first), so a clean state is
re-established by the leg itself.

## Exact-arithmetic discipline

Every verdict-bearing computation uses Python big integers and
`fractions.Fraction` only. No float touches any verdict path: horizon
windows use `bit_length()` (k(x) = floor(log2 x) = bitlen(x) - 1 exactly
for positive x), valuations use 2-adic bit tricks / divmod, and all
certificate responses (betas, gamma tables, budgets, oscillations) are
Fractions.

## Legs

- **leg_a_author_rerun.sh** — the author's route, re-run from committed
  bytes: extracts the L247 evidence, the sibling L246 evidence (the
  statement's "forward cross-validation … 200/2001/20011 bits" exhibit
  is committed there, not under L247), and the pinned `tools` package;
  runs both `evidence/main.py` in full mode with the pinned tools forced
  first on `PYTHONPATH` (and asserts the import actually resolved to the
  pin extraction); greps the statement's committed-exhibit numerics
  (start bitlens 85/6193/28836, the r = 12/16 sha256 reproductions, the
  m = 4 response sum +9/2, max deep run 2, the 200/2001/20011-bit
  forward legs) out of the live output.
- **leg_b_forward_affine.py** — the structurally disjoint reproduction
  (disjointness stated in the module docstring and in the report):
  chains harvested FORWARD from hop orbits of deterministic seeded
  starts (vs the author's backward stage constructor), hop computed
  ONE-SHOT by the affine window identity 2^k hop(x) = 3^o x + C_w with a
  hard divisibility check (vs the author's streaming k-fold iteration),
  and the telescoping cancellation tested hop-by-hop against seeded
  random rational betas and random gamma tables for m in {0, 2, 4, 6}
  (vs the author's fixed table evaluated only at the endpoints).
- **leg_c_lemma_attacks.py** — adversarial attacks on every
  backward-construction lemma in the statement: backstep legality/
  oddness, unit classes with a sharpness control (v == 5 mod 9), the
  ord_9(2) = 6 steering bound with its tight case, the deep/shallow
  dichotomy form checked against ground-truth bitlen drops at the exact
  boundary and under doubling, the stage-drop lemma, a triple-deep
  search WITH interleaved doublings (stronger than the proof page's
  undoubled recursion — its stated F-a fence) exhaustive to v < 2^17
  and randomized near the boundary at 61/200/1000 bits, the undoubled
  exact recursion 9 u2 = 4v - 5 with its 27 < 32 closing bound, and the
  X4 trick plus the sharper hop(2x) = hop(x).

## Failing inputs

Every check names, in its leg's docstring, the input that would make it
fail; no leg is a tautology. Sanity spot: flipping the odd branch to
(3x - 1)/2 in leg B's `hop_stream` breaks B2; corrupting a gamma table
entry breaks B4's exactness; a legal deep-deep-deep run anywhere in
C5's search space prints it and fails the leg.
