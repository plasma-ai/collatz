---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/periodic_defects
desc: Repeated complete-word defects pay source height, but changing blocks have an exact unpaid quadratic switch and separate floors admit a ramp.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/periodic_defects

***

This tests a repair of the [original-source payment gap](depth_payment.md).
A repeated word makes one nonzero integer pay several divisibility
levels. The same conclusion does not follow when its defect changes
at every block.

## One fixed defect really does pay

Write a nonempty complete word $v$ as
$T_v(x)=(px+A)/q$, where $p=3^a$, $q=2^K$, and set
$F_v(x)=(p-q)x+A$. Direct substitution gives

$$
qF_v(T_v(x))=pF_v(x).
$$

If $v$ repeats $r$ times along an integer orbit,
$2^{rK}\mid F_v(x)$. When $p>q$ and $x>0$ its defect is positive,
so $rK\le v_2(F_v(x))\le\log_2F_v(x)$.
This rederives
[[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_index|L8174's repeated-word charge]]
without an additional theorem.

At original clock $n$ the complete prefix gives

$$
2^{n+rK}\mid CM+H,\quad
C=(p-q)3^{S_n},\quad H=(p-q)T_n+A2^n.
$$

Both coefficients are positive. Hence
$M\ge\lceil(2^{n+rK}-H)/C\rceil$. Every prefix carry is retained;
the source and its height have not changed.

[[theory/g1_tower/coherent_carry/L12621_regular_word_exclusions/_index|L12621 applies this charge to two regular H1 words]].
For $w_*=\prod_j1^{\operatorname{bitlength}(j)}0$, a level $d$
repeats $1^d0$ exactly $2^{d-1}$ times, starting at
$n=(d-1)2^{d-1}$. It forces
$B>2^d-d\log_2 3$. For the shallow-burst word repeating
$1^d(10)^{\lceil3d/5\rceil}$ the same number of times at level $d$,
the charge forces
$B>2^d-d-2-(d+\lceil3d/5\rceil)\log_2 3$.
Both lower bounds diverge. Neither formal word has a positive
integer source, although the separate contact relaxation admits
the first. These are prescribed-word exclusions, not H1 exclusion.

## Changing defects must pay their switches

For a complete block $v_j$ from $x_j$ to $x_{j+1}$ let $R_j$ be
its accumulated depth and $K_j$ its length. If the defect is
nonzero, use absolute values and set
$P_j(x)=(R_j/K_j)v_2|F_{v_j}(x)|$. Then exactly

$$
R_j=P_j(x_j)-P_j(x_{j+1}),
$$

$$
\sum_{j<J}R_j=P_0(x_0)-P_{J-1}(x_J)
 +\sum_{1\le j<J}\bigl(P_j(x_j)-P_{j-1}(x_j)\bigr).
$$

The initial coefficient height, final term and all switches remain.
For a first unit-gap run of depth $d\le B$, the initial price is
$O(B^2)$. This observation supplies no payment for the later switches.

For the actual three-run word
$1^d0\,1^{d+1}0\,1^{d+2}0$, $d\ge3$, write
$F_d(z)=(3^d-2^{d+1})z+3^d-2^d$. At its first two heads $x,y$,

$$
v_2F_d(x)=2d+1,\quad v_2F_d(y)=d,\quad
v_2F_{d+1}(y)=2d+3.
$$

Thus the switch is $(d^2+5d+3)/2$, although the preceding
block has only $d+1$ clocks and $0<F_{d+1}(y)/F_d(y)<5$.
For $d=3$, the canonical finite source $19559$ gives $y=33007$,
valuations $(7,3,9)$, ratio $7488/1681$, and switch $27/2$.

[[theory/g1_tower/coherent_carry/L12617_late_pd_completion/_index|L12617 makes these finite patterns genuine full-future pd patterns after the original height]].
[[theory/g1_tower/coherent_carry/L12619_local_switch_obstruction/_index|L12619 proves the resulting local-payment obstruction]],
including the failure of a primitive determinant correction.
The original height varies with $d$; this is no counterexample
to a cumulative allowance $G(B)$.

There is a useful exact simplification for every actual block
from $x$ to $y$:

$$
F_v(x)=q(y-x),\qquad F_v(y)=p(y-x).
$$

On a divergent integer orbit $y\ne x$. Put
$H_j=(R_j/K_j)v_2|x_{j+1}-x_j|$. The switch above is then
$R_j+H_j-H_{j-1}$. Its cumulative bound is the depth sum with an
endpoint term. Calling the evaluated defect a quotient does not
provide a new inequality. When two head depths differ, the
valuation of their difference is their minimum; equal depths
retain the further unit-difference valuation.

## A formal H1 word without sufficient repetition

Consider the ramp $\mathcal R=\prod_{j\ge1}1^j0$. Every head is
pd: a future head gains three in score per depth increment but
pays at least four in clock penalty. Within a late run either
the remaining run or the next head gives an envelope of order $j$.
The envelope is finite and tends to infinity. After $J$ blocks,

$$
N_J=\frac{J(J+3)}2,\qquad
D(N_J)=\frac{J(J+1)(J+2)}6.
$$

The distances between successive zeros strictly increase. A
repeated factor $v^r$ containing a zero must therefore have one
zero in $v$ and $r=2$: otherwise an internal zero gap repeats,
or three zeros have equal successive gaps. Such a square has
$K=j+1$ and starts no earlier than $(j^2-j-2)/2$. Hence
$rK-n\le(-j^2+5j+6)/2\le6$. A zero-free power has
$rK-n\le1$. The initial square $(101)^2$ attains 6.
Even the optimistic repeated-span surplus, before coefficient
prices, is bounded. H1 alone does not force the requisite repeated
coverage.

## Arbitrary block memory still permits separate real floors

At ramp head $j$ take any $m\ge1$ consecutive complete runs. Its
periodic 2-adic source $-A/(p-q)$ agrees with the ramp source
for $K+j$ parity letters and differs at the next one. Indeed,
after the common block, the periodic word has only $j$ leading
ones while the ramp has $j+m$. Parity coding preserves this
first-difference precision because each common branch divides
differences by two and multiplies by an odd number. Thus

$$
v_2 F_{v_{j,m}}(x_j)=K+j
$$

on a sufficiently long actual finite realizer or on the 2-adic
word, not on an arbitrary real evaluation.

Follow the prescribed branches instead from the single real
coordinate $M=255$. Its head values begin
$255,383/2,3457/16,93643/256$ and satisfy $X_j\ge16\cdot2^j$.
For $j\ge2$ every block multiplier is at least $9/8$; therefore

$$
F_{v_{j,m}}(X_j)\ge(p/9)X_j>2^{K+j}
$$

for every $m$. For $j=1,m\ge3$ the same multiplier bound holds.
The two remaining absolute defects are $254>2^3$ and
$1246>2^6$. Thus all individual consecutive-block height floors
pass, with unbounded memory and one real-coordinate parameter.
This parameter has the wrong actual parity itinerary.

The [odd-quotient repair](quotient_payment.md) retains ternary
denominators and primitive contents. Its stronger all-memory
floors also admit a fixed real shadow, as
[[theory/g1_tower/coherent_carry/L12620_primitive_floor_relaxation/_index|L12620]] records.
What remains open is a bound coupling the evaluated divisibilities
at the same actual integer source.

## Controls and evidence

For $3x-1$, the cycle $5,7,10$ has defect $x-5=0$ at its source.
For $5x+1$, the cycle $1,3,8,4,2$ has defect $-7x+7=0$.
The positive expanding nonzero-defect argument excludes neither.
The rational tail from $1/11$ has word 110000 and zero defect
$-55x+5$; general nonzero rational defects need a paid denominator.
The [source-seven form](_index.md#controls) retains its zero.

The [exact evidence](evidence/_index.md) reconstructs full prefix
pullbacks for the two regular words, changing-period cells, and
all-memory floor fixtures. The proofs give the infinite
statements. No general prohibition of source-aware potentials
or solution of the original bill follows.
