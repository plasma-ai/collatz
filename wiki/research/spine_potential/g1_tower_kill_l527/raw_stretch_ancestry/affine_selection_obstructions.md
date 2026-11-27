---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/affine_selection_obstructions
title: Exact limits of affine source selection
desc: A non-source dual, a formal H1 real-mass control and a positive-pole sign-cone obstruction delimit the selected-class construction without refuting its actual-orbit supplier.
created: 2026-10-29T07:20:00Z
updated: 2026-10-29T07:20:00Z
---

# Exact limits of affine source selection

These are author-recorded counterexamples to specified supplier steps,
not counterexamples to L527. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|one-sided selected-class construction]]
states the surviving actual-orbit gap. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/signed/_index|exact replay]]
checks the finite algebra and retained forms.

## A short dual outside every source-evaluation span

Use the literal prefix
$F=1+Az^2+Bz^{10}+O(z^{30})$, where
$A=2(2^r-1)$, $B=2^{r+1}$ and even $r\geq2$, at $n=8,N=14,T=3$.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/prefix_preserving_lifts|complete anchor-index calculation]]
already retains its large linear index and free cubic anchor.
In the homogeneous correction kernel, row $8$ is

$$
 \sum_{j=1}^4j x_{j,6}
       +A\sum_{j=1}^4\binom j2 x_{j,4}=0.
$$

Thus $\phi(x)=\sum_j\binom j2x_{j,4}$ is an integer-valued
functional with a representative
$-A^{-1}\sum_j jx_{j,6}$. It is nonzero: the contact form
$z^4(X-1)^2-Az^6(X-1)$ has $\phi=1$. In coordinates
$y_{j,a}=\rho^ax_{j,a}$, that representative has Euclidean norm
$\sqrt{30}/(A\rho^6)$. The Euclidean covering radius of the integer
kernel is therefore at least $A\rho^6/(2\sqrt{30})$: a real point
with half-integral $\phi$ is that far from every integer-kernel point.
The weighted $\ell^1$ covering radius is at least as large.

Nevertheless the cubic anchor has $t=\chi=1$ and zero correction:

$$
 Q=1+A^3z^6-3X+3X^2-X^3,\qquad Q(z,F)=O(z^{14}).
$$

Nor is $\phi$ in the span of source-evaluation functionals. The form

$$
 (3z-2)\bigl(z^3(X-1)^2-Az^5(X-1)\bigr)
$$

has normal degrees and contact at least $15$, and every $Q_j(\rho)=0$,
but $\phi=3$. Every evaluation $Q\mapsto Q(\rho,-C')$ vanishes
on it, for arbitrary real or complex $C'$. This refutes a literal-only
classification of all short duals by source values. The growing $r$
also changes the finite source and early coefficient price; no cofinal
fixed-source H1 counterexample is asserted.

Dividing a row of $(M,-b)$ by any common divisor leaves the set
$\{(x,t)\in\mathbb Z^{U+1}:Mx=tb\}$ identical. It therefore leaves
the full anchor image, kernel, dual and selected cosets unchanged.
Dividing only $M$ changes the equation. Row normalization can assist
computation, but cannot erase this obstruction.

## Formal H1 does not supply the ordinary real-mass bound

Put $\beta=\log_2(3/2)$, $O_1=16$,
$O_{j+1}=\lfloor3O_j/2\rfloor$,
$q_j=\lfloor\beta O_j\rfloor$, and $q_0=1$. Take the literal word
with first block $(r_0,d_0)=(1,16)$ and subsequent blocks

$$
 r_j=q_j-q_{j-1},\qquad d_j=O_{j+1}-O_j.
$$

Its coefficients are

$$
 F=1+\sum_{j\geq1}(2^{q_j}-2^{q_{j-1}})z^{O_j}.
$$

The weighted events $a_j=(2^{q_j}-2^{q_{j-1}})\rho^{O_j}$ eventually
lie in $[1/4,1]$: the first part is in $(1/2,1]$ and the preceding
power contributes an exponentially small amount. Thus
$S_n=\Theta(\log n)$, although each coefficient comes from the
literal cumulative power-of-two staircase.

This word satisfies positional full H1. Its run starts are
$c_j=O_j+q_j$, and

$$
 3d_j-2c_j=-(1/2+2\beta)O_j+O(1)
$$

strictly decreases eventually. The next gap is
$r_{j+1}=\beta d_j+O(1)$ and the next depth is
$d_{j+1}=3d_j/2+O(1)$. Its exit clearance
$Q_j=3d_{j+1}-2r_{j+1}$ tends to infinity. No intervening even time
is pd; within a run the score decreases by five per step, and every
pd residual depth is at least $Q_j/5-O(1)$. These minima tend to
infinity, not just along a selected subsequence.

For a positive real branch trajectory with fixed $C>1$, its companion
at the start of run $j$ is

$$
 y_j=\frac{C+S_{O_j+1}}{2^{q_j}\rho^{O_j}}=\Theta_C(j).
$$

Odd branches increase it and even branches decrease toward the next
positive minimum, so this real branch trajectory diverges. It is not
an ordinary integer realization. Such a realization would require
$y_j\geq2^{d_j}$, hence

$$
 C\geq2^{d_j-1}-S_{O_j+1}\longrightarrow\infty,
$$

which excludes every fixed source. Independently L10463 excludes its
divergent real mass on a divergent ordinary orbit. Thus polynomial real
growth divided by a state tending to infinity does not by itself prove
weighted coefficient decay; ordinary integrality supplies the repair.

Even keeping the full growing positive anchor baseline does not repair
the coarse real-error estimate on this word. A fixed integer has a
bounded number of representations as a sum of at most four of the
$O_j$: the largest summand lies in $[l/k,l]$, which contains boundedly
many Hadamard-spaced support points, and induction handles the rest.
Therefore the weighted coefficients of $F^k$, $k\leq4$, are uniformly
bounded. Every sufficiently large window $[n,2n-2)$ contains an $O_j$
and a $3O_j$. At their respective linear and cubic nonzero rows,
$Mx=b$ forces $\|x\|_w\geq c>0$. But the coarse bound uses
$M_C(n)\geq S_n^4$ while the full baseline is $O_C(S_n^s)$,
$s=1$ or $3$. Their ratio diverges. This is a failure of the
analytic-only supplier, not of its repaired actual-orbit version.

## The coefficient-sign cone can be empty

The literal periodic word $0\,11\,0\,11\cdots$ has
$F=1/(1-2z^2)$ and finite real value $9$ at $\rho$.
Suppose a normal form has a nonzero odd anchor and all coefficients of
each $Q_j$, $j\geq1$, have sign $(-1)^j$. If $N>d+8$, multiplying
$Q(z,F)$ by $(1-2z^2)^4$ gives a polynomial of degree at most $d+8$
and order at least $N$, so it is zero. Let $J$ be the largest index
with $Q_J\ne0$. At the positive pole $1/\sqrt2$, its one-sign
coefficients imply $Q_J(1/\sqrt2)\ne0$. Its pole of order $J$
cannot cancel with lower powers. This contradiction proves that the
cone is empty, independently of any LP calculation.

The control has dyadic source $C=-9$ and bounded pd depths. It does
not refute the actual positive H1 supplier. Its best immediate repair
allows a small harmful contribution: for $2k\leq n-2$,

$$
 Q_1=-1+2^kz^{2k},\qquad
 Q_0=\sum_{i<k}2^iz^{2i},\qquad Q_2=Q_3=Q_4=0
$$

is an integral form of infinite contact with weighted correction
$(8/9)^k\to0$. At any positive probe source,
$Q(\rho,-C)=(1-(8/9)^k)(C+9)>0$. The probe is not an infinite
ordinary realizer. This repair explains why an asymmetric sign budget
is preferable to requiring the full coefficient cone.

## Source functionals and the exact exclusion direction

If an integer $C'>0$ satisfies $F(\rho)=-C'\pmod {2^N}$, then
$3^dQ(\rho,-C')/2^N$ is integral on the affine relation lattice.
A paid sign-and-size certificate excludes that $C'$. This is a
one-way implication; it does not classify all short duals or construct
an affine point from a lower bound on least realizers.

For example, under a common polynomial envelope, additional estimates
$t\leq2^{\nu n+o(n)}$ and relative coarse correction
$e\leq2^{-\eta n+o(n)}$ exclude $C'\leq2^{cn}$ for every fixed

$$
 c<\min\left(\frac{\eta}{4-s},\frac{2-\log_2 3-\nu}{s}\right).
$$

The strict inequality absorbs the unspecified $o(n)$. A polynomial
factor alone cannot absorb an arbitrary $o(n)$. The weighted consumer
does not require such an exponential correction rate and therefore
does not itself prove this stronger conclusion. Precision $N$ controls
$N$ shortcut parity letters, not necessarily the longer clock encoded
by all coefficients through odd coordinate $N$.
