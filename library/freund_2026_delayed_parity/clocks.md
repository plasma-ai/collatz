---
name: freund_2026_delayed_parity/clocks
title: "Two clocks on a finite quotient"
desc: |
  The two clocks at first entry, reduced modulo a
  varying lattice, are uniform precisely when the
  scaled dual has no short nonzero vector.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# Two clocks on a finite quotient

[[freund_2026_delayed_parity/_index|Source digest]]

***

**Read status: claims checked.**
[TARGET, §§3–5](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/TARGET.md#L192-L353)
studies a first visit to one, to any fixed target prime
to three or to a fixed finite set containing such a target.
Use the shortcut date and the number of odd departures.
At a fixed set condition on entry. If $v=\log_2 X$ and
$\theta=\log_2 3$, every nonzero vector $(r,s)$ in the dual
of the clock lattice must escape bounded regions after the
transformation
$$
 (r,s)\longmapsto\big(\sqrt v(r+s/\theta),-s/\theta\big).
$$
More precisely the shortest nonzero transformed length must
tend to infinity. This is also sufficient. For the ordinary
number of steps to one and modulus $m$, the criterion is
$m=o(\sqrt v)$ and
$\sqrt v\,\|km/(1+\theta)\|/m\to\infty$ for each fixed
positive integer $k$. The draft uses the complementary
frequency with the same distances to integers. Convergent
denominators show that $m=v^{1/4}$ can fail.

[TARGET, §§6–7](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/TARGET.md#L355-L439)
extends the argument to certain infinite sets, including
the squares, by truncation of the first visited site.
For ordinary first entry a shortcut can skip a target.
The source includes the odd predecessor of each skipped
target before counting the final step.

[CLOCK, §§1–3](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/CLOCK.md#L61-L238)
gives the local law at a growing threshold $R$ with
$v=\log_2(X/R)\to\infty$. Its proof compares starting
widths by parity. The overshoot density can also be
read in [RENEWAL, §1](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/opposite/RENEWAL.md#L9-L53).
[QUOTIENT, §§1–5](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/QUOTIENT.md#L1-L271)
retains the entry site for the uniformity test. Adding
both remaining counts from that site, recording a new
site or discarding some sites preserves sufficiency.
The draft makes no claim of necessity after an arbitrary
continuation.

The local law in the article includes the exact entry site.
Periodizing the approximating densities gives the discrepancy
for all lattices. This also estimates the error near a
resonance, even when the discrepancy has no limit.
