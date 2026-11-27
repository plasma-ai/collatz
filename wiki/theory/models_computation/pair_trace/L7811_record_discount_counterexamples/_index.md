---
name: theory/models_computation/pair_trace/L7811_record_discount_counterexamples
desc: "Exact full-source counterexamples to two constant discounts at new records."
tags: []
sources: []
id: L7811
statement: |
  Let f_q(x)=x^(-2) sum_(y hits x) h_x(y)^2 q^R_x(y), with full
  first-hit clocks and original-source record counts for positive
  shortcut Collatz. Its Bellman gap is f_q(Tx)-g(x)^8 f_q(x).
  For q=4/9 this gap at x=11, Tx=17 is strictly less than -1/500.
  For q=7/8 the gap at x=161, Tx=242 is strictly less than -1/10000.
  Both inputs are noncyclic. The estimates include every positive
  source by an exact subtotal through 4096 and a rigorous omitted-source
  bound. They do not assert failure for every constant 0<q<1.
status: proved
tier: 0
depends_on: [L7808]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7811_record_discount_counterexamples

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7811_record_discount_counterexamples/_proof|_proof]]: Proof of L7811 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

Both constant clocks are coercive and have finite initial charge.
Their failure is aggregate Bellman payment. These counterexamples do not
refute source-dependent clocks such as \(2^y/(2^y+R)\).

**Dependency roles.** [[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_index|L7808 supplies the kernel definition, positive-carry domination and Bellman form]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
