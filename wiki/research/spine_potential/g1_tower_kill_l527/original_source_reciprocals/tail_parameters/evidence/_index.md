---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence
desc: "Rerunnable exact full-tail, coefficient-ideal and source-root certificates, with original primitive prices and explicit finite scopes."
tags: []
sources: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:28:52Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/main.py|main.py]]: ...

***

This entry point provides author evidence for L10748-L10751 and the
finite comparisons in [the parent account](../_index.md). It regenerates
every necessary input from the complete source formulas and literal finite
ranges in the retained code. It reads no private path or cached success.
Generated coefficient matrices, residue certificates, complete primitive
polynomials and transcripts stay in ignored `output/`.

From the repository root, using the repository Python environment and
python-flint dependency, run

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/main.py
```

The full run uses exact Python integers, rational arithmetic and FLINT
integer-polynomial/rational-matrix operations, and takes several minutes.
The nine probes run serially. `--quick` preserves the same finite scope.
The shared Checker entry point propagates every failed obligation, including
under optimized Python. Counts describe execution, not proof strength.

## Checked clauses and exact inputs

- Complete-tail pencils: Thue orders2,4,6, cut lengths1,2,4, both common and sliding; four other binary schedules at order4 and length3. Full row denominators, every coefficient gcd, rational determinant evaluations, exact source valuation and norm are checked. Common-terminal factors are divided exactly and their valuations/norms are additive/multiplicative as claimed.
- Polynomial reciprocal weights: Thue orders2,4,6 at(L,m)=(1,0),(1,1),(1,3),(1,7),(2,1),(2,3),(3,5),(4,7), plus four schedules atN4,L2,m3. The one-parameter power-of-three test usesN4,8 and exponents0,2,8,24,64. These are finite price comparisons, not all-order optima.
- Arbitrary-cutoff guard and factor witnesses: the five schedules at starts1,2,4 and order3, with the explicit irregular cutoffs in `util/tail_guard_checks.py` and a common terminal. The same leg replays every preceding polynomial at 97 additional source digits.
- Homogeneous coefficient ideal: exactly the Thue-Morse source, start1, orders2,4,6,8. Both parameter coefficients are cleared before interpolation; complete determinants, full generic coefficient content, exact integer resultants and independent determinant evaluations are checked. The finite resultant bound has support only2,3,5.
- Projective content certificates: exact subdivision on both charts at primes2,3,5. The replay proves pairwise disjointness, complete coverage, and the coefficient divisibility/unit conditions on every entire cell. It proves the stated maxima and quinary residue rule at those four orders, without inferring them at another order.
- Full-source parameter roots: simple Hensel certificates and constant-valuation complementary cells cover both binary projective charts. The replay checks the whole source at extra precision; no rationality assertion about a root is made.
- Positive parameter constructions: all certified source-root branches at local depths32,128,512, first binary contact alone, then coupled to native/maximal ternary content and the quinary residue. The candidate strip is explicit and finite; it is not a global shortest-positive-vector algorithm. The primitive source values and original norm prices of186 retained polynomials are replayed at 97 extra source digits.
- Dyadic identities: exact symbolic coefficients through255 and the direct monomial orbit through depth10 check the displayed formulas. The all-order statement follows from the coefficient identities and binary expansion proof, not this finite check.

The scripts keep the full original head, and finite 2-adic calculations do
not establish that the source is a positive ordinary integer. No whole-L527
claim, independent examination or formal warrant follows. The general
positive-definiteness statements retain their published external premise.
