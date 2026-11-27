---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets
desc: Paid constant dilation, exact dual-phase obstructions and the failed generic positivity implications for the actual Padé kernel.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/positive_cosets

***

The positive-coset route to L527 needs an actual integer Padé pair with a
nonvanishing original-bank evaluation and a norm below its proved dyadic
precision. [[theory/g1_tower/L3449_paid_positive_coset/_index|L3449 supplies a finite positive-cone consumer and a paid constant-dilation theorem]]. The unresolved
arithmetic input is a cofinal bound for the actual affine displacement and
covering radius, at windows whose prefix costs are simultaneously affordable.
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|The integral-image argument]] is an additional repair that
reduces the actual two-dimensional evaluations before imposing their norm.

## The exact paid criterion

For $x=2/3$, $Q(0)=h>0$, put
$\tau=\sum_{j\geq1}|q_j|x^j$ and
$F_D=\sum_{n\leq D}c_nx^n$. Integral contact with $L>D$ gives
$P=[Q\Phi]_{\leq D}$. Thus $\tau<h$ makes both evaluations
positive without requiring convergence of the infinite real series. For the
one original bank and prefix $(S,T,E,d)$,

$$
 \log_2M\geq e-D\log_23-\log_2(h+\tau)
 -\log_2\left(F_D+\frac{3^d(E+3^S)}{2^T}\right).    \tag{1}
$$

For the actual weighted homogeneous lattice, let $a$ be the l1 mass of
the nonconstant perpendicular representative at constant $h_0$, and
$R=\tfrac12\sum\|b_i^*\|_1$. If $a<h_0$, multiply that actual
coset by $k=\lfloor R/(h_0-a)\rfloor+1$, then use nearest-plane
rounding. It gives $h=kh_0$, $\tau\leq ka+R<h$, and pays
$\log_2(2h_0)+\log_2(1+R/(h_0-a))$ in (1).
The theorem uses a radius itself, not a product of successive minima.

For binary tapes, $F_D\leq19683/18659$. At $L/D\to9/5$,
bounded $h_0$ and a uniform $a/h_0<1$, a radius with exponential
rate below $9/5-\log_23$ suffices. The radius need not tend to zero.
Neither that rate nor its arbitrary-H1 analogue is proved.

The exact evidence retains nine finite dilations. For binary
$(D,L)=(80,157),(160,309),(160,317)$, the certified constants are
respectively 396, 1171, and 1800439301. All three final pairs are positive
and satisfy $|A|+243|B|<2^L$. The last case has a valid l1 displacement
bound although the stronger Euclidean sufficient real-gap condition fails.
The nonword control at $(80,145,8)$ starts at $h_0=3$, needs a
certified constant greater than $2^{195}$, and fails the norm test.
The returned small coefficients for any one basis are only upper certificates.

The restricted binary windows $(160,289,16)$ and $(320,577,32)$
also have verified constant-one cone representatives and exact Euclidean
covering certificates. At the same $(D,L)$ without the low-coordinate
restriction, retained constant-one representatives still have $\tau<1$.
No covering verdict is inferred for those unrestricted witnesses from a
saved numerical radius without its original basis.

## Shortest duals are not bank evaluations

[[theory/g1_tower/L3452_nonbank_shortest_dual/_index|L3452 refutes the universal shortest-bank-type classification]] in the actual homogeneous binary kernels
$(160,289,16)$, $(320,577,32)$, and a nonword control kernel
$(80,145,8)$. A nonbank vector is strictly shorter than every integral
dual in the rational span of the two evaluation columns. In the latter two
windows its norm equals an exact Gram-Schmidt lower bound for the whole dual.
Thus a shortest-dual argument cannot assume that all short functionals encode
a rational bank.

There is a narrower useful repair. For a dual vector $u$, every point of
the affine coset $t+\Lambda$ satisfies

$$
 \|t+v\|_1\geq
 \frac{\operatorname{dist}(\langle u,t\rangle,\mathbb Z)}{\|u\|_\infty}.
$$

The numerator, its phase on the particular coset, matters. The retained control
phase gives a lower bound greater than $2^{192}$, obstructing constant
three. The binary phases do not produce such an obstruction. This does not
bound all other dual vectors or prove a cofinal radius estimate.

## Real-gap hypotheses cannot be omitted

Even a nonempty integral Padé kernel need not meet the positive coefficient
cone. For $\Phi=1+X^2+4X^4$, $D=3$, $L=5$, the order-four
equation forces $q_2=-4q_0$. Thus every $q_0=h>0$ has
$\tau\geq16h/9>h$. The explicit pair
$Q=1-4X^2$, $P=1-3X^2$ verifies nonemptiness.

There is also a single infinite counterexample to a generic sparse real-gap
principle. Set $a_1=16$, $b_k=2a_k+1$,
$a_{k+1}=b_k^2$, and let $u_k$ be the least odd integer at least
$(3/2)^{a_k+1}$. Define

$$
 \Phi=1+\sum_{k\geq1}
 \left(2^{2k-1}X^{a_k}+2^{2k}u_kX^{b_k}\right).
$$

Its support gaps strictly increase; their logarithm divided by the preceding
position tends to zero. The exact valuations of successive nonzero coefficients
are $0,1,2,\ldots$. Its real value at $2/3$ converges, since both
terms of pair $k$ are bounded by a fixed multiple of
$2^{2k}(2/3)^{a_k}$.

Choose $L=b_k+1$ and the unique $D$ with
$3^D\leq2^{b_k-\lfloor\sqrt{a_k}\rfloor}<3^{D+1}$.
For all sufficiently large $k$, $a_k+1$ plus every preceding
support position is at most $D<b_k$. In the contact equation at
$b_k$, all preceding support positions other than $a_k$ would
require a coefficient beyond $D$. It follows that
$q_{a_k+1}=-2u_kq_0$, so $\tau\geq2h$.
The pair with $Q=1-2u_kX^{a_k+1}$ and truncated numerator satisfies
the whole contact window. The first two exact windows are $(18,34)$ and
$(1353,2180)$.

This construction changes the odd coefficient factors and does not have the
actual reset coefficient law. It also does not have subexponential coefficient
growth. It refutes only a principle using the stated support gaps, valuations
and real convergence.

A stronger rational-bank control retains the affine support
$e_j=2j^2+7j$, exact valuations $j$, and subexponential coefficients.
Its explicit construction and telescoping proof are in
[[theory/g1_tower/L3452_nonbank_shortest_dual/_proof|L3452]]. Its coefficients
satisfy $2^ja_j<2^{5j+11}$, and its dyadic value is $-243$.
The real tails immediately before successive support points are unbounded;
within a zero interval they vary by the factor
$(3/2)^{e_{j+1}-e_j-1}$. These qualitative tail swings do not exclude
a rational bank. Its odd factors $a_j\ne1$ mark exactly where it fails
the gap-one reset law.

In particular this control cannot have cofinal contact
$L=\lfloor9D/5\rfloor+1$, $Q(0)=1$,
$q_1=\cdots=q_{\lfloor D/10\rfloor}=0$, and
$\operatorname{height}(P,Q)=\exp(o(D))$: the zero initial segment makes
$\tau\leq3H(2/3)^{\lfloor D/10\rfloor+1}\to0$; its real
$F_D$ is bounded; (1) would contradict the fixed integer bank one.
An actual-toll estimate remains outside this obstruction.

## Growing least finite realizers do not imply positivity

The periodic reset pattern $d=1$, $g=2$ has recurrence
$M\mapsto(3M+3)/8$ and compatible rational bank $3/5$.
Its source is $\Phi=3/(1-4X)$, whose dyadic value at $2/3$ is
$-9/5$. If $L>D+1$, cross multiplication forces
$(1-4X)P=3Q$, hence $P(2/3)=-(9/5)Q(2/3)$. There is no pair
with both evaluations positive.

The least positive odd realizers for the first $k$ transitions are the
residues of $3\cdot5^{-1}$ modulo $2^{3k+1}$. They begin
$7,103,615,1639,26215,419431,2516583,6710887$ and tend to infinity.
Otherwise nested residue classes would contain one fixed positive integer
infinitely often, forcing it to equal $3/5$. This is an actual finite reset
control, but it is not H1. It refutes the generic converse from growing least
finite realizers to positive Padé pairs. The one-way integer norm bound remains
valid.

## Remaining work

The relevant arithmetic uses actual odd factors, actual homogeneous lattices,
and their affine phases. The live alternatives are a paid covering estimate
and a complete integral-image update with primitive residue guards. A small
dual product, formal nonrationality, a growing least finite realizer, or an
unbounded real-tail swing supplies neither. The target still needs a selector
for arbitrary H1, including shallow bursts, with every prefix cost paid at the
chosen windows.
