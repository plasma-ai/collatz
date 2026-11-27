---
name: theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope/_proof
title: Supremum envelope and the full-return comparison
desc: Iteration gives necessity; an exact supremum gives sufficient coherent scalar prices.
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Supremum envelope and the full-return comparison

Use the [claim card's notation](_index.md). Iteration gives
\[
 P_{i+r}\le\mu^rP_i+K A_i\frac{\mu^r-2^r}{\mu-2}.
\]
Together with \(E_{i+r}\le P_{i+r}\), \(P_i\le4E_i\), this proves necessity.
Conversely put
\[
 P_i=\sup_{r\ge0}
 \left\{\mu^{-r}E_{i+r}
       -\frac{K A_i}{\mu-2}\bigl(1-(2/\mu)^r\bigr)\right\}.
\]
The \(r=0\) term is \(E_i\); every other term is at most \(4E_i\)
by the interval hypothesis. Thus the supremum is finite and
\(E_i\le P_i\le4E_i\). Separating the zeroth term gives
\[
 P_i=\max\{E_i,(P_{i+1}-KA_i)/\mu\},
\]
which proves the required recurrence.

## Collatz energy and reinforced returns

For the plus-map energies \(E_i=\sum_ev_{A_i}(e)^2>0\) at cutoffs at least
8, every energy with weights in \([1,4]\) lies in \([E_i,4E_i]\).
Conversely every such scalar \(P_i\) is realized by the common weight
\(h_i=P_i/E_i\) on all exits. It is coherent in both adjacent inequalities.

[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|L8710]]
shows that a reinforced-return estimate with \(K_0\) gives the full
recurrence with \(K_0+32\). Conversely the reinforced vector is
coordinatewise no larger than the full next-scale mass, so a full
recurrence with \(K\) gives the reinforced estimate with \(K_0=K\).
Existence with some finite constant is therefore equivalent to the
all-interval condition for some finite constant. This is a reformulation
of an open upper estimate, not its proof or a converse from orbit records.

For a finite list the same proof uses a maximum over available final
indices. The least nonnegative \(K\) is zero or the largest of the ratios
\[
 \frac{E_j-4\mu^{j-i}E_i}
 {A_i(\mu^{j-i}-2^{j-i})/(\mu-2)}\quad(0\le i<j\le4).
\]
The finite evidence recomputes all these constraints and coherent prices.
