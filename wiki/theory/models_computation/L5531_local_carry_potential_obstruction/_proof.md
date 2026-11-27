---
name: theory/models_computation/L5531_local_carry_potential_obstruction/_proof
desc: "Finite overlap languages, local flux inequalities, and exact Farkas certificates with their precise scope."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-26T21:06:12Z
---

# theory/models_computation/L5531_local_carry_potential_obstruction/_proof

Write a state as \(a=(e_a,k_a)\), with \(e_a\in\{1,2\}\)
and \(-2\le k_a<2^{e_a}\). Define

\[
d(a)=(-k_a2^{-e_a})\bmod3\in\{0,1,2\},\qquad
F(a,b)=\left(e_b,\frac{k_b+2^{e_b}d(b)}3-d(a)\right).
\]

The new carry is an integer in the same range as \(k_b\). Indeed
\(k_b+2^{e_b}d(b)\) is a nonnegative multiple of three, at most
\(3\cdot2^{e_b}-1\), so its quotient lies in
\([0,2^{e_b}-1]\); subtracting \(d(a)\) gives the required
range. For a length \(L+1\) row \(R\), let \(F(R)\) be the
length \(L\) row obtained from consecutive pairs.

## Language and inequalities

Fix one of the five parameter pairs in the statement. An exponent block
is permitted when it contains none of the specified forbidden contiguous
words. Start with all permitted initial state blocks

\[
I(e_0,\ldots,e_{L-1})
=((e_0,2^{e_0-1}-2),\ldots,(e_{L-1},2^{e_{L-1}-1}-2)).
\]

For a language \(\mathcal L\) of length \(L\) state blocks,
let \(\operatorname{Ext}(\mathcal L)\) be all length \(L+1\)
rows whose prefix and suffix of length \(L\) both belong to
\(\mathcal L\). Iterate

\[
\mathcal L\longmapsto
\mathcal L\cup\{F(R):R\in\operatorname{Ext}(\mathcal L)\}
\]

to its least fixed point. Termination is finite: there are only ten
states and at most \(10^L\) blocks. This construction preserves the
forbidden-word restrictions on exponent blocks, since \(F\) retains
the exponent of its second argument.

The variables are real functions \(h,f\) on this language and a
real function \(v\) on all exponent blocks of length \(L-1\).
Set \(h\) to zero whenever all carries in its argument are zero.
The remaining requirements, written with all variables on the left, are

\[
h(I(e))-v(e[:-1])+v(e[1:])\ge\mathbf1_{e_0=1}, \tag{I}
\]

for every permitted initial exponent block, and

\[
h(F(R))-h(R[1:])-f(R[:-1])+f(R[1:])\ge0, \tag{T}
\]

for every \(R\in\operatorname{Ext}(\mathcal L)\).

## Exact certificates

The retained [rational weights](evidence/assets/dual_certificates.json)
name each used row by its exponent block for (I), or its full state row
for (T). They contain no solver-specific variable numbering. The
[checker](evidence/main.py) regenerates the least language, verifies that
every named inequality belongs to its specified system, and adds the
inequalities with the displayed nonnegative rational weights. In every
case all coefficients cancel and the right side sums to one. Hence the
weighted inequality is \(0\ge1\), a contradiction.

| \(L\) | Forbidden words | Language size | Nonzero weights |
| ---: | --- | ---: | ---: |
| 2 | none | 84 | 12 |
| 3 | none | 648 | 27 |
| 2 | 11 | 70 | 34 |
| 3 | 111 | 602 | 201 |
| 3 | 111, 222 | 464 | 217 |

All verifications use integer and rational arithmetic. No floating-point
feasibility result or optimization solver is a premise of this proof.
The certificate is finite, author-recorded evidence; it is not an
independent examination or a kernel proof.

## Relation to cyclic trajectories

On an actual cyclic word, summing (I) makes the initial flux telescope,
so the total density is at least the number of exponent-one letters.
Summing (T) makes the transition flux telescope and makes that total
nondecreasing. A zero-carry row would instead have total density zero.
Thus the proposed conditions would provide an obstruction to reaching a
zero-carry row for words containing an exponent one.

The conditions are stronger than that desired global conclusion. Local
overlap closure can admit configurations not reached by any common-time
cyclic trajectory; initial inequalities are imposed without a
positive-conductor restriction. The finite refutations do not exclude
potentials depending on a larger neighborhood, actual reachability,
height, or the full word. They decide only the five displayed repairs.
