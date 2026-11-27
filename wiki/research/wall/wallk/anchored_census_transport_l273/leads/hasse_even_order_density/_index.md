---
name: research/wall/wallk/anchored_census_transport_l273/leads/hasse_even_order_density
desc: |-
  Open literature lead: Hasse computed the density of primes p
  with ord_p(2) even -- exactly the subgroup fence -1 in <2> mod
  p^r, r-independent -- to be 17/24, with finer densities by the
  2-adic valuation of the order. The density half of the general-q
  door's unbuilt classification; at composite S-unit conductors
  the same data makes L568's twin-split criterion a finite
  per-conductor check (matching v_2(ord_p(2)) across the prime
  factors). Tier-0 context.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-11-25T07:28:20Z
---

# research/wall/wallk/anchored_census_transport_l273/leads/hasse_even_order_density

[[research/wall/wallk/anchored_census_transport_l273/leads/_index|..]]

***

**Status: open.** Published anchor (cited as tier-0 context, not
refiled; with no held copy, the statement is not checked against the
print here): H. Hasse,
"Über die Dichte der Primzahlen p, für die eine vorgegebene
ganzrationale Zahl a ≠ 0 von gerader bzw. ungerader Ordnung mod. p
ist", Mathematische Annalen 166 (1966), 19-23. For a = 2 the density
of primes p with ord_p(2) even is 17/24, and the finer densities are
resolved by the 2-adic valuation of the order. No shelf copy; the
citation carries in prose.

**Where it points.** At an odd prime power q^r the claim's fence is
an ord-parity condition: -1 is the cyclic unit group's unique
involution, so -1 lies in <2> mod q^r iff ord_{q^r}(2) is even --
one line in a cyclic group -- and since ord_{q^r}(2) is ord_q(2)
times a power of q, the parity (indeed the whole 2-adic valuation of
the order) is r-independent: the fence at prime conductors is
decided at r = 1. Hasse's theorem is therefore the density half of
the classification the
[[research/wall/wallk/anchored_census_transport_l273/doors/general_q_transport/_index|general-q
transport door names unbuilt -- which odd q fall on each side of the
fence, with what density and structure along q]]: on prime
conductors the transport side of the dichotomy has density 17/24,
the thin-wall side 7/24, and the valuation-refined densities supply
the finer structure.

**The composite half is a finite check from the same data.** At
composite odd D, -1 lies in <2> mod D iff v_2(ord_{p^e}(2)) takes
one common positive value across the prime powers p^e exactly
dividing D -- joint matching of the per-prime valuations, a finite
per-conductor computation from the factorization of D. That
predicate at S-unit conductors is
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's
twin-split criterion (BOTH SIGNS: twin and plus data split iff -1 is
not in <2> mod D)]], so the fence there becomes a per-rung decidable
datum computed from data already needed elsewhere: the same per-rung
factoring that
[[research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|the
dlog-avoidance lead needs for its index caps]] evaluates the fence
outright, and Hasse's valuation densities calibrate how often the
matching should hold along the conductor family -- the null model
behind the windowed-minimum door's sign-economy preference for
sign-blind conductors. The in-corpus evaluation so far is one-sided:
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73's Legendre case
table pins the p mod 8/12/24 classes of primes p | 2^a - 3^b, where
(2|p) = -1 forces ord_p(2) even]]; Hasse's theorem is the two-sided
global calibration of the same predicate.

**Upgrade.** File the ord-parity equivalence with its one-line
cyclic-group proof as tier-0 context on the general-q door, and
evaluate the fence at L568's nine certified ladder rungs from their
factoring data -- an evidence-grade probe under this entry, exact
integer arithmetic, exit 0 = green. A recorded per-conductor fence
table with the observed match rate against the Hasse calibration
would turn this observation into a developed approach to the
classification.

**Background note.** The release preprint
[[../library/openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]]
claims, unconditionally, at least c x/(log x)^2 primes p in every large
open dyadic interval (x, 2x) with ord_p(2) = p - 1 (an unrefereed
manuscript; claims checked, proof not verified). Every such prime has
<2> = F_p^*, so -1 lies in <2> and the prime sits on the transport side of
this fence; the primes with primitive root 2 are claimed to number at
least c x/(log x)^2 per large dyadic interval, a lower bound one
logarithm below the prime scale, and they have positive density (Hooley
1967) under the Riemann hypothesis for the Dedekind zeta functions of the
Kummer fields Q(zeta_n, 2^(1/n)) with n squarefree, inside the
density-17/24 set that Hasse's unconditional theorem already describes.
That hypothesis is not supplied by the Riemann Hypothesis or the Riemann
hypothesis for Dirichlet L-functions, although both are theorems
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development whose theorems the corpus takes on the public verification record]]):
for n with an odd prime factor l the field contains Q(zeta_l, 2^(1/l)),
whose zeta function is that of Q(zeta_l) times the (l - 1)-th power of
the L-function of an irreducible representation of degree l - 1, and
within the classes p = 1 (mod l) no residue class of p decides whether 2
is an l-th power residue. The
preprint adds no density information to the classification this lead
calibrates and changes nothing here; the conditional-routes market under
L315 is where its reservoir is consumed, and
[[research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|the market's source notes record Hooley's hypothesis as read in his paper and why it stays open]].
