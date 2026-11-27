---
name: theory/g2_divergence/L4544_no_double_zero_rich_cover/_proof
title: "Richness without double zeros forces nonvertical-cover merger \u2014 argument"
desc: "Exact normalized transport in a finite nonvertical algebraic cover reaches identity when every word without consecutive zeros occurs arbitrarily late."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Richness without double zeros forces nonvertical-cover merger — argument

***

The statement is [[theory/g2_divergence/L4544_no_double_zero_rich_cover/_index|L4544]].

Use normalized synchronous states Y=A X+B, where A>0 is a rational
2-adic unit and B is 2-adically integral. For input e and actual output
delta=e+B modulo two,

    A'=3^(delta-e) A,
    B'=(3^delta B+delta-e A')/2.                  (N)

Call an input tape no-00-rich when every finite binary word with no
consecutive zeros appears arbitrarily late. It need not itself avoid
00 for the following implication.

**Proposition.** An exact state path on a no-00-rich input tape
inside a fixed finite union of nonvertical algebraic curves over Q
reaches (1,0). Thus a literal path merges. This uses a weaker richness hypothesis than word completeness. It does NOT classify every
00-avoiding tape, or vertical covers.

Here is an all-height proof. A generic transition sends a whole
irreducible curve to another retained irreducible curve. An input-one
cycle of length k with q output ones transforms

    A -> 3^(q-k) A,
    Z=B-A -> (3^q/2^k) Z+b_v.

Translate Z by its rational fixed point beta. The monomial A^i Z^j
then has eigencharacter (3^(q-k))^i (3^q/2^k)^j. Its 2-adic valuation
separates different j. If q!=k it also separates different i, so an
irreducible invariant nonvertical curve is Z=0 after translation.
If q=k the invariant polynomial has form Z^j R(A); irreducibility and
nonverticality give the same conclusion. Every such cycle therefore
lies on a line B=A+beta.

Let N be the number of irreducible components. A generic 1^N path has
a repeated component, hence lies on such lines; input-one transitions
and their inverses preserve this line slope. Input zero changes the
slope of a line B=alpha A+beta to alpha/2. Therefore

    U=1^N 0 1^N

cannot be read wholly by generic transitions. This word has no 00.
Nongeneric transitions have only finitely many rational source points,
because distinct irreducible curves have finite intersections. Hence
the states at the end of U belong to a finite set F.

There is no nonidentity subset P of the cover closed under all
no-00 continuations, keeping the last-symbol automaton. If P is
infinite, an infinite subset on one component supplies a generic
successor for each allowed symbol, after splitting by output and
target component. Following the always-legal U would contradict its
generic unreadability. Thus P is finite. At its minimum slope, repeated
ones cannot lower A and so must always output one. Finiteness forces
B=A-1. After these ones a zero is legal; B is even, so it gives the
same A and B/2. Repeating ones again forces B/2=A-1. Therefore B=0,
A=1, contrary to avoiding identity.

Every nonidentity state of F consequently has a finite no-00
continuation that exits the cover or reaches identity. End each such
word with a one, and successively eliminate the remaining finite F.
The resulting killing word still has no 00. Richness supplies it.

For a native multiplier Q and sign c, replace Z=B-A by
Z=B-rho A, rho=c/(Q-2). The same monomial argument works; zero changes
slope rho to rho/2, and the finite minimum argument has fixed intercept
rho(A-1). Thus the cover restriction survives 3x-1 and 5x+1. It is a
structural restriction, not a divergence or cycle exclusion.

**Finite first test.** The finite-core replay uses slopes g Q^k with
g in {1,13,17}, -4<=k<=2, and offsets b/Q^j with |b|<=100,
0<=j<=4. It removes identity and iteratively prunes every state
having a required allowed transition outside the bank.

- Ternary no-00: 30952 candidate state/phase pairs, no closed core.
- Ternary no-000: 46428 candidates, no closed core.
- Native signed and quinary no-00: no closed core in the stated boxes.
- Positive control D23: 61904 candidates and 90 surviving state/phase
  pairs, including the unit-13 machine. The entire retained core has
  output odd runs at most four, checked by its exact directed graph.

The box did not decide the theorem; the proof did. Nor does a surviving
core mean that the original half-source enters it. A universal nonmerging cover for this rich language is therefore impossible. Restricted
subshifts such as D23 remain outside that refutation.
