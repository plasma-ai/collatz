---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/modulus_averaged_repulsion
desc: |
  Closed (refuted): repulsion from modulus-averaged or modulus-constructed
  mechanisms -- Linnik dispersion and large-sieve averages,
  Graham-Ringrose Omega-constructions, effective x2x3 density --
  cannot reach the pointwise per-rung object; obstructions and
  reopen conditions recorded so the ground is not re-walked.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-11-25T07:28:20Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/modulus_averaged_repulsion

[[research/g2_divergence/coset_minimum_reduction_l419/leads/_index|..]]

***

**Status: dead.** Three mechanism families, each dead for a stated
structural reason -- the death is of the idea as posed, not of a
crude version:

- **Linnik dispersion / large sieve / Bombieri-Vinogradov analogs**
  average over MANY moduli; the family has one conductor per rung, so
  the average at best re-derives the pooled/deduped null -- which the
  claim's SHAPE UNIQUENESS clause already records as the only
  surviving statistical form (a recorded clause of a statement
  refuted as written; the successor L568 asserts no uniqueness).
  Nothing pointwise survives the averaging.
- **Graham-Ringrose-type Omega-constructions** produce cosets with
  large least elements by CHOOSING the modulus; the conductors here
  are fixed by the ladder. The residual value is the obstruction
  template -- a character trivial on <2> and on all small primes but
  not on the coset forces a large minimum -- but its computable part
  at these conductors is the <2,3>-datum, recorded trivial at all four
  demonstration conductors; the dlogs of small primes mod large D are
  unknowable terrain.
- **Effective x2x3 density (Bourgain-Lindenstrauss-Michel-Venkatesh
  class)** points the null direction (orbits get close), and at the
  joint level the corpus's counting lane
  ([[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|L545]],
  open, with no proof in this tree) records the sharp per-scale statement; the Fourier
  fence closes any completion detour around it.

**Reopen conditions (exact).** (i) A dispersion estimate
whose modulus set is the rung family itself AND which carries
per-modulus positivity -- extracting pointwise content from the
average; (ii) the Graham-Ringrose template armed with a computable
non-<2,3> functional at S-unit conductors (something a character can
see that the joint datum does not); (iii) for the x2x3 lane, an
escape statement naming what evades L545's counting law. Absent
one of these, this ground is walked.

**The Riemann hypothesis for Dirichlet L-functions meets neither (i)
nor (ii).**  It is a theorem
([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof of the Riemann hypothesis for every Dirichlet L-function,
weighed here against reopen conditions (i) and (ii)]]).  The large
sieve and Bombieri-Vinogradov take no hypothesis on zeros, so the
first family stands as recorded; at a single modulus the large sieve
is a mean-square bound over the characters mod `D`, of the strength
orthogonality gives, and names no coset.  What the theorem gives at
one modulus fills cosets in: by Lamzouri-Li-Soundararajan's Theorem
1.4, once `D_k >= 20000` every coset of `<2>` mod `D_k` holds a prime
below a ceiling `C(D, h)`, about `3.80e10` at `(149,94)`, and so a
`v`-bad chain head at every depth up to 107 there.  Positive coset
counts are the null direction the first family records, and reopen (i)
asks for pointwise repulsion extracted from a dispersion estimate over
the rung family, so it is not met.  The theorem also caps the Graham-Ringrose template
of reopen (ii): by Lamzouri-Li-Soundararajan's Theorem 1.1, applied to
the kernel of a character trivial on `<2>`, no such character is
trivial on every prime `l` not dividing `D` up to `(ln D + B(D))^2`,
9722 at `(149,94)`, so the template certifies a coset-minimum floor
only below that bound (both theorems are stated on GRH; that they hold
outright, and the cap on the template drawn from Theorem 1.1, are the
corpus's own deductions, not independently reviewed).  The cap lies
above the deep cut at every recorded rung (1223 at `(149,94)`), so it
excludes the template at no recorded rung and limits what reopen (ii)
can yield to a polylogarithm of `D`.  The statements, their sources and the rung figures are on
[[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|the
import-triviality frontier on L568's ladder, the same ladder as here,
whose row 3 states these theorems and whose evidence computes the
figures]].

**Sign-site note.** These mechanisms fail before the sign-site
question arises: they cannot name a per-conductor pinch at all --
recorded as the lens defect (no per-rung placement), which is the
death.
