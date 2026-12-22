---
name: theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence
desc: |
  Compare forward counts with inverse lists, ternary classes
  and intermediate values on finite samples.
tags: []
sources: []
created: 2026-12-16T13:46:19Z
updated: 2026-12-16T13:46:19Z
---

# theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|..]]

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence/main.py --quick
~~~

Both modes run the same three integer comparisons in a few
seconds. Each compares sorted lists with multiplicity.

- At twice the delay use every odd unit $x\le31$ and $2\le k\le10$.
  Reverse every possible number of final halvings before the
  last odd step. The odd parent of $v$ is a unit precisely for
  $v\equiv2,8\bmod9$. Compare with direct iteration through the
  inclusive cutoff. The 99 rows give 455 matches, 358 even and
  eight at the cutoff.
- For every odd unit $z\le23$, $2\le j\le6$, $|h-2j|\le2$,
  split after each possible positive number of odd returns
  below $j$. Choose the ternary class making the initial odd
  input one modulo three, as in Section 4 of the proof.
  The 600 comparisons give 184 matches counting splits.
- For eight inputs, $1\le k\le4$ and $0\le r\le4$, split a
  match at $t=5k$ and recover the starts from all possible
  intermediate units. The 160 comparisons give 624 matches.
  For the 194 with a different intermediate site, compare
  the predicted first odd depth with direct odd iteration.

A positive start reaching $z$ in $h$ steps with $j$ odd
departures is at most $2^h z/3^j$ by the affine formula.
This supplies the enumeration limits in the last two tests.
They check finite identities on actual trajectories.
The asymptotic estimates and implications on escape use
the [[theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof|proof]].
