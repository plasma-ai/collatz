---
name: research/g0_cycles/source_context_carries/profile_selection/repeated_returns
desc: "Thirty-nine native returns escape a one-lap minimum; ordinary selection still owes the new plus modulus."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/repeated_returns

***

The forcing-14303 source
$e=(1^{10},2,1,1,3,2,3,5)$ has counts $(17,27)$ and exact
same-count minimum 385057. Larger periods with the same average
have smaller minima, as
[[theory/g0_cycles/L13144_native_repeated_minima/_index|L13144]]
records.

| Primitive period | Total exponent | Smaller cycles | Least minimum |
| --- | --- | ---: | ---: |
| 17 | 27 | 0 | none |
| 34 | 54 | 23 | 186401 |
| 51 | 81 | 13 | 209185 |
| 68 | 108 | 3 | 145441 |

All 192528 positive odd candidate minima below 385057 are checked
for first return within 68 steps, rejecting a path if it visits
a smaller integer. The scan executes 821498 odd steps and uses
only forcing, source minimum and four laps. No larger-period
coverage follows.

The least two-lap target has maximum 148376563 and $H_0=\max H=9$.
Another has minimum 262177, maximum 17632195, $H_0=3$ and
$\max H=5$. The least four-lap target has maximum 4033973023,
$H_0=12$ and $\max H=17$. Minimum and maximum objectives differ.

For each target, integrate exponent differences, normalize
$\min H=0$, and set $u_i=2^{H_i}Y_i-X_{i\bmod K}$. Every
nonnegative integer carry, Mersenne row, odd target and strict
minimum is checked. With $P=2^A,Q=3^K$, admission pays the
entire $D_n=P^n-Q^n$ and $G_n=D_n/c$, not only the old $G=355$.

## Sum and difference on two laps

For $w_i=3^{K-1-i}2^{e_0+\cdots+e_{i-1}}$, put
$S_j=\sum_iw_i(2^{H_{i+jK}}-1)$, $j=0,1$.
The full numerator is $QS_0+PS_1$, and $G_2=G(P+Q)$.
Since $\gcd(P-Q,P+Q)=1$, full admission is equivalent to
$$
S_0+S_1=0\pmod G,\qquad S_0-S_1=0\pmod{P+Q}.             \tag{2}
$$
Here $P=Q\bmod G$ and $P=-Q\bmod(P+Q)$, with both units.
The two carry coordinates obey
$$
u_0+u_K=(S_0+S_1)/G,\qquad
u_K-u_0=c(S_0-S_1)/(P+Q).
$$
Parity for recovering each carry is automatic: $G,P+Q,c$ are
odd, and the two integer numerators have the same parity.
All twenty-three two-lap records satisfy these identities.

## Ordinary obstruction and surviving question

The [whole-target consumer](_index.md) needs a useful profile
at $c=1$. Repetition does not automatically pay the plus modulus.
Moreover
[[theory/g0_cycles/L13114_ordinary_firing_prefix_bound/_index|L13114]]
prevents a new ordinary carry period when $H_i\le e_i$ everywhere.
The charge is then in $[0,2^{e_i}-1]$, so
$$
u_{i+1}=\left\lceil3u_i/2^{e_i}\right\rceil.
$$
A nondecreasing integer lap map has no nontrivial periodic point.
A new-period ordinary constructor must leave that stable range.
Native forcing does not satisfy this unit-charge bound.

Define on positive dyadic rationals
$$
F_c(z)=3z+c\,2^{\nu_2(z)},\qquad R_{K,A,c}(z)=F_c^K(z)/2^A.
$$
Homogeneity gives $F_c(2^sz)=2^sF_c(z)$. Along a literal profile
$z_i=2^{H_i}Y_i$, one has $z_{i+1}=F_c(z_i)/2^{e_i}$.
Thus the lap map depends only on $K,A,c$, not internal word order.
All 97 native lap transitions are checked directly. A periodic
point with smaller integer odd part and the required mean clock
is precisely the desired target; writing this map does not
produce one.

The fold $F_1(8)>F_1(9)$ has a multiplier-five analogue. Yet the
cycle through 13 has no smaller equal-average one- or two-lap
return, by the complete scan below 13 through six steps. Its
base cycle $(1,3)$ has a different average. For multiplier three
at $A=2K$, the product identity allows only the ordinary base
cycle despite the same fold. At $A<2K$,
$R_{K,A,1}(2^t)=2^{t+2K-A}$ only increases dyadic height.

**[GAP24-R]** A joint sum/difference selector from one closed
ordinary source must force a useful profile, potentially above
the stable range. Native first tests pass; uniform ordinary
existence remains unproved.
