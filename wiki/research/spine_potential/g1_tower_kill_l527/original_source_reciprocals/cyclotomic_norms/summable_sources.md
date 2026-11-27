---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources
desc: Real reciprocal summability bounds every nonlinear dyadic norm component; primitive traces retain an exact signed-affine denominator gap.
tags: []
sources: []
created: 2026-10-30T04:25:00Z
updated: 2026-10-30T05:18:08Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
with checkpoint depths tending to infinity along all sufficiently late
present-dominated times of one positive integer orbit. The complete
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/frobenius_difference|Frobenius difference pays the entire primitive norm content]].
Combining it with reciprocal summability bounds the nonrational
components uniformly over every window and every dyadic norm degree.
The surviving affine selection problem remains open. These are
author-recorded arguments, with no independent tier or whole-target
conclusion.

## One integer gives a summable real source

Fix the divergent orbit of one positive integer x0 and C=x0+1.
Let y_t=x_t+1 and p_t=3^O/2^t. Retain every even letter in the literal
source. A complete even block of length r at odd ordinal l, after E
earlier even letters, contributes

    b_l=2^(l+E)(2^r-1)/3^l.

Every finite complete prefix has the exact identity

    C+F_prefix(2/3)=y_t/p_t
       =C product_(even j<t)(1+1/(x_j+1)).               (1)

Odd letters multiply y by 3/2 and even letters send y to (y+1)/2,
which proves the product identity without omitting any intervening run.

The [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|finite nonrepeating-orbit reciprocal bound]] gives

    sum_(j=t..L) 1/x_j <= K mu_t^(-1/40),
    K=8/(1-2^(-1/40)),  mu_t=min_(j>=t)x_j.             (2)

Its hypotheses apply: an unbounded deterministic integer orbit cannot
repeat a state, and distinct positive integer states tend to infinity.
Thus mu_t tends to infinity. The bound is uniform in the finite endpoint
L, so monotone convergence gives the same bound on the infinite suffix.
This takes a limit along one orbit, not a compactness limit of changing
finite realizers.

For clarity, the arithmetic in the cited proof is a finite residue
census. Length-k parity words biject with residues modulo 2^k. A start
n<=2^k with at most 3k/5 odd letters has its k-step endpoint below
2*3^(3k/5). The remaining residues number less than 2^(39k/40), by the
binomial generating function. Distinct endpoints and the last k states
give at most 4*2^(39k/40) visits below 2^k. Dyadic shell summation gives
(2). The exact integer certificates are 3^24<2^39,
5^40<2^55*3^24 and 3^40<2^79. This is the existing reciprocal bound,
not a new infinite-orbit theorem.

Taking logarithms in (1) and using log(1+1/(x+1))<=1/x proves

    S=sum_l b_l <= C(exp(K)-1)<infinity.                (3)

If a is the complete prefix before a cut at time t, every following
finite window has mass B bounded by the entire future mass:

    B <= S-a
      <= (C+a)(exp(K mu_t^(-1/40))-1) -> 0.             (4)

The limit is uniform in the window end and number of deposits. Also
B<=S for windows with a fixed early start. The real limit S is positive;
the 2-adic value of the source remains -C. The two evaluations are never
identified. H1 enters this argument only through divergence.

## A primitive leading coefficient pays every mass

Use the complete window of the Frobenius-difference argument. For zeta
of primitive order 2^s, s>=2, put n=2^(s-1), A=D(a+R(zeta)), and
D=3^h the least denominator in the power basis. Let

    H(X)=Norm(DX+A),  c=content(H),  J=H/c.

Suppose R(zeta) is nonrational. Distinct literal binary clocks ensure
Delta=A-sigma(A) is nonzero for sigma(zeta)=zeta^3. The full
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/frobenius_difference|binary and ternary divisibility argument]] proves

    c 2^v2(J(C)) <= |Norm Delta| <= (2DB)^n.            (5)

The least coefficient valuation at three is accounted for in c, and
no other odd prime can divide c because H has leading coefficient D^n.
The primitive leading coefficient alone gives ||J||_1>=D^n/c.
Consequently

    g(J)=(v2(J(C))-log2||J||_1)/n <= log2(2B).          (6)

There is no restriction B<1+a in (6). Nonrationality ensures that J(C)
is nonzero, and the bound is uniform in n and the number of deposits.
The earlier bound log2(2B/(1+a-B)) is an additional sharper estimate
when its denominator is positive. Equation (6) also follows for a
compatible 2-adic integral C; the ordinary integer is needed for the
mass bound (3), not for the local binary comparison in (5).

Equations (3) and (6) bound every nonrational component by log2(2S).
For windows whose starts tend to infinity, (4) makes their gains tend
uniformly to minus infinity, even if their ends and degrees grow
arbitrarily fast. In particular, unbounded nonlinear gain cannot be
obtained by selecting overlapping early windows or increasingly long
late windows in this family.

The full primitive dyadic norm is the product of its primitive
components. Multiplicative Mahler measure gives the fully paid bound

    g(product J_i)<=1+sum_i (deg J_i/total degree)g(J_i).

Thus a cofinal unbounded-gain selection from the complete family would
have to obtain unbounded gain in a rational component. Those are powers
of at most two affine forms: the complete positive prefix and the signed
prefix determined by the binary gcd of the occupied tail ordinals.
This conclusion concerns this constructor. It is not a bound on all
original-source polynomials or a proof that no H1 supplier can exist.

## The direct mass contradiction fails at its timing premise

The formal literal tape O^2 E O^3 E O^4 E ... has j-th odd-run depth
d_j=j+1 and unit even gaps. Successive anchor scores 3d_j-2t_j strictly
decrease. Each anchor is pd and its exit clearance is 3(j+2)-2; the
minimum pd depth therefore tends to infinity. Its deposits are

    l_j=j(j+3)/2,  b_j=2^(j-1)(2/3)^l_j,
    b_(j+1)/b_j=2(2/3)^(j+2)<=16/27.

Its real source mass is finite, and its binary clocks tend to infinity.
It defines a compatible 2-adic source, not an ordinary positive integer
H1 orbit. This familiar ramp is a control for the proposed implication
from literal H1 timing to divergent mass. It does not refute any
argument retaining the original ordinary integer. Summability and
H1 timing alone therefore do not give the desired contradiction.

## A trace repair retains the affine price

To avoid the product's degree, take its normalized primitive trace:

    S_w=Tr(a+R(zeta))/n
       =a+sum_(n|l)(-1)^(l/n)b_l.                     (7)

The coefficient weight w_l is zero unless n divides l, and otherwise
is (-1)^(l/n). This follows by summing zeta^(ul) over the odd u modulo
2n. Let l be the first occupied ordinal whose weight differs from one.
The full prefix differs from (7) first by b_l if w_l=0, or 2b_l if
w_l=-1. Complete block clocks T_l=v2(b_l) are at least two apart.
Every later difference has strictly larger valuation, and the complete
positive prefix has source precision larger than these first clocks.
Therefore the exact binary order of C+S_w is

    T_l, if w_l=0;       T_l+1, if w_l=-1.             (8)

If no weight changes, (7) is the old complete prefix. Write the reduced
denominator of S_w as 3^h. The entire primitive affine form is

    U_w(X)=3^h X+3^h S_w,
    log2||U_w||_1=h log2(3)+log2(1+|S_w|).             (9)

Equations (7)-(9) construct a nonzero original value whenever a deposit
changes, but do not bound its complete coefficient price. Real tail
control bounds |S_w|, not the ternary denominator in the useful
direction. The exact open estimate must select cofinal literal H1
windows for which (8) minus (9) is unbounded, with the unchanged C.
This is the original affine arithmetic gap under an explicit trace
operator. No selected-height theorem is inferred from the trace's
existence or from qualitative cofinal escape.

## Standing and continuation

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|exact finite evidence]] retains complete window norms, all content,
large-mass cases, the trace formula and its first-mismatch order, finite
tail products, and the formal ramp timing. The proofs give the universal
statements; finite convergent orbit tests give no infinite H1 realizer.

Distinctness excludes repeated control cycles from (2). The counting
threshold requires 1/2<theta<log_3(2), which has no analogue for five.
The signed fixed point retains C=0 and its zero norm root. The source-seven
guard remains 9(M-7)/4096, zero at seven, in its original coordinate.

The nonlinear norm repair fails with every early coefficient, odd
content and degree paid. The direct mass repair fails at the formal
timing control, and the trace repair stops at the complete signed
ternary denominator. A whole-H1 unbounded-gain supplier remains
equivalent to L527 by the fixed-integer consumer and converse vacuity;
no strictly weaker keystone is asserted. The next arithmetic input
would have to act on the signed denominator at the first changed clock,
or on a different complete integral block or derivative construction.
No whole-target link is discharged here.

The bound concerns literal full-norm components. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/projected_periods|quadratic-period projection]]
changes the constructor before taking its norm. Its Frobenius-three
difference vanishes after projection, and an exact ordinary finite
source violates the old mass bound for this new family. Its complete
primitive price remains open; this does not change the literal theorem.
