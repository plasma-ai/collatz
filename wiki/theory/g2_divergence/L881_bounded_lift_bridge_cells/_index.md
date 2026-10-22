---
name: theory/g2_divergence/L881_bounded_lift_bridge_cells
desc: |
  Bounded nonzero integer lifts and bounded bridge defect force at
  least one of four parent exponents to be bounded. The proof handles
  every vanishing subsum using the imported S-unit count. It supplies
  no orbit inventory and no effective exponent cutoff.
tags: []
sources: []
id: L881
statement: |
  For every real C>=1 and H>=0 there is a finite M(C,H) with the
  following property. Let A,K,B,N,r,s be positive integers, L,J
  nonnegative integers, y,z nonzero integers with |y|,|z|<=C, and W
  an integer with |W|<=H. If
  (2^A-3^K)2^(L+sB)z-(2^B-3^N)3^(J+rK)y=W,
  then min(A,K,B,N)<=M(C,H). There are no restrictions K<=A,
  N<=B or J<=L in this arithmetic assertion. For actual shortcut
  parity segments u^r h v^s, with word data (A,K,c_u), (B,N,c_v)
  and (L,J,c_h), the equation holds for the integer lifts
  y=((2^A-3^K)x-c_u)/2^(rA),
  z=((2^B-3^N)x'-c_v)/2^(sB), where x and x' are the starts of
  u^r and v^s, and
  W=(2^B-3^N)3^J c_u+(2^A-3^K)(2^B-3^N)c_h
    -(2^A-3^K)2^L c_v.
  The bound is qualitative. No recurrence, bounded-lift forcing,
  bounded-defect forcing or divergent-orbit exclusion is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L611]
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:42:44Z
---

# theory/g2_divergence/L881_bounded_lift_bridge_cells

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L881_bounded_lift_bridge_cells/_proof|_proof]]: Exact bridge elimination, valuation separation and all ten
degeneracy cases for the bounded-lift bridge theorem. ESS gives
qualitative finiteness after the coefficients are fixed.

[[theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence/_index|evidence/]]: Literal-orbit checks of integer lifts and bridge elimination,
valuation and degeneracy controls, and exact boundary witnesses.
These checks do not compute the qualitative S-unit cutoff.

***

## Significance

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/temporal_bridge/_index|temporal-bridge
route]] seeks a consumer for two actual repeated segments separated by
an arbitrary connecting word. This claim provides that consumer under
simultaneous bounds on both integer lifts and the bridge defect. It
does not require mechanical words, a unimodular determinant, maximal
repetition, positivity, or divergence for its arithmetic assertion.

The conclusion bounds the minimum of the four parent coordinates.
It does not bound the number of chronological events with a small
coordinate, their positions, or their bridge lengths.

**Dependency roles.**
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 supplies
the imported ESS finiteness theorem]] for nondegenerate equations in
groups of ranks eight and two. Its import standing is tier 1. The
specialization and degeneracy argument here are author work; the source
proof is not reproved here.

## Proof

The [[theory/g2_divergence/L881_bounded_lift_bridge_cells/_proof|proof]]
first derives the actual-word identity and integer lifts. It then
expands the equation into five terms. Nine possible vanishing pairs
are impossible when all parent coordinates are large; the tenth
reduces to finitely many differences of a power of two and a power of
three. The nondegenerate case uses L611 directly.

## Scope and sign-site

Both lifts are signed **integers**, not merely bounded rational numbers.
The positive `+1` in the shortcut map determines each word carry and
the bridge defect. An actual segment supplies lift integrality; it
does not supply lift boundedness. The finite coefficient set in the
S-unit step requires the bridge defect bound as well.

The [[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|pd-separated
deep-run identity in L882]] tests one guaranteed orbit inventory.
Its bridge defects grow, and its parent cells are both `(1,1)`, so it
does not instantiate this claim's growing-coordinate contradiction.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L881_bounded_lift_bridge_cells/evidence/main.py
```

The finite controls check the affine identity against literal positive
orbits, valuation separation, and the exceptional vanishing pair.
They do not calculate `M(C,H)` or replace the imported infinite theorem.

## Current standing

Proved, tier 0: author-recorded by Plasma AI, using L611 at its stated
import standing. No independent examination or formalization is claimed.

## Roadmap

The linked research route still owes actual cofinal events with all four
coordinates tending to infinity and common bounds on the two lifts and
the bridge defect. That is a dynamical obligation, not a consequence
of the S-unit count.
