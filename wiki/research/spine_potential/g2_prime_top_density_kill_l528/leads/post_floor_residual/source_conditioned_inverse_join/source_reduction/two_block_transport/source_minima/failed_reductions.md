---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/failed_reductions
desc: "A necessary offset enclosure yields a scoped finite obstruction, while literal negative offsets and unrestricted finite pools remain possible."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/failed_reductions

***

Write a synchronized shadow at macro boundaries as y_j=p*x_j+q_j with
constant p in (0,1). A macro of r three-symbol blocks has multiplier
9^r/8^r. Let C_j be its original carry and D_j a genuine output carry of
the same length and total odd count. Unequal intermediate counts are allowed.
The offset equation is

    q_j = (8/9)^r*q_(j+1) + (p*C_j-D_j)/9^r.

Suppose all macro lengths satisfy 1<=r<=R and the claimed completion ratio
is EXACTLY p, so q_j/A_j tends to zero. Iterating backwards makes q_j a
convex combination of

    p*C_j/(9^r-8^r) - D_j/(9^r-8^r).

For input blocks 110,101 the first ratio is in [5,7]. The least and
greatest length-3r, count-2r output carries are 9^r-4^r and
2^r*(9^r-4^r), respectively. Define their minimum and maximum ratios over
r<=R to be alpha_R and beta_R. Then necessarily

    5*p-beta_R <= q_j <= 7*p-alpha_R.                 (OB)

This is a proof, not a chosen truncation radius. For fixed p=a/D the integer
offset D*q_j therefore lies in a finite set. Merely allowing unbounded
offsets cannot enlarge this **bounded-macro, exact-ratio** class.

The necessary bound gives a finite exact test for every dyadic slope
p=a/D with reduced denominator D<=64. Use canonical input macros
A B^(r-1), allowing arbitrary literal output words with length 3r and
count 2r. For the input word 000000010110 followed by two A blocks,
the least positive source is n=4012569001979. With R=12 the evidence
exhausts all 340967 initial candidates across all 63 slopes. None survives
the specified macros and their necessary offset bounds. The four known
L6077 constructions pass the proper-code positive controls.

This obstruction requires q_j/A_j tending to zero and bounded matching
macro lengths. Improvement requires only a one-sided normalized bound.
Large negative offsets of clock size, unbounded macro lengths, varying
denominators or unbounded count/length drift remain outside the obstruction.
It is not an impossibility theorem for all positive-integer source reductions.

## A literal one-sided escape from that finite class

For the same n=4012569001979 choose m=1783422971. Through the twelve
displayed blocks, both actual paths have two odd steps per block and
2*T^(3j)(m)<T^(3j)(n). Their half-offsets are large and negative; they
are not assumed negligible after normalization. Every literal parity is
checked. This is a finite witness crossing the preceding finite barrier,
not an infinite donor construction.

The [[theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_index|one-sided consumer]]
is valid for a finite pool at unbounded actual output times. The remaining
problem is to construct that pool coverage without changing the original.

## Nearby physical donors do not give a universal finite rule

Allowing unequal counts at every step does not save each fixed translate.
For d in {2,4,6,8,16,32,64,128,256}, the rule L_t(n-d)<=L_t(n)
fails on a literal A^3-prefixed cylinder. The entire portfolio fails at
n=2728853499, block word 000001101000. For d=2 a separate witness
is n=60364423163, word 000000001000, t=35, endpoints
x=496182359492,y=55131373277 and counts O=24,P=22:
y/3^P>x/3^O. This is a comparison of these actual finite heads.

All offsets d=1,...,32 fail that prefix-order rule on one source
n=3875130048507, word 00000001011011. The weaker budget
L_t(n-d)<=n+5 also fails for every d=1,...,64 on the same source
n=1536626819858427, word 000000010001001100, before its
54-symbol prefix ends. The evidence asset retains all 64 first-crossing
words, lengths, odd counts, carries and endpoints; the checker replays
each full equation 2^M*y-C=3^P*(n-d)>0. Monotonicity makes their
budgets fail simultaneously at the common final horizon.

These refute only the specified finite portfolios. A donor elsewhere in
the full fixed pool {1,...,n-1}, strict minimum separation and a supplier
restricted to an infinite minimizing source remain open. No failure of a
finite greedy policy supplies an all-source obstruction.
