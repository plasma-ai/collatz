---
name: theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence
desc: |
  Compute the maximum three-wait cost over all odd 12-bit
  offsets at every level modulo 1024. Replay one maximizer
  per level directly from the two shortcut bits.
tags: []
sources: []
created: 2026-12-23T03:07:31Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence

[[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/_index|..]]

[[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/evidence/main.py --quick
~~~

Allow about five seconds. The program uses the standard library
and repository tools, with no input files. Both modes check
equation (3) of the [[theory/g2_divergence/L14428_odd_frequency_of_a_biased_companion/_proof|proof]]
over $1024\cdot2048=2097152$ starting states.

At the leaves the code computes the expectation bounds with
exact fractions, then multiplies by $4^3$ and requires integers.
At precision $h$ it stores the values times $4^{3+h}$.
Python integers perform all arithmetic. The unsigned 64-bit
rows suffice since each entry is at most $72\cdot4^{15}$.

For a level $a$ put $d=((3^a\bmod 2^h)-1)/2$. The row
calculation uses the following offsets modulo $2^{h-1}$,
in order of reference bit one then zero. At $E=2z$ they
are $3z,z+d$. At $E=2z+1$ with a remaining mismatch
they are $3(z+d+1),z$. The latter two change level by
$+1,-1$ respectively. Full mode also takes a maximizing
odd offset at each level, using representatives $-512$ to
$511$, and follows the binary tree by the shifted identity
(1) to the same leaves. Quick mode omits this replay.

The sum of the 1024 maxima must be $9728785360960$ at
scale $4^{15}$. The program checks the mean per mismatch,
the addition of $1/1024$ and the resulting frequency bound
as fractions. The validity of the leaf bounds, the cost of
clipping and the estimates for long waits and random paths
require the proof.
