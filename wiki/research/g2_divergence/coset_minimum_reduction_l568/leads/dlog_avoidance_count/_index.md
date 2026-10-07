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
updated: 2026-10-07T22:33:21Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** Published counts:
[[../library/garaev_2018_steklov/_index|Garaev]] and Cilleruelo-Garaev subgroup-interval estimates,
Bourgain-Konyagin-Shparlinski multiplicative translates in residue
rings (their 2008 IMRN paper, Art. ID rnn 090, which no library card
holds; not the held 2012 mod-p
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

**Sign-site.** Thinner than the transport routes but placeable: the
counted objects are the run-closing carry artifacts of the digit
ledger at the conductor.

**2026-10-06 (library note; no change to this lead's state).** The
conditional-routes market under L315 aims its GRH-ARTIN row at this lead;
that row assumed Hooley's GRH only to obtain a reservoir of primes with
ord_p(2) = p - 1. The release preprint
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
(2026-10-07) that the primitive-root route therefore cannot serve this
lead's every-rung target. The order lower
bounds this lead already records at computed rungs are of the kind it
needs and are not what the preprint supplies. Lead metadata unchanged.
