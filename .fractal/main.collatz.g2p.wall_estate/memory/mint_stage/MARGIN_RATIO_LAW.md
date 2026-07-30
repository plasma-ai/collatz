---
name: mint_stage/MARGIN_RATIO_LAW
desc: |
  CONVERGE 21.1: the window/state ratio law (N1) and the BRICK 1 reduction with the gap-word exact kernel (N3). Body verbatim from tmp/converge/; frontmatter added at staging.
created: 2026-07-29T23:51:10Z
updated: 2026-07-29T23:51:10Z
---

21.1 — CONVERGE new work

# mint_stage/MARGIN_RATIO_LAW

Outcome rung, per `.codex/math_prompt.md:515-516`: **Candidate proof** for the
algebra (parts 1–3), **Computational evidence** for the measured constant
(part 4). Tier 0 throughout; no mint id is held by this leaf.

Notation as in `tmp/attack/MARGIN_LEMMAS.md` (verified this step): `f(v) =
(2v-1)/3`; `A(v)` the least `a in {0,1,2,3}` with `2^a v = 2 or 8 (mod 9)`;
`x_j` the base stage state at odd-backstep epoch `j` with gap `a_j = A(x_j)`;
`y_j` its `4^l`-bumped companion with gap `ã_j`; `e_j = bitlen(y_j) -
bitlen(x_j)`; `d_j = y_j - 2^(e_j) x_j`; `W_j = |d_j| / 2^(e_j)`;
`M(x) = |x - 3·2^(bitlen(x)-2)|`; `mu(x) = x / 2^(bitlen(x)-1) in [1,2)`.
Lemma B2 (verified): `M(x_j) > W_j` forces base and companion onto the same
deep/shallow branch.

## 1. The signed drift recurrence has the base state's own multiplier

Write `w_j = d_j / 2^(e_j)`, the *signed* normalized drift (so `W_j = |w_j|`).
Dividing `MARGIN_LEMMAS.md`'s identity (3) through by `2^(e*_j)`, where
`e*_j = e_j + ã_j - a_j = e_{j+1}`:

    w_{j+1} = ( 2^(a_j + 1) w_j + 1 - 2^(-e*_j) ) / 3.                      (R)

**Proof.** Identity (3) reads `d_{j+1} = (2·2^(ã_j) d_j + 2^(e*_j) - 1)/3` with
`e_{j+1} = e*_j`. Divide both sides by `2^(e*_j) = 2^(e_j + ã_j - a_j)`:
the first term becomes `2·2^(ã_j) d_j / 2^(e_j + ã_j - a_j) = 2^(a_j+1) w_j`,
the second `1`, the third `2^(-e*_j)`. Divide by 3. QED

The point of (R): the amplification factor is `2^(a_j+1)/3`, built from the
**base** itinerary's steering gap alone. The companion's steering enters only
through the bounded correction `2^(-e*_j) in (0, 1]` (for `e*_j >= 1`). The base
state obeys `x_{j+1} = (2^(a_j+1) x_j - 1)/3` — **the same multiplier**. Drift
and state are amplified identically; they differ only in the `±1`, which is the
sign-site: the `-1` of `f` gives `x` its `-1` and gives `w` its `+1`.

Machine check: `repro/drift_sign_law.py` verifies (R) exactly (Fraction
arithmetic) on 4,000 high-floor epochs — `recurrence_failures: 0`
(`out/drift_sign_law.txt`).

## 2. The ratio law

Put `rho_j = w_j / x_j`. Then, exactly,

    rho_{j+1} = rho_j + ( rho_j + 1 - 2^(-e*_j) ) / ( 2^(a_j+1) x_j - 1 ),   (Q)

and with `rho_0 = 0`,

    rho_j = sum_{i<j} ( rho_i + 1 - 2^(-e*_i) ) / ( 2^(a_i+1) x_i - 1 ).     (Q')

**Proof.** By (R) and the state recurrence,

    rho_{j+1} = (2^(a_j+1) w_j + 1 - 2^(-e*_j)) / (2^(a_j+1) x_j - 1).

Subtract `rho_j = 2^(a_j+1) w_j / (2^(a_j+1) x_j)` in the form
`rho_j (2^(a_j+1) x_j - 1) = 2^(a_j+1) w_j - rho_j`; the displayed difference is
`(rho_j + 1 - 2^(-e*_j)) / (2^(a_j+1) x_j - 1)`. (Q') is the telescope, and
`rho_0 = 0` because `y_0 = 4^l x_0` gives `e_0 = 2l` exactly and `d_0 = 0`. QED

Consequence: **each epoch moves the ratio by only `O(1/x_i)`.** Every increment
is positive (for `e*_i >= 1`), so `rho_j` increases monotonically from 0, and

    rho_j <= (1 + max_{i<j} rho_i) · sum_{i<j} 1 / (2^(a_i+1) x_i - 1).      (B)

## 3. The certificate is an inhomogeneous-approximation statement

Since `x = mu(x)·2^(bitlen(x)-1)` and `3·2^(bitlen(x)-2) = (3/2)·2^(bitlen(x)-1)`,

    M(x_j) = |mu(x_j) - 3/2| · 2^(bitlen(x_j)-1),   W_j = rho_j · x_j,

so Lemma B2's hypothesis `M(x_j) > W_j` is **exactly equivalent** to

    | mu(x_j) - 3/2 |  >  rho_j · mu(x_j).                                   (C)

With (B) this is an avoidance statement of fixed absolute precision: if
`rho_j <= C / x_0` on a stage, then (C) holds as soon as

    | mu(x_j) - 3/2 |  >  2C / x_0     for every epoch j of the stage.       (D)

**The refinement that matters.** The precision demanded in (D) is set by the
stage's HEAD `x_0`, not by the current state `x_j`. The naive reading of the
door — that the divergence window widens as the stage's states grow — is wrong:
drift and state are amplified by the same factor (part 1), so the *ratio* barely
moves and the window keeps pace with the state instead of outrunning it. A stage
has at most `bitlen(x_0) - 1` epochs, so (D) asks at most `bitlen(x_0)` orbit
points to avoid one interval of width `~2^(-bitlen(x_0) + log2 4C)` around `3/2`.

That is where the door's remaining content lives, and it is an *effective*
inhomogeneous-approximation question: `log2 mu(x_j) = log2 x_j mod 1` and
`log2 x_{j+1} = log2 x_j + (a_j + 1 - log2 3) + O(2^(-bitlen))`, so the points
of (D) are an `a_j`-driven walk by the irrational `1 - log2 3` that must avoid a
`2^(-bitlen(x_0))`-neighbourhood of `log2(3/2)`. Carriers for that terrain are
already in the ledger and are cited, never re-proved: **L261** (tier 2, the
certified CF ladder for `log2 3`, convergents through `24727/15601`) and
**L328** (tier 1, `EIM(143/10, 360, 1)`), with **L260/L261** pricing the
aperiodic-bulk separator.

## 4. The measured constant

`repro/window_ratio_law.py` computes `C = max_j rho_j · x_0` exactly (Fraction
arithmetic) over the stage window, on four families —
`out/window_ratio_law.txt`:

| family | (head, l) pairs | max stage epochs | `C` within the stage |
| --- | ---: | ---: | ---: |
| odd units just above the floor `2^60` | 2,668 | 40 | 56.106 |
| odd units within `±2000` of `3·2^59` (at the cut) | 2,668 | 41 | 50.520 |
| the worst class `x_0 = 3·2^(b-2) - 1`, `b = 61..199` (`M(x_0) = 1`) | 278 | 128 | 8.611 |
| small odd units `< 3000` (below the floor, control) | 1,998 | 10 | 13.848 |

7,612 pairs; every one exact-integer/Fraction arithmetic. `C <= 56.11` on every
family tested, including the adversarially worst one — heads sitting one unit
from the cut, where `M(x_0) = 1` is the smallest value the functional can take
on a legal unit state (`M = 0` is impossible: `3·2^(b-2)` is divisible by 3).

**Fence.** `C <= 56.11` is measured, not proved. Turning (D) into a theorem needs
the missing rigorous input named in part 5.

## 5. The exact obstruction, its brick, and the reopening condition

Two named obligations remain, and they are all that remain:

- **BRICK 1 (pure arithmetic, no equidistribution needed) — reduced further, to a
  one-sided cap on the gap word.** See part 6: BRICK 1 follows from
  `N0(i) <= N2(i) + 2 N3(i) + D` on every prefix of a stage's gap word, with
  `Nk` the count of epochs carrying steering gap `k`. Measured `D <= 11`.
- **BRICK 2 (the effective statement).** (D) itself: at most `bitlen(x_0)` orbit
  points of a stage avoid the `2C/x_0`-neighbourhood of `3/2`, uniformly over
  every z-ladder rung. The total measure of the forbidden set is
  `~bitlen(x_0)·2^(-bitlen(x_0)+7)`, so the statement is heuristically
  overwhelming — the door page already says as much — but an effective proof
  needs an irrationality-measure input for `log2 3` applied to the `a_j`-walk.

**Reopening condition, stated so it can be checked.** The door's certificate arm
closes if and only if BRICK 1 and BRICK 2 both land; the counterexample arm needs
a rung whose stage contains an epoch with `|mu(x_j) - 3/2| <= rho_j·mu(x_j)` at
`x_0 >= 2^60` *and* blocks all of `l in {0,1,2}`. The finite exhibits of record
(`tmp/attack/MARGIN_EVENT_SEARCH.md`: odd heads 137 and 11072) show the
inequality in (C) is genuinely violable on legal unit states, so BRICK 2 cannot be
proved by any state-space-universal argument — it must consume the floor
`x_0 >= 2^60` or the rung inventory. That is the sharpest fence this pass
establishes.

## 6. BRICK 1 reduced to a one-sided cap on the gap word

Rung: **Candidate proof** for the reduction (6.1–6.2), **Computational evidence**
for the measured cap and the frequencies (6.3). Driver
`repro/brick1_reduction.py`, output `out/brick1_reduction.txt`;
`repro/gap_word_stationary.py`, output `out/gap_word_stationary.txt`.

### 6.1 The invariant already bounds the states

L247's stage invariant is `d_i = bitlen(x_i) - steps_i - 1 >= 0`, where `steps_i`
counts steering doublings *and* backsteps, so `steps_i = S_i + i` with
`S_i = sum_{m<i} a_m`. Each backstep drops `d` by exactly 1 (shallow) or 2
(deep), so `d_0 - 2i <= d_i <= d_0 - i` with `d_0 = bitlen(x_0) - 1`.
Substituting:

    bitlen(x_0) - i + S_i  <=  bitlen(x_i)  <=  bitlen(x_0) + S_i.            (L)

Checked on **2,998 real stages** across four families (floor-adjacent, at the
cut, the `M(x_0) = 1` worst class at `b = 61..259`, and small controls):
**0 violations of either side of (L)** (`L_violations: 0` in every row).

### 6.2 The reduction

From (L) with `x_i >= 2^(bitlen(x_i)-1)` and `x_0 < 2^(bitlen(x_0))`:

    x_0 / x_i  <=  2^(i + 1 - S_i),   so   sum_{i<n} x_0/x_i  <=  2 sum_{i<n} 2^(E(i)),

where `E(i) = i - S_i = sum_{m<i} (1 - a_m) = N0(i) - N2(i) - 2 N3(i)` (a gap of
0 contributes `+1`, of 1 contributes `0`, of 2 contributes `-1`, of 3 contributes
`-2`). **So BRICK 1 follows from a one-sided cap `E(i) <= D` on every prefix** —
a pure run/discrepancy statement about the mod-9 gap word, consuming no
equidistribution input whatsoever. This is precisely the shape of the ledger's
existing one-sided-cap machinery (L265's `(alpha, D)-UPPER-CAPPED` definition and
its run-cap lemmas) and of L247's own no-3-deep lemma.

### 6.3 Why the cap should hold — the gap word's exact kernel

The itinerary map is `x -> (2^(A(x)+1) x - 1)/3`, and because of the division by
3 the successor's class mod 9 is fixed by `x mod 27`; each unit class mod 9 has
exactly three unit lifts mod 27. Computing that kernel exactly gives a striking
structure:

    from r in {1, 2, 5, 7}:  successor uniform on {1, 4, 7}
    from r in {4, 8}:        successor uniform on {2, 5, 8}

with exact stationary vector `pi = (1: 2/9, 2: 1/9, 4: 2/9, 5: 1/9, 7: 2/9,
8: 1/9)`, inducing the gap law

    P(a = 0) = 2/9,  P(a = 1) = 4/9,  P(a = 2) = 1/9,  P(a = 3) = 2/9,

mean gap exactly `4/3`, hence **drift of `E(i)` exactly `1 - 4/3 = -1/3` per
epoch**. The measured frequencies over 2,998 stages are
`0.2227 / 0.4430 / 0.1123 / 0.2220` with mean `1.3335` — the exact law to three
decimals.

Two facts from this that are rigorous, not model-dependent:

- **`a = 0` runs pass only through residue 8.** From `r = 2` the successor is
  uniform on `{1, 4, 7}`, none of which is an `a = 0` residue, so `a = 0` at
  residue 2 can never be followed by another `a = 0`. From `r = 8` the successor
  lies in `{2, 5, 8}`, so a run continues only via `8 -> 8`. An `a = 0` run of
  length `r` therefore requires `r - 1` consecutive `8 -> 8` transitions, which
  pins `x` in a residue class of 3-adic depth `r` — a condition of density
  `3^(-(r-1))`. Measured longest `a = 0` run: **7**.
- **The direct sum is small.** `max_i sum x_0/x_i` measured: 169.75
  (floor-adjacent), 122.72 (at the cut), 26.96 (the `M(x_0) = 1` worst class),
  34.35 (small control). So `C' <= 170` on everything tested — consistent with
  the `C <= 56.11` of part 4.

**Honest fence on 6.3.** The kernel above is the *uniform-lift* kernel: it
assumes `x mod 27` is equidistributed over the three unit lifts of `x mod 9`. For
a fixed stage the gap word is deterministic, so `-1/3` is a drift under that
model, corroborated by measurement, not a theorem about an individual orbit. The
two bulleted facts do not depend on the model. What BRICK 1 still needs is a
deterministic cap — most plausibly via the `8 -> 8` depth argument above, which is
a finite 3-adic condition rather than a statistical one.

## What is NOT claimed

No all-rung certificate; no z-ladder termination; no `H_Fa`, F-a, L247, L248, or
Collatz conclusion. Parts 1–3 are algebra awaiting adversarial audit; part 4 is
finite. The twin `(2v+1)/3` flips the `+1` in (R) to `-1`, so `rho` decreases
from 0 and nothing here transports to the twin — the instrument is
sign-consuming, which is what pricing L321 demands. Nothing here is a
divergence-only claim, so the L34 constant-stride ghost is outside its
conclusion, and no almost-all-to-all inference is made.
