---
name: theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/_proof
title: "Literal reverse shells survive every fixed depth \u2014 proof"
desc: "An explicit positive integer family survives arbitrarily long all-one reverse shells with strict ballot and the tested common-gain floors, outside critical original height."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# Literal reverse shells survive every fixed depth — proof

Direct substitution gives
\[
\frac{2x_{j-1}-1}{3}=2^{j+1}3^{J-j}-1=x_j,
\qquad 3x_j+1=2x_{j-1}.
\]
Every \(x_{j-1}\) is odd, so this is exactly a valuation-one step.
The sequence decreases and its last value \(2^{J+1}-1\) is at least
63 for \(J\ge5\). Thus the required lower bound 33 holds throughout.
The cumulative reverse valuation is \(j\), and the credit is \(9j\).
For \(j\ge11\) it exceeds both tested gain floors. As \(J\) is
arbitrary, any fixed depth has an actual positive integer survivor.

However \(x_J>2^J\), hence
\(H(x_J)=\lfloor\log_2(x_J^{16})\rfloor\ge16J>J=A_J\).
This violates the necessary critical original-height inequality. The
family disproves bounded-depth extinction without real height, not a
symbolic induction retaining that height and the actual outgoing profile.
It establishes no positive limiting fraction of surviving residue classes.
The finite tests use \(J=5,11,40,160,400\); the displayed algebra proves
the statement for every \(J\). No cycle exclusion is asserted.
