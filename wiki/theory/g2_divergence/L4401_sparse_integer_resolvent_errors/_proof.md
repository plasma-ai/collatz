---
name: theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_proof
title: Exact segments with sparse errors inside prescribed parity cylinders
desc: A growing pd tape, a finite affine exclusion argument, and exact dyadic error norms with a logarithmic threshold.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-12-09T08:21:53Z
---

# Exact segments with sparse errors inside prescribed parity cylinders

This is an author-recorded proof. Throughout T denotes shortcut 3x+1.
The construction changes the integer at each reset. All assertions about
the inhomogeneous equation retain those changes explicitly.

## A growing tape with all the pd inequalities

For j>=0 set D_j=8+j and concatenate the words

$$
W_j=(1^{D_j}0)(1^{D_j+1}0)(1^{D_j+2}0)(1^{D_j+3}0)
                     (110)^{D_j+1}0^{D_j}.           \tag{1}
$$

Write epsilon_t for this tape and d_t for the number of consecutive
ones starting at t, with d_t=0 at a zero. A stage has length
l_j=8D_j+13 and odd count o_j=6D_j+8. Since log_2(3)>3/2,

$$
\log_2(3^{o_j}/2^{l_j})>D_j-1\geq l_j/11.        \tag{2}
$$

The start time of stage j is t_j=4j^2+73j. In every deep block and
every 110 block the final pure multiplier exceeds one, and no prefix
of such a block has multiplier below one. Along the final zeros the
multiplier decreases to the stage endpoint, which is still larger than
at its start by (2). Thus for P_t=3^{sum_(h<t) epsilon_h}/2^t,

$$
\log_2 P_t\geq t/11-C\sqrt{t+1}.                \tag{3}
$$

Follow the prescribed real affine branches from a positive value n:
y_0=n and y_{t+1}=(3y_t+1)/2 or y_t/2 according to epsilon_t. Then

$$
nP_t\leq y_t,\qquad y_t+1\leq(n+1)(3/2)^t.      \tag{4}
$$

This auxiliary real sequence only specifies the size of the integer
lifts. It is not asserted to have literal parity epsilon_t.

The first 110 in each stage is a pd time of depth two. To verify the
entire future condition, use the score 3d_{k+h}-2h. In the remaining
shallow plateau it is at most 6. The next deep start has depth D_j+1
and is 4D_j+3 steps later, so its score is -5D_j-3<6. Deep starts
inside a stage increase depth by one but are separated by at least
D_j+1 steps; their scores decrease. The first deep starts of successive
stages also have decreasing scores, since their depths increase by one
while their separation is at least 77. Within each odd run the score
decreases by five per step; at zeros it is nonpositive. These cases
cover the infinite future and prove every asserted pd inequality.

Before the first deep start of stage j there are at least D_{j-1}
zeros; after it there are D_j ones. Both lengths tend to infinity.
Consequently the bit tape has the right limit b_h=0 for h<0 and
b_h=1 for h>=0. Its negative-index generating function vanishes while
its nonnegative-index function is 1/(1-s). These cannot be reflections
of one another across an arc. The local quadratic right-limit lemma
in [[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_index|L4270]]
therefore excludes a uniformly bounded radial L2 norm on any arc.
For the sign series use
sum (-1)^{epsilon_t}s^t=1/(1-s)-2*sum epsilon_t*s^t and shrink any
putative regular arc away from 1. The same exclusion follows.

## Positive integer lifts with long exact segments

A word e_0,...,e_{m-1} has a unique starting residue modulo 2^m
realizing those first m shortcut parities. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) With O_{i+1}=sum_(h<=i)e_h,
the residue is

$$
r=-\sum_{i=0}^{m-1}e_i2^i3^{-O_{i+1}}\pmod{2^m}. \tag{5}
$$

This follows by composing affine branches. The integral endpoint implies
integrality at every intermediate step: forward composition gives a
power-of-two denominator, while backward substitution gives an odd
denominator. Each branch then has its prescribed parity. If m>d_t,
the prefix at time t also fixes v_2(x+1)=d_t. Indeed, along consecutive
odd branches x+1 is multiplied by 3/2 until it becomes odd.

Fix Q>=1 and partition the times by

$$
\begin{split}
k_0&=0,& b_i&=\max(1,\lfloor k_i/100\rfloor),& k_{i+1}&=k_i+b_i,\\
m_i&=b_i+\max\bigl(Q+1,b_i,1+\max_{k_i\leq t\leq k_{i+1}}d_t\bigr).
\end{split}                                                   \tag{6}
$$

Choose n_Q to be the least positive residue realizing the first m_0
bits, once and for all. It is nonzero since the first bit is odd. Use
this n in (4). At k_i choose M_i>=y_{k_i} in the prescribed residue
modulo 2^{m_i}, and follow its exact integer orbit for the b_i states
at times k_i,...,k_{i+1}-1. Choose the least such M_i avoiding previous
states, repetitions inside this segment, and, when i>0, the true image
of the preceding state.

Only finitely many lifts are forbidden. More precisely, within this
segment the h-th state is A_h*M_i+B_h with A_h=3^{O_h}/2^h>0.
Equality to an old state excludes at most one lift. For h different
from h', A_h differs from A_{h'}, by multiplicative independence of
2 and 3, so an internal repetition also excludes at most one lift.
There are at most

$$
B_i=k_i b_i+b_i(b_i-1)/2+1
$$

forbidden choices. The selected M_i consequently satisfies

$$
0\leq M_i-y_{k_i}<(B_i+1)2^{m_i}.                \tag{7}
$$

For i=0, b_0=1 and M_0=n_Q, with no exclusions. The resulting sequence
N_t is positive, pairwise distinct, and begins at the one fixed n_Q.
Every parity and every depth on a segment is correct, because the
remaining precision m_i-h exceeds d_{k_i+h}. It also determines the
depth of the true image at the following reset. Therefore

$$
v_2(T(N_t)+1)=v_2(N_{t+1}+1)=d_{t+1}quad(t\geq0). \tag{8}
$$

All the infinite pd inequalities and the nonregular sign trace from
(1) are now literal properties of this integer sequence. For Q=3,
m_0=10 and (5) gives n_Q=767.

## Size, sparsity, and precision of the nonzero errors

At k_i for i>=1 let Delta_i=N_{k_i}-T(N_{k_i-1}). It is nonzero
by the excluded-choice rule. Both terms realize the same prescribed
parity suffix, so

$$
v_i:=v_2(\Delta_i)\geq\min(m_{i-1}-b_{i-1},m_i).  \tag{9}
$$

In particular v_i>=Q. As k_i tends to infinity, (1) gives d_t=O(sqrt(t+1)),
so eventually m_i=2b_i=k_i/50+O(1). Thus v_i>=c*k_i for a fixed
c>0 and all sufficiently large i.

Inside a segment the error in (7) is multiplied by at most (3/2)^{b_i}.
Combining (3), (4), and (7), the binary logarithm of its absolute size
is at most
(1/50+log_2(3/2)/100)*k_i+O(log(k_i+1)), whereas the real value
has binary logarithm at least k_i/11-O(sqrt(k_i+1)). At a reset the
absolute difference is bounded by the sum of the two neighboring
rounding errors. The neighboring starting times have bounded ratios.
Since 1/50+log_2(3/2)/100<3/100, the exponent gap is larger than
k_i/100 for all sufficiently large i. Enlarging a constant over the
finite initial part proves

$$
\delta_i:=\frac{|\Delta_i|}{\min(N_{k_i},T(N_{k_i-1}))}
                  \leq C2^{-k_i/100}.             \tag{10}
$$

The same estimates give N_t<=C'*(3/2)^t, hence v_i<=C''*k_i+C'''
by nonzero integrality of Delta_i. Finally, for sufficiently large k_i,

$$
(1+1/200)k_i\leq k_{i+1}\leq(1+1/100)k_i.
$$

Together with the upper and lower linear bounds on v_i this shows

$$
\#\{i\geq1:v_i<q\}\asymp\log(q+2)              \tag{11}
$$

for all sufficiently large q. No monotonicity of the actual v_i is
required for this comparison.

## Exact dyadic norms and the radial error bound

The infinite equation is

$$
(1-sL)G=u^{n_Q}+E,\qquad
E(s,u)=\sum_{i\geq1}s^{k_i}
             \bigl(u^{N_{k_i}}-u^{T(N_{k_i-1})}\bigr). \tag{12}
$$

Define the squared error norm, with normalized time measure, by

$$
D_\alpha(E)=\sup_{0<\rho<1}\sum_{q\geq1}\alpha_q2^{-q}
 \sum_{\zeta^{2^q}=1}\int_0^{2\pi}
       |E(\rho e^{i\theta},\zeta)|^2\frac{d\theta}{2\pi}.
$$

Time Parseval separates the distinct error times. A monomial difference
has mean square zero on the 2^q-th roots when its exponent difference
is divisible by 2^q, and mean square two otherwise. Monotone convergence
as rho increases to one therefore gives the exact identity

$$
D_\alpha(E)=2\sum_i\sum_{q>v_i}\alpha_q
           =2\sum_q\alpha_q\#\{i:v_i<q\}.         \tag{13}
$$

Equation (11) proves the asserted if and only if condition. In
particular alpha_q=1/[q(q+1)] gives
D_alpha(E)=2*sum_i 1/(v_i+1)<infinity. In contrast, the supremum over
q of the unweighted level norms is infinite. The summable weight
alpha_q=1/[(q+1)(log(q+1))^2] also gives infinite D_alpha, because
its logarithmic moment diverges. These are detection statements, not
operator estimates.

For the radial estimate, let X,Y be positive integers, m=min(X,Y),
and delta=|X-Y|/m. For z>0,

$$
|e^{-Xz}-e^{-Yz}|\leq\delta(mz)e^{-mz}.
$$

With w(z)=(1+|log z|)^2, substitution v=mz gives

$$
\int_0^\infty w(z)|e^{-Xz}-e^{-Yz}|^2\frac{dz}{z}
                    \leq C\delta^2(1+\log m)^2.  \tag{14}
$$

Here C is finite because the integral of
v*exp(-2v)*(1+|log v|)^2 is finite. At any root of order dividing
2^Q, (9) makes the two phases in each error coefficient equal.
Equations (10), (14), log m=O(k_i), and the triangle inequality in
the weighted L2 space show that the sum of coefficient norms is
finite. This proves the claimed bound uniformly over |s|<1 and the
prescribed finite grid.

For a larger fixed grid only finitely many early errors can have
unequal phases. Their boundary values form a finite time polynomial.
After subtracting that polynomial times exp(-z), the same radial
estimate holds. An unsubtracted bound on every larger grid is not
asserted; an unequal phase can make the integral diverge at zero.

## What the obstruction excludes

The right side of any proposed global inhomogeneous estimate depending
only on n_Q, the depth bound, D_alpha with finite logarithmic moment,
and the displayed finite-grid radial norm would be finite here. Its
local parity trace norm would be infinite on every arc. Such an
estimate is false even when its constant depends on the fixed source.

The exact-source case E=0 is outside this counterexample. So is a
sufficiently small error threshold that may depend on n_Q. Keeping
integer exponents and all depth constraints does not make the
specified weakly measured errors harmless, but no prohibition of
all analytic estimates follows.
