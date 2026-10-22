---
name: theory/g2_divergence/L783_weighted_root_division/_proof
title: Proof of weighted root division and its exact limits
desc: |
  Opposite coefficient recursions preserve both centered prime factors.
  The original valuation estimate gives a seed-independent root threshold.
  A division-closed subspace with a one-dimensional evaluation image is
  cyclic, contradicting the normal-index and bounded-span dimensions.
tags: []
sources: []
created: 2026-10-21T04:33:31Z
updated: 2026-10-21T04:33:31Z
---

# Proof of weighted root division and its exact limits

***

Use the notation of the
[[theory/g2_divergence/L783_weighted_root_division/_index|claim]].
Polynomial-pair degree means the larger component degree, and all
spans are over Q. Nonzero centered vectors give nonzero Q and P:
the coefficient map from Q to the degree-d truncation of QF is
triangular with diagonal b_0=1.

## Division preserves the same integer lift

An integer polynomial vanishing at 512/729 is divisible in Z[X]
by C=729X-512. Indeed, after multiplying the root equation by
729 to the polynomial's degree, reduction modulo 729 forces its
leading coefficient to be divisible by 729. Subtract its integral
leading multiple of C and continue by decreasing degree. Apply
this argument to both Q and P.

Write Q_1=Q/C and pad its coefficient list with q'_d=0. Forward
and backward division give, respectively,

```text
q'_k=-sum_(i=0..k) 729^(k-i) q_i / 512^(k-i+1),
q'_k= sum_(j>=0) 512^j q_(k+1+j) / 729^(j+1).        (1)
```

Out-of-range coefficients in the second sum are zero. In the first
sum, for i<=k one has
`v_3(q_i)>=S_(a-i)-m>=S_(a-k)-m`; its denominators are
prime to 3. Thus `v_3(q'_k)>=S_(a-k)-m`. In the second sum
all terms have 2-valuation at least `S_a-S_(a-k)`, because
`S_(a-k-1-j)<=S_(a-k)` and the denominators are odd.
Since q'_k is already an integer, L_k divides q'_k.

Consequently `v_k=q'_k/L_k` is an integer. Division by C preserves
formal X-adic order, since C(0) is nonzero. The pair
`(Q_1,P_1)=(Q/C,P/C)` therefore has order at least 3r+1.
Its numerator has degree at most d-1 and equals the degree-d
truncation of Q_1F. Hence v belongs to the same K_r and the
quotient pair is exactly R(v).

For k<d the coefficient relation at k+1 is

```text
u_(k+1)=729 (L_k/L_(k+1)) v_k-512 v_(k+1),
L_k/L_(k+1) in {1,3/2}.                             (2)
```

Choose k where |v_k| is maximal; k<d since v_d=0. The reverse
triangle inequality in (2) gives
`||u||_infinity>=217||v||_infinity`. The zero quotient is
immediate. This proves division and contraction at every r,
without a norm or realizer assumption on u.

The proof never divides a numerical remainder by C(x), which is
zero. After every division the same centered coefficient estimates
are applied again to the new integer vector.

## Root agreement below an explicit height

Every source has `F_2(x)=1 mod 512`, so F_2(x) is a 2-adic
unit. L778's coefficient proof, before introducing a seed, gives

```text
v_2(Q(x)F_2(x)-P(x)) >= 27r+9+S_a                  (3)
```

unless the remainder vanishes. If exactly one of Q(x), P(x)
is zero, the other has the same lower valuation: use the unit
property when P(x)=0. Let J be its cleared evaluation, divided
by 2^S_a. The preceding valuation makes this division integral,
so J is a nonzero integer with `v_2(J)>=27r+9`.

L778's separate coefficient estimates are

```text
||Q||_1<=3^(S_a-m)||u||_1,
||P||_1<=n 3^(S_a-m)||u||_1,
3^(S_a-m)/2^S_a <= (3/2)^(2r).                     (4)
```

Both components therefore give the common upper bound

```text
|J| <= n^2 3^(14r) 2^(-2r) ||u||_infinity.          (5)
```

Combining (3)--(5) proves

```text
||u||_infinity >= T_r=2^(29r+9)/(n^2 3^(14r))        (6)
```

whenever exactly one component vanishes at x. Thus their roots
agree below T_r. Remove common factors C one at a time using
(1)--(2). Every quotient remains below the same T_r, in the same
centered lattice. A discrepancy in the finite multiplicities would
produce exactly one zero evaluation after the common factors had
been removed, contradicting (6). Their multiplicities are equal.

For H_r=n^16 3^(4r), the sufficient comparison is

```text
H_r<T_r  <=>  (2r+1)^18 3^(18r)<2^(29r+9).           (7)
```

At r=512 it holds by exact integer comparison. The ratio of the
left-to-right comparison at r+1 and r is at most
`(1027/1025)^18 3^18/2^29<1` for r>=512. These two explicit
integer inequalities prove (7) for every r>=512. This is a
sufficient threshold, not a claim that 512 is the least one.

## Normal indices prohibit excessive multiplicity

Suppose `H_s=det(b_(i+j+1))_(0<=i,j<s)` is nonzero. A pair
of both degrees at most s-1 and order at least 2s must be zero.
Its equations at indices s,...,2s-1 are

```text
sum_(k=0..s-1) q_k b_(s+i-k)=0,       0<=i<s.        (8)
```

The matrix in (8), after reversing its columns, is H_s's matrix.
It is invertible, so Q=0 and then P=0.

For a nonzero centered pair of norm below T_r, the preceding
section gives a common multiplicity e at C. Its e-fold quotient
has degree at most d-e and unchanged order. If `2s<=3r+1`,
(8) implies `d-e>=s`. Thus `e<=d-s`. In particular a nonzero
vector whose denominator is divisible by `C^(d-s+1)` cannot
have norm below T_r. This is an all-vector lower bound for that
specified sublattice, not a lower bound for the whole order kernel.

## A division-closed evaluation line is a cyclic space

Let U be a nonzero rational space of polynomial pairs, of degrees
at most d. Suppose its evaluation image at x has dimension at
most one and U is closed under joint division by C. Choose a
nonzero R_0 in U of least degree delta. It cannot evaluate to
zero: division would give a nonzero element of smaller degree.
Thus the evaluation image is a line, spanned by R_0(x).

For R in U choose c in Q with `R(x)=cR_0(x)`. If
`R-cR_0` is nonzero, its quotient by C lies in U and has
degree strictly below that of R. Induction on degree now gives

```text
R=f(X)R_0  for some f in Q[X],
dim U <= d-delta+1.                                (9)
```

The zero difference is the induction's constant-multiple case.
Multiplication by the nonzero pair R_0 is injective, and a
nonzero product has degree delta+deg f, proving the dimension
bound. If the evaluation image had been zero, the initial
minimal-degree argument would already have contradicted U!=0.

## The conditional bounded-span consumer

Assume for contradiction that `F_2(x)=A/217` for a fixed integer A.
L778 proves that, for every sufficiently large r, the evaluation
of U_r is contained in the line `A Q(x)-217P(x)=0`. It also
proves, including deficient-rank levels,

```text
dim U_r > r+1-r/16 = 15r/16+1.                     (10)
```

Take one of the hypothesized unbounded normal indices s>=2 and
put `r=ceil((2s-1)/3)`. Then `s<=2r`, `2s<=3r+1`, and
`s>17r/16`. Equation (8) says the minimal degree delta of
a nonzero element of U_r is at least s. Joint-division closure
and (9) would therefore give

```text
dim U_r <= 2r-s+1 < 15r/16+1,                      (11)
```

contrary to (10). The integer A is fixed while r tends through
these indices; its forcing threshold is not asserted uniformly
over different seeds.

L777 supplies unbounded normal indices for every aperiodic source.
Its literal telescope gives A=217-128Z_0, and its real argument
makes a positive literal realizer necessarily aperiodic. Thus
proving the additional closure hypothesis for such a source
would exclude it. No existence of that closure is inferred from
the single-vector division lemma or from the dimension count.
The statement uses no original-SM jump or collision hypothesis
and supplies no further implication to the complete P5 target. ∎
