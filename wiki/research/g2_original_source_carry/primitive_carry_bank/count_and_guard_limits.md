---
name: research/g2_original_source_carry/primitive_carry_bank/count_and_guard_limits
title: "Count credit, exact guards and finite atlas limits"
desc: "Exact collisions and guarded finite searches distinguish formal count transport from ordinary original-source acquisition; the additional block graph closes only a global-minimum case."
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Count credit, exact guards and finite atlas limits

***

## Count domination is sufficient and has an original price

For actual original gains, a cofinal comparison $Q_s\ge cP_t$ under
divergent positive input gives source divergence by
[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|L4931]].
In synchronous time a lower bound on the odd-count defect supplies this
comparison. It is not proved necessary. Nor does one-sided cumulative credit
bound every local window: take native $n=240$ and paid source $m=15$.
Their first eight bits are 00001111 and 11110000. Since $T^4n=m$,
the source's cumulative count is always at least the input's, but the
clock-four windows are 11110 and 00001. A two-sided discrepancy bound
$|\mu|\le K$ would instead bound every window's deficit by $2K$.

Even that two-sided condition does not transfer formal H2:
[[theory/g2_divergence/L4934_bounded_count_full_depth_obstruction/_index|L4934]]
constructs infinite tapes with $0\le\mu\le11$ and growing gains, input
cofinal $D\le22$, and output $D(t)\to\infty$. No ordinary realization
is claimed. Bounded displacement of ordered zeros does give full-D transfer;
[actual even-cut alignment](even_alignment.md) is a more flexible repair.

A finite paid bank also supplies only a consumer: periodic bank members
have a finite union of trajectories. Any sequence of bank outputs tending
to infinity must eventually use divergent bank members. This does not
construct growing outputs or cofinal full-depth exits of one member.

## Residues lose the clock-dependent precision

For odd positions $p_j,p'_j$ counted from zero, the parity-cylinder identity
is

$$
n-m=\sum_{j\ge1}\frac{2^{p'_j}-2^{p_j}}{3^j}\quad\hbox{in }\mathbb Z_2.
$$

The signed residual after $J$ odd letters obeys
$E_J=3E_{J-1}+2^{p_J}-2^{p'_J}$. At equal-count clock $t$ it is
$E_J=2^t(T^tn-T^tm)$. Its residue modulo a fixed $2^k$ therefore becomes
uninformative once $t\ge k$.

The retained literal witness uses original $z=16777212$ and two paid
source coordinates 4092 and 8188, each following $(110)^4$. At clock 12
the input coordinate is 26873852, and the sources are 6557 and 13118.
Both residuals are zero modulo 4096, but their next bits differ.
Normalizing by $2^t$ does not cure fixed-precision closure: with input
coordinate 20001, differences 2 and 4098 agree modulo 4096 before an
even/even step, but become 1 and 2049 afterward. A viable finite state
must prove a reachable restriction or retain the lost higher digits.

## Exact ordinary guards and bounded atlas searches

For $H(z)=(Az+B)/D$, an ordinary integer pair exists only if
$\gcd(A,D)\mid B$. On input cylinder $z=r+Qk$ the stronger condition is
$\gcd(AQ,D)\mid Ar+B$. A rational affine solution alone supplies neither.
For example $H(z)=2z/3-32/69$ has no integer pair: $46z=32\pmod{69}$
is impossible modulo 23. The graph $13z/18-10/9$ needs
$z=14\pmod{18}$; exactly one of nine lifts of a fixed binary prefix
meets that guard.

An exhaustive one-state enumeration, allowing every output word of the
input's exact length and odd count, gives the following finite counts.
"Both guards" means a nonempty integer subcylinder for each input block;
it does not mean every actual input satisfies the guard.

| Input alphabet | Rational slopes in $(0,1)$ | Both ordinary guards nonempty |
| --- | --- | --- |
| 110, 101 | 0 | 0 |
| 1101110, 1110110 | 23 | 3 |
| 11110111000, 11110110100 | 1073 | 35 |

The three GE maps are $8z/9-4/9$, $13z/18-10/9$ and $17z/36-19/9$.
A finite rational lookahead experiment uses $k$ future input labels as
states, one common slope in $(0,1)$, state offsets, and exact input
length/count on every output edge. For $k=0,\ldots,4$, the 110/101
systems are infeasible. The 110/1110 systems are feasible; GE has models
through $k=3$. The tested GE $k=4$ search is unresolved on timeout.
All feasible models are checked by exact affine identities, and no
timeout is counted as infeasibility. These finite systems exclude no
unbounded-lookahead or changing-count construction.

A second exact test has two lookahead states, count and clock potentials
$(0,u)$ and $(0,v)$ with $u,v\in[-2,2]$. An edge has output length
$3+v_j-v_i$, count $2+u_j-u_i$, and slope $a3^{u_i}/2^{v_i}$.
The thirteen admissible potentials give infeasible systems both with and
without the extra fixed half-source constraint: 26 systems. This excludes
only that declared finite potential set, not arbitrary potentials.
The complete equations and deterministic enumerations are retained in the
[evidence](evidence/_index.md), including the solver's unknown outcome.

## One new global-minimum acquisition and its remaining continuation

[[theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion/_index|L4932]]
uses the fully guarded graph $(z-752)/32$ on the entire 2187/2048 input
language. Its positive original is cheaper by a factor less than $2^{-29}$,
diverges, and has full $D\le12$. This excludes a global $J_9$ minimum
there. Its output blocks 11101110001 and 11011101010 leave the input
alphabet, so unrestricted ordinary-realization exclusion is still open.

The simple repair of cycling through other same-count block alphabets
cannot give additional descent. For two labeled input blocks of common
length $L$, count $O$, deposits $c_0\ne c_1$, and output deposits
$c'_0,c'_1$, put $P=3^O$, $Q=2^L$. A one-state exact affine map obeys

$$
a=\frac{c'_1-c'_0}{c_1-c_0},\qquad
b=\frac{c'_0-ac_0}{Q-P}.
$$

Deposit differences telescope along a chain. A closed chain on the same
labeled pair has $a=1,b=0$, even with expanding intermediate slopes or
common-prefix rotations. The literal test takes L4932's slope $1/32$,
rotates its common first odd bit with slope $3/2$, and returns with slope
$64/3$; the composite is exactly the identity. Changing counts, changing
clocks, and genuine state dependence remain outside this obstruction.

## Half-source shadows and controls

The periodic input $(110101)^\infty$ has rational coordinate $-84/17$.
Its half-source has prefix 100001 followed by period 1010000, with cycle
$18/17,27/17,22/17,33/17,25/17,21/17,19/17$. The output odd density
is $2/7$ against input density $2/3$. Positive three-divisible lifts
of $(110101)^k1$ with long zero completions, for
$k=1,2,4,8,16,32,64$, have complete input $D=6$ and an exactly half-priced
original source. Their clock-$6k$ defects are
$-2,-4,-8,-18,-36,-72,-146$. They vary the original and already violate
the global forward minimum floor; no source-dependent or complete-minimum
bound is refuted.

Inserting a fixed positive number of odd letters between every pair of
even steps transfers the formal gain and depth bounds, but fails ordinary
acquisition even on input 1. Its proposed output origins for one, two,
and three added odd letters are $z=-4,-8/11,-16/49$. They are negative,
not members of a positive original bank.

The native signed cycles through 1,5,17 have gains $3/2,9/8,2187/2048$;
thus a claim that all native signed cycles have vanishing gain is false.
Native quinary cycles through 1,13,17 have gains $25/32,125/128,125/128$.
All are admitted. Positive ternary deposits, distinct integer states and
the exact graph residuals identify the extra arithmetic used by the
actual consumers. No rational tape or finite lift replaces a fixed original.

A wrapping circle condition such as
$[0,2/9]\cup[7/9,1)$ is not a single ordinary interval inside $[0,1]$.
Even the formal substitution $s=7/9,t=4/9,p=9,q=8$ fails
$qt-1\le(p-q)s$, giving $23/9\le7/9$. This supplies no empty-set
bridge for the block language and no Mahler-type equivalence.
