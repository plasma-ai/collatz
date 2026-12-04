---
name: theory/models_computation/L8426_negative_rational_template_descent
desc: "Two full windings of any negative rational template, with an optional partial winding and a contracting zero tail, strictly lower every ordinary positive integer source."
tags: []
sources: []
id: L8426
statement: "Let T be the shortcut 3x+1 map. Let Q be a nonempty binary word of length p and odd count k with 3^k>2^p. Let r>=2, let R be a proper prefix of Q, possibly empty, and let b>=0. Put W=Q^r R 0^b. If the complete multiplier of W is less than one, every positive integer x whose physical parity word begins with W satisfies T^|W|(x)<x. The core Q, its length, and r are unrestricted."
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:47:02Z
---

# theory/models_computation/L8426_negative_rational_template_descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8426_negative_rational_template_descent/_proof|_proof]]: A denominator-aware pivot at an arbitrary negative rational cycle gives a uniform odd-count bound and a complete ordinary-input remainder.

[[theory/models_computation/L8426_negative_rational_template_descent/evidence/_index|evidence/]]: Exact analytic-tail inequalities, gap reduction, all expanding cores and partial windings, literal ordinary-input guards, and native controls.

***

The expanding core Q has a negative rational fixed point. The proof
uses that point as a reference while keeping x an ordinary integer and
keeping the literal unit offset. It does not replace x by the numerator
of a rational orbit.

The [proof](_proof.md) bounds any hypothetical nondecreasing instance
uniformly in the core, its period and the number of windings.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the published-source-qualified logarithm bound]].
Exact power-gap reduction leaves 27,324 cores and a short complete
guard check. None has a nondecreasing ordinary instance. The
[evidence](evidence/_index.md) recomputes the reduction and every case.

**Standing.** Author-recorded, tier 0. The imported logarithm theorem
is used at L328's recorded scope; it is not reproved here. No
independent examination or novelty comparison with all periodic-word
exclusions is claimed.

No positive integer cycle can have W as a complete cyclic word. More
locally, the minimum of a nonterminal integer cycle cannot begin with
such a contracting prefix. The missing universal step is occurrence
of a usable prefix, or a different source-dependent reduction.
The theorem does not supply that step.

Run the complete evidence from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L8426_negative_rational_template_descent/evidence/main.py
```

## Roadmap

No obligation remains for the stated local descent. Occurrence of a
usable prefix in a hypothetical nonterminal cycle is open in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/template_pivots|template-pivot sketch]].
