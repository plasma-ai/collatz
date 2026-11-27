---
name: theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form
desc: "Actual half gaps have an odd crossing structure, a minimal height-three boundary and exact two-sided carry equations."
tags: []
sources: []
id: L10633
statement: |
  Let one positive odd integer 3x+b cycle, b positive and odd, have
  original primitive counts (2v,2a). Put d_i=S_(i+v)-S_i-a and
  m_i=2^d_i*x_(i+v)-x_i with cyclic cumulative exponent sums. These gaps
  are nonzero, satisfy the recurrence and product sign law in the proof,
  and have an odd number of negative-to-positive crossings. If every
  m_i/b is dyadic, each such crossing has d_i>=3, with m_i/b=-1 when
  d_i=3; the corresponding heavy source prefix is exactly (2,1).
  The two actual incident half returns obey the carry equations in the
  proof. If gcd(b,x_0)=1, all normalized differences are dyadic exactly
  when gcd(b,2^a+3^v)=1, and all normalized sums are dyadic exactly when
  gcd(b,2^a-3^v)=1. In this coprime-native case both admissions force b=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form/_proof|_proof]]: Author proof of L10633, including its exact hypotheses, controls and limitations.

***

The normal form retains both incident literal source returns. It
does not replace them by an abstract difference orbit or assert that
all crossing excursions belong to A,B,C. A source with a single crossing
still needs a new target word; changing its count or boundary is allowed.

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
