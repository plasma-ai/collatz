---
name: theory/models_computation/L13126_polynomial_comparison_entropy/_proof
desc: "Fibonacci chain counts and finite-window maps with uniformly bounded fibers give the exact entropy and its formal scope."
tags: []
sources: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13126_polynomial_comparison_entropy/_proof

***

**Verification record.** Complete author proof by exact word counts
and uniformly finite fibers. The finite enumeration supplements the
argument; it is not a premise for the all-length statement. No
independent review or external theorem is used.

Interleave the j residue classes of eta. Within each binary chain,
R forbids 11; P forbids 010 and 101; T forbids 000 and 111.
These equivalences follow by listing the binary pairs or triples in
the defining equation. Let F_0=0,F_1=1 be the Fibonacci numbers.
The R chain of length l has F_(l+2) words. For P or T the count is
2F_(l+1) when l>=1, and one for l=0.

For completeness, track whether the last two digits agree. In P,
an agreeing pair can be followed by either digit, while a differing
pair must repeat its final digit. The counts in the two states
therefore obey the Fibonacci recurrence, with counts 2 and 4 at
lengths one and two. For T an agreeing pair must change and a
differing pair allows either choice, giving the same totals.
R has the usual recurrence obtained by its final digit. The roots
of x^2-x-1 give positive constants times phi^l for these counts.

For an e-prefix of length n the needed eta-prefix has length n+j
for R or n+2j for P,T. Each residue class has one of the above
chain lengths, whose sum is n+j or n+2j. Products of the counts
therefore grow as phi^n up to positive factors depending on j.
Every allowed finite chain extends infinitely: repeat the last
digit for P, alternate as needed for T, and append zeros for R.

Given e and the first j digits of eta, the R equation determines
each later eta digit uniquely. For P or T the first 2j suffice.
Thus every e-prefix has at most 2^j or 2^(2j) preimages of the
needed length. Its number of possible prefixes is bounded above
by the eta count and below by that count divided by the stated
constant. Both language entropies are consequently log(phi).

The output constraints are closed and shift invariant; their
continuous finite-window images are compact and shift invariant.
Since phi<2, the input languages are proper. A proper binary
subshift has a forbidden finite word. Inserting that word beyond
any prescribed prefix proves empty interior, and closedness gives
nowhere density. Its Bernoulli probability is at most C_j(phi/2)^n
for every prefix length n, and hence zero.

A fixed suffix-start pullback allows only a fixed number of arbitrary
leading digits. Its prefix count differs by at most a constant,
and it remains closed, nowhere dense and null. A finite union has
the same properties and entropy upper bound. A closed restriction
specifying an initial carry or residue is a subset, so these bounds
also apply to it. Such a restriction need not itself be shift
invariant; invariance is used only for the containing language.

At j=1, exact enumeration first misses 010 for R, 00011 for P,
and 01001 for T. The evidence checks chain counts and the uniform
fiber bounds for j=1,2,3 and n=1,...,9.
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/symbolic_domains|The arithmetic scope is kept separate from the entropy statement]].
A countable collection of ordinary eternal words could lie entirely
in these formal null sets; the theorem supplies no contrary
arithmetic conclusion.
