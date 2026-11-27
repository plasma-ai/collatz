---
name: theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls
desc: "Six strict-band least-period changed-forcing cycles have ordinary normalized S and nonordinary U, with no admitted half word; five boundary controls admit fixed halves."
tags: []
sources: []
id: L12167
statement: |
  For the accelerated map (3x+d)/2^v2(3x+d), the cycles with
  (d,minimum)=(59,181),(59,185),(59,217),(59,149),(59,221),
  and (151,113) have globally least nonfixed primitive period,
  even-even totals (2t,2a) with 3^t<2^a<4^t, and changing
  absolute half-height. After dividing their physical phases by d,
  every folded sum S is an integer, every folded difference U has
  reduced denominator d, and no positive exponent word of length t
  and total a has unit numerator divisible by D=2^a-3^t.
  The five controls (181,23),(181,55),(337,107),(337,91),(337,47)
  instead have a=2t and admit the fixed all-two half word. These
  controls do not refute the complete ordinary S/U implication.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:37:48Z
---

# theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/_proof|_proof]]: Exact cycle, half-admission and least-period certificates, with the normalized sign identity.

[[theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence/_index|evidence/]]: Twelve retained exponent words, exact normalized coordinates and complete shorter-period and half-word checks.

***

The [_proof.md](_proof.md) gives the exact finite certificates and a
complete minimum bound for the shorter-period check. The distinction
between no half word and no nonfixed half word matters at $a=2t$.

**Standing.** Author-recorded exact finite proof, tier 0. These are
changed-forcing controls, not positive ordinary unit cycles.

**Area frame.**
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The ordinary-selection sketch requires both conductors on one source]].
The rational sign-crossing identity still holds for these controls;
its integer-spacing consequence is unavailable.

## How to verify

Read the proof and the [evidence index](evidence/_index.md), then run:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence/main.py

## Roadmap

The finite control statements are closed at author standing. They leave
the complete ordinary half-target implication open.
