---
name: theory/g0_cycles/literal_compensation/L10631_powered_boundary_classification
desc: "All-period native fixed-mean censuses classify twenty smooth powered B/C charts; only ten physical charts admit an A interior."
tags: []
sources: []
id: L10631
statement: |
  Let A,B,C be the unit-forcing light maps in L10626. Exactly twenty
  affine maps T(Y)=uY+t with u>0 and u,t in Z[1/6] satisfy complete literal
  identities T B^r=L_V T and T C^s=L_W T for some positive integers r,s
  and positive exponent words V,W. Among these, exactly the ten physical
  phase charts listed in the proof also admit S=L_P T and
  S A^q=L_H S for some nonnegative-length positive-word prefix P, positive
  q and positive word H. All ten have minimal powers r=s=q=2 and
  reproduce actual source phases. They cannot supply an ordinary
  half-period target on an original primitive source with an odd number
  of paired exchanges. This classifies this common-chart design only.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10631_powered_boundary_classification

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10631_powered_boundary_classification/_proof|_proof]]: Author proof of L10631, including its exact hypotheses, controls and limitations.

***

The classification permits arbitrarily large powers and target periods.
The finite reduction is a bound on cycle minima at prescribed mean
exponent, followed by exact resolution of every possible minimum. It is
not a bounded-period extrapolation. Grouping A with neighboring returns
in L10626 avoids the separate-A-interior requirement.

## Standing and evidence

Author-recorded tier 0. No independent whole-statement review or promotion
is asserted. The [full argument](_proof.md) gives the precise scope.
[[research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/_index|The retained evidence]] reconstructs the required
words and computations from exact inputs. Run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`
from the repository root.

## Roadmap

The stated claim has no open clause. The
[[research/g0_cycles/higher_support_literal_descent/closed_return_repairs/_index|whole cycle sketch]] retains the unknown ordinary-source
selector, uncovered source classes and original coprime totals. This result
does not settle L526.
