---
name: theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms
title: "L10127: Discrepancy norms and full selected-root partitions"
desc: "Exact small-prime valuations of whole-word resultants and a multiplicity-preserving selected-root encoding expose a false pair-partition induction."
tags: []
sources: []
id: "L10127"
statement: "Set K=1551848006402113504948370330097145984603738386486617026684794267558205, a=3^266, b=2^422, alpha=a/b and beta=3a/(2b). Consider positive cyclic itineraries of A(Z)=alpha*Z+K and B(Z)=beta*Z+K. For a binary word with length m, 0<n<m ones and gcd(m,n)=1, let c_j count its final j ones, d_j=m*c_j-n*j, d_min=min d_j, d_max=max d_j and Delta=d_max-d_min. Put F(X)=sum_(j<m) 2^(n-c_j)*3^c_j*X^j, H(X)=2^n-3^n*X^m. Its nonzero resultant has v2=m*n-d_max and v3=n*(m-1)+d_min; its 2,3-free part R* satisfies R*<=3^Delta*m^(m/2). For P0=b^(m-1)*F(a/b) and D=b^m*H(a/b)>0, choose m*U+n*V=1 and t=(3/2)^U*(a/b)^(-V) modulo D. Then gcd(D,P0)=gcd(D,sum t^(d_j-d_min)), with full prime powers, and the same holds after multiplying by K. Splitting the latter sum by the current reversed letter into H0,H1 preserves this gcd: gcd(D,P0)=gcd(D,H0,H1). Refinement to two-letter sums is false, with actual closing-root counterexamples 00011 modulo 7 and 0^21 11 modulo 49. Noncoprime counts and zero formal resultants require separate factor cancellation."
status: "proved"
tier: 0
depends_on: ["L10121"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10127: Discrepancy norms and full selected-root partitions

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_proof|_proof]]: The exact small-prime part of the word norm and a full-denominator positive-polynomial encoding preserve the closing information but do not justify termwise refinement.

[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/evidence/_index|evidence/]]: Exact resultant valuations, full selected-root gcd identities and pair-partition counterexamples modulo seven and forty-nine.

***

The [proof](_proof.md) gives the argument with its exact domain.
The [executable evidence](evidence/_index.md) checks the stated finite
obligations and retains every compressed input it needs.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|whole-word closing and resultant identities]] fix the selected root and the meaning of the full divisor. The valuation and partition deductions are written out. Its large-norm, wrong-root and primitive zero-resultant controls retain their original scope.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. The finite checks do not substitute
for the written universal deductions.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete ordinary closing problem]]
remains open outside the stated conclusions; this result does not settle
the shifted-gcd bound.
