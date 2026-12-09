---
name: theory/g0_cycles/L895_minimum_parity_decoder/_proof
desc: |
  The product pin bounds both sides of the closing equation. A parity
  congruence with A+ceil(log_2 K) bits then becomes integer equality;
  the valuation of a nonzero return defect gives its rejection time.
tags: []
sources: []
created: 2026-10-21T05:27:47Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L895_minimum_parity_decoder/_proof

[[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895]]

All indices start at zero. For a word `v` of length `a` and weight `k`,
write `F_v` for its chronological composition of
`F_0(x)=x/2` and `F_1(x)=(3x+1)/2`. Direct induction gives

\[
 F_v(x)=\frac{3^k x+S(v)}{2^a},\qquad
 S(v0)=S(v),\quad S(v1)=3S(v)+2^a.                 \tag{1}
\]

For the stated word `w`, the rotation identity is

\[
 2S(\operatorname{rot}^{i+1}w)
 =3^{b_i}S(\operatorname{rot}^i w)+b_iD.           \tag{2}
\]

Thus `x_i=S(rot^i w)/D` is a positive periodic branch orbit. The
integer `D` is odd and prime to three. A rational with odd denominator
has a well-defined parity by reduction modulo two. Since
`S(rot^i w)=b_i mod 2`, the parity of `x_i` is `b_i`; the branch
orbit is the actual orbit of this rational extension of `T`.

## The minimum and numerator bounds

Set `x=x_0`. A positive minimum cannot use the even branch, which
would send it to `x/2<x`. Multiplying `x_(i+1)/x_i` around the cycle
therefore gives

\[
 \frac{2^A}{3^K}
 =\prod_{i:b_i=1}\left(1+\frac1{3x_i}\right)
 \le\left(1+\frac1{3x}\right)^K.
                                                               \tag{3}
\]

Consequently `x<=R`. Put `u=2^(A/K)/3>1`. The elementary bound
`1-u^(-K)<=K(1-u^(-1))<K(u-1)` gives

\[
 DR=\frac{2^A(1-u^{-K})}{3(u-1)}
 <\frac{K2^A}{3}.                                  \tag{4}
\]

In particular

\[
 0<S(w)=Dx\le DR< K2^A/3,\qquad
 DM\le DR<K2^A/3.                                  \tag{5}
\]

These inequalities use the minimum rotation. They are not bounds for
an arbitrary point on the same orbit. They remain valid when the
word repeats, with the stated `A,K,D` of that word.

## The parity address

For any length-`l` binary word `v`, there is exactly one residue
`r(v)` modulo `2^l` realizing its parities. Its representative is

\[
 r(v)\equiv-3^{-|v|_1}S(v)\pmod {2^l},\qquad
 0\le r(v)<2^l.                                      \tag{6}
\]

Here the inverse is modulo `2^l`. To see that (6) gives the whole
parity word, reduce its numerator condition
`3^(|v|_1) r+S(v)=0 mod 2^l` modulo two. The first bit must agree
with the parity of `r`. Divide the first affine step by two and
apply the same argument to the remaining word. This induction also
shows uniqueness. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The argument applies to odd-denominator rationals
after multiplying by their odd denominator.

The rational point `x=S(w)/D` has periodic parity word `w`. Thus
for every prefix length `l` its least parity residue satisfies

\[
 Dr_l\equiv S(w)\pmod {2^l}.                         \tag{7}
\]

At `L=A+ceil(log_2 K)` one has `2^L>=K2^A`. If `r_L<=M`, both
`Dr_L` and `S(w)` lie in `[0,K2^A/3)`, by (5). Their difference is
a multiple of `2^L` by (7) and has absolute value less than `2^L`.
It is zero. Hence `D|S(w)` and `r_L=S(w)/D`.

Conversely, if `D|S(w)`, the positive integer `n=S(w)/D` follows
the same periodic parities, by (2). It is the minimum and so
`n<=M` by (3). Also `M<K2^A/(3D)<2^L`. The unique representative
in (6) is therefore `r_L=n`. This proves the equivalence, including
the cases `M=0` and `K=1`.

## Exact rejection of a nonclosing candidate

Let `1<=n<=M` have first `A` parities `w`. From (1),

\[
 q=T^A(n)-n=\frac{S(w)-Dn}{2^A}\in\mathbb Z.
                                                               \tag{8}
\]

Both nonnegative quantities in the numerator are less than
`K2^A/3`, so `|q|<K/3`. If `q=0`, then `n=x` and it is periodic.

Suppose `q!=0`. On odd-denominator rationals, two points whose
difference has two-adic valuation `h>=0` have equal parities for
exactly the first `h` indices and different parities at index `h`.
Indeed, at each equal-parity step their difference is multiplied by
`1/2` or `3/2`, decreasing its valuation by exactly one. When the
valuation reaches zero their parities differ. This is a congruence
statement, with no assertion about convergence of integer orbits.

Equation (8) gives

\[
 n-x=-\frac{2^Aq}{D},\qquad
 v_2(n-x)=A+v_2(q),                                  \tag{9}
\]

since `D` is odd. The first disagreeing bit is exactly this index.
Moreover `2^(v_2(q))<=|q|<K/3<K`, so
`A+v_2(q)<A+ceil(log_2 K)=L`. Thus the length-`L` prefix rejects
every nonclosing candidate in the pin interval. It preserves a
closing candidate at every depth; no contraction of that case is
implied.
