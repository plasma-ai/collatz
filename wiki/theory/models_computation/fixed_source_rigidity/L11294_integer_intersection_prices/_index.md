---
name: theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices
title: "L11294: exact source prices of integer-intersection coordinates"
desc: "Two-sided CRT cylinders equal the original forward cylinder, backward lifetime retains its history, and Newton carries are ordinary state differences."
tags: []
sources: []
id: L11294
statement: "Let q>=2 be a power of two, p>q odd, c=p-q, and q*y_(j+1)=p*y_j+c*e_j with binary e_j. For past and future words of lengths m,n>=1 and carry banks F,G, the midpoint residues Y=c*F*q^(-m) modulo p^m and Y=-c*G*p^(-n) modulo q^n are exactly the full forward cylinder under y0=(q^m*Y-c*F)/p^m. Their least CRT representative gives the least y0 in [0,q^(m+n)), and their periods correspond exactly. Along a positive ordinary path the unique positive backward lifetime satisfies b(y_m)=m+b(y0). The dyadic survivor set is preserved by y -> -1-y, with native class c0 carried to -1-c0 modulo c. If p=q+1, the Newton carry recursion t0=y0, t_(M+1)=(t_M+Delta^M e0)/q gives t_M=Delta^M y0, with |t_M|<=y0/q^M+(2^M-q^(-M))/(2q-1). These carries need not be positive: at p/q=9/8, y0=891711488 and the integral word 0000100010010101, Delta^10 y0=-15."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:15:00Z
updated: 2026-12-09T08:08:24Z
---

# L11294: exact source prices of integer-intersection coordinates

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices/_proof|_proof]]: Complete CRT and backward identities, the signed survivor symmetry, and Newton differences with their binomial price.

***

**Standing.** Author-recorded proof, tier 0. These identities give no
integer-survivor exclusion or independent verification. They identify the
arithmetic a proposed intersection or transform estimate must still use.

The [[research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections|survivor sketch]]
retains the coupled small-interval distribution question. The CRT identity
does not rule out a new distribution theorem: it rules out treating these
past and future congruences as two independently acquired restrictions on
the original. Native positive classes are retained separately from all-y
signed exclusion.

## How to verify

Read [_proof.md](_proof.md). From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --integer-intersections-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]]
exhausts 17552 complete cylinders at the native ratios and 3/2, and checks
4096 sampled Newton identities plus the explicit counterexample. It retains
all banks, native classes and endpoints. Finite cylinder realizers vary with
the word and supply no infinite ordinary source.

## Roadmap

The stated two-sided CRT cylinder, backward-lifetime, and Newton-carry identities are closed at author standing (tier 0; no independent review or Lean formalization). Resolving the coupled small-interval survivor distribution question in [[research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections|the survivor-intersections sketch]] remains open.
