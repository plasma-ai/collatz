---
name: theory/models_computation/annular_gluing/L9286_fixed_window_escrow/_refutation
title: "Refutation and surviving first-window bound"
desc: "An exact positive-orbit counterexample separates the valid initial compatibility window from the false all-window bank."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# Refutation and surviving first-window bound

***

Use the finite chart and climb definitions of
[[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]]. For a port p, beta(p) is the time
L(p) to its climb's final port q(p), plus F(j(q(p))), where
F(j)=2^(j+1)-2. The signed debit telescopes to
elapsed+beta(last)-beta(m).

For the exact original m=6631675, the native orbit terminates, so every
chart and climb used in the witness is finite. The retained executable
evidence constructs its full path, selects ports by actual annulus changes,
and finds the downward chart

\[
t=40:\quad 8951251949\longmapsto3356719481.
\]

The new port's upward climb ends at 20114203639877 at t=71, A=91. Direct
evaluation of the two beta values gives debit 35167192219679 and cumulative
signed debit 35184355311686. Both exceed the proposed fixed bank
2*3^26+26=5083731656684. These exact witness values are retained as inputs
and recomputed; an independent choice of a new source is not involved.

The initial-window implication survives. Put K0=bit_length(m)+3 and
M0=2^K0. If the climb top of the last port is reached at time t_q with
A_(t_q)+1<=K0, the compatible center gives
q<2^(K0-A_(t_q))*3^t_q<=3^K0. Also t_q<=A_(t_q)<K0 and F(j(q))<=2q.
The cumulative signed debit is at most t_q+F(j(q))<K0+2*3^K0.
It is the unsupported extension beyond this window that the witness
defeats. A lower bound on raw center sizes or on a particular bit-charge
ledger does not exclude every net reserve with exactly matched liabilities.
