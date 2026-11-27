---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters
desc: "Unit-evaluation filters, positive binary shadows, exact complementary-face failure and a tested one-retained-exit repair; ordinary selection remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:10:21Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/complementary_faces|complementary_faces]]: Complete complementary-face joins, an exact changed-forcing failure, a bounded one-retained-exit repair, and the remaining ordinary residue intersection.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/_index|evidence/]]: Exact cyclic-filter inputs and full finite replays with optimized-Python checks and native controls.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/poles|poles]]: A complete finite parameter reduction for binomial unit-pole filters, exact denominator scope, and a symbolic quadratic repair obstruction.

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/signed_matching|signed_matching]]: Full-prime-power scalar admission for matching filters, exact signed repairs and the separate minimum and maximum gaps.

***

The target is no nontrivial positive ordinary Collatz cycle, L526.
The route starts from the complete cyclic source, uses a filter to obtain a
literal forcing vector, and tries to preserve full admission while lowering
one specified rank. It has three separate consumers: minimum, maximum, or
primitive lexicographic (A-K,number of exits). They cannot be interchanged.

The [[theory/g0_cycles/L2945_unit_evaluation_cycle_consumer/_index|unit-evaluation
consumer]] proves admission when the denominator polynomial evaluates to a
dyadic unit at three. The [[theory/g0_cycles/L2946_binary_complementary_shadow_consumer/_index|binary
shadow consumer]] gives a positive integral nonliteral vector, legal phase
rounding and strict primitive block rank conditional on admission. The
[[theory/g0_cycles/L2947_forcing_uniform_complementary_supplier/_index|nine-letter
refutation]] shows that even the whole complementary face need not contain
an admitted word at arbitrary positive integer forcing.

These are author results, tier 0. No new independent review, K classification,
or proof of L526 follows. The finite successful repairs use changed forcing.

## Complete conditional argument and remaining links

Choose a hypothetical nontrivial ordinary cycle of least primitive rank
(A-K,number of exits). Encode it by its positive exponent word e, let
D=2^A-3^K and rho_e be its cyclic cofactor, and retain D dividing rho_e.
If e is mixed binary, every admitted complementary target has smaller rank
by L2946. Thus a source-forced target would contradict leastness.

[GAP U] Force a zero cofactor modulo the entire ordinary D in a strict
complementary face, or in the union obtained by freeing one old exit.
The latter repair has a strict-rank guarantee when O+1<A-K, with
O=2K-A. The bounded first test succeeds, but no uniform intersection
principle has been proved. [GAP N] Cover nonbinary least sources: the
pole-four V may have a negative coordinate. The
[[theory/g0_cycles/L2948_dominating_pole_literal_classification/_index|dominating-pole classification]]
repairs positivity but rules out direct scalar-literal extraction on an
ordinary countercycle; coupled selection remains missing. [GAP X] A separate least-maximum
argument needs literal admission and a strict maximum inequality; positive
nonliteral averaging supplies neither. [GAP M] The signed minimum supplier
still needs a negative full-D charge on an actual ordinary source.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/_index|boundary-carry formulation]]
retains the complete source and target equations for the fixed-count face.
Its alternative maximum graph permits arbitrary clocks and laps under
L2949, with exact integer reconstruction but an open source-forced kernel.
Neither changing consumers nor enlarging the finite test proves admission.

The unrestricted strict supplier on a globally least countercycle is
equivalent to L526, by leastness and vacuity. The restricted binary
one-retained-exit supplier has unknown strict strength. Its proposed tool
is a source-conditioned intersection theorem for the complete cyclic
cofactor residue sets, or an exact carry exchange preserving enough rank.

## Evidence and reading

Read [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/poles|the complete single-pole failure and quadratic repair]],
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/complementary_faces|the full faces, their finite repairs and the remaining residue intersection]],
and [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/signed_matching|the signed-matching admission calculation and distinct rank tests]].
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|source-profile
route]] supplies the surrounding minimum and original donor constructions.

From the repository root run `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/main.py`. It checks exact rational
arithmetic, all declared finite domains, full prime-power admission and the
native 3x-1 and 5x+1 controls. Its assets retain the six source words,
the 22 bounded repairs, the signed targets and all stated domain totals.
No saved success output is read. Algebraic proofs are written on the claims
and research pages; a finite replay is not uniform ordinary coverage.
