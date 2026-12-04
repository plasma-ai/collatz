---
name: research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/route_limits
title: "Scope of routing and count-debt obstructions"
desc: "A closed affine identity restores both counts; finite carrier failures and a successful integer-shift row do not supply global closure."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Scope of routing and count-debt obstructions

***

Suppose each native row is an affine identity

    F_target H_in = H_out F_source,
    H_j(x)=lambda_j x+b_j, lambda_j nonzero.

Comparison of derivatives gives

    lambda_out/lambda_in=3^(n_target-n_source)2^(E_source-E_target).

Multiplication around a closed state walk forces equality of both total
counts, by unique factorization. This excludes changed total type only
for closed nonzero affine identities. It does not exclude pointwise
closure at an actual source, non-affine constructions or terminal
rejection with unbounded states. The retained denominator-five rational
control has a smaller nonterminal target with debt rate4/51; it refutes
a broader algebraic impossibility, not an ordinary Collatz assertion.

Bounded phase/debt/offset data can give closure, but necessity of bounded
debt for nonterminality is unproved. Retaining source information in an
unbounded offset alone gives no nonterminal certificate either.

## An integer-shift row beyond letter boundaries

For A=P²Q and t=14212141111121121, exact coefficients give

    F_t(x-120)=F_A(x)-98, type(17,27).

At a greatest ordinary source cut X>=5448257644411, both endpoints are
positive odd integers and every target production is below T(X).
Dyadic forward denominators and triadic backward denominators intersect
only in integers, proving all intermediate integrality; successive odd
labels give the exact native valuations. The target's five- and ten-step
prefix sums are10 and18, not8 and16, so it crosses same-type P/Q row
boundaries. A reconstructed ordinary finite source with incoming Q has

    source X=5760137701243, target=5760137701123,
    source endpoint=5542227042031, target endpoint=5542227041933,
    source full maximum=30720734406628,
    target row full maximum=25920619655056.

The row has no same-type continuation from offset98 for any A/B block
of one through four letters. In particular it has no matched one-letter
return to offset120. Longer groupings and temporary count changes are
outside this finite failure. No closed ordinary supplier is asserted.

## Sufficient certificates are not necessary route tests

Testing a line at rho(1+10^-6)Z instead of the actual source input, or
requiring it safe for every Z>=759037952, is a sufficient certificate.
Failure need not be failure at a specified actual source Z. A finite
offset window and a fixed slope-denominator grid are additional
restrictions. The L9717 normalized slope has denominator16*13*3^21,
outside the grid(1/3159)Z. Longer incoming contexts can support such
denominators; a one-letter residue class is not forced globally.

The retained exact-position macro test uses no multiplicative epsilon
and no flat floor. It tests mu in

    3109588/351, 93312/13, 93312/13-1/3159, 93312/13+1/3159,

offsets in[-150,220], and same-type A/B rows with each source prefix
below the original greatest cut. Every nonidentity uniformly safe
route dies within two macro letters. PPQQ after a greatest P/Q cut
is not realizable below that cut and is excluded. This is a result
about this certificate class, not about all source-dependent routes.

The lower-slope test uses identity-relative slopes

    1/3,1/9,1/27,1/81,1/243,1/729,1/2187,1/6561,1/19683,1/2,2/3,4/9,

offsets in[-1000,1000], and prefixes P^24, PPQ(PQ)^12, P^24Q^14.
Every candidate is killed on the last prefix even with height checks
removed. The failure is exact counts/integrality/window compatibility;
it is not an impossibility theorem beyond the declared grids.

The [routing evidence](evidence/routing/main.py) reruns these complete
finite domains. It reads no cached output. The explicit variable-center
J_r construction is outside the old H/G return tests and remains a
concrete route at its count-restoration gap.
