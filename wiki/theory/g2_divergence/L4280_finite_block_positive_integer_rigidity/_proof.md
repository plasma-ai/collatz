---
name: theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_proof
title: Proof of finite-block arithmetic rigidity
desc: |
  Positive inverse chains and adjacent zero-gap lengths force exact
  suffix carries, one-count conservation and a coordinate projection.
tags: []
sources: []
created: 2026-10-26T08:32:37Z
updated: 2026-10-26T08:32:37Z
---

# Proof of finite-block arithmetic rigidity

This is the author-recorded proof of
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280's classification]].

Let T(x)=x/2 for even x and (3x+1)/2 for odd x, Q its parity map, and
Phi=Q^{-1}. Fix k>=1 and f:{0,1}^k -> {0,1}. Write F=f_infinity and
H=Phi F Q. Let B be the positive integers whose T-orbit reaches 1.

**Theorem.** If H(B) is contained in the positive integers, then there is
j in {0,...,k-1} with f(x_0...x_{k-1})=x_j. Consequently H=T^j on Z_2.
In particular, universal positive-integer preservation forces a projection.

All uses of the preservation hypothesis below are at explicit members of B.
The theorem does not assume that every positive integer reaches 1.

## Parity conjugacy

For completeness, the inverse branches are R_0(y)=2y and
R_1(y)=(2y-1)/3. They map Z_2 into the even and odd 2-adic integers,
respectively, and T(R_e(y))=y. A specified m-bit prefix w therefore
determines a residue class modulo 2^m through the composition of these
inverse branches. The classes for the prefixes of one infinite tape
are nested and determine a unique 2-adic integer. This constructs Phi,
proves that Q and Phi are inverse, and proves T Phi=Phi shift.
Local evaluation gives F shift=shift F, so H commutes with T.
These facts do not assert any preservation of ordinary rational numbers
or positive integers.

## 1. The zero word and a scale factor

F commutes with the shift, hence H commutes with T. Set h=H(2^{k-1}),
a positive integer. If f(0^k)=1, then for every t>=0 the first t output
bits of F(Q(2^{t+k-1})) are 1, followed by Q(h). The inverse odd branch is
R_1(y)=(2y-1)/3, so

    H(2^{t+k-1})=-1+(2/3)^t(h+1).

For sufficiently large t this is negative, contradicting the hypothesis.
Thus f(0^k)=0. Setting c=h/2^{k-1}>0 gives

    H(2^a)=c 2^a                  (a>=k-1).                 (1)

The rational number c belongs to Z[1/2]. On the period (10)^infinity,
F produces a period of length dividing two. The four possible output
periods 00, 10, 01, 11 have Phi-values 0, 1, 2, -1 respectively.
Since H(1)>0, the output is 10 or 01. In particular arbitrarily long
alternating input words have arbitrarily many output ones, even when
their finite endings are followed by zeros.

## 2. Exact constraints from positive inverse chains

For any finite word w=w_0...w_{m-1}, define its number s(w) of ones and
carry C(w) by

    (T_{w_{m-1}} o ... o T_{w_0})(x)=(3^{s(w)}x+C(w))/2^m,
    C(w)=sum_{i:w_i=1} 2^i 3^{#{j>i:w_j=1}}.

Here T_0(x)=x/2 and T_1(x)=(3x+1)/2 are the specified affine branches.
In particular Phi(w0^infinity)=-C(w)/3^{s(w)}, because its m-th
iterate is zero.
If s(w)>0, then C(w)>0 and 3 does not divide C(w). Let u(w) be the
first m bits of F(w0^infinity), and put r(w)=s(u(w)), D(w)=C(u(w)).
Since f(0^k)=0, every later output bit is zero.

For each sufficiently large L satisfying

    2^L=C(w) (mod 3^{s(w)}),

the number

    n_L=(2^L-C(w))/3^{s(w)}                               (2)

is a positive integer. Such L exist arbitrarily far out: 2 generates
the units modulo 3^s for every s>=1. One elementary proof is induction:
2 has order 2 modulo 3 and v_3(2^{2*3^{s-1}}-1)=s, by induction using
(1+3^s a)^3-1 with 3 not dividing a. Its order is therefore
2*3^{s-1}, the full number of units.

The inverse branches R_0(y)=2y and R_1(y)=(2y-1)/3 give the exact
parity prefix w to (2), and its m-th iterate is 2^{L-m}. Thus n_L
belongs to B. Choose also L-m>=k-1. Its full parity tape is
w0^{L-m}(10)^infinity. The first m output bits are u(w), and (1)
gives its entire rational output, including the periodic tail:

    H(n_L)=(c 2^L-D(w))/3^{r(w)}.                          (3)

It follows from integer preservation that

    c C(w)-D(w)=0 (mod 3^{min(s(w),r(w))}).                (4)

Congruences here are in Z[1/2], so multiplication by a power of two
is invertible. For the all-zero word (4) is vacuous and remains true.
No claim about an integral finite 2-adic prefix is used in this step.

## 3. A variable zero gap upgrades the congruence to equality

Fix any word b beginning with k-1 zeros. For any finite word a and
any g>=k-1, the local outputs for w=a0^g b separate exactly:

    u(w)=u(a)0^g u(b).

Indeed the gap screens the last k-1 windows of a from b, and the
initial k-1 zeros of b make every window that starts inside the gap
all-zero. Hence, writing M=|a|,

    C(w)=3^{s(b)} C(a)+2^{M+g} C(b),
    D(w)=3^{r(b)} D(a)+2^{M+g} D(b).

Apply (4) to a0^g b and a0^{g+1}b. Their s and r are identical.
Subtracting the two congruences gives

    c C(b)-D(b)=0 (mod 3^q),
    q=min(s(a)+s(b), r(a)+r(b)).                           (5)

Now take a=(10)^N. Here s(a)=N, and for 2N>=k-1 one has
r(a)>=floor((2N-k+1)/2), since only the last k-1 output windows can
depart from an alternating output. Thus q tends to infinity.
The fixed rational c C(b)-D(b) has denominator
a power of two, so (5) forces the exact identity

    D(b)=c C(b)                 (b begins with 0^{k-1}).   (6)

This is a statement about a fixed rational with unbounded
3-divisibility. Each congruence is justified by its own explicitly
constructed positive integer, using the universal preservation premise.
No conclusion about one specified divergent orbit is inferred.

## 4. Conservation of ones and identification of the projection

Fix a=0^{k-1}1, so C(a)>0, and let b be any word beginning with
k-1 zeros. Apply (6) to a, b, and a0^g b. The separated carry
formulas give

    (3^{s(b)}-3^{r(b)}) c C(a)=0.

Consequently r(b)=s(b). In particular u(0^{k-1}1) has precisely one
one. If it is in position ell, 0<=ell<=k-1, then (6) gives

    c=2^{ell-(k-1)}=2^{-j},    j=k-1-ell in {0,...,k-1}.

For every b beginning with k-1 zeros,

    Phi(F(b0^infinity))=-D(b)/3^{r(b)}
                      =2^{-j}(-C(b)/3^{s(b)})
                      =Phi(shift^j(b0^infinity)).

The last equality uses the j initial zeros of b; they are j actual
even inverse branches. Injectivity of Phi gives
F(b0^infinity)=shift^j(b0^infinity). Finally put b=0^{k-1}p for any
arbitrary k-bit word p. Comparing output bit k-1 gives f(p)=p_j.
This proves the forward implication, including k=1, when the padding is empty.
Conversely f(x_0...x_{k-1})=x_j gives F=shift^j and H=T^j;
every iterate of T maps positive integers to positive integers.

## Controls and scope

For 3x-1, the constant-one block rule has H(n)=1 for every n in Z_2,
since 1 is a fixed point. In particular it maps 5,7,10 to 1 and is
not a projection. Step 1 fails with this sign: repeated inverse odd
branches approach +1 instead of -1. The positive sign matters at
an actual real inequality, not just in notation.

The separation identity is algebraic and applies also with 5 in place
of 3. Projection rules survive the exact 5x+1 cycle and finite-history
controls. Arithmetic rigidity alone does not imply that those histories
converge or diverge, and does not imply absence of divergence for 3x+1.

If S is any nonempty forward-invariant subset of the positive integers,
then T^j(min S) belongs to S and is at least min S. Thus the proved
classification supplies the stated barrier to universal finite-window
descent. It does not classify block rules required to preserve only one
orbit, or prove L528.

## Verification record

The full argument is author-recorded, without independent review or Lean
verification. The necessary integer inputs, their complete rational images,
the zero-gap separation, the limiting divisibility and the final symbolic
identification are explicit above. Finite executable controls exercise the
arithmetic and window boundaries; they do not certify the unbounded
quantifiers in the proof.
