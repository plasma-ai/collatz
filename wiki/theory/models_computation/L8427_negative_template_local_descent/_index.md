---
name: theory/models_computation/L8427_negative_template_local_descent
desc: "A first multiplier crossing below one with at most three negative unit-template runs strictly lowers its ordinary integer source; all nondecreasing contracting instances are classified."
tags: []
sources: []
id: L8427
statement: "Let x>1 be an ordinary integer following a nonempty shortcut 3x+1 word W=P1 0^b1 ... Pj 0^bj, with j<=3, nonnegative bi and Pi finite prefixes from arbitrary phases of the negative cycles through -1, -5 and -17. If the multiplier of W is less than one and every proper prefix has multiplier at least one, then T^|W|(x)<x. Without the proper-prefix condition, some row among the first |W|+1 steps is below x."
status: proved
tier: 0
depends_on: [L328, L8425]
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:47:02Z
---

# theory/models_computation/L8427_negative_template_local_descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8427_negative_template_local_descent/_proof|_proof]]: Virtual fixed points transfer the template-pivot bounds to finite paths; a complete residue test classifies every nondecreasing contracting three-run instance.

[[theory/models_computation/L8427_negative_template_local_descent/evidence/_index|evidence/]]: All oriented input guards after the real-pivot length reduction, the exact finite exception list, and first-crossing checks.

***

This is a local statement on one ordinary source; it assumes no
integer cycle. A virtual rational fixed point transfers the positive
pivot bounds in
[[theory/models_computation/L8425_negative_template_three_run_exclusion/_index|L8425's three-run proof]]
to a hypothetical nondecreasing finite path. The
[proof](_proof.md) then checks the complete physical input guard.

There are four nonterminal exceptions to endpoint descent without
the first-crossing hypothesis: 7, 9, 19 and 25 each increase by one
on one length-eight word. Every exception has an earlier multiplier
crossing and takes an even step below its starting value immediately
after the displayed word.

**Standing.** Author-recorded, tier 0, with the same L328
published-source-qualified logarithm input as L8425. No independent
verification or universal source coverage is claimed.

Run the [complete evidence](evidence/_index.md):

```sh
uv run --no-sync python wiki/theory/models_computation/L8427_negative_template_local_descent/evidence/main.py
```

## Roadmap

No obligation remains for the stated local descent. Selecting a full
decomposition from an arbitrary cycle is open in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/template_pivots|template-pivot sketch]].
