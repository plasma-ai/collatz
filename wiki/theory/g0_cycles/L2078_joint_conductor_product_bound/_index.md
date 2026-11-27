---
name: theory/g0_cycles/L2078_joint_conductor_product_bound
desc: "Open product-conductor lower bound sufficient to exclude every constant-height positive ordinary-integer source."
tags: []
sources: []
id: L2078
statement: |
  Let f be any positive exponent word with 2^a>3^t, where t is its
  length and a its total. Let R be any odd reversal set and assume
  L=min_{i in R} f_i>=2. Let q and d be the reduced denominators of
  the cyclic unsigned and signed recurrences in L2073. Then qd>=4^(L-1).
  Equivalently, if xbar=rho/(2^a-3^t) and
  v=rho_R/(2^a+3^t), the product of the two cancellation gcds is
  at most ((2^a)^2-(3^t)^2)/4^(L-1).
status: open
depends_on: [L2073]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# theory/g0_cycles/L2078_joint_conductor_product_bound

[[theory/g0_cycles/_index|..]]

***

The statement is **open**. Finite tests and the family theorem below
do not establish a uniform bound. No verification tier or strictly
weaker keystone classification is asserted.

By [[theory/g0_cycles/L2073_joint_word_denominator/_index|L2073's exact unit-source test]],
an ordinary integral source at eligible height $H<L$ would have
$qd\mid(2^H+1)(2^H-1)<4^{L-1}$. The proposed lower bound would
therefore exclude every such source. It is at least as strong as that
exclusion; neither a converse nor strictness is proved here.

[[theory/g0_cycles/L2075_repeated_base_conductor_bound/_index|The repeated-base theorem]]
proves the bound for arbitrary odd reversal schedules on repetitions
of $(1,L)$, $L\ge3$.
[[theory/g0_cycles/L2076_projective_odd_period_rigidity/_index|The period theorem]]
determines the primitive signed repetition count for each fixed scalar
itinerary and $d$, but does not bound the varying primitive itinerary.

## Roadmap

The remaining estimate must control both cancellation gcds uniformly
in the primitive word, all block lengths, and reversal order. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/failures|counterexamples to the real-floor, minimum-placement and unequal-block substitutes]]
do not refute this statement. The multiplier-five version is false:
$f=(1,4)$ with its last letter reversed gives $q=1$, $d=57<64$.
Any proof must therefore use more than a forcing- or multiplier-invariant
positivity argument.
