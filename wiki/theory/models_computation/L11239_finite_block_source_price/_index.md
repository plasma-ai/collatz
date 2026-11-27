---
name: theory/models_computation/L11239_finite_block_source_price
title: "Finite blocks admit fully paid useful source forms"
desc: "Finite substituted blocks and dictionaries of at most eight sign patterns have uniform arithmetic source bounds with every contact and coefficient charged."
tags: []
sources: []
id: "L11239"
statement: "Put p=243, q=128 and alpha=log2(p/q). Let one positive ordinary native path q*t_(j+1)=p*t_j-(17+eta_j)/2, eta_j in {-1,1}, have a prefix X of length m followed by T blocks of length K from r specified sign patterns. Choose integers d0,c>=1 with T>=d0+c, nu=d0+1 and s=(r-1)c+1<nu. For any integer A>=1 satisfying A^(nu-s)>=(3nu)^s, put H=nu*A. If (4H+1)q^K<=p^K, then its unchanged original x=36*t_0-5 satisfies log2(x+1)>=1-alpha*m+K*(7c-alpha*d0)-log2(9000H). The proof constructs a nonzero integral affine form with degree price at most m+Kd0 and binary precision at least 1+7(m+K(d0+c-v)), where v is the common removed zero order; its full primitive content is paid on both magnitude and valuation. Separately, if the actual finite prefix is X mu^i(Y), mu(a)=(a,-a), K=2^i>=64, m/K<=2^(111K/10), D=ceil(2m/K+2) and length(Y)>=30D, then log2(x+1)>=(K/16-5/2)D+37K/40-13. This second bound caps every adjacent-convergent contact by the supplied finite block."
status: "proved"
tier: 0
depends_on: ["L11238"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:07:10Z
---

# Finite blocks admit fully paid useful source forms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11239_finite_block_source_price/_proof|_proof]]: Capped adjacent contacts and common indicator denominators give two finite-block source bounds while retaining the native occurrence gap.

[[theory/models_computation/L11239_finite_block_source_price/evidence/_index|evidence/]]: Exact finite originals test capped contacts, six common-denominator forms, a positive zero outside the guard and a determinant-one rank obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
two finite constructions and states their unrestricted acquisition gap.
The [exact evidence](evidence/_index.md) checks supplied words, every
ordinary endpoint, complete source forms and the relevant failures.
No independent examination or Lean proof is held.

The adjacent-convergent construction uses
[[theory/models_computation/L11238_adjacent_convergent_tower_price/_index|L11238's normalization and real degree-jump bound]].
A finite substituted block suffices when it reaches the capped contact
required by the useful-pair selection. No auxiliary continuation is
treated as an actual native tail. In the explicit statement one can
take a whole acquired prefix of length at most61m+90K.

The dictionary construction imposes one common denominator and pays
its independent coefficient equations. Indicator streams sum to
1/(1-z); the equation b(1)=0 pays that relation and removes one stream.
One-hot compatibility bounds the total numerator and error without
multiplying their real price by the number of patterns. A real-root
guard supplies nonvanishing at the unchanged ordinary source.

For 2<=r<=8, write t=r-1. For every fixed
0<=gamma<alpha(1-t*alpha/7), choose theta with
alpha/7<theta<1/t and gamma/(1-t*theta)<alpha. The finite theorem
excludes cofinal dictionary blocks with m/K<=2^(gamma*K) and

    d0=ceil((alpha*m/K+8)/(7theta-alpha)),
    c=floor(theta*d0), T>=d0+c.

The patterns and their type sequences may vary with K. The threshold
and every coefficient ceiling are effective from the finite construction.
For eight patterns the sufficient exponent is alpha(1-alpha), about
0.0695. This is a sufficient range of this method, not an optimality
or impossibility claim about other forms.

Nine patterns give an exact counterexample to a free seven-direction
compression: their augmented affine rank is nine and the specified
common-denominator matrix has determinant one. The whole finite word
has an ordinary positive native source. This refutes a word-uniform
finite compression, and leaves a source-conditioned cofinal supplier open.

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11239_finite_block_source_price/evidence/main.py`.

## Roadmap

Neither construction acquires the required finite blocks on an arbitrary
native infinite path. The general useful integer-height bound and the
independent full selected ordinary/complementary tuple estimate remain open
in [[research/models_computation/source_arithmetic_tools/logarithms/_index|the fixed-source arithmetic sketch]].
The other source interfaces, other native languages and universal occurrence
are also open. These restricted theorems do not prove GE termination,
a pillar or the Collatz conjecture.
