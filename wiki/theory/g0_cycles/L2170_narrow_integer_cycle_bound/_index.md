---
name: theory/g0_cycles/L2170_narrow_integer_cycle_bound
desc: >-
  L2170: an exact confined-context count, coupled to shared integer values,
  bounds the number of odd states of a primitive positive integer 3x+1
  cycle with largest-to-smallest odd-value ratio at most 209/100 by 2^36.
tags: []
sources: []
id: L2170
statement: >-
  Let K>=2 and let y_0,...,y_(K-1) be distinct positive odd integers,
  with y_K=y_0 and 3y_i+1=2^(e_i)y_(i+1) for positive integer exponents
  e_i. If max_i y_i / min_i y_i <= 209/100, then K < 2^36.
  The argument consumes L328's effective inequality
  |log_2(3)-p/q| > 1/(360 q^(143/10)) for all integers p and q>=1,
  with that claim's published-source qualification.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T00:00:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2170_narrow_integer_cycle_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_proof|_proof]]: Proves the shared-context separation and exact strip-counting bound, then combines odd-integer spacing, the logarithm estimate, and finite rotation occupancy with an explicit uniform tail.

[[theory/g0_cycles/L2170_narrow_integer_cycle_bound/evidence/_index|evidence/]]: Exact rotation-arc occupancy, 28 dyadic-bin inequalities, uniform-tail constants, small strip counts, and the literal integer-cycle controls supporting the narrow-spread period bound.

***

The [proof](_proof.md) retains one ordinary integer at each rank and its
actual successor. Repeated exponent contexts force distinct shared values
to differ by a large multiple of 3. An elementary count of walks in a
strip bounds the number of possible contexts. Ordinary odd-integer spacing
also makes the affine corrections small on the required context length.

**Dependency and standing.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
effective logarithm estimate]] that bounds the smallest cycle value by a
power of K. Its derivation consumes Rhin's published Proposition at the
source standing recorded there. This claim's proof and finite certificate
are author-recorded, tier 0; no independent review is claimed.

**Qualified exclusion corollary.** Taking the published bound
K > 7.20 times 10^10 for every nontrivial cycle, the stated narrow family
is empty, since 2^36 < 7.20 times 10^10. The consumed statement is
Hercher's Corollary 24, Table 1, final all-m row, as recorded with its
[[../library/hercher_2023_no_mcycles_91/_index|claims-checked source
qualification and unverified computational inputs]]. This use is confined
to that row; it uses neither Theorem 21 nor Corollary 29's conditional
stronger floor. The period bound in the statement does not consume Hercher.

**Controls and limits.** The positive unit forcing gives the positive
logarithm defect and its upper bound by K/(3 min y). For forcing c>0,
that estimate has an extra factor c; forcing -1 reverses its sign.
Multiplier 3 supplies both the transported divisibility and the exact
rotation used in the count. The generic shared-value divisibility preserves
the positive 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and
17, and the offset-59 integer clearing. None is covered by the
3x+1 exclusion corollary. The trivial cycle has K=1 and is excluded from
the hypotheses. Rational centers need not have the ordinary spacing or
integer divisibility used here.

The [[research/g0_cycles/shared_integer_values/_index|shared-value
argument]] explains the unrestricted remaining gap. No bound on the ratio
max y / min y for all hypothetical cycles is proved, and no claim of
priority over the literature is made.

## Evidence

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2170_narrow_integer_cycle_bound/evidence/main.py
```

The exact checker verifies the rotation occupancy and every finite dyadic
bin used in the proof, the explicit constants for the infinite tail, small
strip counts, and the literal affine controls. It does not verify Rhin's
published proof or Hercher's computational inputs.

## Roadmap

The period bound is complete at author standing with its stated source
premise. The qualified corollary excludes only the specified narrow family;
arbitrary ordered integer cycle sets remain unresolved.
