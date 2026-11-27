---
name: research/models_computation/relational_induction/original_price_clauses/evidence
desc: "Exact native paths, original-price boundaries, symbolic terminal construction, controls and bounded incoming decisions."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# research/models_computation/relational_induction/original_price_clauses/evidence

[[research/models_computation/relational_induction/original_price_clauses/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/original_price_clauses/evidence/main.py
```

The suite is deterministic, uses Python integers and Fraction with
`tools.Checker`, and writes no files. It needs only the repository
Python environment. A full run is normally a few minutes. All obligations
remain active under `python -O`. The optional `--quick` reduces only
small-price forward comparisons from 40 to 20 and 30 to 15; it retains
the exact hard witnesses and theorem-critical constants. `--section`
selects `escape`, `terminal`, `core`, `transport`, `suppliers`,
`center_copy`, `center_bank`, `ladder` or `incoming`;
the default `all` runs every section.

## Inputs and checked scope

All exact inputs are the literal words and parameter tuples in the
retained modules. There is no cached-success or scratch dependency.

| Section | Exact input and obligation |
| --- | --- |
| escape | The nine tuples (37,1,2,0), (38,1,2,0), (80,1,2,0), (80,1,2,11), (150,2,5,30), (38,2,10,20), (37,4,2,8), (80,1,2,64), (80,1,2,128). Construct the least positive native original divisible by 9, replay source and helper words, check prices, literal hard prefixes and complete true-head certificates. The third tuple must be unpaid; the others paid. The two altered-map head guards must fail. |
| core | The literal length-74 G, the fixed suffix residue modulo 3^81, its exact valuation 79, and every r=37,...,80,t=1,...,5. Recompute alpha,beta, native inverse suppliers and every finite inequality needed for the exact price table. The proof's monotonicity covers parameters outside this finite rectangle. |
| terminal | Recompute the full r=38,t=1,s=2,q=20 exponent congruence, its discrete logarithm, n's divisibility by 9 and all coefficient/constant signs without allocating 2^e. Replay the long-run formulas at a=6,e=729. Construct the 1013-bit finite-bank original, all eleven paid helpers, their complete specified clock windows and its true head certificate. |
| transport | Exhaust all requested source words through lengths 9,8,7 for (3,1),(3,-1),(5,1), checking literal prefixes and explicit power-of-two endpoints. Replay the five certificate-depth witnesses, n=27's contracting-head failure, and the even Mersenne mergers through exponent 256. |
| suppliers | Compare two-run inverse decisions with forward enumeration for every price through 40 and three-run decisions through 30. Reconstruct the 859-bit original, exhaust the finite three-run search at its specified endpoint, and check its 32-run paid repair and complete true-head certificate. |
| center_copy | Check the V center identity and 28 literal native copies at r=37,38,53,80. Replay the complete disjoint 3x-1 paths from 29360145 and its paid copy 14680081, including the helper's 168-step certificate. Preserve actual top-bit disjoint-cycle controls for both altered maps. |
| ladder | Reconstruct the full r=53 terminal congruence and its positive original, compare exact coefficients for the top bit and price, and check both literal length-49 native words and their uniform affine merger. Check the whole L8268 family closure, the fixed H core's divisibility by 3 and 191 overpriced excursion prefixes, the complete 330-word conjugacy failure, the exact post-deflation refill, and the physical-clock fixtures. |
| center_bank | Recompute all 583 rational constant orbits from the terminal and copied-endpoint formulas. Independently check their affine entry words, actual-native precision thresholds, two negative entries and every member of the 38 positive forms. Check all macro parameters and literal exit calibrations; the proof supplies the uniform clock inequalities and disjoint-shadow argument. No cached table of words is read. |
| incoming | Reconstruct the least full native r=53 fixture and its genuine head certificate. Exhaust the inverse window through 1024 times 2k+1, with cap 500000, and check its minimum is the overpriced H ancestor. Separately construct the specified CRT surrogate and exhaust each of five 64-times-target windows, with cap 1000000. Exhaustion, not a cap hit, is required. These surrogate tests are not assertions about all pure-power originals. |

The large symbolic terminal source is defined by its exact congruence
and affine expression in 2^e. It is not expanded, and its actual top-bit
head is not claimed to have an unconditionally known certificate. Its
positivity, integrality, price comparisons and hard prefix follow from
the stated finite reductions. Exhaustive finite checks prove only the
explicitly delimited bounded searches; no source census or random sample
is used to establish universal convergence.

## Mathematical dependencies and standing

The proofs of L8267-L8273 supply all infinite quantifiers; L8269's
finite-word realization has its stated separate scope. The native
prefix W and original carry bounds are consumed from L8261-L8263;
L8264 supplies the Mersenne identity and original top-bit interface.
The shared helper `util/common.py` implements the elementary native word
and CRT formulas directly. `util/escape.py` carries the clause and
terminal arithmetic, `util/suppliers.py` the bounded incoming decision,
and `util/transport.py` the finite-word lifts and rank counterexamples.
`util/ladder.py` carries the corrected coverage and paid progression,
`util/centers.py` the guarded copies and complete finite exit bank, and
`util/incoming.py` the exact windows with their limited scopes.
All computations are author checks. No independent review, Lean proof,
B2 verdict or conjecture verdict is implied by a successful run.
