---
name: theory/g0_cycles/L2588_coupled_endpoint_closure
desc: 'L2588: two uniquely selected endpoint integers are compatible under the full affine prefix exactly when the exponent word has integer closure.'
tags: []
sources: []
id: L2588
statement: >-
  Let m>=3 and c>=1 be odd integers and w=(e_0,...,e_(K-1))
  a nonempty word of positive integers with rho=m^K/2^E<1,
  E=sum e_i. Rotate a phase with every incoming segment gain less
  than one to zero. Put H=cK/[m(1-rho)] and unroll the literal rows
  x_i=u_i*x_0+beta_i. Choose h>=1 with m^h>=H. At phases 0 and
  K-1 intersect [u_i+beta_i,u_i*H+beta_i) with the CRT class
  from one outgoing odd row and h incoming rows, modulo
  2^(e_i+1)*m^h. Each intersection contains at most one integer.
  The word is realized by a positive odd integer cycle with exactly
  these exponents if and only if both intersections are nonempty
  and their elements p_0,p_last satisfy
  (p_last-beta_last)/u_last=p_0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# theory/g0_cycles/L2588_coupled_endpoint_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2588_coupled_endpoint_closure/_proof|_proof]]: Record-phase height, endpoint uniqueness, a short return congruence and full-prefix equality give exact integer closure.

***

The [proof](_proof.md) uses exact incoming congruences, a strict
closed height bound, and the full affine prefix between the endpoints.
It is an arithmetic criterion for closure, not a uniform nonclosure
theorem. For m=3,c=1, excluding its compatible nontrivial primitive
case is equivalent to the positive integer cycle target L526.

**Verification record.** Complete author-recorded proof, tier 0;
no independent review or formalization. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
It checks both signs of the nonzero discrepancy on rational witnesses,
empty endpoint intervals on four hard fixtures, and compatibility on
all required positive-forcing integer controls. Negative-forcing
controls fall outside the hypotheses.

## Roadmap

The criterion is proved. A strict exclusion for every nontrivial
ordinary source is open, as stated in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/coupled_intervals|coupled
interval sketch]]. No claim of a strictly weaker keystone is made.
