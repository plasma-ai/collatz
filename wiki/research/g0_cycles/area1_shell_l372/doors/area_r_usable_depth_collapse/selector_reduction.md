---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_reduction
title: Bar item 4 reduced to one size lemma
desc: |
  Reduction note: bar item 4's residue is threshold feasibility, the
  criterion is the window Delta(r,j) = log2|D_j| - log2 K_{r,j} - b/2 >
  O(1) with window width C - A = 2 Delta/alpha + O(1), and the whole
  obligation reduces through (S1)/(S2) to a geometric-vs-logarithmic
  race in the ladder data. (S1) is proved on s1_size_lemma; the
  selector built on this reduction is selector_theorem. Driver:
  evidence/depth_free/selector_reduction.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-10-07T21:24:50Z
---

# Bar item 4 reduced to one size lemma

***

**Standing: author-recorded, tier 0, audit open.** This is a **reduction note**,
not a claim page: it mints nothing, proves no bar item, and must not be read as
discharging bar item 4. Its content is that bar item 4's remaining obligation is
a *single named inequality*, and that the route to that inequality runs through
L618's own part (ii). The named inequality (S1) is since **proved** on
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/s1_size_lemma|s1_size_lemma]],
and the selector built on this reduction is
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]];
this note remains the map that connects them to the bar.

## What is already uniform

Lemmas E (corner reduction), R (the `O(1)` staircase comparison), and V (the
valuation witness) of the horizon extension draft are **level-free**: they hold
at every level and every depth, with no per-level input. In particular
F_1/F_2/F_3 have `v_3(C') = 0` with no computation at all, and F_0's single
3-adic tie slice sits at `S_3 = q_j - 1 - v_3(K_{r,j})` with
`v_3(K_{r,j}) = 0` for odd `m` and `q_r` for even `m`.

Therefore the entire residue of bar item 4 is **threshold feasibility**.

## The criterion

The `F_0` base inequality needs `E_A > log2 K_{r,j} + b + 3 - log2|D_j|` —
the exact normalized family is `K·2^{b-E_A+1} < |D_j|/4`, which costs three
bits, not the two an earlier draft of this line printed (witness to the
one-bit gap: `K = 1, b = 10, D = 17, E_A = 8` passes the `+2` form and fails
the exact form; the door's staged proofs use the exact `+3` form
throughout); the
`F_3` base inequality needs `alpha(C+1) < log2|D_j| - log2 K_{r,j} - 2`, with
`alpha = log_2 3` and `b = p_{r+1} + p_r - 2`. Since `E_s = alpha·s + O(1)`, a
feasible `A < C` exists if and only if

    Delta(r,j) := log2|D_j| - log2 K_{r,j} - b/2  >  O(1).             (*)

`Delta` is not merely a pass/fail flag — it is the **width of the feasible
threshold window**:

    C - A  =  2·Delta(r,j)/alpha  +  O(1),

the correction being absolute (about 5 seams), not proportional. Checked against
every exactly-derived threshold pair the corpus now has:

| (r,j) | C − A exact | 2Δ/α | deviation (seams) |
|---|---:|---:|---:|
| (6,8) | 229 | 234.7 | 5.7 |
| (8,10) | 14,909 | 14,914.5 | 5.5 |
| (8,11) | 14,906 | 14,911.5 | 5.5 |
| (8,12) | 14,906 | 14,910.9 | 4.9 |
| (8,13) | 14,898 | 14,902.6 | 4.6 |

and the individual base-threshold predictions land within 1% of the exact values
(`A`: 62.8 / 676.4 / 677.9 / 678.2 / 682.3 against 64 / 678 / 679 / 679 / 683;
`C`: 294.0 / 15,587.3 / 15,585.9 / 15,585.6 / 15,581.4 against 293 / 15,587 /
15,585 / 15,585 / 15,581).

## The two size lemmas

    (S1)  log2 K_{r,j} = p_j - p_{r+1} + log2(q_j/q_{r+1}) + O(m)
    (S2)  log2 |D_j|  = p_j - log2 q_{j+1} + O(1)

reduce (*) to

    (p_{r+1} - p_r)/2  >  log2(q_j q_{j+1}/q_{r+1}) + O(m).           (**)

The left side grows **geometrically in r**; the right side grows only
**logarithmically in q_j**. So an admissible depth always exists, and a fixed
depth has very long reach.

**(S2) is classical convergent theory:**
`|D_j| = 2^{p_j}|1 - 2^{q_j alpha - p_j}|` with
`1/(q_j + q_{j+1}) < |q_j alpha - p_j| < 1/q_{j+1}`.

**(S1) was the one open brick — it is exactly the bound L618 declines to
claim** ("NOT claimed: any Archimedean bound on `K_{r,j}`"), and it is proved,
with explicit constants, on
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/s1_size_lemma|s1_size_lemma]].
The route that proof follows is the one this note names: the route is
L618(ii)'s matching-sum S-unit form: `K_{r,j}` is a sum of `F_m` monomials with
all coefficients 1, over matchings of the path `{r+2,…,j}`, and the
all-unmatched matching `prod A_n` **dominates** — a matched pair contributes
`B_n = 2^{p_n - p_{n-2}}` where its two unmatched vertices would contribute
`A_{n-1}A_n ≈ a_{n-1}a_n 2^{p_n - p_{n-2}}`. Hence
`log2 K_{r,j} = sum log2 A_n + O(m) = p_j - p_{r+1} + O(sum log a_n)`, which is
(S1). This is a bounded lemma about a sum with unit coefficients — **not** an
assumed coefficient bound, and so not the thing bar item 4 forbids.

## Measurements

A logarithmic recursion for `log2 K_{r,j}` and `log2|D_j|` was validated against
exact `bit_length` for **every** `0 <= r < j <= 13` (max deviation 0.9999 bits —
within `bit_length`'s own one-bit granularity) before being used at larger `j`.
The continued fraction is computed at three precisions (200/500/1000 digits) and
truncated to the precision-stable prefix, with its head pinned to the
exact-integer computation:
`[1,1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5,7,1,1,4,8,…]`.

**The existence measurement below is superseded by a decided
certificate.** The former row "levels 8..30 admitting some depth with
`Delta > 0` — all" was a floating-point measurement; it is replaced by an
exact decision (`evidence/depth_free/de_b_certificate.py`):
for **every** level `8 <= j <= 117` there exists a depth `3 <= r <= j-2`
satisfying the corpus's exact (W) and (G) — every admissible depth scanned,
exact integer brackets in **both** directions (a YES and a NO are each
proofs), zero undecided rows, all **68** Cond_3-failing levels in the range
certified, on **120 certified partial quotients** (rational-bracket
certified — `ln 2 = 2·atanh(1/3)`, `ln 3` likewise, explicit tail bounds,
Euclidean common-prefix of the interval endpoints — not precision-stable
floating truncation). Certifying-depth multiplicity runs 1–42 per level;
the tightest levels are `j = 8, 9` (exactly one depth, `r = 6`).

| measurement | result |
|---|---|
| (S1) residual, 45 `(r,j)` pairs, `j <= 30` | max **0.5 bits** (against `p_30 ≈ 7.7·10^14`) |
| depth existence, `8 <= j <= 117` | **DECIDED — all levels certified** (exact; see above) |
| minimal depth with `Delta > 0`, `j = 9..30` (floating measurement of (*), not the exact (W)) | **r = 6**, constant across the range; under exact (W) depth 6 reaches only `j <= 13` (depth_reach) |
| `Delta(8,j)` decay | **3.49 bits per level**, `j = 10..30` |
| `Delta(8,30)` | **11,749.7** — positive; window still ~14,830 seams |

**Consequence for the door's fixed-depth question.** A fixed depth does *not*
saturate anywhere near the bar's horizon: `r = 8` is still admissible at
`j = 30` with a ~14,830-seam window. The tight `F_0.base` margin at `j = 13`
(`|D_j|/4M = 1.443`) is an artifact of choosing the *minimal* admissible `A`, not
a saturation signal — the honest headroom measure is the window width `C - A`,
which is ~14,900 at every horizon level.

## Runnable check

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 selector_reduction.py
# EXIT=0, "ALL SECTIONS PASSED"
```

The report is written to `output/selector_reduction_output.json` (its
S1-status string records the standing at measurement time; the proof is the
s1_size_lemma page's). Expected runtime is about a minute. This driver is a
validated measurement — the logarithmic recursion is validated against exact
`bit_length` at every `0 <= r < j <= 13` before use at larger `j` — not an
exact-integer proof leg.
