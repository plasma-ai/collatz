---
name: g1_tower/L428_shared_break_ledger/routes/depth_dlog_ruler
desc: |
  The depth–dlog ruler: at every anchor hop with arrival level
  K = d'+g >= 3 the mantissa-carry phase must lie in <3> (an
  index-2 gate readable mod 8) and the current depth is pinned in
  one class mod 2^{K−2} — at deep arrivals EQUAL to the truncated
  base-3 discrete log of the phase. H1-tending becomes
  self-referential phase tracking along witness windows. Serves g1.
  Posed sub-problem: mint the dictionary/ruler and derive the
  phase-transport recursion.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T16:16:57Z
---

# g1_tower/L428_shared_break_ledger/routes/depth_dlog_ruler

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|the
map of record]] — the same object as this claim's coset form, read with
the dependence inverted: the depth is demanded BY the mantissa state,
not the mantissa by the depths.**

## The dictionary and the ruler

At a THEOREM U hop `(d, m) → (g, d', m')`
([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1;
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]] coordinates, tier
0 read live), put `K = d' + g`. For `K >= 3`:

- **(R1, gate)** `u := (1 − 2^g)·m^{−1} mod 2^K` lies in the cyclic
  subgroup `<3> <= (Z/2^K)^×` — equivalently `u ≡ 1, 3 (mod 8)`, an
  index-2 condition coupling `m mod 8` and `g`. On the `g = 1` face:
  mantissas `≢ 5, 7 (mod 8)` are demand dead-ends
  (`v_2(3^d m + 1) <= 2` for EVERY `d`), and depth parity is pinned by
  `m mod 8`.
- **(R2, ruler)** `ord(3 mod 2^K) = 2^{K−2}` (LTE at 2 — the exact
  2-side mirror of L579(i)'s `ord(2 mod 3^k) = 2·3^{k−1}`), so
  `d ≡ ind_3(u) (mod 2^{K−2})`: the current depth is pinned in a single
  class by the current mantissa-and-carry phase. Equivalently (the
  dictionary form): for live `m` there is a unique
  `s(m) = dlog_3(−1/m) ∈ Z_2` with `v_2(3^d m + 1) = v_2(d − s(m)) + 2`
  on the correct parity; demand-`>= L` depths form ONE class mod
  `2^{L−2}` (AP-rigidity).
- **(R3, pinning)** Whenever `2^{K−2} > d` — every deep arrival — the
  congruence has one admissible value below the modulus and `d EQUALS
  ind_3(u)`: the depth IS the truncated base-3 discrete logarithm of its
  own phase.

Through L577(E) and
[[g1_tower/L578_clearance_financing_cap/_index|L578]](e): H1 in tending
form demands the depth stream to track its own phase stream to
ever-growing precision, eventually always, window by window — the
cross-hop, pd-history-conditional object in dynamical coordinates. The
records lens adds the burn-guard: pd is a suffix record, the clearance
recursion is a reversed-time Lindley recursion, the canonical witness
decomposition is regenerative splitting — that deterministic Wiener–Hopf
package is EXHAUSTED by L577/L578/L579; the silent spot is exactly the
record-increment law this route poses.

## Evidence (exact integers, inlined)

Exhaustive dictionary/dead-end checks over odd `m <= 511`, `d <= 512`, 20
dlog bits: 65,536 + 65,536 checks, zero exceptions; 1,536 AP-rigidity
checks; on genuine orbits (2,691 seeds: odd `x < 5001` and `2^N − 1`
skeletons through `N = 200`, 200 hops per seed) 49,069 ruler/gate checks,
40,237 minimal-representative equalities, 34,650 gap-one demand checks —
zero exceptions. Mutation controls all fire: negated carry, dropped `+1`
(the `m = 3^k` degeneracy), ruler shifted one class; the formal index-2
gate rejects exactly half (3,456/6,912) of formal pairs.

## Lens

Completion pair: Z_2 depth at the address `−1` (`v_2(x+1)`, the run law)
vs the R height of the phase's coset representative. The `+1` enters in
the phase argument `1 − 2^g` (the Mersenne carry), at the tracked address
`v_2(x+1)`, and as the gate's index-2 cut. Ghost input: the law's objects
— mantissa, carry, coset phase — do not exist on
[[g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s ghost (any integer
pair `(d, m)` generates a genuine orbit by hop autonomy, so synthetic
comparators must be word-level with formal mantissas, where (R1)–(R3) are
unsatisfiable as stated). Twin transport: the twin's carry shifts every
phase; a kill built on phase arithmetic must locate its final pinch in the
phase-shift recursion where the carry sign lives.

## Posed sub-problem and first leg

Mint (R1)–(R3) with the LTE-2 proof and the evidence harness, then derive
and verify the **phase-transport recursion**: from THEOREM U,
`θ_{n+1} ≡ θ_n − d_n − ind_3(carry unit) (mod 2^{j−2})` — the next phase
is the current phase shifted by the current depth plus a carry correction
whose `ind_3` is where the `+1` lives. The tracking demand then couples
consecutive depths through the phase: a second-order recurrence ON THE
DEPTH STREAM, conditional on the pd schedule. The missing theorem (the
ruler-tracking exclusion): a per-window cost floor PLUS cross-window
tracking incompatibility at positive rate — no published record-process
statement has this dependence structure (regime-switching records,
δ-records, and Markov-modulated extreme-value theory all condition the
bar on something other than the holder's internal arithmetic). Honesty:
log-size floors alone are archimedean-comfortable and do not compose to
the kill; the incompatibility half is the new mathematics, and if genuine
phase residuals show no structure beyond the recursion, its hardness is
the coset-minimum wall's (L568) in new coordinates.

Cheap next probes, specs ready: the phase-residual structure scan (pd
anchors vs all anchors vs the geometric null, merged-orbit deduped) and
the exact truncated-coset functional graph on
`(d mod 2^{j−2}, m mod 2^j)`, `j = 8..20`, with its tilted spectral trend
γ(j) — bounded away from 0 names the target constant; vanishing kills
uniform-constant exponential φ shapes and re-denominates the expectation
toward bank churn.

## Standing debts

Novelty: (R1)–(R3) are elementary 2-adic group theory, surely
known-to-experts in isolation; the mintable content is the assembly onto
the anchor stream and the pd-record reading. Check against
Rowland–Yassawi / Medina–Moll 2-adic valuation trees and the 2-adic
conjugacy classics before any mint ships. The dlog reading at 2-power
conductors is a THIRD conductor family beside L568's S-unit conductors
and the `3^{2k_1}` stratum — the conductor-transport question recurs here
and is not discharged by this route.
