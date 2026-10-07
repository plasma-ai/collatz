---
name: research/g1_tower/shared_break_ledger_l428/leads/least_representative_floors
desc: |
  Finite-window freeness and the least-residue floors: no
  finite-modulus k-hop anchor window is obstructed at any k (the
  complete obstruction list is three k = 1 laws), so any demand-rate
  instrument must consume magnitude (integrality) or the pd future;
  per hop the mantissas are bounded below by least coset
  representatives (R2/R3), with m' = R3 whenever m' < 3^d. The
  demand rate law is a growth law for least representatives — the
  windowed coset-minimum bound L568 names as missing. Serves g1.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T17:20:00Z
updated: 2026-10-07T22:30:38Z
---

# research/g1_tower/shared_break_ledger_l428/leads/least_representative_floors

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

***

**Tier-0 lead. Serves gap g1 as coordinates and as a fence on candidate
instruments; bounds nothing by itself.**

## Finite-window freeness (the structural negative, proved shape)

For every k-hop anchor word with finite-modulus labels (mantissa
congruences at any moduli, cofactor/gcd patterns, window-truncated
pd/clearance labels): the realizing seeds form EXACTLY one residue class
mod `2^{A_k+1}` (`A_k = Σ(g_j + d_{j+1})`), nonempty — induction on hops,
each hop's exact-valuation congruence met by exactly one class of the
free parameter (classical core: the Terras/Everett parity-vector
bijection; the backward k-hop form is L379's LEMMA L-dagger, tier 1; the
forward transport would mint as a transport lemma, never new
mathematics). The 3-adic data is SLAVED: for `j <= d_i`,
`m_{i+1} ≡ (2^{g_i} − 1)·2^{−(d_{i+1}+g_i)} (mod 3^j)` — a word function.
Mod-p labels (`p >= 5`) follow a word-determined affine bijection,
CRT-independent of the 2-power class. Hence the obstructed labeled windows
are exactly those violating three k = 1 laws: the mod-3 pinning/slaving,
cofactor consistency
([[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|the
cofactor lead]]), and the predecessor clause (`x ≡ 0 mod 3` at a
non-initial anchor). Exact-integer regression: 40/40 constructive word
lifts and 12/12 exhaustive spacing checks (class spacing exactly
`2^{A_k+1}`), 5,416 slaving congruences, mutation controls (wrong-parity
word realized by zero seeds; short modulus splits detection) all fire.
These counts, like the 2,774 floor checks below, are author-recorded;
no script or log is retained with this lead.

**The corollary with teeth.** Any instrument whose hypothesis AND
conclusion are bounded-window, bounded-modulus measurable is dead by this
freeness, not by heuristic — its conditionals are satisfiable by the
2-adic realizer of any word. The conditioning must consume one of exactly
two things: MAGNITUDE (the terminating binary tail of an integer seed —
where the height/budget machinery lives), or the FUTURE-measurable pd
record (L578(e)'s canonical-window structure, licensed only under the
TENDING form). Crossover scale: the k-hop class outruns the bank's bit
supply when `A_k + 1 > log2 m_n` — why the rank-1 door denominates in
even steps and bank churn, re-derived from below.

## The least-residue floors (per-hop shadow of integrality)

At every hop `(d, m) → (g, d', m')` of a positive orbit:

```
m  >= R2(d, g, d') := least positive rep of 3^{−d}(1 − 2^g)  mod 2^{d'+g}
m' >= R3(d, g, d') := least positive rep of (2^g − 1)·2^{−(d'+g)} mod 3^d
```

with EQUALITY `m' = R3` whenever `m' < 3^d` (one-way; the iff-form with
strict inequality is FALSE at general gap — when `3^d | 2^g − 1` the
least positive representative is `R3 = 3^d`, and `m' = R3 = 3^d` occurs,
257 cases observed in 2,774 exact checks — so consumers cite the one-way
implication, or the iff `m' = R3 ⟺ m' <= 3^d`. At gap 1, where
`R3 < 3^d` always, the strict iff holds:
[[theory/g1_tower/L596_coset_minimum_duality_lemma/_index|L596]]'s
`m' = r + q·3^d` form). Deep in a tail whose bank grows
slower than depth, the mantissa stream IS a sequence of least coset
representatives at conductors `3^{d_n}`. Empirically the single-hop
gap-1 bank demand grows like `3^d/poly(d)` (`log2 b_1(d) ≈ L3·d −
O(log d)`; 310 bits at `d = 200`), against the `√d` churn floor
L579(v) proves — the size of the prize.

## Convergence (the weave point)

The demand rate law read here is a lower-bound law for windowed least
coset representatives along the orbit's own word — the object
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] names as its
own MISSING clause, met from this side at prime-power conductors (a third
conductor family beside L568's S-unit conductors; conductor transport not
discharged). The proper-segment regime of that floor (`log d ≪ ℓ`) is
covered by the published 2-adic linear-forms cap (the trichotomy route's
import); the full-period regime is where the constant realizers live. One
minted floor pays both horns.

## What would upgrade this

The parent minting (i) the transport lemma + freeness classification and
(ii) the R2/R3 floor pair (one line each from THEOREM U; R3 apparently
unstated in the corpus) as vocabulary rows the door's lanes cite — cheap,
and the corollary then fences every future bounded-window proposal at
zero cost. Sanity harness before any mint: the floors must not fire on
the record-margin separation schedules and must fire visibly on
`d_n = n + 2`.
