---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/alternatives
desc: Exact recurrence, joint-prime and backward-digit replacements, with their repaired premises, first tests and remaining actual-integer gaps.
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/alternatives

***

These alternatives concern the same original-source arithmetic gap as the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|dual-lattice sketch]].
They neither prove L527 nor establish a universal prohibition on obtaining
its missing estimate. Each counterexample below addresses its stated
premise only. All statements and calculations are author-recorded.

## Homogeneous recurrence: keep the toll-one slice

The complete bank recurrence has the form

$$q_i m_{i+1}-p_i m_i=A_i,\qquad p_i=3^{D_i},\ q_i=2^{K_i},$$

where $A_i$ is the complete positive odd toll, including shallow letters.
Eliminating successive tolls gives a homogeneous three-term recurrence,
but its converse says only that

$$\frac{q_i m_{i+1}-p_i m_i}{A_i}=C$$

is independent of $i$. The original map requires **$C=1$**, positive
initial bank, and the complete original prefix. Merely finding a nonzero
integer solution of the homogeneous recurrence is insufficient. In the
one-even-gap grammar $A_i=1$, an integer solution on the toll-one slice
is odd at every bank because the next recurrence has even $q_i$ and odd
$p_i$.

An exact counterexample to the weaker existence criterion takes constant
depth four and gap one: $p=81,q=32$. The nonzero integer sequence $m_i=1$
solves the homogeneous equation and has toll $C=-49$. In fact all infinite
integer solutions are constant. Write the general solution as
$A+B(81/32)^i$; the difference of consecutive values is a fixed rational
multiple of $81^i/32^i$. Its integrality for all $i$ forces that multiple
to vanish. Thus the tolls are exactly $-49\mathbb Z$, excluding one.
This is a constant-depth control, not an H1 counterexample.

For $d_i=4+i$ and gap one, the exact recurrence is

$$2^{d_{i+2}+1}m_{i+2}
=(2^{d_{i+1}+1}+3^{d_{i+1}})m_{i+1}-3^{d_i}m_i.$$

The homogeneous product $\Pi_i=\prod_{j<i}3^{d_j}/2^{d_{j+1}+1}$
has logarithm $\Theta(i^2)$. A positive toll-one solution has
$m_i\ge m_0\Pi_i$, so its ordinary generating function has radius zero.
The normalized solution $m_i/\Pi_i$ instead loses integral coefficients.
Neither normalization supplies an integral power series with positive
radius to which an analytic rationality theorem could be applied. No
such external theorem is assumed.

### The normalized Hankel test is fully charged

For a depth sequence beginning at a selected anchor, set

$$S_j=\sum_{h<j}d_h,\quad T_j=\sum_{h<j}(1+d_{h+1}),\quad
E_0=0,\quad E_{j+1}=3^{d_j}E_j+2^{T_j}.$$

The bank recurrence gives
$2^{T_j}m_j=3^{S_j}m_0+E_j$.
The determinant
$\det(X+E_{i+j}/3^{S_{i+j}})_{0\le i,j<n}$ is affine in $X$,
since its variable part is rank one. This is the same normalized object
as [[theory/g1_tower/L3162_convex_tail_normalization/_index|the convex-tail determinant]],
not an additional integral construction obtained for free by homogenizing.

Clear both coefficients, divide their complete common content, pull the
result through **every preceding bank**, then convert $m_0=(M+1)/2^{d_0}$
to the original seed. The evidence does exactly this and checks the
valuation bit on the same formal word. For order $n$ its local valuation
is $V=nT_{n-1}-(n-1)T_{n-2}$ in these tested instances. After an original
anchor $s$, the source precision is $H=T_s+V+d_0$.

| Depth family | Original anchor | Orders | Primitive surplus intervals |
| --- | ---: | --- | --- |
| AP, $d_i=4+i$ | 0 | 2, 4, 8, 16 | $(7,8]$, $(14,15]$, $(30,31]$, $(55,56]$ |
| AP | 12 | 8, 16, 32, 40 | $(22,23]$, $(87,88]$, $(184,185]$, $(232,233]$ |
| TM | 12 | 8, 16, 32, 40 | $(-97,-96]$, $(-1220,-1219]$, $(-11572,-11571]$, $(-23243,-23242]$ |

Here surplus means $H-\log_2(|a|+|b|)$ for the complete primitive
original pair. The intervals follow from integer bit lengths, with no
floating-point comparison. These are selected determinants, not a maximum
over the full kernel. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/calibration|AP Vandermonde calibration]]
has its specialized all-order mechanism; the missing TM primitive-content
estimate remains open. A variable-coefficient theorem must use more than
the rank-two recurrence or existence of its finite integer lattices.

## Geometric calibration: the kernel does permit growing gain

In the one-even-gap word take $d_0=10$ and
$d_{i+1}=\lceil8d_i/5\rceil$. These depths give formal H1: successive
deep-anchor scores decrease since $3d_{i+1}-5d_i-2<0$, while the portion
of each run that remains future-maximal has depth tending to infinity.
Even exits are dominated by the next deep anchor. This positional statement
does not assert a positive integer realizer.

At the end of the next odd run put
$D=\sum_{i<j}d_i$, $N=D+d_j-1$, $H=N+j+1$.
There are no carry deposits with $D<k<N$, so the scalar polynomial
$P=1$ has original pair

$$A=3^D,\qquad B=3^D+\sum_{k\le D}c_k2^k3^{D-k}.$$

The nonzero deposit at $k=D$ is a power of two, so $B$ is odd and
$3\nmid B$. Thus $(A,B)$ is primitive and guarded; its weighted cost
is $3^D$. The next deposit gives exact valuation $H$ on this word.
Since $d_i\le(5/8)^{j-i}d_j$, $D\le5d_j/3$. Consequently

$$H-\log_2(3^D)
\ge\frac{8-5\log_2 3}{3}d_j+j\longrightarrow\infty.$$

The coefficient is positive by $3^5<2^8$. This calibration refutes an
unqualified claim that signed carry kernels can never yield growing
precision-minus-height. It is compatible with excluding this restricted
formal word from the positive-integer domain. It gives no all-H1 supplier.

## Joint prime-place atoms: a density repair, then a false closure

[[theory/g1_tower/L3220_h1_joint_prime_atom_density/_index|The joint-prime atom theorem]]
uses fixed-term integer arithmetic to prove that every H1 empirical limit
has mass at least $1-(3/5)\log_2 3$ at $(-1,-1)$, and every selected-exit
limit has mass at least $2/5$. Exit geometry alone fails at intermediate
times: the depth-cubing counterword in L1453 has density dips tending to zero.

The invariant diagonal mixture

$$\frac25\delta_{(-1,-1)}+
\frac3{10}\delta_{(1,1)}+\frac3{10}\delta_{(2,2)}$$

meets those bounds and has positive mean homogeneous growth. It is also
realized as the joint empirical limit of the formal shallow-burst word
used in the dual tests. To check its H1 condition, let
$d_i=16+i$, $c_{i+1}-c_i=d_i+1+2b_i$ and

$$Q_i=3(d_i+1)-2-4b_i\in
[\lceil\sqrt{d_i}\rceil,\lceil\sqrt{d_i}\rceil+3].$$

The next deep score exceeds the even exit's score by $Q_i\to\infty$;
it exceeds every intervening depth-one score, whose maximum relative to
that exit is one. The next deep score is lower than the current deep
score, since their difference is $Q_i-5d_i<0$. Thus the deep anchors
are precisely the deep-run future maxima and shallow times do not
become pd. Within a deep run, the pd portion has remaining depth at
least $Q_i/5-O(1)$, tending to infinity. This proves formal H1.

As $b_i/d_i\to3/4$, the deep-run time fraction tends to $2/5$ and
the alternating fraction to $3/5$. For each fixed $V$, except at $O(V)$
positions near each block boundary, the next $V$ parity bits determine
the 2-adic residue to be $-1$, 1 or 2. At the same positions the odd
branches in the past multiply differences by powers of three and determine
the matching 3-adic residue. Hence both coordinates converge empirically
to the diagonal three-atom mixture. For $V=8$ and 40, 80, 160 blocks,
the evidence independently reconstructs future 2-adic and past 3-adic
residues and checks that at most $6V$ times the block count lie outside
these three residues. The limit follows from the block lengths, not
from extrapolating the finite counts.

This tests and defeats the repair that merely adds the second prime place
to invariance and drift. The remaining input is a return restriction or
atom exclusion that uses **one positive integer** beyond those formal-word
observables. It is unknown here and is not claimed strictly weaker than L527.

## Backward residues: an exact source-digit identity

For a prefix of length $t$ with $k_t$ odd letters write

$$x_t(s)=\frac{3^{k_t}s+A_t}{2^t},\qquad
r_t\equiv A_t2^{-t}\pmod{3^{k_t}},\quad0\le r_t<3^{k_t}.$$

Then $s_t=(2^tr_t-A_t)/3^{k_t}$ is an integer and

$$s_t\equiv\rho_t\pmod{2^t},\qquad
-\frac{A_t}{3^{k_t}}\le s_t<2^t-\frac{A_t}{3^{k_t}}.$$

The parity of **$r_t$** agrees with the next prescribed letter if and
only if $s_t\equiv\rho_{t+1}\pmod{2^{t+1}}$. Indeed, applying the
affine prefix to $s_t$ gives $r_t$, and one further parity condition is
exactly the source extension congruence. This is a bijective re-encoding
of a source bit, not an independent congruence.

On an actual H1 orbit L3195 gives $x_t/3^{k_t}\to0$ (use the complete
carry identity and its subpolynomial numerator). Since $x_t$ is a
positive integer in the residue class of $r_t$, eventually $x_t=r_t$
and $s_t=M$. To contradict this, a further arithmetic theorem must force
wrong parity at arbitrarily late times. That theorem is open.

| First test | Letters | Wrong-parity times | Last wrong time, zero-based |
| --- | ---: | ---: | ---: |
| AP, 60 one-even-gap blocks | 2070 | 1033 | 2069 |
| TM, 60 one-even-gap blocks | 2955 | 1483 | 2954 |
| Actual seed 27 | 180 | 4 | 4 |
| Actual seed 16063 | 180 | 12 | 13 |

The evidence checks the exact extension equivalence at every time. In
these samples $s_t$ happens to be the ordinary nonnegative source residue;
the general moving-interval identity is the statement retained. Neither
a 3-adic sink nor the finite mismatch counts prove an infinite source-digit
theorem on H1. The recurrence and backward-digit replacements remain
available, with these missing inputs explicit.
