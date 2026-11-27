---
name: theory/models_computation/sparse_transport/L8062_repeated_block_source_budget/_proof
title: "L8062: Repeated expanding blocks spend original arithmetic height \u2014 proof"
desc: "A centered divisibility identity bounds every square in an actual reserve-nine/ten A path and excludes the Thue-Morse code."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8062: Repeated expanding blocks spend original arithmetic height — proof

***

[[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies exact integer A phases and complete original words]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P* and the unchanged original-to-section height bound]].

Consider actual later A phases with r in {9,10}. In section coordinates

    G_r(z)=lambda_r z+1/8,
    lambda_r=3^(2r+1)/2^(3r+3).                    (7.1)

Both are expanding, lambda_9>17/16, and lambda_10^3<2. The latter two
inequalities are exact integer comparisons. Hence

    G_r(z)+2 <= lambda_r(z+2),
    z_j+2 < 2^(j/3)(z_0+2).                        (7.2)

For a block w of length m write G_w(z)=(A z+C)/2^D. Here A is an odd
power of three, D>=30m, A>2^D and C>0. Composing (7.2) gives
C<=2(A-2^D). Set E_w(z)=(A-2^D)z+C. The exact centered identity is

    E_w(G_w(z))=A E_w(z)/2^D.                       (7.3)

If w repeats twice starting at position j on an INTEGER path, its endpoint
is integral, so 2^(2D) divides E_w(z_j). Also
0<E_w(z_j)<A(z_j+2). Since A/2^D<2^(m/3), (7.2) gives

    (z_0+2)^3 > 2^(89m-j)                          (7.4)

whenever the exponent is nonnegative. More generally k repetitions spend
kD powers of two in (7.3). The compressed block center has rational height independent of its repetition count.

Let epsilon_i be the parity of the binary digit sum of i, and set
r_i=9+epsilon_i. The morphism 0->01,1->10 fixes this word. Its 11 at
positions 1,2 becomes a square of period m=2^h starting at j=2^h after
h substitutions. Thus (7.4) demands
(z_0+2)^3>2^(88*2^h) for all h, impossible for one integer z_0.
No infinite positive integer A path has this Thue-Morse reserve code.

For the original P* initial A entry, the reconstruction gives z_0+2<n+8.
Indeed if K0=245*2^78+81B0, then

    z_0=(3^73 n+3^18 K0+2^113)/2^116,
    3^73<2^116, 3^18 K0+2^113<6*2^116.             (7.5)

Hence every finite prefix containing that square has
(n+8)^3>2^(88*2^h). This is an actual least-original bound, not a
density estimate.


## Verification scope

This is a complete author argument for the stated scope. Exact finite tests check the displayed identities and retained witnesses; they do not extrapolate to unproved continuations. No independent verification tier is claimed.
