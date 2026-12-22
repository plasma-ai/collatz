---
name: theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence
desc: |
  Reconstruct the two ternary witnesses and bound the
  four probabilities by integer and rational arithmetic.
tags: []
sources: []
created: 2026-12-16T11:52:00Z
updated: 2026-12-16T11:52:00Z
---

# theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence

[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_index|..]]

[[theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13914_first_meetings_on_successive_rises/evidence/main.py --quick
~~~

Both modes run the same calculation. It takes a few seconds or
less. The check uses integers and fractions. It counts reverse
words by their odd steps and remaining ternary residue, charges
unstopped prefixes at length 36, and includes the tail of signed
levels above 11. It also recovers both classes of witnesses
and checks numerical inequalities in the image estimate.

See the [[theory/g2_divergence/L13914_first_meetings_on_successive_rises/_proof|proof]] for the
cut on a visiting path, the estimates justifying the two
truncations and the comparison with the limiting law.
