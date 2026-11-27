---
name: theory/g2_divergence/pole_excursions/L4642_positive_pole_endpoint_charge/_proof
title: "Positive poles charge a burst through its terminal zero root: proof"
desc: "Exact argument, ordinary guards, controls and limitations."
tags: []
sources: []
created: "2026-10-27T16:30:00Z"
updated: 2026-10-27T16:56:07Z
---

# Positive poles charge a burst through its terminal zero root: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/evidence/_index|Shared evidence and its owned input files]] accompany this author proof. Paths beginning `evidence/` below are relative to that research package.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/complete_excursions/notation|the affine word and zero-root conventions]] and [[theory/g2_divergence/pole_excursions/L4641_covering_burst_charge_counterexample/_index|the covering-burst counterexample]].

Start at exponent J=0 with c>0. Suppose
the actual output word is1^h0^N and the complete clearing ends at J=0. If W
is the input word, L=h+N, then O(W)=h. Writing C_W for its positive
3x+1 affine carry and beta'=c'+206 for the terminal zero root gives

    beta'*2^(h+N) = c*3^h + C_W + 206*2^h.

This follows directly by composing the output burst and zeros and
equating the slopes. In particular beta'>0 and

    3^h/2^(h+N) < beta'/c.

No upper bound on h or N, no negative-cycle classification and no generic
clearing-speed assumption is used. More generally, for initial exponent
j0 and final exponent j1, put O=h+j0-j1, L=h+N, and
beta'=c'+206*3^(-j1). The identity is

    beta'*2^L = c*3^O + C_W + 206*3^(-j1)*2^h,

and the same P_input<beta'/c follows. It therefore permits nonpositive
boundary exponents rather than demanding J0 at every return.

For the preceding counterexample, c=707. Since

    140*3^1122 < 707*2^1776 < 141*3^1122,

Any such next burst/clearing ending with beta'<=140 makes the combined
multiplier below one. This is the precise endpoint hypothesis; it is not
proved that every later actual return has it. Positive 5x+1 has a related
positivity inequality, which alone supplies no source descent. The useful
carry sign changes for 3x-1; our unchanged complete pair also fails both
cousin identities as recorded above.

## Full-future shielding needs overlap

A later burst must cover the end of the preceding burst as well as its
zero stretch. Let the previous burst end be followed by g zeros, then a
new burst of length h. At a cut u steps before the previous end, the two
witnesses give max(3u,3h-2g-2u). For an integer target W and a sufficiently
long preceding burst, this is at least W at every such cut exactly when

    3h-2g >= W+2floor((W-1)/3).

Here W60 gives98, not merely60. With g338, the smallest sufficient new
length is258. A length246 burst gives only minimum38 on the full preceding
charge, even though it covers the zero stretch at level60.

From (0,707), output1^2580^251 reaches (0,-197), zero root9. The positive
charge identity proves contraction; the combined two-burst word has
length2285, common weight1380 and3^1380<2^2285. Its truncated output
envelope is at least60 through all1776 cuts of the first charge, so the
lower bound is valid for every literal continuation, without an assumption
about the terminal future. Seven tested second-burst lengths from246 to1024
all contract; these samples are not needed for the proved endpoint lemma.

The joint guarded prefix has its own fixed ordinary original pair, with
least extra U padding1264, input/output entrance clocks15076/15040 and
end clocks17361/17325. The pair reaches1 after100868/101444 steps. Its
maximum full input D on this interval is24; full output D is at least60
through the first charge and equals3 at the final boundary. Original
K_m<(n+1)/10 is checked at both intermediate boundaries and at the end.
The all-parameter convergent input completion uses cofactor323, D(323)=6,
the same compatible M=0mod51 construction, and terminal input1. It has
input entranceD0, finalD3 and maximum24. Output convergence is asserted
only for the explicit finite fixture.

This is a different source chosen to realize the whole joint prefix, not
a replacement future for the p335 fixture. A formal choice of the next
burst is not permission to change n or m on the actual hypothetical orbit.
The combined signed residual is(9+2P)/103>0 and the quinary residual
numerator is4mod5, with P=3^1380/2^2285.
