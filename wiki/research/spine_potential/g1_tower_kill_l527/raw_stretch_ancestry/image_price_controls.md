---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/image_price_controls
title: Full-basis obstructions and cheap evaluated-image repairs
desc: A literal four-term family separates full-basis height from two cheap image directions; a paid block repair fails at the dense original head.
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# Full-basis obstructions and cheap evaluated-image repairs

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|paid-image implication]]
needs one escaping pair or two independent affordable pairs. Controlling
every direction of the coefficient lattice is a stronger demand. The
following literal family distinguishes those demands exactly.

## Four coefficients with long necessary basis directions

Fix integers $L<m<n-L$ and prescribe

$$
F=1+2z^L+4z^n+8z^{n+L}+O(z^{n+m+1}).              \tag{1}
$$

These are complete unit-stretch coefficients: successive odd-run depths
are $L,n-L,L$, followed by a run long enough to leave the displayed
window empty. They have positive finite realizers and can be followed
by a formal tending-depth tail. No single infinite integer orbit is
asserted.

For $Q=\sum_{j=0}^nq_jz^j$ in the $n<k\leq n+m$ kernel, the
equations at $k=n+s$ are

$$
q_s=-2q_{s-L}\ (L<s\leq m),\qquad
q_{n+s-L}=-2q_s\ (1\leq s<L),\qquad
q_n=-2q_L-4q_0.                                  \tag{2}
$$

The coordinates $q_1,\ldots,q_L$ are independent free directions;
the last two sets in (2) occupy indices above $m$. Every spanning set
therefore contains a vector with one of those coordinates nonzero.
Following its recurrence chain through $m$ gives a coordinate of magnitude
at least $2^{\lfloor m/L\rfloor-1}$. Thus the last successive minimum
is at least that large, for either Euclidean or $\ell^1$ norm.
For fixed $L$, this defeats any full-basis bound depending only on the
four support events and a fixed polynomial factor in $n$.

Yet

$$
Q_0=1-4z^n,\quad P_0=1+2z^L,\qquad
Q_1=z^{m+1},\quad P_1=z^{m+1}(1+2z^L)
$$

are in the same kernel and have denominator coefficient norms $5$ and
$1$. The cap $m+1+L\leq n$ pays the entire second numerator.
At $2/3$ both pairs are positive for large $n$, and their ratios
are $(1+2q^L)/(1-4q^n)$ and $1+2q^L$, which differ. Hence their
evaluated pairs are independent. A long necessary basis direction does
not exclude cheap arithmetic escape.

Exact tests at $(L,n,m)=(2,64,51),(4,128,102),(8,128,102),(12,192,153)$
give lower exponents $24,24,11,11$ and sampled LLL maximum norm bit
lengths $27,27,14,14$. The two explicit norms remain $5,1$.
This is a counterexample to the stated sparse-event full-basis supplier,
not to an eventual theorem on every fixed H1 word.

## Repair a misaligned block, paying its entire head

If $F=U+z^bV+O(z^J)$, take

$$
Q=U-z^bV,\qquad P=U^2,\qquad
n=\max(\deg U,b+\deg V,2\deg U).
$$

Then $QF-P=-z^{2b}V^2+O(z^J)$, so contact is at least
$N=\min(2b,J)$. With positive $U(q),V(q)$ and
$q^bV(q)<U(q)$, the evaluated pair is positive. Its degree, every
coefficient of the original head $U$, and the full contact window must
all be paid.

For $U=1+2z^L$, $V=4+8z^{L+\delta}$, the norm is $15$.
The tests $(L,b,\delta)=(2,64,1),(8,128,3),(12,192,11)$ have
$(n,N)=(67,128),(139,256),(215,384)$ and give lower bounds on a
positive ordinary source $C$ of
$1{,}943{,}160$, $51{,}426{,}961{,}299$ and
$10{,}181{,}344{,}362{,}685$. These are obtained by the exact inequality
$2^N\leq A+CB$. The last window has $m=168$; using
$\lfloor4n/5\rfloor=172$ would cross the contact and is invalid.

This repair fails as a general supplier on the unit automatic support
$S_i=i^2/2+O(i)$. At a new support $b=S_i$, the entire preceding
head has degree $u=S_{i-1}$ with $u/b\to1$. The square construction
pays $n\geq2u$ and has $N\leq2b$, so

$$
N-(\log_2 3)n\leq(2-2\log_2 3+o(1))b<0.
$$

Deleting the old head would delete the original source. This is the exact
failure point of this block repair, not a prohibition on other dense-head
constructions.

## A staircase retains the right data but does not make elimination sparse

For the canonical literal series put $b_0=1$ and
$b_{k+1}=b_k+c_k$. Each $b_k$ is precisely the power of two recording
all preceding evens. For $B(z)=\sum b_kz^k$,

$$
zF=(1-z)B-1,\qquad B(2/3)=3-2C\text{ in }\mathbb Q_2.
$$

For $H=QB$ and $k>n$, $(QF)_k=H_{k+1}-H_k$. Thus a kernel
makes the full filtered staircase constant across its window. No raw
coefficient has disappeared. In the canonical five-map convention the
analogous value at $2/5$ is $1-2x_0$.

Counting only the staircase jumps does not bound correction costs.
For the automatic unit coefficients, exact Berlekamp--Massey elimination
modulo three through degrees $256,1024,4096$ has respectively
$19,41,86$ nonzero inputs but $159,666,2721$ nonzero discrepancy
updates, with recurrence orders $128,513,2049$.
This refutes the literal implementation claim of at most one update per
nonzero input; it is not an asymptotic lower bound for every algorithm.

At $n=128,m=115$ the exact scalar kernel nevertheless contains a
positive evaluated pair with coefficient norm below $2^{20}$ giving
$C\geq160{,}377{,}542{,}118$. It uses only the nonzero integer size
and contact $244$. The reconstructed $Q$ has all 129 coefficients
nonzero and is irreducible over $\mathbb Q$ in the finite factor test.
This finite dense-head success does not prove cofinal growth of the bound.

The surviving next construction retains the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|single-monomial formal staircase]],
and seeks a paid exact integral head coset. It does not price all basis
directions or equate input sparsity with few elimination steps. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|exact evidence]]
reconstructs all controls on this page.
