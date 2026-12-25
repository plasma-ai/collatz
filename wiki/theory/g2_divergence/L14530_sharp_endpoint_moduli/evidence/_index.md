---
name: theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence
desc: |
  Check all 2224 choices of width, cap and exponents through
  width six by counting weighted sums. Read the parity blocks
  of the mass seventeen witness directly.
tags: []
sources: []
created: 2026-12-24T03:29:05Z
updated: 2026-12-24T03:30:36Z
---

# theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence

[[theory/g2_divergence/L14530_sharp_endpoint_moduli/_index|..]]

[[theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence/main.py
~~~

Allow a few seconds. Both modes use the standard library and the
repository harness with integer arithmetic. All inputs are in the
program. The default covers $1\le n\le6$, $1\le m\le16$ and
$0\le p,q\le n$. The flag `--quick` restricts $n$ to at most
four, giving $864$ choices in place of $2224$.

A column with signed weights can be written as $s_i-c'$,
where $0\le s_i,c'\le m$, by subtracting the sum of the
negative weights from both the weighted bit sum and the offset.
Conversely [Section 3 of the proof](../_proof.md) realizes every
list of the $s_i$ with unit weights. Choosing the offset $c'$
then realizes the desired differences.

Two bit sets mark the weighted sums reached by at least one
and by at least two lists of the $s_i$. Each next digit shifts
both sets by its weight times its value. Intersections between
distinct choices also contribute to the second set. A second
list at $c'(9^n-8^n)$ detects a nonconstant list with zero
weighted difference. Above that point test all positive multiples
of $8^p9^q$ as differences. Reflecting $s_i$ and $c'$ about
$m/2$ accounts for the negative ones. Compare the resulting
decision with the formula at every grid point.

Both modes construct the sixteen binary rows for $d_i=16-i$
at width eight, solve for a starting residue and iterate from
it to check the tape and both endpoints. They also iterate
twelve shortcut steps from $4331$ and
check the states, endpoint multiples and nonzero digits.
Arbitrary widths require the proof.
