---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/clock_scope
desc: "Functional clock preservation, finite point pins and an exact failure of slope-only maximum certificates."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/clock_scope

***

For a positive exponent word u write T_u(t)=(3^l*t+C_u)/2^A. Suppose
nonconstant affine boundary maps satisfy functional packet identities
T_v H_i=H_(i+1) T_u and close after m source traversals. Composition
gives T_V H_0=H_0 T_(w^m). Slopes then give

    3^L/2^B=3^(ml)/2^(mA), hence (L,B)=(ml,mA).

This is the affine case of
[[theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_index|the rational-identity classification]].
It preserves the target primitive clock ratio, not necessarily its
primitive length. A polynomial identity of degree d instead multiplies
both complete clock coordinates by d. Nonlinear maps with a fixed
dictionary of degree at least2 require the source fixed point to be a
critical point of its selected boundary map; allowing source-dependent
centers avoids a finite list but does not supply the target fixed point.

## Pointwise matching has a different scope

An affine packet defect is e*t+f. If both coefficients vanish it is an
identity; if e=0 and f!=0 it never matches; otherwise there is just one
possible input t=-f/e. Equality at that input cannot justify slope
comparison. Native3x-1 gives the exact counterexample

    source=(17,25,37,55,41,61,91), u=(1,1,1,2,1,1,4),
    target=(5,7), v=(1,2), H(t)=(t-7)/2,
    T_v H(t)-H T_u(t)=117*(t-17)/4096.

At17 the closed integer target lowers the maximum91 to7 and changes
clock(7,11) to(2,3). Negative ordinary cycles give the mirrored example
at-17 with H=(t+7)/2. For5x+1, source13 and target1 under H=(t-11)/2
give defect-25*(t-13)/256 and change(3,7) to(2,5). Positive ordinary1
also distinguishes pointwise equality: words(2) and(2,2) with H=id
agree there despite unequal slopes. These are control-scope
counterexamples, not nontrivial positive ordinary cycles.

A fixed finite affine packet dictionary has finitely many nonidentity
input pins. If every positive odd integral pin either fails its literal
branch or reaches1, no nontrivial ordinary cycle can use a nonidentity
packet. The identity clock proof then applies. Adaptive or unbounded
pins remain outside this finite reduction;
[[theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion/_index|the bounded height exclusion]]
is only a result in its expressly stated parameter range.

Coverability by a fixed dictionary may be a property of the cyclic word
alone, with junction congruences decided by finite parity data. This
does not show that source integrality is irrelevant: D_w|C_w is itself
a word property and could imply coverage. A smaller same-ratio cycle
is necessary for an affine identity cover, but is not sufficient to
belong to a specified dictionary. No empirical fraction of finite open
windows is used as a coverage measure or an independent-trial estimate.

## Peak certificates require intercepts

Take H(x)=(7x-3)/8 and the literal ordinary windows

    u=(3,1,2), source=(29,11,17,13),
    v=(2,1,3), target=(25,19,29,11).

The source slope envelope is1 and the scaled target envelope63/64,
but both maxima equal29. The target's relevant state is(63x+29)/64;
its margin below x is(x-29)/64. The intercept is decisive at x=29.
Both endpoints are odd and match. The source is a first return to the
junction class13 modulo16, so first-return selection does not cure the
failure. This does not affect the actual affine certificates of
[[theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_index|the retained two dyadic packets]],
which include their intercepts. All controls and this witness are rebuilt
by the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|local exact evidence]].
