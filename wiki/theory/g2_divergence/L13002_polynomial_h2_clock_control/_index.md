---
name: theory/g2_divergence/L13002_polynomial_h2_clock_control
title: "A formal H2 word with polynomial homogeneous growth"
desc: "A deterministic feedback word has depth-two full-pd points, finite real carry and polynomial growth, without an asserted ordinary integer address."
tags: []
sources: []
id: L13002
statement: |
  Let A=110 and B=10 have homogeneous multipliers a=9/8 and b=3/4.
  Start with A^3. Put p0=1 and F_m=((m+16)/16)^(5/4).
  After m chosen blocks, choose A when p_m<=F_(m+1), otherwise choose B,
  and multiply p_m by the chosen multiplier to get p_(m+1).
  Then bF_m<p_m<=aF_m for all m>=0. The infinite formal parity word
  has P_t=Theta(t^(5/4)), all odd runs at most2, and infinitely many
  depth-two full-pd points. Every nonempty homogeneous prefix exceeds1.
  For every positive formal real starting value x, its affine trajectory
  stays above x, has X_t=Theta(t^(5/4)), and normalized carry tending to
  a finite limit kappa-x. Its real-tail ratio is O(t^(-1/4)), equivalently
  O(X_t^(-1/5)). No positive ordinary integer realization is asserted.
  Thus the formal envelope and real-completion hypotheses alone do not
  imply t=O(log X_t).
status: proved
tier: 0
depends_on: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# A formal H2 word with polynomial homogeneous growth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13002_polynomial_h2_clock_control/_proof|_proof]]: A two-sided feedback envelope gives polynomial prefix growth, bounded run depth and summable real carry.

[[theory/g2_divergence/L13002_polynomial_h2_clock_control/evidence/_index|evidence/]]: Exact feedback decisions and affine-prefix checks on four finite lengths, supplementing the infinite envelope proof.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) proves
the infinite construction. It concerns a formal parity word, not a
counterexample to L528 or an ordinary-source growth theorem.

This complements [[theory/g2_divergence/L12998_bounded_defect_h2_controls/_index|the expanding bounded-defect controls of L12998]]
by making homogeneous growth polynomial rather than exponential.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13002_polynomial_h2_clock_control/evidence/main.py
```

The exact finite checks cover16,64,256 and1024 chosen blocks; the
asymptotic result follows from the displayed induction and convergent
tail estimate in the proof.

## Roadmap

Any exponential clock-to-height estimate for the hypothetical ordinary
source requires information beyond these formal hypotheses. The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/canonical_targets|canonical-target attempt]]
records where that missing ordinary-source input would be used.
