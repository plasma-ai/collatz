---
name: theory/g0_cycles/L2789_ternary_carry_descent_family
desc: "An explicit unbounded word family admits literal ternary convolution and ordinary maximum descent."
tags: []
sources: []
id: L2789
statement: |
  Let B be any finite word over {1,3}, including empty, and let
  w=(1,B,2,1,3,B,2,3), h=|B|+3, b=sum(B)+6, K=2h, A=2b.
  The word w is primitive. Its cyclic convolution
  Z_j=2^S_j+8*2^S_(j-1)+2^b*2^S_(j-h) admits carry pattern
  (2,1^(h-2),0)^2 and a target word all of whose exponents are positive.
  If w is a nontrivial positive ordinary cycle, this target is an entire
  nontrivial positive ordinary cycle with primitive odd period at most K
  and strictly smaller maximum. Hence this family cannot contain a
  globally least nontrivial ordinary source under (primitive period, maximum).
  For B=(1) the displayed target has no nonnegative synchronous prefix
  mixture at the fixed clock, although the stated carry construction exists.
status: proved
tier: 0
depends_on: [L2787, L2788]
created: 2026-10-27T13:22:00Z
updated: 2026-10-27T13:45:18Z
---

# theory/g0_cycles/L2789_ternary_carry_descent_family

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2789_ternary_carry_descent_family/_proof|_proof]]: The carry rows, positivity and strict peak comparison for every word over the two-letter parameter alphabet.

***

The target may leave this family. The conclusion concerns a globally
least source; it is not an iteration proof excluding every cycle in the
language. The family has even-even counts by construction, with no such
restriction imposed on arbitrary ordinary sources.

**Dependency roles.**
[[theory/g0_cycles/L2787_positive_cyclic_convolution_transport/_index|L2787 supplies literal integer transport and its decorated inverse]].
[[theory/g0_cycles/L2788_integer_spacing_carry_descent/_index|L2788 supplies the exact crossing formula and primitive-rank accounting]].

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/positive_convolution/evidence/_index|exact evidence checks the finite family grid, matrix obstruction and a larger rational instance]].

## Roadmap

The family construction is complete. Extending it to every hypothetical
least ordinary source is open in the
[[research/g0_cycles/nonaffine_words/positive_convolution/_index|positive-convolution sketch]].
