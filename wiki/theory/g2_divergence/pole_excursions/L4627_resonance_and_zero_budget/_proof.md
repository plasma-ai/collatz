---
name: theory/g2_divergence/pole_excursions/L4627_resonance_and_zero_budget/_proof
title: "Dyadic resonance and the zero budget of pole returns \u2014 argument"
desc: "Dyadic resonance and the zero budget of pole returns."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Dyadic resonance and the zero budget of pole returns — argument

Put $a_J=(17/32)3^J$. At $P_J$, $y+1=a_J(x+1)$.
Since $v_2(a_J)=-5$, positive ordinary integrality forces $d(x)\ge5$.
If $y$ is even, $d(x)=5$. Its odd input step and even output step give
new slope $a_J/3$ and pole

$$
\zeta_J=-1-\frac{48}{17\,3^J}.
$$

More generally $a=u3^J/2^k$, $v_2(u)=0$, gives pole
$-1-2^{k-1}3^{1-J}/u$. Its first $k$ literal bits are $1^{k-1}0$;
at offset $k$ its depth is $v_2(u-3^{k-J})-1$. Thus in the stated
class the first five bits are $11110$ and the next depth is
$r(J)=v_2(17\,3^J-243)-1$.

## Binary resonance

Modulo eight, $17\,3^J=243$ holds exactly for odd $J$.
For $h\ge3$, three has order $2^{h-2}$ modulo $2^h$, and
$v_2(3^{2^{h-2}}-1)=h$. Squaring proves the valuation step inductively.
Consequently, adding $2^{h-2}$ to a solution exponent preserves the
congruence modulo $2^h$ and toggles its next bit. Starting at the odd
class modulo two gives exactly one exponent class modulo $2^{R-1}$
with $r(J)\ge R$ for every $R\ge2$. No integer exponent solves the
rational equality $17\,3^J=243$, by its valuation at seventeen.

Least nonnegative representatives for required depths $5,7,10,14,18$
are respectively $1,17,81,593,8785$. The owned checker lifts through
required depth twenty. If the actual input has $D\le W$ after departure
and $r(J)>(W+10)/3$, the exact shadow calculation gives
$d(y)\le\lfloor(W+10)/3\rfloor$: its common prefix has length at most
$5+\lfloor(W+10)/3\rfloor$, and $v_2(a_J/3)=-5$.
This controls that present depth, not its complete future.

## A return needs many output zeros

For equal-length input/output words $W,Z$ returning $P_J$ to $P_{J'}$,
write $A=O(W)$ and $B=O(Z)$. Coefficient comparison gives

$$
J'=J+B-A,\qquad E(Z)=a_{J'}E(W),\qquad
\frac{E(Z)}{3^B}=a_J\frac{E(W)}{3^A}.
$$

Here
$E(V)/3^{O(V)}=\sum_{i:V_i=0}2^i/3^{O_V(i)}$.
Remove any initial common-one segment. The first output bit is now zero;
the input has exactly five initial ones. The return must include the
input's first zero, since otherwise $E(W)=0<E(Z)$. Its contribution is
$32/243$. If $Z$ has $N$ zeros, its zero indexed by $j=0,\ldots,N-1$
contributes $2^j(2/3)^b\le2^j$, where $b$ is the count of earlier ones.
Therefore

$$
2^N-1\ge a_J\frac{32}{243}=17\,3^{J-5}.
$$

This is independent of the word length. Starting exponents $9,16,17$
require at least $11,22,24$ output zeros, respectively. It excludes few-zero
returns, without excluding other full-depth exits.

## A paid ordinary resonance

The mathematical input `evidence/assets/words.json` under the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|evidence owner]]
contains words $E,F$ with lengths $258$ and weights $137,218$.
They are independently rebuilt by forty output zeros and then an odd
coast to the first pole $-1$: $F=0^{40}1^{218}$. The exact pole recursion

$$
a'=3^{f-e}a,\qquad
c'=T_e(c)-\mathbf1_{f=0}\frac{3^e}{2a}
$$

checks every input bit and the endpoint $(J,c)=(81,-1)$, starting from
$(0,-1)$. The constant and linear affine identities are checked separately.
Seventy initial common ones are the least padding that keeps all input
prefix multipliers at least one through this entrance.

For the complete input word
$W=1^{70}E\,111110\,1^7 0$, write its length, weight and carry as
$L,A,C$. Let $b$ be the least residue of $-C3^{-A}$ modulo $2^L$, and set
$n=b+2^L$, $m=(17n-15)/32$. This fixes one pair, with $0<m<n$.
The checker follows both literal orbits to one, in $1966$ and $2653$
steps. With the complete terminal $1,2$ cycle included in the envelopes,

$$
K_m(328)=\frac{17}{32}K_n(328),\qquad
D_x(329)=12,\quad d_y(329)=7,\quad D_y(329)=21.
$$

The pole at time $329$ is $\zeta_{81}$, whose first sixteen bits are
$11110\,1^{10}0$. The seven-one actual run attains the local estimate.
Original payment includes the entire padding and bridge.

## Why a single agreement window is insufficient

At a pole $P_J$ with at least five input ones,

$$
y-T^5(x)=\frac{(17\,3^J-243)(x+1)}{32}.
$$

Its valuation is $L=v_2(17\,3^J-243)+d(x)-5$. For $J\ge3$ the
nonzero integer difference is positive and less than $y+1$, so
$2^L<y+1$. Thus this window is shorter than $\log_2(y+1)$.
It cannot supply the larger generic complete-depth recognition window of
[[theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport/_index|L4602]].
This does not preclude using additional future structure.

## Controls and scope

The zero budget is an affine fixed-point identity, with cousin versions.
The specific $E,F$ source-contraction identity fails unchanged for $3x-1$
by a nonzero constant residual. For $5x+1$ its linear residual is already
nonzero: the relative odd count gives $5^{81}$ rather than $3^{81}$.
The checker verifies both coefficients exactly. Sign conjugation changes
the positive source domain. Neither modular exponent lifting nor this one
positive finite pair acquires a resonance on a prescribed divergent source.
