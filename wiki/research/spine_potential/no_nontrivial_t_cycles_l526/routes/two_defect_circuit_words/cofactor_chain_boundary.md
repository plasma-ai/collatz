---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/cofactor_chain_boundary
title: What the integral cofactor chain retains
desc: |
  The exact circuit-entrance cofactor equations form the classical
  cyclic chain matrix. Its Smith form has only one nontrivial
  invariant factor, the full conductor. Linear elimination alone
  supplies no independent congruence to remove the defect-count loss.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# What the integral cofactor chain retains

**Standing.** Author-recorded derivation and assessment by Plasma AI,
tier 0. The exact chain equation is classical; its source interface is
given below. No bound uniform in the number of circuits or exceptional
circuits is proved.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral
entrance argument bounds every fixed defect count]] but loses an
exponential factor in that count. One proposed repair is to retain all
integer entrance cofactors jointly, instead of replacing each by a
scalar height bound. This note identifies exactly what the linear
part of that repair says.

## Exact chain and its invariant factor

Let m>=2 circuits have parameters (k_i,h_i), with k_i,h_i>=1 and
indices read cyclically. At an actual odd cycle entrance x_i put

```text
x_i+1=2^k_i c_i.
```

The exact circuit map in the coordinate y=x+1 is

```text
y_(i+1)=(3^k_i/2^(k_i+h_i))y_i+1-2^(-h_i).
```

Consequently the integer cofactors satisfy

```text
2^(h_i+k_(i+1)) c_(i+1)-3^k_i c_i=2^h_i-1.          (1)
```

Write a_i=3^k_i, b_i=2^(h_i+k_(i+1)), and t_i=2^h_i-1.
The matrix C of (1) has -a_i on the diagonal and b_i in column
i+1 modulo m. Put K=sum k_i, A=sum(k_i+h_i), and
Delta=2^A-3^K. Then

```text
det C=(-1)^(m-1) Delta.                               (2)
```

Only the diagonal and the cyclic off-diagonal permutations contribute.
Delta is nonzero, since a positive power of 2 is not a positive power
of 3.

Two (m-1)-minors are particularly simple. Rows 0 through m-2
with columns 0 through m-2 give the upper triangular determinant
product_(i<m-1)(-a_i), a signed pure power of 3. The same rows
with columns 1 through m-1 give the lower triangular determinant
product_(i<m-1)b_i, a pure power of 2.
Their greatest common divisor is 1. Hence the greatest common
divisor of all (m-1)-minors is 1.

The determinantal-divisor characterization of Smith normal form
therefore gives

```text
Smith(C)=diag(1,...,1,|Delta|),
Z^m/C Z^m is isomorphic to Z/|Delta|Z.                 (3)
```

In particular the integer solvability condition on t is one class
vanishing in this cyclic quotient. It is not m independent
congruence obstructions. Modulo 2, (1) already forces every integral
c_i to be odd.

## What this does and does not add

The joint linear equations retain the entire fixed circuit itinerary.
Their unique rational solution is C^(-1)t. Formula (3) says that
performing unimodular row and column elimination alone cannot extract
additional invariant congruences independent of the full conductor.
Changing the cyclic base point changes the representative test, not
the quotient's invariant factors.

This is not an impossibility theorem for arithmetic use of the chain.
Size inequalities, correlations between parameters, or restrictions
on actual itineraries might still be decisive. However, retaining
the c_i as new variables, deriving (1), and eliminating them does
not itself give such a restriction or improve the exponential
defect-count bound.

The chain matrix is the one in
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons–de Weger's
version 1.44, Sections 2.1 and 2.2]], with h_i denoted ell_i and
c_i denoted a_i there. Those sections of the held transcription
were read for the comparison. The chain, determinant and Smith
calculation used here have been derived above. The source is the
authors' 2010 revision of a refereed 2005 paper; those editions
were not identified with each other or independently compared.
No later bound in that source is a premise here.

## Failed repair and the next obligation

The intended repair was a new joint integrality constraint strong
enough to remove the exponential loss in the number of defects.
Its linear version returns the classical chain and the single
conductor quotient (3). It leaves the hardest link unchanged.

Reopening this angle requires an explicit estimate or itinerary
restriction beyond linear elimination, with its dependence on m
and the exceptional-circuit count displayed. Another formulation
of the same chain, or a finite increase in the excluded defect
count, does not supply that input. The existing fixed-defect
theorem remains at its stated scope; unrestricted defect count
and the full cycle target remain open.
