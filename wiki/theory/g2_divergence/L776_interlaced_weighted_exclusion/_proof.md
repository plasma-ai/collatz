---
name: theory/g2_divergence/L776_interlaced_weighted_exclusion/_proof
title: Proof of the interlaced weighted exclusion
desc: |
  Restored event counts give a two-point series; a common root product
  proves the simultaneous order, exact denominator, and unique least
  valuation. The resulting integer contradiction excludes the class.
tags: []
sources: []
created: 2026-10-20T22:02:05Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the interlaced weighted exclusion

***

Use the parameters of the
[[theory/g2_divergence/L776_interlaced_weighted_exclusion/_index|claim]].
Norms below are real coefficient norms; infinite-series evaluations
and valuations are in `Q_2`, with `v_2(2)=1`.

## The common coefficient identity

For `ell>=2n`, all coefficients of `Q_n` participate in convolution.
The identity
`binom(ell-k,2)=binom(ell,2)-ell*k+binom(k+1,2)` gives

```text
r_(i,ell)=[Q_n(Z)T_q(u_i Z)]_ell
  =q^binom(ell,2) u_i^ell C_n(u_i^(-1)q^(-ell))
  =q^binom(ell,2) u_i^ell
     product_(a=0,1) product_(s=2n+1..3n)
        (1-(u_a/u_i)q^(s-ell)).                         (1)
```

When `2n+1<=ell<=3n`, the factor with `a=i`, `s=ell` is zero.
Thus both remainders start at degree at least `3n+1`. This is a
single common product, not multiplication of two scalar Padé pairs.

## Every denominator and the coefficient norms

Label the `2n` roots by their stream and their exponent `s`. A
subset `K` of `k` roots contributes to `Q_n` the monomial

```text
(-1)^k t^(2k) x^[m E(K)+pk+delta*k_1],
E(K)=sum_(root in K)s-k(k+1)/2,
```

where `k_1` is the number selected from stream one. The exponent
`E(K)` is nonnegative. Selecting all roots gives `E=3n^2` and
the top coefficient exactly `t^(4n)x^D_n`.

For completeness, no coefficient of either truncation needs a
larger exponent. Let `l=2n-k` be the number of omitted roots.
The least sum of their exponents is
`2nl+floor((l+1)^2/4)`: the exponents available for omission
are `2n+1,2n+1,2n+2,2n+2,...`. Consequently

```text
3n^2-E(K) >= floor((l+1)^2/4)+l(l-1)/2.               (2)
```

A term contributing to `P_(n,i)` has an additional series index
`j<=l`. It adds `m binom(j,2)+(p+i*delta)j` to the exponent
of `x`. Relative to the top coefficient of `Q_n`, the `p` part
cannot increase. The offset part increases by at most `delta*l`,
while (2), after adding `binom(j,2)`, still loses at least
`m floor((l+1)^2/4)>=ml`. Since `m>delta`, the total exponent
remains at most `D_n`. Every exponent of `t` is at most `4n`.
All exponents are nonnegative. Therefore

```text
Lambda_n=3^(4n)729^D_n
```

clears `Q_n,P_(n,0),P_(n,1)`. The top coefficient of `Q_n`
has reduced denominator exactly `Lambda_n`, because its numerator
is a power of two. Thus omitting the extra `3^(4n)` from this
specific clearing factor is not legitimate.

In the real absolute value, `0<q<1` and `0<u_i<1/2`.
Discarding the nonnegative powers of `q` in the subset expansion,
and then bounding the series tails by a geometric series, gives

```text
||Q_n||_1 <= (1+u_0)^n(1+u_1)^n <2^(2n),
||P_(n,i)||_1 <= ||Q_n||_1/(1-u_i) <2^(2n+1).        (3)
```

Since `w=e_b/d_b`, the stated `Qhat_n,Phat_n` are integral.
Their norm sum is less than
`(3d_b+2e_b)2^(2n)Lambda_n`. All clearing factors are odd.
Every nonconstant term of `Q_n(1)` has positive 2-adic valuation,
whereas its constant term is one. Thus `Qhat_n(1)` is odd.

## The combined remainder cannot cancel

For `ell>=3n+1`, the valuation of each quantity subtracted from
one in (1) is
`9m(s-ell)+9(a-i)delta<0`. Here `delta<m` is essential.
The rule `v_2(1-y)=v_2(y)` for `v_2(y)<0` therefore gives

```text
v_2(r_(0,ell))
 =9m[binom(ell,2)-2n*ell+5n^2+n]
    +(2+9p)ell+9delta*n,
v_2(r_(1,ell))-v_2(r_(0,ell))=9delta(ell-2n)>0.      (4)
```

Each component's valuation strictly increases with `ell`: its
increment is `9m(ell-2n)+2+9p+9i*delta>0`.
Multiplying component one by `w` adds `1+9b>0`. Consequently
the whole evaluated remainder has a uniquely least term, namely
component zero at `ell=3n+1`. Its valuation is exactly

```text
V_n=9mn(7n+1)/2+(2+9p)(3n+1)+9delta*n.              (5)
```

This proves both exact formal order and evaluated nonvanishing;
the latter is not inferred from the former. Multiplication by
`d_b Lambda_n` preserves (5).

If `Theta=A/B` were rational, with integers `A,B` and `B!=0`,
then

```text
I_n=A Qhat_n(1)-B Phat_n(1)
```

would be a nonzero integer of valuation `V_n+v_2(B)`, and (3)
would bound its absolute value by a fixed constant times
`2^(2n)Lambda_n`. But `log_2(729)<10` and `log_2(3)<2` imply

```text
log_2(2^(2n)Lambda_n)<10D_n+10n,
V_n-(10D_n+10n)
 =(3m/2)n^2+(9m/2+7p-delta-4)n+2+9p -> infinity.
```

This contradicts `2^V_n<=|I_n|` for large `n`, proving irrationality.

## Literal source and its cumulative counts

The event gaps are

```text
B_k-A_k=b+delta*k>0,
A_(k+1)-B_k=p-b+(m-delta)k>0.
```

Thus the streams strictly interlace, and the counts before `A_k`
and `B_k` are exactly `2k` and `2k+1`. In particular, with
`S_N=sum_(j<N)eta_j`,

```text
sum_(j>=0) eta_j x^j t^S_j
  =x^h [T_q(u_0)+t x^b T_q(u_1)]=x^h Theta.         (6)
```

In the anchor coordinate `z=y+1`, the shortcut word `1^d 0`
acts by `f_d(z)=(3^d z+2^d)/2^(d+1)`. The ordered words
`222` and `322` therefore act by `x^(-1)z+c` and
`(xt)^(-1)z+c`, respectively, where `c=217/128`.
Writing `Z_N` for successive macro anchors gives the telescope

```text
Z_0=x^N t^S_N Z_N-c Psi_N,
Psi_N=sum_(n=1..N)x^n t^S_n.                         (7)
```

For integer anchors the first term tends to zero in `Q_2`.
The formal depth word also has a unique 2-adic seed: for a finite
shortcut word with bits `b_i`, the carry recurrence
`K_(i+1)=3^b_i K_i+b_i 2^i`, `K_0=0`, gives the unique residue
`y=-K_L 3^(-sum b_i) mod 2^L`. Backward induction on the
numerators `3^(sum_(j<i)b_j)y+K_i` proves that this residue
realizes every prescribed parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) These residues nest. For the
first `N` macro words, (7) identifies the anchor residue as
`-c Psi_N mod 2^(9N+S_N)`; the omitted tail starts at valuation
at least `9N+S_N+2`. Hence the unique anchor seed is `-c Psi`,
where `Psi` is the infinite sum in (7).

Finite summation by parts gives

```text
(1-x)Psi_N=x+(t-1)x sum_(j<N)eta_j x^j t^S_j
                 -x^(N+1)t^S_N.                    (8)
```

Using (6), `cx/(1-x)=4` and `t-1=-1/3` in the limit of
(8) yields `z*=-4+(4/3)x^h Theta`. It is irrational, and so is
the shortcut seed `nu=z*-1`. This proves the integer-realizer
exclusion. A necessary seed identity has not been used to assert
existence of positive integral forward orbits.

## Placement and collisions

Both alternating gaps tend to infinity. The event count before
macro position `N` is `O(sqrt(N+1))`. Thus the depth word has
infinitely many threes of density zero, mean depth two, and is
not eventually periodic. A bounded-length coding with a fixed
positive number of threes per word would give positive lower
density; a fixed zero number would remove the infinite tail of
threes. Both are impossible.

Three consecutive macro events have span either `mk+p`, when
the first is `A_k`, or `mk+p+delta`, when the first is `B_k`.
Each list is strictly increasing, and the lists are disjoint
modulo `m`. Therefore no two different triples of consecutive
events have the same span. If matching depth windows at distinct
positions contained three threes, their corresponding triples
would contradict this uniqueness. Each matching window contains
at most two threes.

The next three events after depth position `t` are at distance
`O(sqrt(t+1))+O(1)`: their stream index is `O(sqrt(t+1))`, by
the displayed quadratic positions, and the next three gaps are
linear in that index. Hence every matching-window length satisfies
`M=O(sqrt(t+1))+O(1)`. If `a_t` counts threes before depth `t`,
then `D_t=2t+a_t`, `E_t=3t+a_t`, and `a_t=O(sqrt(t+1))`.
Putting `beta=2 log_2(3)-3>0`,

```text
E_(t+M)-D_t log_2(3)
 =3M-beta*t+a_(t+M)-log_2(3)a_t
 <=-beta*t+O(sqrt(t+1))+O(1).
```

This is bounded above, including the finitely many small starts.
There are no adjacent threes; no assertion about SM jump levels
is needed for this argument.

A finite depth prefix has an invertible rational affine map.
Pulling back the irrational seed preserves irrationality. Its
finite contribution does not change density or the coding
obstruction. Removing its bounded initial portion from matching
windows reduces to the preceding collision estimate with fixed
index shifts. All stated finite-prefix conclusions follow. ∎
