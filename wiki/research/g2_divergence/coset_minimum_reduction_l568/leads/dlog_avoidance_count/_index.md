---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count
desc: |
  Open lead: published subgroup-interval counts bound the
  NUMBER of small coset elements, so the windowed bound restates
  equivalently as discrete-log avoidance -- the dlogs of the few
  small elements avoid the wall-relevant windows. Relocates the
  mystery from minimum size to dlog position. Tier-0 lead
  material, not probed here; the probed copy with its evidence is on
  L419's ladder (L419 itself is refuted-as-written terrain:
  citable, never relied on).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-11-25T07:28:20Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** Published counts:
[[../library/garaev_2018_steklov/_index|Garaev]] and Cilleruelo-Garaev subgroup-interval estimates,
Bourgain-Konyagin-Shparlinski multiplicative translates in residue
rings (their 2008 IMRN paper, Art. ID rnn 090, which no library card
holds; not the 2012 mod-p
[[../library/bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|cosets paper]]),
Heath-Brown-Konyagin via Stepanov's method, Shkredov energy
refinements -- upper bounds on the number of coset elements below y,
nontrivial once the order of 2 mod D is a power of D (author-recorded
at computed rungs: ord ~ D^0.84 and D^0.89, subgroup index 4). Only
Garaev's Theorem 1 is checked against the print, on its card (error-term
exponents 1/2, 1/2, 3/8, 1/8, as the probed L419 copy records them); the
other counts are named here, not transcribed. Garaev's count is a
prime-modulus theorem and does not apply with a composite D in place of
p; both computed rungs are composite (7153 = 23 * 311 and
5077565 = 5 * 71 * 14303), as the probed copy's DL-DOMAIN records.

**Pre-probe copy.** This copy predates the lead's bridge-cost
probe: the live probed material — the transcribed anchor, the named
obligations (DL-DOMAIN, DL-POSITION, DL-ANCHOR), the (PRUNE)
incidence sieve with its census, and the evidence leg — is
[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|the probed copy]],
and any use of this lead reads that probed material, never this one. Its
host claim L419 is refuted-as-written terrain: citable, never relied on —
the probed copy is consumed as the lead's own record, and nothing
taken from it consumes L419's claim surface.

**The reformulation (equivalent).** Given |C ∩ [1, y]| <= E, the
windowed statement becomes: the window violates the bound only if the
base-2 discrete log of one of at most E small elements lands in it --
**windowed repulsion = dlog avoidance of a short list**. The pinned
(19,12) picture is the worked case: one small element, dlog
period-deep, anchored window clean. The surviving pooled null is the
statistical version; the pointwise avoidance clause is the missing
object, relocated to where
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|window_zone_localization]]
shows it lives.

**Escape statement (Fourier fence).** Stepanov and energy methods are
polynomial-method and divisor-counting arguments, not the
completion/moment detour the fence closes; equidistributing the dlogs
themselves by character sums is terrain the Fourier fence closes and is not
proposed --
the avoidance clause stays the honest residual.

**Bridge obligation.** Per-rung certified order/index data (order
lower bounds are free; index caps need factoring -- data-starved past
the factoring wall, a stated limitation) plus a genuinely new
zero-density statement for dlogs in short anchored windows.
**Upgrade:** persistent index caps make E explicit. **Kill:** if
ord/D^theta degrades along rungs, the counts trivialize.

**The Riemann hypothesis for Dirichlet L-functions does not supply
the bridge through one bound for every character.**  That hypothesis
is a theorem
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof of the Riemann hypothesis for every Dirichlet L-function,
the theorem this paragraph weighs against the bridge]]), and a route
through the window's character expansion with one bound for every
nonprincipal character cannot certify a short window.  A window of `W`
consecutive offsets of a coset `a<2>` mod `D`, with `W` at most the
order `P` of 2, is not a subgroup and has no `L`-function.  Such a
route expands the window into the characters mod `D`, whose
coefficients are `chi-bar(a)/phi(D)` times geometric sums in
`chi-bar(2)`, and inserts
bounds for the character sums `S_chi(y)` over `[1, y]` that hold for
every nonprincipal character alike.  For any one such bound and any
`y <= (D - 1)/2`, orthogonality over the characters mod `D` puts the
bound at least at `(c(y) (phi(D) - c(y)) / (phi(D) - 1))^{1/2}`, where
`c(y)` counts the `n <= y` prime to `D`.  Evaluating the expansion at
a point of the window, where the window's indicator is 1 and the
principal coefficient is `W/phi(D)`, puts the total size of the
nonprincipal coefficients at least at `1 - W/phi(D)`, while the main
term is `W c(y)/phi(D)`.  So once
`W^2 (phi(D) - 1) <= (phi(D) - W)^2`, about `W <= phi(D)^{1/2}`, the
error bound is at least the main term at every such `y`, and main term
plus error bound is never below 1, so no window is ever certified
empty.  The Zone-II windows have `W <= rho_k`, and
[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|the
import-triviality frontier's evidence, which checks this window bound
at each rung]] finds that `rho_k` and `2 log2 D` both meet it at six
rungs, from 17 against 81 at `(19,12)` to 218 against about `2.4e21`
at `(149,94)`; a window longer than about `phi(D)^{1/2}` is not
covered.  This deduction is the corpus's own and is not independently
reviewed.  With the theorem's own per-character bound,
`y^{1/2} D^{o(1)}`, a window count is controlled only for `y` of order
`(D/W)^2`, up to logarithmic and `D^{o(1)}` factors, which exceeds `D`
for such `W`.  The barrier binds only arguments that bound the
nonprincipal terms of the window's expansion one at a time by a bound
valid for every character mod `D`.
The zero-density statement the bridge asks for concerns dlogs in
windows; it shares only its name with zero-density estimates for the
zeros of `L`-functions.

**Sign-site.** Thinner than the transport routes but placeable: the
counted objects are the run-closing carry artifacts of the digit
ledger at the conductor.

**Library note.** The
conditional-routes market under L315 aims its GRH-ARTIN row at this lead
(the label recalls Hooley's conditional proof of Artin's conjecture);
that row assumed Hooley's hypothesis, the Riemann hypothesis for the
Dedekind zeta functions of the Kummer fields Q(zeta_k, 2^(1/k)) with k
squarefree (as Moree's survey, arXiv:math/0412262v2, § 5, states it;
[[../library/moree_2012_artin_primitive_root_conjecture_survey/equation_9|the
library page for the survey's equation (9), Hooley's theorem, records
that statement]]),
only to obtain a reservoir of primes with ord_p(2) = p - 1. The Riemann
hypothesis for Dirichlet L-functions, a theorem
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof, which settles Hooley's hypothesis only where the Kummer
field is abelian]]), gives it only for k = 1 and k = 2, whose fields Q
and Q(sqrt 2) are abelian; for every k with an odd prime factor l the
field contains Q(zeta_l, 2^(1/l)), which is not abelian over Q, and
there the hypothesis stays open. The release preprint
[[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]]
claims that reservoir unconditionally, with at least c x/(log x)^2 primes
in every large open dyadic interval (x, 2x) (an unrefereed manuscript;
claims checked, proof not verified). For this lead that is context, not an
input: the lead needs, per rung, ord_D(2) at least a fixed power of the
actual conductor D = |2^E - 3^k| with a certified index cap; a prime
divisor of D with large base-2 order is one way to get it (the market's
THIN-ARTIN and CRT-ORDER bridges), and a count of primes in dyadic
intervals says nothing about the divisors of a prescribed thin sequence.
The corpus's own
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (vi)]] cuts the
other way on part of the ladder: on a rung with E odd and k even, 2 is a
quadratic residue modulo every prime divisor, so no divisor has primitive
root 2 -- at the pinned (19, 12) rung, |D| = 7153 = 23 * 311 with
ord_23(2) = 11 and ord_311(2) = 155, index 2 at each; the market records
that the primitive-root route therefore cannot serve this lead's
every-rung target. The order lower
bounds this lead already records at computed rungs are of the kind it
needs and are not what the preprint supplies.
