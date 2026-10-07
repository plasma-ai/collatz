---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum
desc: |
  Several-variable Mahler carrier for a genuinely non-quasi-affine
  stratum of the collapse complement: Perron block schedules
  (exponent streams on primitive integer-matrix orbits, dim >= 3)
  collapse onto regular singular T-Mahler systems whose
  Adamczewski-Faverjon admissibility condition IS DIV*; the one
  leg missing for TIF* on the stratum is the 2-adic transposition
  of the analytic lemma chain. Carries the strata map and the
  truncation boundary law. Lead language.
tags: []
sources: []
status: open
created: 2026-07-31T15:40:00Z
updated: 2026-10-07T22:34:53Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/_index|evidence/]]: Exact-integer witness driver for the x^5 = x + 1 Perron schedule:
the per-one seed series equals the block telescope modulo 2^2048,
anchor scores strictly decrease, clearances positive and growing;
stdlib only, exit 0 = green.

***

**Status: open. Tier 0 — a designed import with candidate checks on
their own chain. Consumed at live tiers:
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (proved, tier 0 — the
telescope), the tape form (proved, tier 0 — L687's iff on the ledger),
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 1 — H1
membership via (E));
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|theta_reach_boundary]]
(cite-only) is the boundary this route extends.**

## The stratum and the carrier

Let `S` be an n×n primitive non-negative integer matrix (n ≥ 3),
`v₀ ∈ Z₊ⁿ`, `v_{k+1} = S v_k`. The orbit theta `F(z) = Σ_k z^{v_k}`
satisfies exactly `F(Tz) = F(z) − z^{v₀}` with `T = Sᵗ` — the pair
`(1, F)` solves a rank-2 REGULAR SINGULAR T-Mahler system with
`A(0) = I` (the n-dimensional sibling of Fredholm's
`f(z^d) = f(z) − z`). A block schedule whose joint exponent stream
`(N_k, W_k)` embeds in one S-orbit (a PERRON schedule, ratio
`ρ = ρ(S)`) collapses L601's telescope, after the same Mersenne split
the reach boundary uses, onto two orbit-theta values:
`−ν = 1 + F₁(α) − F₂(α)`, `α` the {2,3}-unit point with 2 in the
N-slot and 1/3 in the W-slot. The +1's sites survive intact: the
telescope constant −1; the Mersenne carry as the DIFFERENCE of the two
orbit streams; the q-inhomogeneity as the inhomogeneous monomial
`−z^{v₀}`.

## The hypothesis check (the load-bearing computation)

Against Adamczewski–Faverjon's regular singular lifting theory
(arXiv:1809.04823; Theorem 2.1/Corollary 2.2, Definitions 1.1/1.2/3.1/
3.3 transcribed on the survey record): admissibility condition (b) —
all coordinates of `T^k α → 0` geometrically — holds iff the
schedule's ones-density exceeds `1/λ`, i.e. **AF-admissibility at the
archimedean place IS the DIV\* condition**; class M is satisfiable by
design (irreducible non-cyclotomic characteristic polynomial +
primitivity), T-independence is designable (irreducibility of powers
against the {2,3}-unit annihilator lattice), and regularity is free
(unipotent polynomial `A(z)`). AF Corollary 2.2 then delivers
archimedean linear independence of `1, F₁(α), F₂(α)` — true and
unusable alone: realization constrains only the 2-ADIC value, and the
archimedean form is bounded away from 0 on integer-realized words (the
Borel–Dwork conclusion-type failure in a new costume).

## The import (the route's rung)

**2-adic AF lifting for regular singular systems**: Theorem
2.1/Corollary 2.2 over C₂ — convergence on the 2-adic polydisc,
condition (b) in `|·|₂`. The arithmetic legs (heights, T-independence,
the Masser/Corvaja–Zannier vanishing theorems) are place-free or
algebraic; the analytic leg has the standard C₂ maximum-principle
analog; precedents: Adams (Amer. J. Math. 88 (1966) — the p-adic
Gelfond–Schneider auxiliary-function machine, the correct precedent
class for the estimates, not a Mahler-method print) and BDGP's p-adic
run (the Manin case; Pellarin's survey states the p-adic clause;
primary sighting of the Inventiones statement still owed).
2-adic bonus: condition (b) at v = 2 reads `|α^{v_k}|₂ = 2^{−N_k} → 0`
— free for every schedule — and the Mahler method's geometric gain
carries no height-split window (the corridor's γ-disease is a
quadratic-exponent disease; the Perron stratum is not quadratic).
Landing gives TIF* (through L601 and the tape form) on every Perron
schedule in the band — the first beyond-quasi-affine stratum carried
by printed-method mathematics.

Obligations, stated and never assumed: (i) the transposition audit —
list the analytic-leg lemmas against the C₂ maximum principle; draft
the transposed chain or name the first genuinely failing lemma;
(ii) functional linear independence of `1, F₁, F₂` over `Q̄(z)`
(elementary exponent-set argument, owed); (iii) per-family DIV\* and
H1 membership in the TENDING form via L577(E) — the reach card's
membership currency, re-proved off-class per family.

**Obligation (i), discharged in survey form (at lead level; the
assembly is owed, the audit is done).** The full lemma chain of
arXiv:1809.04823's Thm 2.1/Cor 2.2 was inventoried from the source
against the C₂ maximum principle, with three findings. (1) **No
failing lemma.** The chain's only deep Diophantine input — the
vanishing theorem AF derive their condition-(C) supply from — is
Corvaja–Zannier, *S-unit points on analytic hypersurfaces*, Ann. Sci.
ENS (4) 38 (2005), no. 1, 76–92, Theorem 3
([[../library/corvaja_zannier_2005_ens/theorem_3|carded, claims checked]]), which is PRINTED
at an arbitrary place ν of the number field (C_ν-convergent series,
S-unit points tending to 0 in K_ν, height control; an explicit 2-adic
instance runs on p. 78), so it needs no transposition at all, and a
p-adic Masser print is not needed (Masser's role is subsumed).
Cautions from the card: "an explicit 2-adic instance runs on p. 78" is
overstated — page 78 carries a parenthetical remark under the
Corollary of Theorem 1 naming the 2-adic absolute value as admissible,
not an instance of Theorem 3; on Masser, the print (p. 77) says of its
results "In a way they are less general than Masser's (for instance we
require algebraic coefficients for the series in question)" and calls
them more general in allowing S-unit sequences with no special
structure, and whether AF's use subsumes Masser is
this route's reading of arXiv:1809.04823, not checked; AF's paper is
not carded, so what they derive from Theorem 3 is not checked either;
and Proposition 3, cited below, is not read or checked on the card.
(2) **The analytic surface is three items, all standard swaps**: the
Cauchy coefficient inequality (⇢ Gauss-norm identity on closed
polydiscs), geometric tail summation (⇢ the ultrametric inequality),
and one triangle subtraction (⇢ the ultrametric equality case) — no
Schwarz lemma, no zero-counting, no compactness anywhere in the
machine; the auxiliary function is a valuation-kernel construction
with no Siegel lemma, and the historical Loxton–van der Poerten index
gap is fixed algebraically (Noetherian ring argument), so it
transposes for free. The one genuinely new lemma for FULL generality
— the 2-adic regular-singular gauge — is vacuous for this route's
system (explicit unipotent gauge `Φ = [[1,0],[F,1]]`, ultrametrically
convergent term by term). (3) **The import target should be re-pinned
to the successor print arXiv:2012.08283** (the 2020 rewrite: the
regular-singular hypothesis is gone; the core is Nullstellensatz
relation matrices — place-free — replacing the gauge entirely).
Caveat carried: CZ05 Proposition 3's at-ν display was not sighted
(only the ramified-gauge branch consumes it; this route's analytic
gauge never does). Supply honesty for the shared break ledger: the
assembled chain outputs independence of Mahler-function VALUES —
ν-integrality genre through L601 and the tape form — and nothing in
it sees an individual toll block; an effectivized version would be
upstream supply for the saturation demand's instrument CLASS, never
the per-block corner. The remaining work on (i) is assembly: re-prove
the r = 1 analytic-gauge case over C₂ with the three swaps —
write-up-sized, no new mathematics sighted; it would be the first
char-0 p-adic-place Mahler-method print (searched absence).

## The witness

`x⁵ = x + 1` (irreducible, Perron ρ = 1.16730…, no root-of-unity
factors), `W = (30,35,41,48,56)`, `N = (40,47,55,64,75)`: depths
5, 6, 7, 8, 9, 11, … increasing, gaps increasing, density
→ 0.747 > log₃2, and the elementary-Liouville margins tend to −∞ —
genuinely past the truncation boundary below. Machine record
(evidence): the per-one seed series equals the exact block telescope
modulo `2^2048` over 27 recurrence blocks; every generated anchor
score strictly decreases (each anchor pd); clearances positive and
growing 14 → 675.

## The truncation boundary and the strata map

Raw p-adic Liouville truncation kills iff `ρ > λ·dens` — NOT
`ρ > λ`; the golden-ratio near-miss (`φ = 1.6180 > λ = 1.58496`)
makes every 2×2-orbit schedule truncation-free, so the genuine band
opens at dimension 3 (plastic 1.3247 and supergolden 1.4656 sit below
λ); one-variable Mahler (`T = (d)`, `d ≥ 2`) is entirely
truncation-dead — several variables is the only Mahler regime that
reaches anything new.

The collapse complement fragments (the route's frame): S0 eventually
quasi-affine (the reach boundary's measured cell); S1 super-geometric
(free — elementary truncation); S2 Perron (this route — one import
from TIF*); S3 Sturmian/Hecke–Mahler (VACUOUS against H1: Sturmian
exponent graphs have bounded runs, and H1 forces unbounded runs — a
one-line closure of the only printed linear-growth Mahler shelf);
S4 sector-quadratic value streams (identity-only: the census's
Hickerson–Mortenson entry); S5 polynomial super-affine and S6 generic
(the desert — no printed instrument at any place; the
ν(w)-integrality mechanisms alone read them). The Perron stratum is
countable and measure-zero: reach extension, never the kill —
consistent with the chart's terminal form.

## Fences / lens

TENDING horn only — the per-family H1 proofs ride L577(E)'s tending
criterion and are stated in obligation (iii), never assumed.
Ghost-immune: a ν(w)-integrality consumer through L601 and the tape
form. Independence from the map of record's gaps (g1, g2) stated:
perimeter completion of the reach boundary, the same service class as
the fiber currency, composing with it and substituting for nothing.
Construction data `(S, v₀, initials)` explicit — the chart's design
law is satisfied by construction.
