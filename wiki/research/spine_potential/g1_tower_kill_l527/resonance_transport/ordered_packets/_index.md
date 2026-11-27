---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets
desc: "The whole H1 sketch through ordered actual packets, its exact linear-loss gap, and tested logarithmic, entropy and complexity repairs."
tags: []
sources: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:23:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/evidence/_index|evidence/]]: Exact finite checks of ordered identities, actual reset compatibility, logarithmic coordinates, carry products and signed cyclic controls.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/pade_first_test|pade_first_test]]: An exact finite Padé-kernel test on a ramp, one defect and persistent perturbations, with all denominator and height costs retained.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/real_carry|real_carry]]: A distinct-prefix reciprocal proof, positive real staircase convergence, and the resulting bounded height correction on actual selected chains.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/transport|transport]]: Exact ordered-packet transport with its bank charge, endpoint height, nondegeneracy and signed cyclic controls retained.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]:
exclude a divergent positive shortcut orbit whose checkpoint depths
tend to infinity along present-dominated times (H1). The argument
below is open at one pointwise arithmetic estimate. All new deductions
are author-recorded; no whole-target proof or weaker-keystone warrant
is claimed.

## The complete conditional argument

At an odd anchor write x_i+1=2^d_i M_i with M_i positive and odd.
Between selected pd anchors let o_i count the additional odd steps
after the initial run, G_i be the full stretch length from that run's
exit to the next selected anchor, and A_i be the full
positive odd toll. Put D_i=d_i+o_i and K_i=G_i+d_(i+1). The exact
stretch identity and its composition are

```
2^K_i M_(i+1)=3^D_i M_i+A_i,
2^K M_r=3^D M_0+sum_(i<r) A_i 2^u_i 3^v_i,
D=sum D_i, K=sum K_i,
u_i=sum_(j<i) K_j,   v_i=sum_(j>i) D_j.                (1)
```

The dyadic clocks increase and the ternary exponents do not increase.
Every proper initial sum in (1) has exactly the next correction's
dyadic valuation. Positivity gives nondegeneracy. Shallow bursts stay
inside o_i,G_i,A_i; no gap-one assumption has been made.

The dependency roles are precise. The fixed-dimensional specialization
of Evertse's published Theorem 2 in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]
bounds, for each fixed r and epsilon>0,

```
Q=K-log2 M_0-sum log2 A_i-epsilon*log2 H <= c(r,epsilon),
H=max(3^D M_0, A_i 2^u_i 3^v_i).                      (2)
```

All outside factors and the dimension-dependent constant are retained.
The source theorem is an external premise, not proved here. L1452's
elementary toll and height deductions and the selected-mass estimate
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]] give,
on a sufficiently late H1 selection,

```
F>2N/5,  N=K,  N/r -> infinity,
Q > delta*N-(1+epsilon)log2 M_0-epsilon*alpha*d_0,
alpha=log2 3,   delta=1-(3/5+epsilon)*alpha.            (3)
```

For example epsilon=1/100 makes delta>0. Thus Q-rho*r tends to
infinity for every finite rho at this one original integer state.

The [real-carry calculation](real_carry.md), with its distinct-state
reciprocal proof included, supplies

```
log2 H=alpha*D+log2 M_0+theta,
0<=theta<=C_0,  C_0=1+K_0/(3 ln 2),
K_0=8/(1-2^(-1/40)).                                  (4)
```

Consequently the following statement would close the argument.

**Open actual-chain loss bound.** For some fixed
0<epsilon<2/5-log_3(3/2), every divergent positive integer orbit,
at each fixed initial selected pd anchor, has finite constants C,B
such that every sufficiently late selected prefix satisfies

```
K-(1+epsilon)log2 M_0-sum log2 A_i-epsilon*alpha*D
    <= C*r+B.                                         (5)
```

The constants may depend on that initial state. Equations (3)-(4)
prove that (5) excludes H1. Equation (5) is unproved here; neither
Evertse's finite-dimensional theorem nor a bound on its number of
solutions supplies it. Restricted to hypothetical H1 orbits, the full
supplier is equivalent to L527 by this implication and vacuity.
The statement over all divergent orbits is not asserted to be strictly
weaker, and no referee has classified it as a keystone.

## Why order alone does not settle the loss

[[theory/g1_tower/L3534_unrestricted_width_growth/_index|L3534]]
constructs packets of height-priced quality at least
(1-epsilon)w log2 w minus a linear cost at every fixed bank,
with a ternary envelope at most 2w. It rules out linear loss on the
unrestricted class, including its positive subclass. It does not rule
out fixed-width finiteness or an H1 supplier of strong fixed-width
packets.

A universal ordered bound is still stronger than (5). Let n=3^E,
L=floor(log2 n), and s_2(n) be the binary digit sum. Then

```
3^E-sum_(j<L, bit_j(n)=1) 2^j=2^L.                   (6)
```

This is an ordered nondegenerate packet at bank one, with correction
ternary exponents zero, width s_2(3^E)-1 and height 3^E. The bank
exceeds the absolute sum of the negative coordinates. Its successive
partial valuations are the next binary clocks. A bound Q<=C*w+B
on all such ordered packets would imply

```
C*(s_2(3^E)-1)+B >= (1-epsilon)*alpha*E-1.             (7)
```

Adding instead the nonzero binary digits of 2^(L+1)-3^E gives a
positive packet of width L+2-s_2(3^E) and the same height. Thus the
positive ordered version would also force linearly many binary zeros.
These implications are proved; the required digit bounds are neither
proved nor refuted here. They are not consequences of a finite search.

## The compatible logarithmic face

The [transport calculation](transport.md) retains the bank charge and
shows that composition creates no extra saving. In the gap-one case,
actual compatibility additionally requires

```
D_i=d_i, K_i=d_(i+1)+1,   u_i+v_i=D-d_0+i.            (8)
```

A generic chain of affine bank identities need not satisfy (8):
3*1+1=4*1 followed by 27*1+1=4*7 gives 81+27+4=16*7, but its
second input depth three disagrees with the first output depth one.
For full selected stretches the change of u_i+v_i is instead
G_i-o_(i+1), so (8) cannot silently discard shallow bursts.

Write M=(-1)^eta(-3)^s with eta in {0,1}, s in Z_2. The element -3
generates 1+4Z_2 and
v2((-3)^t-1)=2+v2(t) for t!=0. The formula follows first for integer
t by repeated squaring, and then by continuity. Therefore

```
v2(3^d M+1)=1                       if d+eta is even,
v2(3^d M+1)=2+v2(d+s)               if d+eta is odd.   (9)
```

The zero exception in the second branch would require M=-3^(-d),
outside positive integers. A genuine gap-one reset consequently has
d_next=1+v2(d+s(M)) and the exact affine update for M_next. Equation
(9) is a coordinate formula, not an independence or averaging theorem.
The missing input on this face is a pointwise bound on the accumulated
resonance sizes along the compatible sequence, with the original bank
and all depth costs retained.

No local bound uniform in bank height is available: for fixed d>=2,
take N a positive multiple of 2*3^(d-1) and
M=(2^N-1)/3^d. This is a positive odd integer. Its actual gap is one,
its next depth is N-1 and its next bank is one. The increasing initial
bank cost prevents this changing-bank family from refuting (5).

## Entropy and complexity repairs

Counting exponent compositions and clocks suggests entropy of size
r log(E/r)+r log(V/r), absorbable by epsilon height charges plus
O_epsilon(r). The failed step is assigning probability 2^-V to
a specified bank's congruence. A nested family containing just one
residue can contain the same ordinary integer at every precision.
The cycle through one is a concrete arithmetic control for this
count-to-pointwise failure; it is not an H1 orbit or a refutation of
(5). A pointwise arithmetic estimate remains necessary.

The parity-complexity repair also fails at a specified implication.
The elementary collision argument used in
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas's
Theorem 5]] is reproduced here: equal length-n parity blocks at a<b
force 2^n to divide x_b-x_a. Distinct actual integer states and
x_j<(3/2)^j(x_0+1) exclude such a collision among the first
approximately n/log2(3/2) blocks. This gives a linear complexity floor.

But the formal word W=1^2 0 1^3 0 1^4 0 ... has positional H1 and
quadratic block complexity. Write B_t=3a_t-2t, with a_t the remaining
odd-run depth; pd means B_t=max_(s>=t) B_s. At a depth-d anchor the next anchor's
score is smaller by 2d-1; within the odd run it decreases by five per
step. The pd portion ends at 5s>2d-1, so its depths tend to infinity;
no even exit is pd. Factors with two zeros, h ones between them and
a leading ones exist whenever

```
max(0,n-2h-3)<=a<=min(h-1,n-h-2).                     (10)
```

Choosing h in an interval strictly inside [n/3,n/2] gives a positive
constant times n^2 distinct factors. Hence positional H1 alone does
not force a complexity contradiction. No infinite positive integer
realization of W is claimed.

## Tested scope and post-mortem

The [exact evidence](evidence/_index.md) checks (6), (8)-(10), the
transport counterexample, genuine finite reset chains, signed cyclic
controls, and finite carry products. Its actual starting grid contains
4096 states and 4027 gap-one resets, with maximum block length ten
and no reached search cap. Twenty additional fixtures prescribe
constant, ramp, slowly increasing and alternating depths through
width 64. Each fixture has a positive odd initial bank and every reset
is certified, but longer fixtures change that bank. None establishes
or refutes (5).

The tested logarithmic, entropy and complexity repairs supply no
pointwise amortization. The universal ordered claim reaches the digit
problems (7); narrowing to actual chains reaches the compatible
resonance average (9). There is no concrete further mechanism here
that proves that average or controls shallow-burst tolls. The earlier
canonical-record and fixed-width suppliers remain open; retiring
them is not a mathematical refutation. Larger exponent cutoffs,
longer beams and a renamed scalar potential do not fill the gap.

All infinite conclusions must concern the same original positive
integer. The signed controls retain the actual toll
sigma*(2^g-1), as detailed in [transport](transport.md). The real
boundary in [real_carry](real_carry.md) is positive, although the same
rational partial sums tend to zero in Q_2. Neither limit supplies a
short signed representation. L527 remains open at (5).
