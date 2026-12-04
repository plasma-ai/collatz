---
name: theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant
title: "L10121: Whole-word resultants and the selected closing root"
desc: "A necessary resultant divisor retains the whole closing word; exact controls separate its norm, root and formal-factor losses."
tags: []
sources: []
id: "L10121"
statement: "Let a=3^266, b=2^422 and K=1551848006402113504948370330097145984603738386486617026684794267558205. For a binary word w of length m with 0<n=sum(w)<m, let c_j count its final j ones, F(X)=sum_(j=0)^(m-1) 2^(n-c_j)3^c_j X^j, H(X)=2^n-3^n X^m, P=b^(m-1)F(a/b), and D=b^m H(a/b)>0. The closed affine cycle for maps Z->(3^266/2^422)(3/2)^w_i Z+K has Z_0=K*b*P/D. It is ordinary integral if and only if D divides K*P. Moreover gcd(D,P) divides Res(F,H). If gcd(m,n)=1, this resultant is nonzero. For reversed bits beta_j, c_j=sum_(i<j)beta_i and cyclic beta_(-1), the identity (1-X)(2-3X)F=X*sum_j(beta_j-beta_(j-1))2^(n-c_j)3^c_j X^j holds modulo H. No uniform nondivisibility theorem is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# L10121: Whole-word resultants and the selected closing root

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_proof|_proof]]: Closing divisibility, the resultant identity, boundary cancellation and explicit controls.

[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/evidence/_index|evidence/]]: Exact word polynomials, resultants, selected roots and formal-factor controls.

***

The [proof](_proof.md) retains the exact closing denominator, then separates
the losses caused by taking a resultant, forgetting its selected root, or
leaving a common polynomial factor uncancelled. Its controls include a
primitive zero-resultant word and a failed resultant-size bound.

**Dependency roles.** The theorem is proved directly for the displayed maps.
The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|physical normal form]]
identifies them with the coasts 159 and 160 of the return family; that
identification is context, not an input to the polynomial proof.

**Standing.** Author-recorded, tier 0. The [evidence](evidence/_index.md)
checks exact identities and explicit failures; it is not an independent review.

## Roadmap

The necessary divisor and boundary identity are proved. Uniform separation
at the selected root remains open in the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|closing-divisor sketch]].
