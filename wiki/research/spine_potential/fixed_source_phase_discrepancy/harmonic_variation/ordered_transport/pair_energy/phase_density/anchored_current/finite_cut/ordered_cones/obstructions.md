---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/obstructions
desc: "Projective residue ambiguity, exact ordered-product prices, and a zero-total obstruction delimit the repaired cone."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/obstructions

***

## Homogeneous consistency does not force residue stabilization

For a length-$b$ parity word, $2^bx_b=3^ox_0+c$ gives inverse residue
$\rho_b=-c3^{-o}\pmod{2^b}$. A homogeneous row in the residue kernel,
evaluated on actual integer endpoints, is divisible by $2^b$; if its
weighted absolute price is below $2^b$ its value is zero. This elementary
observation is not a prohibition on proving both smallness and nonzeroness
from additional divergence hypotheses.

The proposed stronger stabilization assertion fails on the infinite tape
$00\,111\ldots$. Its 2-adic endpoint vector is $(-4,-2,-1)$.
The positive forced real vector $y=(4,2,1)$ corresponds to center 8, and
$r_b=(2^b-4,2^b-2,2^b-1)$. For every integer row $g$,

$$
g\cdot r_b=2^b\sum g-g\cdot y.
$$

Therefore every congruence row with $\sum|g_i|y_i<2^b$ is zero-valued on
$y$ at every scale. Nevertheless $r_b$ never stabilizes and $y$ is not
proportional to $r_b$. Even $3\sqrt{2^b}\max y<2^b$ holds for $b\ge8$.
The exact hyperplane $r_b^\perp$ contains the short vector $(1,-3,2)$,
but every independent row outside its span has $y$-price at least $2^b$.
A bound on the product of successive minima gives no bound on each minimum.
This forced real trajectory is not the ordinary positive orbit of four.

Here is the exact projective repair, at author standing. For nonzero
$q\in\mathbb Z_2^n$ and fixed $y\in\mathbb R_{>0}^n$, require that every
$g\in\mathbb Z^n$ with $q\cdot g\equiv0\pmod{2^b}$ and
$\sum|g_i|y_i<2^b$ has $y\cdot g=0$. This holds for an unbounded sequence
of $b$ if and only if

$$
y=cv,\qquad q=\alpha v,\qquad c\ge2^{v_2(\alpha)},
$$

where $v$ is a primitive positive integer vector and
$0\ne\alpha\in\mathbb Z_2$. In that case it holds at every scale.
For proof, set $K=\lfloor\sqrt{2^b}\rfloor$. On every pair of coordinates,
the $(K+1)^2>2^b$ sums $a q_i+d q_j$ give a nonzero congruence relation
with coefficients at most $K$. Its price is eventually below $2^b$,
so consistency forces a rational ratio $y_i/y_j$. Thus $y=cv$.
If $v_jq_i-v_iq_j\ne0$, every relation orthogonal to $y$ on that pair is
a multiple of $(v_j/d,-v_i/d)$, $d=\gcd(v_i,v_j)$. Its nonzero multiplier
must have size at least a constant times $2^b$ to satisfy the congruence.
This contradicts the same square-root witness. All cross products vanish;
Bezout for primitive $v$ gives $q=\alpha v$ with $\alpha\in\mathbb Z_2$.
Writing $s=v_2(\alpha)$, for $b>s$ the kernel is exactly
$v\cdot g\in2^{b-s}\mathbb Z$. If $c\ge2^s$, a nonzero value has absolute
size at least $2^b$. If $c<2^s$, represent $2^{b-s}$ using one coordinate
of $v$, with a bounded remainder paid by a fixed Bezout vector. This gives
price $c2^{b-s}+O(1)<2^b$. For $b\le s$ the claimed sufficiency follows
from $\min y_i\ge2^s\ge2^b$.

An affine anchor removes the ambiguity. Append a constant coordinate 1
to both $q$ and $y$. Centering each residue in $[-2^{b-1},2^{b-1}]$,
the row subtracting that integer constant has price below $2^b$ for
large $b$, so forces equality to the fixed $y_i$. Alternatively one odd
transition $2q_{i+1}-3q_i=2y_{i+1}-3y_i=1$ in the projective form gives
$\alpha D=cD=1$. Here $D=2v_{i+1}-3v_i$ is positive odd and $c\ge1$,
so $D=1$ and $c=\alpha=1$. The counterexample has no odd transition
among its first three samples; including the next sample gives the cheap
row $x_2-x_3=-1$. This remains a fixed-window characterization, not a
quantitative estimate for growing windows.

## Two centers do not add future information

Write finite affine prefixes $x_t=\lambda_tm+c_t$. For rows $f,g$, put
$A(g)=\sum g_t\lambda_t$, $C(g)=\sum g_tc_t$ and
$U(g)=C(g)-\tau A(g)$, where $\tau$ is the future center increment.
Then exactly

$$
A(f)U(g)-A(g)U(f)=A(f)C(g)-A(g)C(f).
$$

The tail cancels. After clearing prefix denominators this is the
determinant of the complete source forms, a finite rank test. Two
zero-valued source forms at $m$ both lie on $C=-mA$, so their determinant
vanishes even after separate content removal. This identity supplies no
additional future constraint.

## Ordered products retain a price or lose the source

For distinct actual endpoints, the nonzero Vandermonde product
$V=\prod_{i<j}(x_j-x_i)$ has

$$
v_2(V)=\sum_{i<j}\operatorname{LCP}(e_{i+\cdot},e_{j+\cdot})
=\sum_{\ell\ge1}\#\{i<j:\text{their length-}\ell\text{ factors agree}\}.
$$

Indeed common parity branches divide an endpoint difference by two and
multiply it by an odd number at each step; after exactly $v_2(x_j-x_i)$
steps the parities differ. The real bound $|V|<X^{n(n-1)/2}$ for
$X=\max x_i$ supplies no excess valuation. At $(m,H)=(27,22),(27,55),
(31,22),(31,55),(77671,100)$ the valuation and odd-part bit lengths are
$(329,1395),(1653,11619),(287,1521),(1597,11647),(5945,117956)$.
At 27/31 and $H=100,200$, repetition makes the product zero. These data
do not refute a source-dependent estimate restricted to divergence.

For odd input times $b_i$, the reduced centers
$\Theta_j=m+\sum_{i<j}2^{b_i}/3^{i+1}$ are increasing. Their difference
$\Theta_j-\Theta_i$ has reduced denominator $3^j$ and numerator valuation
$b_i$: the last summand supplies nonzero residue modulo three and the
first supplies the unique least binary valuation. For $j=0,\ldots,s$ the
Vandermonde denominator is therefore $3^{\sum_{j=1}^s j^2}$ and its
numerator valuation is $\sum_{i=0}^{s-1}(s-i)b_i$. The denominator cannot
be omitted. Every difference is independent of $m$, so this normalization
also discards ordinary-source information. Synthetic negative-pole words
have the same positivity. The open input is a collision-price bound using
the actual source, not merely these identities.

## Zero-total ordered signs fail on the native families

For $a_j=C_jr^j/P$, choose $L$ with $r^LC_{\max}<C_{\min}$.
Then $S_j=\sum_{i<L}a_{i+j}$ is strictly decreasing. If $M\ge L$,
a nonzero row $u$ of total zero, all proper prefix sums $p_j\ge0$, and
$\sum_j u_ja_{i+j}=0$ for $i<M$ would give

$$
0=\sum_j u_jS_j=-\sum_jp_j(S_{j+1}-S_j)>0.
$$

The opposite one-sign orientation fails identically. The three native
families permit $L=3,1,1$ respectively. This exact obstruction is repaired
by L10715's positive total and nonpositive proper prefix sums; merely
enlarging a search in the zero-total cone cannot repair it.

## Restricted dyadic-sign extension

For $t_n=\eta\prod_j\epsilon_j^{\operatorname{bit}_j(n)}$, with
$\epsilon_j\in\{\pm1\}$, every $\epsilon_k=1$ gives a prefix square of
length $2^{k+1}$. Code the signs by two fixed nonempty shortcut words
and start at a fixed symbol suffix $a$. With $q=2^k>a$, let $h$ be the
parity length of the first $q$ symbols and $c$ that of the first $a$.
The suffix agrees with its $h$-shift for at least $h-c$ bits, so
$2^{h-c}\mid x_h-m$. Meanwhile $x_h+1\le(3/2)^h(m+1)$.
If positive signs occur infinitely often, these inequalities force an
actual return for large $h$, contradicting divergence. A fixed interior
code position can first advance to a boundary.

If positive signs occur only finitely often, choose $K$ after them.
Then $t_{2^Kn+r}=t_r(-1)^{\operatorname{popcount}(n)}$.
The tail is a fixed two-word morphic Thue code with a fixed suffix,
so its exclusion is conditional on
[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_index|L10712's author-recorded shifted morphic theorem]].
The finite combinatorial test checks all seven-level sign choices,
three suffixes, unequal code lengths, and all three-level initial sign
choices followed by negative signs. No general automatic-tape or
arbitrary-switching conclusion is asserted.
