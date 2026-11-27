---
name: theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_proof
desc: "Cyclic envelopes, gauge equivalence, ordinary rotations and exact failures of the tested repairs."
tags: []
sources: []
created: 2026-10-27T16:39:23Z
updated: 2026-10-27T16:39:23Z
---

# theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_proof

[[theory/g0_cycles/L2933_unbounded_paired_offset_envelopes/_index|..]]

The standing is author tier 0. Throughout, an exponent word uses the literal
positive unit-forcing rows $2^e y'=3y+1$, with every exponent positive.
Its numerator is

$$
\rho(e_1,\ldots,e_k)
 =\sum_{j=0}^{k-1}3^{k-1-j}2^{e_1+\cdots+e_j}.
$$

## Source and offset equations

Each nonzero label $s_i\in\{1,2\}$, together with its following
$L_i$ zero labels, is the physical group
$G_i=1^{s_i}2^{2L_i+2}$. At its initial cut write $x_i=18w_i+1$.
The two preceding exponent-two steps force this congruence on an ordinary
source. With $d_1=1,d_2=5$, the source equations are

$$
2^{s_i+4+4L_i}w_{i+1}
 =3^{s_i+2+2L_i}w_i+3^{2L_i}d_{s_i}.
$$

On an ordinary source, $w_i=9^{L_{i-1}}t_i$, where $t_i$ is an
odd integer prime to three. This follows by clearing the preceding zero
run: its initial coordinate is $16^{L_{i-1}}t_i$. The previous nonzero
row makes that coordinate prime to three, and the next nonzero row makes
$w_i$ odd.

Put $l=L_{i-1}$, $L=L_i$, $s=s_i$, and define

$$
\begin{aligned}
k&=s+2+L,&a&=s+4+3L,\\
P&=3^{s+2+l+L},&Q&=2^{s+4+4L},\\
c&=-2^a+3^k+C3^Ld_s.
\end{aligned}
$$

For $Y_i=Cw_i+3^lq_i-1$, the main target word must have numerator

$$
\rho_i=Qq_{i+1}-Pq_i+c. \tag{1}
$$

Indeed, the initial point of the following $L$ exponent-one steps is
$2^L(Y_{i+1}+1)/3^L-1$. Substitution of the source row gives (1).
The appended ones restore exactly the source's total odd count $K$ and
division count $A$. Also $\prod P_i=3^K$, $\prod Q_i=2^A$.
Positive source closure gives $\Delta=2^A-3^K>0$.

## Complete local intervals and cyclic bounds

For a positive composition of $a$ into $k$ parts, the attained extremes
of its numerator are

$$
\ell=3^k-2^k,
\qquad
h=3^{k-1}+2^{a-k+1}(3^{k-1}-2^{k-1}). \tag{2}
$$

Place all excess exponent sum in the final letter for the minimum, or in
the first for the maximum. Every prefix exponent sum lies between these
two choices, which proves both inequalities.

For the displayed $k,a,Q$,

$$
\frac{h-\ell}{Q}
 =\frac{(2^{3+2L}-2)(3^{s+1+L}-2^{s+1+L})}
        {2^{s+4+4L}}<2. \tag{3}
$$

At $L=0$ the two values are $15/16,57/32$; at $L=1$ they
are $285/256,975/512$. For $L\ge2$, the expression is strictly
below $(3/2)^{s+1}(3/4)^L\le243/128<2$.
Consequently $q_{i+1}$ lies in an interval of width below two:

$$
\frac{Pq_i+\ell-c}{Q}
 \le q_{i+1}\le
\frac{Pq_i+h-c}{Q}. \tag{4}
$$

There is at most one odd candidate. It must still be a literal numerator.
The exact decoder repeatedly subtracts $3^{k-1}$, takes the two-valuation
of the remainder to recover the first exponent, and divides by that power
of two. The final exponent is fixed by $a$. Interval membership alone
is insufficient.

As $q_i$ increases, both endpoints of (4) increase. Two valid odd outputs
cannot be in the opposite order: their separation would be at least two,
larger than the interval width. Thus each permitted successor is a partial
nondecreasing function. Its one-lap composition has the same property and
has no periodic point of period greater than one. If a point moves upward,
later defined iterates cannot return below its first image; the downward
case is symmetric. Powers add no closed assignments for this construction.

For a complete finite decision procedure, write
$q_{i+1}=r_iq_i+f_i$, with $r_i=P_i/Q_i>0$. Compose once at any
anchor. Replacing every numerator by $\ell_i$ or $h_i$ gives intercepts
$B_-,B_+$, and the multiplier is $R=3^K/2^A<1$. Every closed
assignment satisfies

$$
\frac{B_-}{1-R}\le q_{\rm anchor}\le\frac{B_+}{1-R}. \tag{5}
$$

The same bounds hold for arbitrary powered assignments, even for grouped
variants whose successors need not be nondecreasing: iterate the one-lap
inequality through all laps and divide by $1-R^r$. The geometric sums
give (5) again. Propagating the two extremal affine rows gives these exact
finite intervals at every anchor. Enumerate the odd integers in a smallest
interval and run the decoder around the source. This is a complete procedure
for the specified source, with no chosen cutoff on offsets or powers.
Finiteness is not a uniform complexity bound.

In integral form closure retains the whole conductor:

$$
\Delta q_0=
\sum_i(\rho_i-c_i)
 \prod_{j<i}Q_j\prod_{j>i}P_j. \tag{6}
$$

Odd $q_0$ requires the right side to be $\Delta$ modulo $2\Delta$.
Separate local dyadic conditions do not replace this final equality.

## Ordinary reconstruction and the slope gauge

For an ordinary source, every boundary $Y_i$ is an odd integer.
After literal concatenation, each intermediate lies in $\mathbb Z[1/2]$.
Closed-word reconstruction gives its denominator dividing the odd conductor
$\Delta$. Thus every intermediate is an integer; its rotated numerator
is odd, so every prescribed valuation is exact. Positive unit numerators
and $Delta>0$ force positivity. Since some source label is nonzero,
$A<2K$, and the target is not a repetition of the odd fixed point one.

For two positive odd slopes $C,C'$, set

$$
q_i(C')=q_i(C)+(C-C')\frac{w_i}{3^{L_{i-1}}}. \tag{7}
$$

The added quantity is an even integer on an ordinary source. This is a
bijection on odd offsets and preserves every $Y_i$. The source equation
shows that its contribution to $Qq_{i+1}-Pq_i$ cancels the change in
$C3^Ld_s$. Every literal word, positivity, closure and target minimum is
unchanged. A small odd slope therefore gives no minimum advantage when
the offsets are unrestricted. On a rational source (7) can be nonintegral;
its real identity does not preserve that source's odd offset lattice.

Conversely, an ordinary target in this group dictionary ends the preceding
group with $L_{i-1}$ ones. Therefore $Y_i+1$ is divisible by
$3^{L_{i-1}}$, and
$q_i=(Y_i+1-Cw_i)/3^{L_{i-1}}$ is automatically an odd integer.
Unbounded offsets parametrize these targets exactly. They do not add an
ordinary height constraint.

## A closing ordinary assignment with unchanged rank

Suppose one integer $r$ satisfies
$\max_i L_i\le r\le\min_i s_i$. Rotate the actual source by its
first $r$ exponent-one steps and set

$$
Y_i=\frac{3^r(x_i+1)}{2^r}-1.
$$

The main output is $1^{s_i-r}2^{2L_i+2}1^{r-L_i}$, followed by
$1^{L_i}$. These chunks are the original cyclic word rotated by $r$
steps. Their main counts are precisely $k_i,a_i$. Since $Y_i+1$ is
divisible by $3^r$, equation (7)'s inverse formula gives an odd integer
$q_i$. This closes by actual source integrality, but has exactly the
source minimum. For isolated zero labels, $r=1$ gives explicitly

$$
Y_i=27w_i+2,
\qquad q_i=\frac{(27-C)w_i+3}{3^{L_{i-1}}}.
$$

Existence of this assignment does not prove it is unique or prevent a
different strict target.

## Zero clocks and the identity assignment

Let $K=s+2+2L,A=s+4+4L$ now denote one full group's local counts.
Allow a main word $v$ of counts $K-m,A-m$, followed by $m$ ones,
where $0\le m\le2L$. In canonical offsets $u_i=3^{m_{i-1}}q_i$,
the boundary is $Y_i=Cw_i+u_i-1$, and its equation is

$$
2^Au'-3^Ku
 =3^m\bigl(\rho(v)+2^{A-m}-3^{K-m}-C3^{2L-m}d_s\bigr).
$$

The full-word numerator is
$\rho(v1^m)=3^m\rho(v)+2^{A-m}(3^m-2^m)$. Substituting yields

$$
\rho(v1^m)=2^Au'-3^Ku-2^A+3^K+C3^{2L}d_s. \tag{8}
$$

This is exactly clock zero with the same boundary offsets. If clock zero
allows every positive local composition of $A$ into $K$ parts, every
other mode merely splits a terminal run of ones from a word already
allowed. The union, including arbitrary mode switching, equals clock zero.
This conclusion preserves each local group cut; it does not admit every
word of the global totals without those cuts.

For an ordinary source set $u_i=(18-C)w_i+2$, which is odd. Then
$Y_i=18w_i+1=x_i$, and the original $G_i$ is allowed at clock zero.
Its numerator from (8) is
$18\,3^{2L}d_s+2^A-3^K$, exactly the literal source numerator.
Thus this enlarged dictionary admits the identity target on every ordinary
source in the grammar. Its minimum is unchanged. A universal strict
consumer cannot be inferred from existence of these assignments.

## Complete rational tests and ordinary neighboring failures

The exact guard label words are

$$
\begin{aligned}
S_1&=(1,0,2,1,1,1,2,1,2,2,1,2,2,1,2,2,1),\\
S_2&=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1),\\
S_3&=2^{127}0^{52}.
\end{aligned}
$$

Their positive rational source points are reconstructed from their literal
words, without assuming integrality. At $C=29$, the complete smallest
odd anchor ranges in (5) are respectively
$-57,-55,\ldots,71$, $-35,-33,\ldots,61$, and empty. The last
real interval lies strictly between zero and one. No offset assignment
closes. Every positive odd $C\le17$ also fails all three guards when
its complete interval is tested. These are 27 further exact finite tests,
not a bounded-offset sample or an ordinary counterexample.

Two repairs on $S_1,S_2$ also have complete negative tests. Clock zero
has smallest complete anchor sets of 154 and 153 odd integers, with no
closed assignment. It therefore rejects the full variable-clock union.
Separately, group two or three consecutive nonzero source returns at a
time, retaining only the terminal run of ones and deleting the intermediate
offset seams. For each initial nonzero cut, partition consecutively into
these groups, with the final shorter group retained. All 62 such partitions
have no assignment at any power. Their complete anchor ranges, not a
preset integer bound, are enumerated. Grouped return maps are checked for
all cycles in their finite one-lap relation; monotonicity (3) is not assumed
for a grouped row. For these rational sources each boundary is a 2-adic
odd number. A positive exponent word between two such boundaries has odd
2-adic intermediates by backward recursion, so its exponents are the
uniquely prescribed valuations. Thus at most one decoded successor can
occur even for a grouped row; the evidence also checks this directly.
No arbitrary grouping theorem follows.

Ordinary input does not automatically continue a nearby displacement.
The exact open label windows $1011$ and $1012$ have boundary coordinates

$$
\begin{aligned}
&(173037,146000,82125,69293,58466),\\
&(664557,560720,315405,266123,336812).
\end{aligned}
$$

At their interior $s=1,l=1,L=0$ row, the rotation word is $221$,
with numerator 37. Write $q=q^{\rm rot}+2z$. Then

$$
\rho=37+64z'-162z,
\qquad \rho\in\{19,23,29,31,37,49\}. \tag{9}
$$

For $z=1$, its complete interval for $z'$ is $[9/4,87/32]$;
for $z=-1$, it is $[-45/16,-75/32]$. Neither contains an integer,
despite the positive ordinary target input. For $z=2,-2$, the unique
interval candidates produce numerators 33 and 41, neither literal.
The larger displacement $z=4\to z'=10$ does work locally, giving
numerator 29 and word $212$. This successful local repair prevents an
unwarranted uniqueness conclusion. It supplies no global strict target.
Grouping that row with its following nonzero return removes the
intermediate offset seam. For both displayed ordinary windows and each
$z\in\{-2,-1,1,2,4\}$, the complete two-row numerator interval still
has no literal output with the grouped counters. Thus the successful
single-row displacement is not continued by that particular repair.

The evidence recomputes the intervals, all decoder tests, the ordinary
source valuations, and native cycles for $3x-1$, $5x+1$, and negative
$3x+1$. The displayed source and target identities use positive unit
forcing explicitly. None of these checks transfers an exclusion to a
different native map.

## Remaining link to the cycle problem

The restricted offset consumer and its decision procedure are complete.
The exact missing input is a compatible target with strict rank. For the
one-lap construction, an output exponent at least three would lower the
block count of a binary source at the same $K,A$; primitive reduction
instead lowers $A-K$. A minimum comparison is another possible rank,
but must be proved on the selected target. An arbitrary powered target
does not inherit that one-lap block comparison.

Rotation and clock-zero identity close through ordinary integrality and
do not lower either source cycle. The neighboring holes and rational
failures do not rule out another assignment. Arbitrary grouping restores
the whole target numerator and its divisibility by $\Delta$, rather than
proving that divisibility for a different word. Selecting such a strict
target and covering source grammars outside the paired family remain open.
