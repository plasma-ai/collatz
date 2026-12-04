---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/transfer
desc: Paid boundaries and grouped repetitions fail to preserve the pointwise toll floor, leaving a fixed-source transfer gap.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/transfer

***

## Exact closure does not preserve a pointwise subclass

For a signed generalized cycle put $N=\sum K_i$, $D=\sum D_i$,
$a_i=\sum_{j<i}K_j$, $b_i=\sum_{j>i}D_j$ and
$$
\Delta=2^N-q^D,\qquad S=\sum_i2^{a_i}q^{b_i}C_i.
$$
The closure equation is $\Delta m_0=sS$. A positive natural-unit integer
cycle exists exactly when $s\Delta>0$ and $|\Delta|\mid S$, as proved
in [[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_proof|the closure minimizer]].
For completeness, all prefix divisibilities also follow directly from
$$
P_j=q^Dm_0+s\sum_{i\le j}2^{a_i}q^{b_i}C_i
   =2^Nm_0-s\sum_{i>j}2^{a_i}q^{b_i}C_i.
$$
The first expression has exact $q$-valuation $b_j$; the second has exact
binary valuation $a_{j+1}$ before the final edge. At the final edge use
the unit property of $m_0=S/|\Delta|$. The first expression proves
positivity for $s=1$, the second for $s=-1$. Hence division by
$2^{a_{j+1}}q^{b_j}$ recovers a positive unit bank. The endpoint terms
force $S$ and $\Delta$ to be units, so bank parity is not an independent
probability factor once full integer closure holds.

This algebra puts no upper bound on individual tolls. The proposed
floor preservation in
[[theory/g1_tower/L8492_pointwise_boundary_preservation/_index|L8492]]
is refuted by a one-edge floor-admissible prefix whose canonical closer
violates the floor. In the retained 256-edge source-one path with growth constant
20, total clocks are $N=10769$, $D=10715$ and the last bank has 6214
binary digits. Its canonical closing exponent is 6218. Exactly six
closers pass the floor and 250 fail. This is a finite compatibility test,
not an infinite-path construction.

## Why repetition and grouping do not transfer the cycle result

The retained five- and seven-edge cycles meet the pointwise floor at
every edge. The seventeen-edge and paid three-edge cycles each fail one
floor; the 34-, 41- and 61-edge records fail 8, 10 and 20 respectively.
A positive mean loss is not a pointwise bound. Repetition of any one
fixed cycle leaves its clocks bounded.

Grouping $r$ complete turns of a fixed cycle, with base bank $M$ and
totals $(D,N)$, gives the uniquely forced toll
$$
C_r=sM(2^{rN}-q^{rD}).
$$
For $s=1$ the closure sign requires $q^D<2^N$, so
$$
\frac{C_r}{2^{rN}}=M\left[1-\left(\frac{q^D}{2^N}\right)^r\right]
\longrightarrow M>0.
$$
The pointwise floor would bound this ratio by $2^{-.049rN}\to0$.
For $s=-1$, $q^D>2^N$ and the toll ratio grows instead. Thus both
signs eventually violate the floor under whole-turn grouping. Natural
five has the same positive-sign calculation with units modulo ten.
Exact tests at $r=1,2,4,8$ on the seven native witnesses find only the
five-edge $r=1$ grouping admissible. This conclusion charges the full
composed toll, not one old edge toll.

## A qualified consequence of hypothetical high-depth cycles

Fix $h$. Suppose native unit-toll cycles at depths $d_j\to\infty$
were available with every $K_i\ge h$. Let their periods, binary totals
and base banks be $t_j,N_j,M_j$. Enter from one with
$$
k_h=\min\{k:2^k>3^h\},\qquad C_*=2^{k_h}M_j-3^h,
$$
then repeat the cycle $r_j$ times. The unrestricted path quantity is
$$
R_j=.99(k_h+r_jN_j)-\log_2C_*-.01\log_2M_j.
$$
Choose $r_j$ so the fixed entry and endpoint costs divided by $r_jN_j$
tend to zero. Then $R_j/(k_h+r_jN_j)\to.99$, while
$(1+r_jt_j)/(k_h+r_jN_j)\to0$, because $N_j/t_j>d_j\log_2 3$.
This conclusion concerns separate finite unrestricted paths. The entry
need not meet the pointwise floor, different cycles need not connect,
and repeating one cycle does not make its clocks tend to infinity.
It therefore does not turn these cycles into an L3797 counterexample.

## A coupled-class sanity condition

If a raw complete-stretch class in the coordinate $y=x+1$ has affine
map $(3^o y+A)/2^G$, with $G\ge1$, $A\ge3^o$ and
$A\ge2^{G-1}$, then its raw toll is $A$ itself. Under those premises,
$A=1$ forces $o=0,G=1$. If constant depth $d$ further forces
$D=d,K=d+1$, a unit-toll cycle with $d\ge2$ is impossible, because
$d+1<d\log_2 3$, contrary to L8489. The strict inequality follows
from $3^2>2^3$ and then increases with $d$.

This is a conditional sanity check on that specified coupling, not a
reconstruction of the actual-word consumer. In particular replacing the
raw toll by $A+2^G-3^o$ would mix coordinate conventions. Normalization
can change the coupling. L3797 does not impose this coupled-class
restriction, so the check proves no exclusion for its full path class.

The exact remaining transfer input is a floor-preserving construction
with fully charged access and return, clocks tending to infinity, and
the original single-source envelope. Free choice of a source for each
prefix does not supply it.
