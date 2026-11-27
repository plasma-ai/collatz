---
name: theory/models_computation/L9685_balanced_offset_rational_family
title: "L9685: balanced offset rational family"
desc: "Balanced B/G words give rational source and target cycles of unbounded minimum in the critical exponent range, outside both canonical exceptions."
tags: []
sources: []
id: L9685
statement: "There is a sequence of positive rational native 3x+1 cycles whose words are concatenations of B=(1,3,1) and G=(1,2,3,1,2,1,1), such that the minima of these cycles and of their offset-three replacement cycles tend to infinity. Source and target have the same n,E, their ratio E/n tends to log_2(3) from above, and for all sufficiently long members the target whole maximum is strictly smaller. In this sequence 0<E-n*log_2(3)<log_2(81/64)<1 and n+E is even. Consequently D=2^E-3^n>1 does not divide 2^E-1, and there is no lower positive conductor 2^(E-r)-3^n with r>=1. This is a rational family, with no assertion of ordinary integer realizability."
status: proved
tier: 0
depends_on: [L9683, L9684]
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# L9685: balanced offset rational family

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9685_balanced_offset_rational_family/_proof|_proof]]: Uniform bounds on balanced contiguous products give growing rational minima and exponent totals immediately above the critical line.

***

This calibration shows that the conditional language of L9684 cannot be
dismissed by a fixed upper bound on its minimum label or by the easy
$E/n\geq5/3$ exclusion. It does not turn rational cycles into integer ones.

**Standing.** Author-recorded tier 0, with the
[[theory/models_computation/L9685_balanced_offset_rational_family/_proof|balanced-product proof]].
No independent or formal verification is asserted.

**Dependency roles.**
[[theory/models_computation/L9684_integer_offset_block_descent/_index|L9684 supplies the exact block replacements and affine height inequalities]];
its ordinary-integer theorem is not applied to rational inputs. Its explicit
affine inequalities apply once the rational cut labels exceed the same lower
bounds.
[[theory/models_computation/L9683_exceptional_native_order_criteria/_index|L9683 excludes the first exception by parity]].

## Verification

Read the proof. An exact 43-block recipe, with $(n,E)=(253,401)$, is checked by:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

The script checks the rational phases and full maxima, not just approximate
logarithms. The infinite assertion rests on the proof.

## Roadmap

No author-proof obligation remains for this rational family.
[[research/models_computation/native_offset_descent/_index|The integer coverage problem]]
requires additional structure that is absent from this calibration.
