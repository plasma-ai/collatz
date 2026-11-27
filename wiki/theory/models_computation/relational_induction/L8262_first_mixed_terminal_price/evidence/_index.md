---
name: theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence
desc: "Exact constants, carry identities, terminal inequalities under relaxed necessary conditions, and control cycles."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:41:44Z
---

# theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence

[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_index|..]]

[[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) using `uv run --no-sync python` from the repository
root. It uses standard-library integer and rational arithmetic and
`tools.Checker`, runs on one CPU in under a minute, and reads no output cache.

The check reconstructs the source word and its carry, all numerical
constants in the proof, and candidate terminal expressions for
j=64,...,2000 and four fixed r,t pairs satisfying the two necessary size
bounds. The inverted source in these last tests may be rational; these
are deliberately relaxed arithmetic tests, not native integer witnesses
and not evidence that a terminal guard is nonempty. Native provenance is
the hypothesis of the theorem and is retained in L8261.

The proof, rather than the finite test domain, establishes all infinite
quantifiers. The evidence also replays the required disjoint control cycles.
