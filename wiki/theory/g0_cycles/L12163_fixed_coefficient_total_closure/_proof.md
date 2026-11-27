---
name: theory/g0_cycles/L12163_fixed_coefficient_total_closure/_proof
desc: "A complete paired-shadow carry reduction classifies total closure with a fixed coefficient and identifies its physical odd-seam obstruction."
tags: []
sources: []
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:05:00Z
---

# theory/g0_cycles/L12163_fixed_coefficient_total_closure/_proof

***

Set $g=1004872583$ and $M_0=3^{21}$, and use the word numerator
defined in [the shadow lemma](shadows.md). Throughout, the hypothesis is
closure at **every state and every nonnegative label**, with one fixed
$\gamma\in\mathbb Z[1/3]$. No source existence is assumed.

## Bounded corrections and the two anchors

If $\gamma=0$, every admitted word follows the actual odd orbit of its
correction. Exact excess 15 for arbitrarily long prefixes forces a hit
on -1 with excess 15: a bounded-excess infinite tail must use only ones,
and its 2-adic valuation forces -1. A sufficiently long edge then has
successor -1 in S. But -1 has only exponent-one steps, so it cannot
admit a label-zero word of length 21 and clock 36. Thus gamma is nonzero.
Its 2-adic valuation is nonnegative. Valuation zero
fails at label zero: odd corrections make the right side of the target
identity even, but every positive word numerator is odd. Thus $v\ge1$.

The shadow lemma makes every correction a first preimage of -1 with
excess at most 14 when $v\le36$, or exactly 15 when $v\ge37$.
The corrections therefore lie in
$\mathbb Z[1/3]$. A correction with E extra halvings has the exact form

$$
\delta=-1-\sum_{j=0}^{E-1}2^j(2/3)^{i_j},\qquad
1\le i_0\le\cdots\le i_{E-1}.                         \tag{1}
$$

This follows by unwinding the recurrence: an extra halving at step i
contributes its next binary weight times $(2/3)^i$. Repeated indices
allow several extra halvings at one step. In particular

$$
1\le-\delta\le C_E=(2^{E+1}+1)/3.                      \tag{2}
$$

Put $Y=251\delta+16\gamma$. A label four gives

$$
2^{40}Y'=3^{25}Y+251\rho(w).                            \tag{3}
$$

All these Y are bounded by (2). Iteration of fours clears their powers
of three in the denominator, at 25 powers per step; their membership in
$\mathbb Z[1/3]$ excludes any remaining denominator two. The resulting
bounded integer sequence eventually repeats. Its periodic part is positive,
since every cyclic composition of (3) has positive forcing and multiplier
less than one. Its odd boundaries lie in $[844,18418738]$, by the minimum
and maximum positive $(25,40)$ numerators divided by g. The complete
constant-four graph, derived in
[[research/g0_cycles/full_u_weighted_selection/resonant_selection|the resonant-selection account]],
has 211207 edges and only the cycle $27781\leftrightarrow29287$.
The default evidence replays that graph. Hence S contains the two anchors

$$
\delta_A=(27781-16\gamma)/251,\qquad
\delta_B=\delta_A+6.                                    \tag{4}
$$

They are negative, so (4) also proves $\gamma>0$. This argument did
not assume S finite.

## Bounds with no denominator cutoff

Let E be the largest first-hit excess among states; it exists because
the excesses are integers bounded by 15. In the range $1\le v\le36$,
the suffix at an excess-E state has length $n=22+E-v\ge1$ and first
exponent at least two. Its minimum numerator is
$5\cdot3^{n-1}-2^{n+1}$. Since its successor correction is negative,
the shadow identity implies

$$
\gamma>\frac{2^{v-1}(2\cdot3^{n-1}-2^{n+1})}{g}.       \tag{5}
$$

If p is a forced prefix of either anchor, of length o, clock c and
excess e, then the rest has excess at most $E-e$. Thus

$$
-\delta\le\frac{2^c C_{E-e}+\rho(p)}{3^o},\qquad
\gamma\le\frac{Y+251(2^c C_{E-e}+\rho(p))/3^o}{16}.    \tag{6}
$$

Read p from the orbit of $Y/251$ only while its clock is strictly
less than $v+4$. The difference $-16\gamma/251$ has valuation $v+4$,
so every exponent in that prefix is forced. The strict inequality
retains the possible changed valuation at its endpoint.

For $v=1,2$, (2), (5) give $E\le5$; for $v=3,4$ they give $E\le6$.
But $v_2(28032)=7$ in $\delta_A+1=(28032-16\gamma)/251$ forces
at least $r=4,5,7,6$ initial ones respectively. Since
$\delta_A+6\le-1$, after those ones the magnitude is at least
$1+6(3/2)^r>C_E$. These four valuations are impossible.

For the remaining low valuations, exact comparisons of (5) and (6)
give the following sufficient caps. Prefix entries are extra halvings,
that is, exponent minus one.

| v | E cap | Forced prefix at A |
| --- | ---: | --- |
| 5 through 14 | 9 | (0,0,0,0,0,0,1) |
| 15,16 | 10 | (0,0,0,0,0,0,1,4,2,0) |
| 17 through 19 | 11 | (0,0,0,0,0,0,1,4,2,0,2) |
| 20,21 | 12 | (0,0,0,0,0,0,1,4,2,0,2,2) |

The evidence checks each integer E and v in these finite ranges using
exact fractions, including positivity of the suffix length and its clock
budget. No bound on any $i_j$ in (1) is imposed.

## The complete carry graph

For the pair in (4), let a and b count extra halvings already used in
the two series (1). Their difference is six. Processing the next
position with $k_A,k_B$ extra halvings gives

$$
R'=3R/2-\bigl((2^{a+k_A}-2^a)-(2^{b+k_B}-2^b)\bigr),
\qquad(a,b,R)_{\rm initial}=(0,0,6).                    \tag{7}
$$

The residual R is dyadic by (7) and belongs to $\mathbb Z[1/3]$
by the remaining finite series. Hence it is an integer, and only even
R can precede another step. The unused excess gives

$$
-2(2^E-2^b)/3\le R\le2(2^E-2^a)/3.                    \tag{8}
$$

Counts a,b never decrease. If both stay fixed while R is nonzero,
$|R|$ strictly increases, so this finite graph is acyclic except for
the empty delay at zero carry. Count all paths to the first zero after
the forced prefix; handle nonempty zero-carry continuations separately.
Omitting the empty zero delay loses no possible nonempty continuation.

| Cap and forced prefix | States | Accepting first-zero paths |
| --- | ---: | ---: |
| 9, seven positions above | 335 | 0 |
| 10, ten positions | 721 | 0 |
| 11, eleven positions | 1547 | 0 |
| 12, twelve positions | 4716 | 1 |
| 14, nonempty continuation from (12,10,0) | 943 | 0 |

The unique path gives

$$
\gamma_0=\frac{53\cdot2^{26}}{3^{13}},\qquad
\delta_A=-\frac{50264659}{3^{13}},\quad
\delta_B=-\frac{40698721}{3^{13}}.                       \tag{9}
$$

Its slope valuation is 26, so it supplies no candidate at v=20 or 21.
For $22\le v\le36$, both anchors have the forced 13-step prefixes
displayed below. Their extra-halving counts are 12 and 10, and the
residual is zero. The last row excludes any further balanced nonempty
tail, including arbitrarily delayed tails. Thus (9) is the only case
in this whole valuation range.

For $v\ge37$, every correction must have excess 15. The first
anchor's first 25 exponents are forced, of clock 40, using all 15 extras.
It must reach -1 without any further extra halving. This forces

$$
\delta_A=-1318998023065/3^{22},\qquad
\gamma=547\cdot2^{37}/3^{22}.
$$

The companion $\delta_A+6$ reaches -7 after 25 steps of clock 40.
It therefore cannot reach -1 with the same excess budget. This treats
the overflow case directly, without a negative-length suffix formula.

The carry driver recomputes all paths and also compares fifteen small
domains against independent inverse-word enumeration. These are alternate
author calculations, not independent verification.

## The surviving component and its seam

The exact prefixes and suffixes are

$$
\begin{aligned}
p_A&=(1,1,1,1,1,1,2,5,3,1,3,3,2),& c_A&=25,\\
p_B&=(4,2,1,3,1,1,1,1,1,1,3,2,2),& c_B&=23,\\
r_A&=(3,1,1,1,2,1,1,1),& b_A&=11,\\
r_B&=(1,1,3,2,1,1,1,3),& b_B&=13.
\end{aligned}
$$

For every $l\ge0$, the word $p_A\mathbin{.}1^l\mathbin{.}r_A$
sends A to B, and $p_B\mathbin{.}1^l\mathbin{.}r_B$ sends B to A.
The identities

$$
\delta_i=-\frac{2^{c_i}+\rho(p_i)}{3^{13}},\qquad
2^{c_i}(\rho(r_i)-3^8)=\gamma_0g+2^{36}\delta_{1-i}
$$

pay respectively the $3^l$ and $2^l$ coefficients, proving every
label at once. After the prefixes, the targets are $106N-1$ and
$424N-1$. They are the two physical source boundary values; the p's
are the last thirteen physical exponents and the r's the first eight
of the opposite track. Thus this is the physical source recut thirteen
odd steps earlier. The forcing-251 control checks the literal 50-word
rotation by 37 positions, with target values $27781/251,29287/251$.

If a state has denominator depth s, the target identity gives successor
depth at most $\max(s-(21+l),13)$. Any periodic state path therefore
has depth at most 13. The subset of S of those depths is closed and
finite, with at most

$$
\frac{(C_{14}-1)3^{13}}2+1=8706597904
$$

odd numerators. Every periodic path is in this subset. A four-run of
at least that many labels sends each of its states into the unique
four-cycle. Choose arbitrarily large $J\equiv1\pmod {2g}$ with
$J-1\ge8706597904$ and $J\ge2R$, where $R=1398020$, and use the order

$$
4^{J-1}\mathbin{.}(4+R).
$$

Its resonance is $L_f-4J=R$. Its conductor is positive: use
$2^{40}>3^{25}$ and $2^{81}>3^{51}$ at $J\ge2R$.
Every possible periodic state would be in the anchors before the last
label. The odd number of swaps has no fixed state. The evidence also
checks the four simple conductor factors modulo their squares. No
ordinary source for these orders is asserted.

## Scope checks

Bounded excess alone does not bound denominator depth. Put
$d_A=-3949097/59049$, $d_B=d_A+6$ and
$\gamma_b=164478976/59049$. For every $k\ge14$, the pair

$$
\delta_i(k)=d_i-8192(2/3)^k,\qquad
\gamma(k)=\gamma_b+128512(2/3)^k
$$

has excess 14, first hit at k, reduced denominator $3^k$, and slope
valuation 14. The explicit finite prefixes of $d_A,d_B$ have excess
13; appending one extra halving at position k proves the formula from
(1). These pairs fail (5), uniformly already at k=14. They calibrate
why the carry argument is needed in place of a denominator cutoff.

The theorem keeps gamma fixed even though S may be infinite. It does
not cover a coefficient chosen for a particular source, a moving scalar
carry, or a graph containing only transitions needed by the actual order.
[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|The signed returning macros give a positive partial-graph control outside that hypothesis]].
Any ordinary target sharing a physical phase with a primitive source
follows the same deterministic orbit, so recutting that component cannot
close in half its primitive period. A disjoint target is not ruled out.
The power-three admission argument is multiplier-specific: $1/3$ is a
rational fixed point of $(5x+1)/8$. No control with missing ordinary S
refutes the complete ordinary implication.
