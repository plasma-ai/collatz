---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/periodic_transfer
title: "Exponent precision for fixed periodic pasts"
desc: "Fixed n and C determine a future exponent residue after paying v_2(C), v_2(o) and the literal terminal guard."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# Exponent precision for fixed periodic pasts

***

[[theory/g2_divergence/L4773_power_exponent_cylinders/_index|The exponent-cylinder argument]] extends to each fixed periodic past as follows.

Fix one primitive u, one C and one ordinary n with its literal first-boundary
guards. Put t=T(u), o=O(u), E_u=E(u), Q=3^o-2^t, and

    R_n=(C*2^(nt)-E_u)/Q,
    z_n=(C*3^(no)-E_u)/Q.

Q is odd. For a future departure word w of length T, its cylinder gives

    C*3^(on) = Q*xi_w+E_u mod 2^T.                  (P1)

Write s=v2(C). If T>s, divisibility of the right side by 2^s is necessary;
after division one inverts the odd part of C. Put k=T-s. For k>=3, the
resulting unit must lie in the base-three power subgroup, namely the
residues one or three modulo eight. Its base-three logarithm gives

    o*n = ell mod 2^(k-2).                         (P2)

This has a solution exactly when gcd(o,2^(k-2)) divides ell. It then fixes
n modulo 2^max(0,k-2-v2(o)). At k=2, powers of three have order two, so
use o*n=ell mod 2 instead. At k<=1 there is no exponent bit beyond the
necessary coefficient congruence. If T<=s, that coefficient congruence is
Q*xi_w+E_u=0 modulo 2^T. Thus small moduli must not be treated by the
k>=3 order formula.

For an accepted w with endpoint depth f replace T by T+f+1 and use wf.
Every earlier actual cut is again implied by the final congruence. Ordinary
integrality and the literal repeated past are additional guards: (P2) alone
does not assert them, and neither C nor n is changed during a certificate.

All seven first-boundary fixtures were reconstructed with the existing exact
guard before testing this transfer. The different slopes are retained:

| period | n,C | t/o | accepted future | exponent data with literal endpoint guard |
|---|---|---|---|---|
| 23 | 58,68 | 7/5 | empty | n even at the boundary |
| 23 | 59,76 | 7/5 | empty | n odd at the boundary |
| 223 | 151,268 | 10/7 | 33 | final n=151 mod 256 |
| 223 | 149,352 | 10/7 | 23 | final n=5 mod 8 |
| 223 | 213,940 | 10/7 | 3 | final n=5 mod 16 |
| 233 | 33,2512 | 11/8 | empty | no nontrivial exponent modulus obtained |
| 233 | 37,2044 | 11/8 | empty | no nontrivial exponent modulus obtained |

The period-233 exponent o=8 pays three lost dyadic bits once precision is
large enough, in addition to v2(C); it is not the period-23 slope or order.
Empty accepted futures are not padded with hypothetical cuts. This proves
the family-level transfer, but leaves a uniform separation estimate and
coverage of growing primitive periods open.
