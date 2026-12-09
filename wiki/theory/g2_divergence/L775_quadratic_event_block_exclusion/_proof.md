---
name: theory/g2_divergence/L775_quadratic_event_block_exclusion/_proof
title: Proof of the quadratic-event block exclusion
desc: |
  Literal shortcut cylinders give the cumulative-weight seed identity.
  Summation by parts reduces quadratic event positions to L774;
  increasing event gaps give the placement and finite collision excess.
tags: []
sources: []
created: 2026-10-20T19:40:53Z
updated: 2026-12-09T08:21:53Z
---

# Proof of the quadratic-event block exclusion

***

All sequence positions start at zero, except the event number `k>=1`.
For a binary macro word `eta`, put

```text
x=512/729,   t=2/3,   c=217/128,
S_N=sum_{0<=j<N} eta_j,
C_N=9N+S_N,   O_N=6N+S_N.
```

Here `N` counts three-depth macro words; `C_N` counts shortcut steps
and `O_N` counts odd shortcut steps. The depth-clock quantities `D_t,E_t`
in the claim use a different index. Write `Z_N` for the anchor after
`N` macro words and `z_l` for the anchor after `l` individual depths.

## Literal affine maps and cylinders

In the coordinate `z=y+1`, an odd shortcut step sends `z` to `3z/2`
and an even step sends `z` to `(z+1)/2`. Thus the depth-`d`, gap-one
word has affine map

```text
f_d(z)=(3^d z+2^d)/2^(d+1).
```

For an actual path its depth must equal `v_2(z)`; prescribing a depth
does not assert integrality. Ordered composition gives

```text
f_2(f_2(f_2(z)))=(729/512)z+217/128,
f_2(f_2(f_3(z)))=(2187/1024)z+217/128.
```

Hence a realization must obey

```text
Z_(N+1)=x^(-1)t^(-eta_N) Z_N+c.                     (1)
```

Multiplying by `x^(N+1)t^(S_(N+1))` and telescoping yields the exact
finite identity

```text
Z_0=x^N t^(S_N) Z_N-c Psi_N,
Psi_N=sum_{n=1}^N x^n t^(S_n).                      (2)
```

Every exponent uses the exclusive convention `S_n=sum_{j<n}eta_j`.
If all `Z_N` are integers, the first term in (2) tends to zero in
`Q_2`, since its valuation is at least `C_N`.

The same identity identifies the seed without supposing that an integer
realizer exists. For a finite parity word `b_0,...,b_(L-1)`, form the
integer carry

```text
K_0=0,   K_(i+1)=3^(b_i)K_i+b_i 2^i,
o_i=sum_{j<i} b_j.
```

Its cylinder is exactly
`y=-K_L 3^(-o_L) (mod 2^L)`. To see both directions, the identity
`2^i y_i=3^(o_i)y_0+K_i` proves necessity. Reducing its final
numerator modulo `2^(L-1)` forces integrality of the preceding
numerator. Backward induction gives all intermediate integral states;
at each step `3^(b_i)y_i+b_i` is even precisely when the parity of
`y_i` equals `b_i`. This proves sufficiency and uniqueness of the
residue. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The residues nest under extension and determine one element
of `Z_2`.

Apply this to the `N` macro words. Substituting `z=y+1` into the
same affine formula and comparing with (2) gives the anchor cylinder

```text
z=-c Psi_N (mod 2^C_N).                              (3)
```

The numbers `-c Psi_N` are 2-adic integral: each summand has
valuation `9n+S_n-7>=2`. The omitted tail has valuation at least
`C_N+2`, since its first exponent is
`9(N+1)+S_(N+1)-7=C_N+2+eta_N` and later exponents strictly increase.
Consequently the unique anchor seed is

```text
z*=-c sum_{n>=1} x^n t^(S_n).                        (4)
```

The shortcut seed is `nu=z*-1`. In particular, (4) is a necessary
identity for an integer realizer. It is not a construction of positive
integral forward orbits.

## Summation at the event positions

Let `G(X)=sum_{n>=0} t^(S_n)X^n`. Coefficient differences give

```text
t^(S_(j+1))-t^(S_j)=(t-1)eta_j t^(S_j),
(1-X)G(X)=1+(t-1)sum_{j>=0} eta_j X^(j+1)t^(S_j).     (5)
```

For finite prefixes the endpoint term is essential:

```text
(1-x)Psi_N
  =x+(t-1)sum_{j=0}^{N-1} eta_j x^(j+1)t^(S_j)
     -x^(N+1)t^(S_N).                                (6)
```

For the source in the claim, the event gaps are
`j_(k+1)-j_k=mk+a>=1`, so `S_(j_k)=k-1`. Reindexing `k=ell+1`
gives

```text
j_(ell+1)=h+m binom(ell,2)+(m+a)ell,
sum_{k>=1} x^(j_k+1)t^(k-1)
  =x^(h+1) T_(x^m)(t x^(m+a)).                       (7)
```

All series converge 2-adically; the finite identity (6) also justifies
the passage to the limit. Because `c x/(1-x)=4` and `t-1=-1/3`,
equations (4)–(7) yield

```text
z*=-4+(4/3)x^h T_(x^m)((2/3)x^(m+a)).                (8)
```

Here `m>=1` and `p=m+a>=1`, so
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774]]
proves the value in (8) irrational. Its coefficient is nonzero rational.
Thus `z*` and `nu=z*-1` are irrational and no integer realizes the
parity word. Equivalently, under a proposed integer anchor `z_0`, one
could insert the forced rational value

```text
T_(x^m)((2/3)x^(m+a))=A/B,
A=3*729^h(z_0+4),   B=4*512^h
```

directly into L774's nonzero integer forms. This exposes the consumer's
exact arithmetic input.

## Varying composition and placement

There are infinitely many events and their gaps increase without bound.
Their number before macro position `N` is `O(sqrt(N+1))`. In the depth
word the threes occur exactly at

```text
e_k=3j_k=3h+3m binom(k,2)+3a(k-1),
e_(k+1)-e_k=3(mk+a).                                 (9)
```

Thus the density of threes is zero, the mean depth is two, and the
word is not eventually periodic. An eventually periodic word with
infinitely many threes would have bounded gaps between them.

Suppose a tail were partitioned into nonempty words of length at most
`L`, each with the same number `b` of threes. If `b>=1`, that tail
would have lower density of threes at least `b/L>0`; if `b=0`, it
would have only finitely many threes. Both contradict (9).

Even regrouping from one event to the next does not produce fixed
composition. That depth word contains one three and `3(mk+a)-1` twos;
its slope is

```text
3^(6(mk+a)+1)/2^(9(mk+a)+1),
```

which varies with `k`. The proof has not replaced the original symbols
by blocks of a common slope.

Pair-balanced words in either phase have density `1/2` of threes,
and every `223/322` substitution has density `1/3`. Neither contains
these tails. There are no adjacent threes in (9). In particular the
PB4 word used by the steady-drift lead's TW criterion, whose first
five depths are `32233`, cannot occur to length five in this word.
This comparison uses the definitions of the earlier classes, not
their exclusion theorems.

## Finite equal-factor collision excess

Suppose `d[s:s+M]=d[t:t+M]` with `s<t`. The later window contains
at most one three. Otherwise two consecutive threes in that window
would be matched to two consecutive threes in the earlier window,
with the same gap. Strict increase of the gaps in (9) forces the two
event indices to coincide, contradicting `s<t`.

Let `r` be the first event index with `e_r>=t`. Such an index exists.
If `r>=2`, then `e_(r-1)<t` and
`e_(r-1)>=(3m/2)(r-1)(r-2)`, so
`r<=2+sqrt(2t/(3m))`. A window with at most one three must end
before the second event `e_(r+1)` is included. Therefore

```text
M<=e_(r+1)-t
  <=3[m(2r-1)+2a] = O(sqrt(t+1)).                   (10)
```

The case `r=1` gives the fixed bound `M<=e_2`. Constants here and
below may depend on `m,a,h`, and are uniform in `s,t,M`.

Let `b_v` count threes among the first `v` depths. Then
`b_v=O(sqrt(v+1))`, `D_v=2v+b_v`, and `E_v=3v+b_v`.
With `beta=2 log_2(3)-3=log_2(9/8)>0`,

```text
E_(t+M)-D_t log_2(3)
  =3M-beta*t+b_(t+M)-log_2(3)b_t
  <=-beta*t+O(sqrt(t+1))+O(1).                       (11)
```

This is bounded above. For each bounded `t`, (10) bounds the possible
lengths `M` as well. The supremum in the statement is finite.

## Finite prefixes

The affine map of any finite depth prefix is `z -> A z+B` with
nonzero rational `A` and rational `B`. The anchor seed for that prefix
followed by the stated tail is `(z*-B)/A`, which is irrational by
(8). No integer realizes it. A finite prefix leaves density,
aperiodicity, and the bounded-regrouping argument unchanged.

For collisions, discard at most the prefix length from the two
matching windows until both are in the quadratic-event tail. The
remaining matching windows satisfy (10), with a fixed shift of the
later starting index. Thus their original length is still
`O(sqrt(t+1))+O(1)`. Prefix contributions to `D_t,E_t` are fixed
constants, and (11) still applies. This proves every assertion. ∎
