---
name: theory/models_computation/pair_trace/L10722_native_phase_confinement/_proof
desc: "A monotone lift gives at most L plus one words, and the original integer source supplies the finite count."
tags: []
sources: []
created: 2026-10-29T10:20:00Z
updated: 2026-10-29T10:20:00Z
---

# theory/models_computation/pair_trace/L10722_native_phase_confinement/_proof

## Phase recurrence

Use the parameters of the statement. Since the carries are positive and
bounded and $\beta=P/Q>1$, the series defining $\theta$ converges. Direct
iteration of the affine recurrence gives

$$
r_n=\sum_{j\ge0}\frac{c_{n+j}Q^j}{P^{j+1}},\qquad
\frac{c_0}{P-Q}\le r_n\le\frac{c_1}{P-Q},\qquad
r_{n+1}=\frac{Pr_n-c_n}{Q}.                         \tag{1}
$$

For a finite window, these last affine relations and positive phases are
the specified compatibility hypotheses. They do not assert an infinite
ordinary continuation of that finite source.

## Word count inside the band

Enclose the finitely many phases in a half-open interval $J=[a,a+l)$ with
$0<l<\Delta/P$. Such an interval exists even when the given enclosing
interval is closed. Put $F_i(r)=(Pr-c_i)/Q$ and
$D_i=J\cap F_i^{-1}(J)$ for $i=0,1$.

The two preimage hulls have length $Ql/P$ and their left endpoints differ
by $\Delta/P$. Hence $D_0$ lies strictly to the left of $D_1$. For
$r\in D_0$ and $r'\in D_1$,

$$
F_1(r')-F_0(r)=\frac{P(r'-r)-\Delta}{Q}<0.           \tag{2}
$$

Their images have the reverse order inside $J$. The two possible outputs
at a common point differ by $\Delta/Q>l$, so at most one carry can keep
both phases in $J$.

Prescribe $G=F_0$ on $D_0$ and $G=F_1+l$ on $D_1$, and extend these
prescriptions by $G(r+l)=G(r)+l$. They are nondecreasing within each
domain. Across the gap between $D_0$ and $D_1$, the added $l$ makes the
second output larger. Across the period boundary, (2) makes the next
$D_0$ output larger. These assertions also cover an empty domain. Fill
the remaining gaps by a nondecreasing extension, equivariant by $l$.
Thus $G$ is a nondecreasing degree-one lift on the line.

If a point survives for $j$ steps inside $J$, induction gives

$$
G^j(r)=r_j+lN_j(r),\qquad
N_j(r)=\left\lfloor\frac{G^j(r)-a}{l}\right\rfloor,   \tag{3}
$$

where $N_j$ counts its $c_1$ carries. The iterate $G^j$ remains
nondecreasing and of degree one. On the half-open interval $J$, its
integer-valued floor $N_j$ takes at most two consecutive values and is
nondecreasing. It has at most one threshold. A word of length $L$ is
recovered from the successive differences of $N_1,\ldots,N_L$.
Their at most $L$ thresholds split $J$ into at most $L+1$ word classes.
Consequently there are at most $L+1$ words whose $L+1$ phases stay in $J$.
This argument includes threshold endpoints through the half-open convention.

## Distinct original integers

Set $k=\log_Q\beta$ and

$$
L=\left\lceil\log_Q\theta+(n_0+N)k\right\rceil.       \tag{4}
$$

Since $\theta\beta^{n_0}=x_{n_0}+r_{n_0}>1$, the exponent in (4)
is positive and $L\ge1$. If $L\ge N$, then
$N\le2L+1$ is immediate. Otherwise there are $N-L$ length-$L$ factors
whose $L+1$ phase positions all lie in the window. Any prescribed factor
fixes its initial integer $x_n$ modulo $Q^L$: its affine equation has
coefficient $P^L$, invertible modulo $Q^L$. The associated values are
distinct because $P>Q$ and every carry is positive. Moreover

$$
0<x_n<\theta\beta^{n_0+N}\le Q^L.                    \tag{5}
$$

There is at most one of these integers in each residue class modulo
$Q^L$. The word count therefore gives $N-L\le L+1$ in the remaining
case as well. Since $L\le\log_Q\theta+(n_0+N)k+1$,

$$
N(1-2k)\le2kn_0+2\log_Q\theta+3.                   \tag{6}
$$

The hypothesis $P^2<Q^3$ says exactly $k<1/2$, so division proves the
bound. Eventual confinement would fix $n_0$ and $\theta$ while allowing
$N$ to be arbitrarily large, a contradiction.

The same proof gives the finite-window version. Equivalently its numerator
can be written $2\log_Q(x_{n_0}+r_{n_0})+3$. A formal continuation used
to choose a compatible phase for a finite fixture is not claimed to be
the actual future of the ordinary integer after that fixture ends.

## Scope and controls

The ordinary integer assumption enters (5) and the one-residue count.
A 2-adic source has no such ordered size bound; arbitrary real phases have
no such congruences. Choosing a new integer realizer at each horizon does
not give the fixed $\theta$ needed for the infinite conclusion.

All three families $(9,8,5,7)$, $(243,128,251,287)$,
$(2187,2048,2363,2491)$ and the control $(5,4,1,2)$ satisfy $P^2<Q^3$.
The $3x-1$ cycle $5,7,10$ has native recurrence $8x'=9x-5$ at $x=5$.
It violates both positive carry and distinct increasing values, so the
argument does not exclude it. For $5x+1$ the conclusion concerns only
this confined native class. The fair quarter mean is greater than its
geometric mean $(5/4)^{1/8}>1$; the decay needed by the full fixed-cut
consumer is absent. No divergent five-map orbit is assumed.

This is an author-recorded proof. The universal conclusion is not a
consequence of a finite word census.
