---
name: theory/g2_divergence/L4005_stage_resultant_content_bound/_proof
title: A resultant bound for residual numerical stage content — proof
desc: |
  Complete author-recorded proof of L4005, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# A resultant bound for residual numerical stage content — proof

***

**Verification record.** Author-recorded proof; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

Fix D>=8 and any nonnegative common terminal zero length e. The two
stages are the depth orders (D,D+1,D+2,D+3) and (D,D+2,D+1,D+3),
each followed by (110)^(D+1) and e zeros. Require q>p in the notation
below. This includes the balancing rule of [[theory/g2_divergence/L4004_slow_thue_morse_primitive_supply/_index|L4004]].

The two middle-order stage maps at fixed D have the same length L and
odd count o. Write q=3^o, p=2^L and deposits E_0,E_1. Direct composition
of the swapped middle blocks gives the exact commutator

    Delta=E_1-E_0=-2^(2D+2)3^(4D+6).              (13.1)

Thus Delta has no prime divisor other than two or three. For a binary
stage word epsilon of length k>=1, put

    S(T)=1+T+...+T^(k-1),
    P(T)=sum_(i=0)^(k-1) epsilon_i T^(k-1-i),
    G=gcd(S,P) monic,  Q=S/G, R=P/G,
    d=deg G, n=k-1-d.

For a polynomial H with specified degree N write
H_h(q,p)=p^N H(q/p); use N=k-1 for S,P, d for G and n for Q,R.
Then the local return pair is

    A=(q-p) S_h(q,p),
    E=E_0 S_h(q,p)+Delta P_h(q,p).

The exact formal factor G_h divides both entries and is coprime to six.
After factoring it, define

    d_1=gcd(q-p, E_0 Q(1)+Delta R(1)),
    R_*=|Res(Q,R)|, with R_*=1 when Q=1.

The full content g (which is already coprime to six) satisfies

    g/G_h(q,p) divides d_1 R_* .                 (13.2)

Indeed gcd(Q_h,E_0 Q_h+Delta R_h)=gcd(Q_h,R_h), since Q_h is coprime
to Delta. This gcd divides Res(Q,R) by the integer resultant identity,
evaluated at q/p modulo the gcd, where p is a unit. The factor from
q-p is exactly d_1 by evaluation at T=1. Finally gcd(ab,c) divides
gcd(a,c)gcd(b,c), including every prime-power multiplicity; this gives
(13.2). No assumption of a full cyclotomic factor for the residual
numerical divisor has been made.

Moreover

    1<=R_*<=k^n,
    g/G_h(q,p) <= (q-p) k^n.                     (13.3)

For the bound, all roots of Q lie on the unit circle. At each such root
|P(zeta)|<=k, so |Res(Q,P)|<=k^n. Since S is squarefree, Q and G are
coprime and their nonzero integer resultant has absolute value at least
one. Multiplicativity Res(Q,P)=Res(Q,G)Res(Q,R) proves (13.3).
The case Q=1 is immediate. This proof does not estimate the coefficients
of a polynomial quotient by a cyclotomic factor.

By [[theory/g2_divergence/L4000_complete_seed_pullback/_index|the complete original-prefix content law]], g is precisely the complete
content coprime to three; ancestors add only a power of three. Therefore
(13.2)-(13.3) genuinely bound the partial numerical contribution at the
original seed, while all dyadic precision and the three-primary content
must still be accounted for separately.

This replacement has a useful scale consequence on one slow level:
k<=2m+1 and D=m+8 imply

    log2(g/G_h)=O(D+k log k)=O(m log m)=o(m^2).

Partial numerical divisors left after G cannot alone pay a quadratic
prefix-height deficit in this specific alphabet. Large formal G, longer
cross-level words, other cuts, or different form families remain possible.
No theorem forcing or excluding adequate G on arbitrary H2 is obtained.

`evidence/util/stage_resultant_probe.py` tests (13.1), the exact return identity,
the entire formal factor, the divisor (13.2), and the bound (13.3) on all
68 slow fixture forms in the retained slow-fixture test. The largest residual g/G_h is
119. A nonformal numerical divisor really occurs: the de Bruijn word
starting at stage 1040 of length 16 has G=1, g=85, d_1=1 and
Res(Q,R)=6885. The length-32 word starting at 1032 has G=1, g=119,
d_1=7 and resultant 16563816805. These examples keep partial divisors
alive while bounding their role; they are not another favorable-word census.

The resultant argument is sign-free and supplies no positive-integer
occurrence statement. Changing to 3x-1 reverses the deposits and does
not change these gcd bounds. For 5x+1 the commutator has the extra
factor 5-2=3, so the corresponding divisor bound must also retain that
factor. Neither control is excluded by this algebra alone. The same
positive integer enters only when an occurring nonzero form is fed to
the integer consumer; that final coverage input is still absent.
