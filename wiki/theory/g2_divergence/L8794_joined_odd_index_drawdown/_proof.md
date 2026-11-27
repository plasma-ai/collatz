---
name: theory/g2_divergence/L8794_joined_odd_index_drawdown/_proof
title: "A finite join can have unbounded canonical drawdown \u2014 argument"
desc: "Argument, hypotheses and limits at author standing."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# A finite join can have unbounded canonical drawdown — argument

***

The drawdown of a sequence $(d_k)$ is
$\sup_{i\le j}(d_i-d_j)$. Whole-clock drawdown dominates its restriction
to odd clocks. Finite height gives
$p_k\le k\log_2 3+O(1)$ because the positive summands are bounded.

For $r>0$ the lag is
$$
q_k-p_k=\delta-(p_k-p_{k-r}).
$$
The fixed-length gap sums are unbounded above, so the lag is unbounded
below. One fixed earlier lag therefore gives infinite drawdown.

For $r=-s<0$, the lag is $\delta+p_{k+s}-p_k$. Its fixed-length gap
sums are again unbounded above. They also return infinitely often
below a finite constant. Indeed, summing $p_{k+s}-p_k$ over
$N\le k\le K$ telescopes to at most $s p_{K+s}$, so its average has
limsup at most $s\log_2 3$. It cannot eventually stay above
$s\log_2 3+1$. Unbounded peaks followed by these later returns give
infinite drawdown. Ignoring finitely many initial indices changes
neither conclusion.

With the shifted index, $q_{k+r}-p_k=\delta$ eventually. This is the
correct alignment for a finite join whose prefixes have different odd
counts. A joining construction can instead transfer the identical
future directly and need not pass the canonical same-index bank.

A formal control makes the distinction explicit. Start at label 5 with
the prescribed tape
$$
\prod_{j\ge1}(110)^{100j}0^j,
$$
and prepend one odd branch to make the label 3 join it. Put
$g=(9/8)^{100}/2>1$. The multiplier after level $j$ is
$g^{j(j+1)/2}$, and throughout the level it is at least its preceding
endpoint multiplier. Thus the input has a whole floor of 5, divergence,
and finite height; its additive height is bounded by a constant times
$\sum j g^{-j(j-1)/2}$. The input odd-run bound is two and the output
bound is three. Both heights are finite, giving finite positive charge,
and erased adjacent runs have length at most two.

Here $q_{k+1}=p_k+1$, while the canonical lag is
$1-(p_k-p_{k-1})$ for $k\ge1$, with arbitrarily negative excursions.
The prescribed input fails literally at clock one: $5\to8$ is followed
by an odd branch giving $25/2$. The output fails at clock two. Neither
integer initial label makes this an ordinary counterexample.
