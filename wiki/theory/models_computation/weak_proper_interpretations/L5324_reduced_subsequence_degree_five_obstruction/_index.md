---
name: theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction
desc: "Exact nonnegative dual identities exclude reduced binary subsequence potentials through degree five."
tags: []
sources: []
id: L5324
statement: |
  For D in {1,2,3,4,5}, no function P(n)=c_empty+sum_{1<=|p|<=D} c_p N_p(b(n)), with arbitrary real coefficients and b(n) the binary expansion below its actual leading 1, is proper and satisfies P(2m)>=P(m) and P(2m+1)>=P(a*m+b) for every m>=1, for any of (a,b)=(3,2),(3,1),(5,3). N_p counts scattered occurrences of the binary pattern p.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5324; no numerical solver or cached success is used.

***

## Proof from exact finite identities

Along n=2^L the value is

    P(2^L)=c_empty+sum_(h=1)^D c_(0^h) binomial(L,h).

Properness forces a highest nonzero coefficient c_(0^j)>0. Coefficients
c_(0^h) for h>j vanish. For each degree D, each 1<=j<=D and each displayed
map, `evidence/assets/duals.json` supplies a nonnegative rational linear
combination of the differences

    E(m)=P(2m)-P(m), O(m)=P(2m+1)-P(a*m+b)

equal to

    -c_(0^j)+sum_(h>j) a_h c_(0^h).

All other pattern coefficients cancel exactly. Weakness makes this
combination nonnegative, whereas the highest-coefficient choice makes it
strictly negative. If every all-zero coefficient vanishes, P is constant
on powers of two; if its highest coefficient is negative, P tends to
negative infinity there. These cover all alternatives.

The checker independently recomputes every scattered-subsequence count
using integer dynamic programming and verifies all 45 rational identities.
No optimizer or floating-point tolerance is used. The following source
parameter bounds cover every j; they are sufficient bounds, not claims of
minimality.

| D | 3x+1 | 3x-1 | 5x+1 |
|---|---|---|---|
| 1 | 4 | 4 | 4 |
| 2 | 16 | 16 | 16 |
| 3 | 16 | 64 | 64 |
| 4 | 64 | 64 | 64 |
| 5 | 64 | 256 | 256 |

## Scope

The all-degree reduced problem remains open.
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|The all-degree mixed-word collapse]]
uses inequalities not assumed here, so it does not supply that extension.
The control conclusions exclude this value class and do not assert that
any 3x-1 or 5x+1 orbit diverges.

One cannot instead normalize every proper P with P(1)=0 by requiring
P(n)>=|b(n)| for all tested n. The proper subsequence polynomial
binomial(|b(n)|,2) vanishes at 2, and no positive rescaling repairs that
constraint. It need not be weak to refute the proposed implication from
properness. The dual proof uses only a genuinely necessary leading-sign
condition.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
