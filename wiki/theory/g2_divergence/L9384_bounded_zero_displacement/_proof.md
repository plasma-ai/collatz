---
name: theory/g2_divergence/L9384_bounded_zero_displacement/_proof
title: "Bounded zero displacement — proof"
desc: "A zero-free inner interval gives a bound on every future odd run, hence on the full depth envelope."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:30:00Z
---

# Bounded zero displacement — proof

***

For a positive ternary shortcut orbit, $d(t)=v_2(x_t+1)$ is exactly the
number of consecutive odd steps starting at $t$. In particular every odd
run is finite and each orbit has infinitely many parity zeros.

Take $t$ late enough that all zeros at the following clocks are in the
given matching. If the output is odd throughout $[t,t+\ell)$, a source
zero in $[t+R,t+\ell-R)$ would have its matching output zero inside
$[t,t+\ell)$, a contradiction. For $\ell>2R$ this proves
$d_x(t+R)\ge\ell-2R$; for $\ell\le2R$ the desired bound is automatic.
With $\ell=d_y(t)$, this gives

$$
d_y(t)\le d_x(t+R)+2R.
$$

Apply this inequality at every $t+s$, subtract $2s$ after multiplying
by three, and take the maximum over **all** $s\ge0$. The result is

$$
D_y(t)\le D_x(t+R)+6R.                            \tag{1}
$$

These are full envelopes, not truncated tests for pd. By
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's envelope characterization]],
cofinally bounded $D_x$ gives cofinally bounded $D_y$, hence H2 for $y$.
The fixed shift $R$ of the clock does not affect cofinality.

Let $Z_x(t),Z_y(t)$ be the counts of zeros before $t$. Away from the
discarded prefixes, the matching yields

$$
Z_x(t-R)-c\le Z_y(t)\le Z_x(t+R)+c
$$

for a constant $c$ accounting for the fixed index shift and prefixes.
At most $2R$ zeros lie in the intervening interval, so $Z_y-Z_x$ is
bounded. Since $q_y-q_x=Z_x-Z_y$, the odd-count difference is bounded.
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 therefore gives divergence of the same ordinary output]].

## Scope and controls

The zero-matching argument is combinatorial. Its H2 interpretation uses
the ternary identity for odd-run lengths and L4506, whose full-envelope
finiteness uses $27<32$. Its divergence conclusion uses positivity and
ordinary integrality through L9383.

The $5x+1$ cycles through 17 and 13 are disjoint, with repeated parity
words $1100100$ and $1110000$. Their corresponding zero positions differ
by at most one. Thus bounded zero displacement alone does not force
merger. These cycles are not divergent and do not contradict the claim.
The retained research evidence replays both native cycles exactly.
