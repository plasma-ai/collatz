---
name: theory/g2_divergence/L779_moving_tail_weighted_separation/_proof
title: Proof of moving-tail forcing and arithmetic separation
desc: |
  Literal macro composition determines the anchor modulo a growing power
  of three. An explicit real growth bound pays for moving the tail.
  Linearity transfers nonvanishing from a saturated combination to a
  member whose integral height has already been bounded.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of moving-tail forcing and arithmetic separation

***

Use the notation of the
[[theory/g2_divergence/L779_moving_tail_weighted_separation/_index|claim]].
All spans are over Q. Three-adic valuations are normalized by v_3(3)=1,
with v_3(0)=infinity. The variable x is the rational number 512/729;
a series evaluated in Q_2 is distinguished from its real evaluation.

## The complete preceding-source identity

The literal macro formulas are

```text
Z_(j+1)=a_j Z_j+217/128,
a_j=3^(6+eta_j)/2^(9+eta_j),
product_(j=0..t-1) a_j=3^K_t/2^E_t.                 (1)
```

Their ordered affine composition gives

```text
2^E_t Z_t=3^K_t Z_0
       +(217/128) sum_(j=1..t) 3^(K_t-K_j)2^E_j.    (2)
```

Multiplying by -128 and adding 217*2^E_t proves

```text
2^E_t A_t=beta_t-128*3^K_t Z_0.                    (3)
```

Every quantity in (3) is an integer. In particular, no inverse power
of two is left in the congruence certificate. The counts in K_j and
E_j are exclusive cumulative counts, including the endpoint j.

For t>=1 the j=t summand cancels the first term defining beta_t.
For t>=2 this leaves

```text
beta_t=-217 sum_(j=1..t-1) 3^(K_t-K_j)2^E_j.         (4)
```

The unique least three-adic valuation is that of j=t-1, namely
K_t-K_(t-1)=6+eta_(t-1). All earlier summands have valuation
larger by at least six. The factors 217 and 2 are units at three.
This proves the claimed valuation of beta_t. Since K_t>=12 at t>=2,
(3) also recovers v_3(A_t)=6+eta_(t-1) for an integer realization.

The finite preceding word supplies beta_t and K_t. It supplies no
integer realization: (3) is a necessary identity for an actual one.

## Paying for the moving anchor

Set a=2187/1024 and c=217/128. Positivity and (1) give

```text
Z_t <= a^t Z_0+c(a^t-1)/(a-1) < a^t(Z_0+2),
c/(a-1)=1736/1163<2.
|A_t|+217 <= C(Z_0) a^t,
C(Z_0)=128(Z_0+2)+434.                              (5)
```

The constant in (5) depends only on the single initial anchor Z_0.
It is uniform over the source and all t. The use of positive actual
anchors is explicit here.

Restore the shifted counts
`S^(t)_j=S_(t+j)-S_t`. Apply L778 to this shifted source, at level r,
and write a_r=2r+ceil(r/2) for its centering index; this a_r is distinct
from the real number a in (5). For a lifted pair associated with u,
L778 gives

```text
I_t=729^(2r)[A_t Q(x)-217P(x)] in Z,
v_2(I_t)>=27r+9+S^(t)_(a_r)        if I_t!=0.        (6)
```

The seed identity for the shifted actual orbit is required for (6).
The same result supplies a nonnegative integer m with
`S^(t)_(a_r)-m<=2r` and the height bound

```text
|I_t| <= (|A_t|+217)(n+1)729^(2r)
                3^[S^(t)_(a_r)-m] ||u||_1.          (7)
```

Put `J=I_t/2^[S^(t)_(a_r)]`. When I_t is nonzero, J is an integer
of valuation at least 27r+9. For `||u||_infinity<=n^(4p)3^(pr)`,
use `||u||_1<=n^(4p+1)3^(pr)` and

```text
3^[S^(t)_(a_r)-m]/2^[S^(t)_(a_r)] <= (3/2)^(2r).
```

Equations (5)--(7) therefore give

```text
|J|/2^(27r+9)
 <= [C(Z_0)n^(4p+1)(n+1)/512]
           [3^(14+p)/2^29]^r a^t.                  (8)
```

For p=4 and t<=r/4, the fourth power of the exponential factor
on the right is at most `(3^79/2^126)^r`. It tends to zero
exponentially because

```text
3^79 < 2^126.                                       (9)
```

For p=3 and t<=r the exponential factor is at most

```text
(3^24/2^39)^r,
3^24=282429536481 < 549755813888=2^39.               (10)
```

The polynomial factors in (8) do not change either limit. Thus there
is one R(Z_0) after which the right side is less than one for both
specified ranges, every eligible t, and every bounded generator u.
A nonzero integer J cannot meet this bound and (6). It follows that
I_t vanishes on all these generators and hence on their rational span.

This argument permits t to vary with r. It never substitutes a changing
anchor into a limit whose unspecified constant depends on that anchor.

## The source-only residue test

For an integral degree-at-most-d pair, q* and p* in the statement
are integers. Multiplication of its functional by 2^E_t and use of (3)
gives the exact identity

```text
2^E_t I_t = J_t-128*3^K_t Z_0 q*,
J_t=beta_t q*-217*2^E_t p*.                         (11)
```

If q*!=0, the last term on the right has valuation at least
K_t+v_3(q*), since Z_0 is an integer. Hence
`v_3(J_t)<K_t+v_3(q*)` prevents cancellation and gives I_t!=0.
If q*=0 but p*!=0, nonvanishing is immediate from
`I_t=-217p*`. Neither conclusion requires the real sign of Q(x),
a rational-rank argument, or an assumed integral lift.

For t>=2 put alpha=6+eta_(t-1). By (4),
`v_3(beta_t q*)=alpha+v_3(q*)`, with alpha<K_t. If q* and p*
are nonzero and `v_3(p*)!=alpha+v_3(q*)`, the two terms of J_t
have distinct valuations. Their minimum is strictly below
K_t+v_3(q*). This proves inclusion of the valuation-only test.
When exactly one of q*,p* vanishes, the same conclusion follows
directly. The pair of zero evaluations passes neither test.

Equal valuations need not imply equal higher digits. The residue test
can therefore succeed when the valuation-only test fails. Its exact
finite strictness control is given in the linked arithmetic investigation.

## Integral saturation and transfer to a bounded member

Let R_i=(Q_i,P_i), for 1<=i<=k, be lifted bounded generators, and
let B have their joint coefficients as columns. A certificate

```text
Bc=0 (mod 3^e) coefficientwise,
R=Bc/3^e,       c in Z^k, e>=0,                    (12)
```

constructs an integral pair in their rational span. Both polynomial
coefficient lists must be checked. Divisibility of an evaluated number
or of one leading coefficient alone does not prove (12).

The order relation is linear, and remains true under (12). More
importantly, the functional is linear:

```text
I_t(R)=sum_i c_i I_t(R_i)/3^e.                     (13)
```

If R passes (11)'s test, (13) proves that some original R_i has
nonzero functional. That member has the paid-for order, integral height,
and valuation from (6)--(8). No estimate for the height of R is needed
for this transfer. The same reasoning applies to any integral pair in
the rational span, not only one produced by powers-of-three division.

If the separating certificate exists for unbounded r in either eligible
moving-tail range, it contradicts the uniform vanishing proved above.
This proves the conditional exclusion in the statement. Existence of
the certificate, or nonvanishing anywhere in the bounded span, has not
been proved. Saturation preserves a rational span and cannot by itself
change its evaluation image. The broader P5/L528 implication is not
part of this claim. ∎
