---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction
desc: |
  The moving-tail cap bridge (TC) -- the localization the tier-1
  universal-prefix lemma needs before it can be invoked on an MCLD
  residual cell -- is not a missing localization theorem. Given the
  live-target band S(w) <= (767/500) 3^K and the cell-spectrum floor
  S(P) >= 3^f - 2^f, the exact split identity
  S(w) = 3^k S(P) + 2^n S(V) caps the tail carry and reduces (TC) to a
  ONE-SIDED DISCREPANCY BOUND on the crossing prefix:
  with delta_r = n_r - f_r log2 3, (TC) holds whenever f_r >= 2,
  k_r >= 3 and delta_r > -log2(1250/267) = -2.2270, while the companion
  delta_r <= log2(767/500) = 0.6173 is already forced by the band. The
  height branch is unconditional for f_r >= 2 (exact rational sign
  computation); only the support branch carries the threshold. (TC) is
  therefore automatic whenever f_r < 1.7095 r + 3.8071, and requiring
  the strip at every crossing of the collapse band is a
  bounded-remainder condition on the halving necklace -- the family of
  L367's Christoffel clause, weaker than 1-balance so no kill follows.
  Both filed (TC) countermodels are band-inadmissible, and for the
  affine one the band is exactly the repair. Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T08:14:18Z
updated: 2026-08-01T08:59:47Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/_index|evidence/]]: Exact drivers for the (TC) reduction -- standard library only, exact
int/Fraction arithmetic throughout, deterministic; each writes only
the JSON beside itself. Run from this directory, any order:
tc_reduction.py (split identity on 15,302 word/split pairs; the
f >= 2 rational sign computation; the falsification sweep -- 277
band-admissible rows, 67 (TC)-false, 113 firings, zero on a
(TC)-false row; planted control `--control band` fires on 4,148
(TC)-false rows and exits 1); tc_witness_check.py (both filed (TC)
countermodels against the band hypothesis); strip_upper_edge.py
(band-forced upper edge, 2,943 rows, crossover at 72.35);
delta_dynamics.py (the exact 2^{delta_n} identity on 502 rows). All
exit 0 from this location with terminal lines CONVERGE_*_OK; the
control run exits 1 with CONVERGE_TC_REDUCTION_FAIL.

***

**Standing: author-recorded, tier 0.** A reduction, not a theorem about
L526: it converts one filed proof obligation into another, strictly more
combinatorial one, and asserts no tier. It touches no ledger row.

## What (TC) is

The corner_window door's MCLD program collapses the completion count to a
0/1 indicator above `r_2`, identifying a surviving residue with a single
tail carry `S(V)` in the residual cell `(k_r, a_r) = (K - f_r, A - n_r)`.
To read that tail with the universal-prefix lemma
(`routes/carry_spectrum_order_gaps/evidence/universal_ladder_lemma.md`,
tier 1 — read live) one must first know the tail sits below the residual
cell's own first cap:

    (TC)   S(V) - (3^{k_r} - 2^{k_r})
             <  min( 2^{a_r} - 2^{k_r - 1},  (3^{k_r+1} - 2^{k_r+1})/2 ).

The lemma's corner corollary bounds the **full** target `xΔ` and its eight
successors; it says nothing about cyclic suffixes. (TC) has stood as an
unowned obligation.

## The reduction

**The split identity (elementary, no hypothesis).** Write a cell-(K,A) word
as `q_0 < … < q_{K-1}` and split at halving-index `n`, so `f` odd steps
precede the split and `(k,a) = (K-f, A-n)`. Regrouping the carry sum,

    S(w) = 3^k · S(P) + 2^n · S(V),

with `S(P)` the literal prefix carry in cell `(f,n)` and `S(V)` the shifted
tail carry in cell `(k,a)`. Nothing is assumed; the evidence script checks
it on every word and every split of five cells.

**The two consumed inputs.**

- *Floor.* `S(P) >= 3^f - 2^f`: the cell-`(f,n)` spectrum minimum, attained
  at `q_i = i` and summing geometrically. This is carried by L2(c)'s left
  inequality (tier 2 — read live) at the prefix cell, and equally by
  L371(ii)'s spectrum bottom (tier 1); it holds for every prefix word,
  whether or not `q_0 = 0`.
- *Band.* `S(w) = xΔ <= (767/500) 3^K` for every live corner target — the
  same held window input the tier-1 corner corollary itself consumes
  (`x <= X*` with `X*/t_0 < 767/500`, checked there by exact cross
  multiplication).

**The cap.** Together,

    S(V)  <=  3^k · ρ · ( 267/500 + (2/3)^f ),        ρ := 3^f / 2^n.

Divide (TC) by `3^k` and put `θ := 2^A/3^K ∈ (1, 1001/1000)`, so
`2^a = θ · 3^k · ρ`.

*Height branch.* `S(V) - (3^k - 2^k) < 2^a - 2^{k-1}` becomes

    ρ · ( 267/500 + (2/3)^f - θ )  <  1 - (3/2)(2/3)^k.

Because `θ > 1`, the left coefficient is negative exactly when
`267/500 + (2/3)^f < 1`, i.e. exactly for `f >= 2` — as exact rationals,
`f = 1` gives `+301/1500` and `f = 2` gives `-97/4500`, decreasing
thereafter. So for `f >= 2` and `k >= 3` the height branch holds for
**every** `ρ > 0`: unconditional.

*Support branch.* `S(V) - (3^k - 2^k) < (3^{k+1} - 2^{k+1})/2` becomes

    ρ · ( 267/500 + (2/3)^f )  <  5/2 - 2(2/3)^k,

whose corner limit is `ρ < (5/2)/(267/500) = 1250/267 = 4.6816…`.

**Statement.** With `δ_r := n_r - f_r log₂3` (so `ρ_r = 2^{-δ_r}`):

> (TC) holds at the corner whenever `f_r >= 2`, `k_r >= 3`, and
> `δ_r > -log₂(1250/267) = -2.2270`.

The companion bound is not an extra hypothesis: from
`2^{n}(3^k - 2^k) <= 2^n S(V) <= S(w) <= (767/500)3^K` the band already
forces `δ_r <= log₂(767/500) = 0.6173`. (TC) is thus a one-sided
discrepancy bound inside a two-sided strip of width **2.8443 bits** about
the line of slope log₂3.

## What it buys, and what it does not

- **Automatic regime.** Every crossing block contributes at least one
  halving, so `n_r >= f_r + r` and `δ_r >= r - 0.5849625 f_r`. Hence (TC)
  is automatic whenever `f_r < 1.7095 r + 3.8071`, i.e. whenever the
  per-crossing odd-step rate `λ = f_r/r` is at most ≈1.71. The MCLD
  program's band admits `λ` up to `K/r_2 = 3.6868`, so the obligation
  bites only on 3-heavy prefixes.
- **Where the residue lands.** Requiring the strip at every crossing of
  the collapse band is a bounded-remainder condition on the halving
  necklace — the family of L367's Christoffel clause (tier 1: no
  nontrivial positive T-cycle has a 1-balanced halving necklace at any
  slope). The strip is wider than 1-balance, so **no kill follows**; the
  value is that (TC) now sits inside an in-tree barrier family rather than
  standing as an unowned new theorem.
- **The filed countermodels are explained, not contradicted.** The affine
  crossing-boundary witness at `(K,A) = (6,11)`, `c = Δ = 1319`, has full
  carry 1361 against a band cap of 1118.3 — over by a factor 1.217. The
  bound above, computed from the band cap, gives `S(V) <= 37.83`, inside
  (TC)'s requirement `S(V) < 51.5`; computed from the witness's own
  oversized carry it gives exactly `S(V) <= 53`, which breaks it. The band
  is the repair. Cap-type honesty: that affine witness violates only the
  SUPPORT cap (`D_L = 65/2`; its height cap `D_H = 124` is not violated),
  while at the corner the lemma proves height is the first cap — the
  literal `+1` witness (`x = 347`, deviation 79) violates both thresholds
  (60 and 65/2), so neither witness refutes the corner-type seam. The
  `x = 347` start lies on no cycle at all: the band hypothesis is
  undefined there and the witness refutes only an unconditional seam — as
  its own filing records.
- **It does not revive fifth-map status.** The displacement route's other
  blocker — the coordinate tautology, under which a positive one-sided gap
  at a live target *is* non-membership — is untouched and remains fatal to
  map status on its own.

## Fences

L5 (tier 1): the reduction consumes integrality nowhere and claims no
decision — it is a scope statement about which cells the universal ladder
may be read on, not a bound on any target. L118 (tier 1): it constrains no
cycle; it relates a prefix statistic to a tail cap. L167 (tier 1): no
decrease certificate, no MARF-class shape. The reduction's whole content is
the split identity plus two cited inequalities.

## Posed sub-problem

Prove or refute `δ_r > -2.2270` at every crossing `r` of the collapse band
for a hypothetical corner cycle — equivalently, that no crossing prefix is
3-heavy by more than 2.227 bits. First construction step: decide whether
the MCLD block law (`d̄/s̄ = A/K - 1`) plus the band's own
`δ_r <= 0.6173` already forces it for `λ > 1.71`, or whether a 3-heavy
excursion of unbounded depth is consistent with the block structure.

## Evidence drivers staged with this draft

- `tc_reduction.py` (RESOLVE-amended), terminal line
  `CONVERGE_TC_REDUCTION_OK`, exit 0; planted control
  `python3 tc_reduction.py --control band`, terminal line
  `CONVERGE_TC_REDUCTION_FAIL`, exit 1.
- `tc_witness_check.py`, terminal `CONVERGE_TC_WITNESS_CHECK_OK`,
  exit 0.
- `strip_upper_edge.py`, terminal `CONVERGE_STRIP_EDGE_OK`, exit 0.
- `delta_dynamics.py`, terminal `CONVERGE_DELTA_DYNAMICS_OK`, exit 0.

All standard-library-only and deterministic; each writes only the JSON
beside itself. REVIEW must re-run all four (plus the control) from the
filed location before the leg is green.
