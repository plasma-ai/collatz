---
name: theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence
desc: |
  Reproduce the 50 shifted word comparisons and the maximum
  odd count surplus on seven million odd starts. Check the
  constants and four translated pairs with both kinds of visitor.
tags: []
sources: []
created: 2026-12-23T02:58:18Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence

[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/_index|..]]

[[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/evidence/main.py --quick
~~~

Allow tens of seconds for the full run and a few seconds for
quick mode. Both use integer and rational arithmetic in the
repository environment, with no data files.

For the [[theory/g2_divergence/L14408_first_contact_after_an_adjacent_exchange/_proof|comparison after the last deficit]],
compute one binary representative for each of the 50 words
$A^kD^jA^{12-j}$ with $0\le k\le24$, $j=7,8$. Check its
bits. Starting four higher, find the first simultaneous tie
in site and odd count before the shifted count falls behind.
Check all dates in the table, including the empty cases.

For every odd $b<14\,000\,000$ find the maximum of
$2J_h(b)-h$ over all prefix lengths. Starting at one with
maximum one, compute in increasing order of $b$ through the
first smaller odd site and use its stored maximum for the
rest. Check that the overall maximum is 92, first at
$8\,400\,511$. Quick mode replaces this range by odd
$b<20\,480$ with maximum 37 first at $13\,255$. Only the
full run verifies the finite surplus bound used in the proof.

Both modes check the two deficits in (5), the small cut
inequalities and the final density bound in (8). For
$(m,M)=(1,265),(25,300)$ with and without the extra terminal
bit, choose the translation with $3^{M+4}\mid d$ and a start
in the simultaneous exception class. Check both prescribed
words, both visitors to date one and the visitor saving $m$
steps at $n-1$ on the second path. These examples test the
translation congruences. They do not select a deadline for
the density estimate or check the asymptotic conclusions.
