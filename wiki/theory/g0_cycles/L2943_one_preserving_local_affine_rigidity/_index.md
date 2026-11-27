---
name: theory/g0_cycles/L2943_one_preserving_local_affine_rigidity
desc: "Every exact finite-window affine rule on the full binary shift that preserves source-one rows and positive target exponents is the identity."
tags: []
sources: []
id: L2943
statement: |
  Fix nonnegative integers a,b and let a state be a binary window
  (e_(i-a),...,e_(i+b)) in {1,2}^(a+b+1), with successor state
  shifted one position and an arbitrary new binary letter. On every
  such edge s->t write e for its current letter. Suppose H is an
  integer function on states, v is a rational function on states,
  and lambda is rational, such that u_s=2^H(s) satisfies
  u_s=lambda+2^e v_t-3v_s, f=e+H(t)-H(s)>=1, and H(t)=H(s)
  whenever e=1. Then H is constant, lambda=2^H, and v is identically
  zero. In particular every target exponent f equals its source e.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# theory/g0_cycles/L2943_one_preserving_local_affine_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_proof|_proof]]: Padding by ones fixes the affine boundary chart, and positive-word injectivity forces every finite output word to agree.

***

**Standing.** Complete author proof, tier 0. The full binary shift and
exact affine identities are essential hypotheses. This is a restriction
on a proposed constructor, not an exclusion of Collatz cycles.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/local_rules|local-rule
attempt]] tested finite rational kernels before the arbitrary-window
argument. The unrestricted proof allows past context and anticipation.
It leaves actual-source-only rules, restricted languages, conductor
congruences, unbounded state and changes at source-one rows outside its
scope.

**How to verify.** Read [_proof.md](_proof.md). The finite calibration is
replayed by `uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py`
from the repository root. Its widths one through four do not establish
the theorem for arbitrary windows; the proof does.

## Roadmap

The stated rigidity theorem is complete at author standing. A whole-source
or unbounded-state construction remains a separate open possibility.
