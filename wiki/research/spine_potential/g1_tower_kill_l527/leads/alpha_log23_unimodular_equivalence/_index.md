---
name: research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence
desc: |
  Tier-0 lead: the transducer rotation alpha = 2 - log_(3/2)(2) is the
  image of lam = log2(3) under the integer Moebius map [[2,-3],[1,-1]]
  (det +1), so (Serret) their CF tails splice —
  alpha[3+k] = lam[5+k], certified for 100 terms. One
  Diophantine object serves three fronts: arm 1's alpha ladder, the
  cycles front's log2(3) continuant chapter with its covering fence
  (transported verbatim), and the keyhole's dormant (S) site;
  p* + alpha = 1 prices a fourth constant. No new measure is asserted.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-05T22:40:00Z
updated: 2026-10-07T21:10:27Z
---

# research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/alpha_log23_unimodular_equivalence/evidence/_index|evidence/]]: Exact stdlib driver: the unimodular identity and its integer
inverse; certified rational enclosures of lam and alpha (width
< 1e-240); the tail splice
alpha[3+k] = lam[5+k] for 100 terms with a shifted-splice negative
control; low convergents of both constants re-certified by integer
power comparisons (L261's ten reproduced); the denominator ladder;
window-continuant equality across the splice and the reuse-law
decomposition; p* + alpha = 1. Seven named exit-determining checks.

***

**Status: open; tier 0, author-recorded.** This page composes tier-0
objects, L328 (tier 1, read live) excepted, and says so; every
consumed object is cited below at its recorded rung. The only
effective irrationality measure on this page is L328's for `log2(3)`,
transported to `alpha` at the same exponent; no measure strong enough
to pay arm 1's rate demand is asserted — the transducer arm's rider
and the cycles front's out-of-reach fence are both carried verbatim.
What this lead does is merge demand sites and transport
infrastructure and fences: one rotation, three fronts. (Corrected
2026-10-07: this paragraph and the rungs paragraph previously said
no measure appears anywhere here, against the L328 transport below.)

## The identity and the splice

Write `lam = log2(3)` and let `alpha = 2 - log_(3/2)(2)` be the
transducer rotation number of
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|transducer_carry_sustainability]]
(derivation N5/N20). Since `log_(3/2)(2) = 1/(lam - 1)`,

    alpha = 2 - 1/(lam - 1) = (2*lam - 3)/(lam - 1),

an integer Moebius image of `lam` by the matrix `[[2, -3], [1, -1]]`
of determinant `+1`, with integer inverse `[[-1, 3], [-1, 2]]` — so
`alpha` and `lam` are `SL2(Z)`-equivalent. By Serret's classical
theorem (equivalence under the `GL2(Z)` Moebius action is the same as
eventually identical continued-fraction tails), the two expansions
splice; here the splice is machine-certified directly, so nothing
below leans on the theorem's fine print:

    alpha = [0; 3, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]
    lam   = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...]

    alpha[3 + k] = lam[5 + k]   for k = 0, 1, 2, ...

certified for 100 consecutive terms by exact interval arithmetic
(`evidence/`), with `alpha`'s convergent denominators computing to
exactly `3, 7, 24, 31, 179, 389, 9126, 18641` — the ladder recorded on
the derivation at N20. Past the splice the partial quotients are the
same integers, so every window continuant `K(a_u..a_v)` of `lam`'s
tail IS a window continuant of `alpha`'s tail (index shift by 2), and
conversely.

**Measure transport (two lines, constants explicit both ways).** For
`x' = (a*x + b)/(c*x + d)` with integer `a, b, c, d`, `ad - bc = ±1`,
and any rational `p/q` with image `p'/q' = (a*p + b*q)/(c*p + d*q)`:

    (a*x + b)(c*p + d*q) - (a*p + b*q)(c*x + d) = (ad - bc)(q*x - p),

so `|x' - p'/q'| = |x - p/q| * q / (|c*x + d| * |c*p + d*q|)`; the
inverse matrix being integral, every rational near `x'` arises this
way with `q` bounded by an explicit multiple of `q'`. Concretely: any
effective `|lam - p/q| >= C q^(-mu)` yields
`|alpha - P/Q| >= (C * 3^(1 - mu)/(lam - 1)) * Q^(-mu)` for rationals
`P/Q in (0, 1)` (outside that window the inequality is trivial once
the constant is shrunk below `min(alpha, 1 - alpha)`), and conversely
any effective measure for `alpha` yields one for `lam` with constant
`C/(2 - alpha)` — same exponent, both directions. The transport is
classical continued-fraction theory. The corpus holds a measure for
`lam`: [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1,
read live), `|log2(3) - p/q| > 1/(360 q^{14.3})` for all `q >= 1` — and
by the displayed transport it yields an effective measure for `alpha`
at the same exponent `14.3`. What this page does NOT assert is that
that exponent quality pays arm 1's rate demand: whether N26.2's
residual bounds close under `mu = 14.3` is an open pricing question
(the derivation's own rider marks the rate input missing), and pricing
that question against N26.2's explicit constants is the cheap open act
this identity exposes. The transported statement is recorded so that
any partial on either side — including a measure restricted to a
denominator range — pays every front below at once.

## Front 1 (live payer): the transducer arm-1 rate demand is a log2(3) demand

On the g1 side,
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/derivation|derivation]]
N20.2/N20.3 (candidate proofs, tier 0; conditional where labeled)
push divergent-orbit boundary-hit pass-gaps up `alpha`'s
continued-fraction denominator ladder, and the standing rider — "No
effective irrationality measure for `alpha` is asserted or consumed" —
marks the missing rate input; N26.2's residual bounds degrade exactly
as `(m + 1) alpha` nears an integer.
[[theory/spine_potential/L608_occupancy_residue_pincer/_index|L608]] (claim
of record, tier 0, tier-1 gate open on its roadmap) makes N20.2's
conclusion effective: `sum_l ||M_l alpha|| < 6033` on every divergent
boundary-hit orbit — a sum indexed by the boundary hits `M_l`, not by
the ladder; the ladder is what the `M_l` are pushed up against. By the
identity above, that entire demand family is a `log2(3)` demand: the
rate input the derivation records as missing is inter-derivable, with
explicit constants, with an effective irrationality measure for
`log2(3)`; L328 is one, at exponent `14.3`, and whether that exponent
pays N26.2's residual bounds is the open pricing question above.

## Front 2 (live payer): the cycles front's chapter and fence transport

The cycles front already owns the `log2(3)` continued-fraction chapter.
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_full_modulus/_index|unexplored_leads_full_modulus]]
poses the certified digit factory (an unprobed infrastructure row):
extend the certified CF digit stream of `log2(3)` with exact
enclosures. Through the splice, that stream generates `alpha`'s
partial quotients past index 3 by reindexing alone, hence `alpha`'s
denominator ladder to any range — the ladder against which N20.2
pushes the `M_l`, and the `||(m + 1) alpha||` degradation sites of
N26.2. One digit stream funds both fronts.

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/_index|adaptive_depth_resonance_runs]]
carries the generalized reuse law (lemma, tier 0, proved in place):
`gcd(H_u, H_v)` divides the CF transfer continuant `K(a_(u+2)..a_v)`
of `log2(3)`, with the pricing fence that any covering-style bound
must come from non-divisibility of CF-tail continuants of `log2(3)` —
out of reach for any current tool. Past the splice, `alpha`'s
continuants are literally those tail continuants (the same integers;
`evidence/` checks window-continuant equality and the reuse-law
decomposition on the certified range). The fence therefore binds the
transducer arm's ladder verbatim: a covering-style pose against arm
1's pass-gap ladder is already fenced by the same out-of-reach
non-divisibility input, and must not be posed as a covering problem
on the g1 side either.

## Front 3 (recorded dormant demand site): the keyhole (S) hole

[[theory/spine_potential/L692_two_rung_decoder/derivation/_index|keyhole_shell_rendering]]
(tier-0 lead prose; its own `alpha` denotes `log2(3)`) records that
"(S) between consecutive convergents" needs an upper bound on
`q_(i+2)` against `2^(p_i)` — "what an effective irrationality measure
for `log2(3)` would supply; no elementary route is known and none is
invoked here". That page routes around the hole — "the density
construction above needs neither side" and "no irrationality measure
is invoked anywhere in this section" — so the keyhole side is a
recorded dormant demand site, not a live need: it would consume the
shared object only for the convergent-ladder instantiation of its
spread rungs. L328 is an effective measure of the kind that page
names; whether its CF-denominator control
`q_(k+1) < 360 q_k^(13.3)` supplies (S) is not checked here. The
merge is still real: the dormant site and arm 1's
live rate demand name one Diophantine hole, not two.

## The rider: one rotation prices a fourth constant

The g2p constant `p* = (2 - lam)/(lam - 1)` — recorded tier 0 on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]],
whose verification record notes the `p*` formula and decimal survived
a non-author refutation pass with no tier asserted — satisfies

    p* + alpha = 1   identically:   (2 - x) + (2x - 3) = (x - 1).

So `p*` is the same rotation read from the other end, and every
Diophantine statement about `alpha`'s ladder is one about `p*`'s;
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/aggregate_clearance_is_ledger_visible/_index|aggregate_clearance_is_ledger_visible]]
already carries `2 - 1/(L3 - 1)` — `alpha` itself — as a numeric
1-density bound in `(0.29048, 0.29049)` without naming the rotation.
Likewise `beta = 2 - alpha = log_(3/2)(2)`, so `||k beta|| = ||k
alpha||` — a note the derivation already records.

## Prior art inside the corpus, and what is new here

The g1 side partially anticipates the link: the derivation's rate
remarks (N14, N20) already name the missing `alpha` measure as
"Baker-type linear forms in two logarithms" — i.e. a two-logarithm
object — and already record `||k beta|| = ||k alpha||` and that `beta`
is irrational exactly because `log2(3)` is. What no corpus page states
is the content filed here: the exact unimodular identity with
determinant `+1`, the Serret tail splice with certified splice indices
`(3, 5)`, the resulting identity of `alpha`'s ladder continuants with
the cycles front's `log2(3)` tail-continuant chapter, the
constant-explicit two-way measure transport, the verbatim fence
transport, and `p* + alpha = 1`. Serret's theorem and unimodular
measure transport are classical; no novelty is claimed for them — the
marginal content is corpus assembly. In the background,
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 0) certifies
`log2(3)`'s first ten convergents by integer power comparisons; the
evidence leg reproduces exactly those ten by the same comparison kind.

## Rungs consumed (tier honesty)

Every object composed here but L328 (tier 1, read live) is tier 0,
L261 included (background cross-check only): N20/N20.1/N20.2/N20.3
are candidate proofs on the derivation page (conditional where
labeled); L608 is tier 0 with its tier-1 gate open; the reuse law is
a tier-0 lemma proved in place on the resonance-runs lead; the
keyhole (S) note and the digit-factory row are
tier-0 lead and door prose (the latter an unprobed pose); `p*` is
tier 0 as recorded above. The identity, splice, ladder, and continuant
checks on this page are machine-verified exact arithmetic (`evidence/`,
exit 0) and author-recorded — tier 0 until independently audited. A
measure for `alpha`/`log2(3)` good enough to pay arm 1's rate demand
remains unpriced: L328's exponent `14.3` transports, and whether it
suffices is open.

## Evidence

`evidence/main.py` (stdlib + `fractions`, deterministic, a few
seconds, exit 0 = green; no floating point in any exit-determining
comparison) runs seven named checks: E1 the unimodular identity,
determinant, and integer inverse, as exact polynomial identities; E2
certified rational enclosures of `lam` and `alpha` of width `< 1e-240`
(integer-fixed-point atanh series with proven tail bounds), bracketing
the recorded decimals of `alpha` and `p*`; E3 every low convergent of
both constants re-certified by pure integer power comparisons
(`3^q` vs `2^p` for `lam`; `3^(2q-p)` vs `2^(3q-p)` for `alpha`),
reproducing L261's ten recorded convergents; E4 the tail splice
`alpha[3+k] = lam[5+k]` for `k = 0..99` on certified CF prefixes (248
and 250 terms), with a shifted-splice negative control that must fail;
E5 the denominator ladder `3, 7, 24, 31, 179, 389, 9126, 18641`
exactly; E6 window-continuant equality across the splice and the
reuse-law decomposition
`H_v = K(a_(u+2)..a_v) H_(u+1) + K(a_(u+3)..a_v) H_u` on `lam`'s
ladder; E7 `p* + alpha = 1` as an exact polynomial identity.

## First act (posed)

Mint the identity-splice-transport lemma as its own claim — one page:
the exact algebra of the matrix identity, the certified splice (this
leg's E4, extendable to any range the L526 digit factory funds), and
the two-line transport statement with its explicit constants — and
cross-point it from the three consumer pages (the derivation's N20
block, the resonance-runs fence, the keyhole (S) note), so the corpus
carries one Diophantine hole instead of two. Shape and estimate only:
the evidence already runs green here; the remaining work is an id, a
statement, and three labeled edges.
