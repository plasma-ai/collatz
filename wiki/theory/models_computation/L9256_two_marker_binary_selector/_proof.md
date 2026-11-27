---
name: theory/models_computation/L9256_two_marker_binary_selector/_proof
title: "Useful relations for two-marker binary words \u2014 argument"
desc: "An explicit polynomial-height signed selector survives a pair of marker flips at distinct phases."
tags: []
sources: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Useful relations for two-marker binary words — argument

Fix m>=2 and 1<=k<m. Let a be any binary
period of length m and let epsilon agree with a_(j mod m) through index 3m.
Flip just positions m and 2m+k. Put

~~~text
delta_0=1-2a_0,   delta_1=1-2a_k,   sigma=delta_1/delta_0 in {1,-1},
J=floor((m-1)/k),
Q(X)=1+sum_(r=0)^J sigma^r X^(m-rk),
gamma(X)=(1-X^m)Q(X).                                    (14)
~~~

Then gamma has m constant columns, all zero, degree 2m and exactly

~~~text
H=2 ceil(m/k).                                            (15)
~~~

Here is a direct proof, including the boundary columns. For 0<=u<2m,
the difference s_u=epsilon_u-epsilon_(u+m) is zero except

~~~text
s_0=-delta_0,   s_m=delta_0,   s_(m+k)=-delta_1.
~~~

Writing Q_l=0 outside 0<=l<=m, the weighted column at j is

~~~text
-delta_0 Q_(-j)+delta_0 Q_(m-j)-delta_1 Q_(m+k-j).
~~~

For j=0 it vanishes because Q_0=Q_m=1 and Q_(m+k)=0.
For 1<=j<m, set l=m-j; construction (14) gives
Q_l=sigma Q_(l+k), so it also vanishes. Q has ceil(m/k)+1 coefficients
of absolute value one. In (1-X^m)Q the only overlap is at degree m,
where 1-1 cancels. This proves (15).

If sigma=1, Q(rho)>1. If sigma=-1, its nonconstant part is
rho^m times a finite alternating geometric sum with ratio -rho^(-k).
That sum is positive, so again Q(rho)>1. Therefore

~~~text
|G|=(rho^m-1)Q(rho)>rho^m-1,
106 |G| > H rho^(-m).                                    (16)
~~~

For the last inequality use H<=2m and
rho^m-1>=m(rho-1), with 106(rho-1)>2. Thus this is an explicit signed
selector for every period and every allowed phase k, not an inference from
the reduced basis. It applies to the same original clock and fits the
degree allowance d<=2m+1. As m tends to infinity, its polynomial height
and (16) would force the unchanged source lower bound to diverge. It only
handles this stated family of prefixes.

The selector is constructed from a finite word. Ordinary integrality enters
only when the integer-trap argument in L9253 is applied to that
word along an actual chain. An independently chosen residue representative
or a 2-adic completion does not supply such a chain. The native controls retain their own hypotheses: the signed map requires its changed offset and
signs, and the five-map has q^3/p^2<1, so this degree/height construction
cannot force its source bound to infinity. No control cycle is excluded by
a generic whole-map inference.

The exact formula was checked for all phase offsets at every m from 2
through 64, using one recorded deterministic period per m: 2016 cases.
Both signs of sigma occur in these tests. This is a check of the formula;
the preceding proof supplies the all-m statement.

Six additional fixtures verify that the construction reaches outside the
collision cases. In each, all 2m+2 length-m windows are distinct even after
identifying a word with its complement, and none is constant:

| m | k | Number of distinct complement classes | Useful norm from an exact kernel vector |
| --- | --- | --- | --- |
| 31 | 1 | 64 | 4 |
| 31 | 15 | 64 | 6 |
| 61 | 1 | 124 | 4 |
| 61 | 30 | 124 | 6 |
| 62 | 31 | 126 | 4 |
| 96 | 48 | 194 | 4 |

The periods and full sparse coefficients are retained in the research evidence. The
formula (14) is not claimed to minimize the norm; at k=1 its norm is 2m,
whereas the listed fixtures have a degree-(2m+1) norm-four vector. All listed
vectors were tested against the exact kernel and inequality (16)'s general
selection condition. No lower bound for the best useful height is inferred.

**Standing:** useful selection for the two-marker periodic family is proved
at author scope, including examples with no window collisions. A general
binary word has not been shown to admit this decomposition or any substitute.
The absence of collisions alone has not been shown to bound a spanning set,
or to supply a useful short direction. That implication is unknown here.
