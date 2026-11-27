---
name: theory/g0_cycles/L2725_full_u_without_fixed_edges
desc: "An exact primitive even-even full-U cycle has no fixed U-state edge anywhere, although it still has a strict physical cut."
tags: []
sources: []
id: L2725
statement: "For the positive exponent word w in evidence/assets/word.json, let t=306, a=485, D=2^a-3^t, M=2^a+3^t, x_i=rho(rotation_i(w))/(DM), h_i=sum_{j=0}^{t-1}w_{i+j}-a, P_i=2^max(-h_i,0)x_i, Q_i=2^max(h_i,0)x_{i+t}, U_i=P_i-Q_i, and S_i=P_i+Q_i, with cyclic indices modulo 612. The word is primitive of length 612 and total 970, 3^t<2^a<4^t, 5459<min_i x_i<5460, and |h_i| is nonconstant. Every U_i is integral and every x_i and S_i has reduced denominator D>1. At every one of the 612 edges, (h_i,U_i)!=(h_{i+1},U_{i+1}). Nevertheless some nonzero physical difference has H6=|z||z|_2|z|_3 strictly below one."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2725_full_u_without_fixed_edges

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2725_full_u_without_fixed_edges/evidence/_index|evidence/]]: Direct reconstruction of a full-U anticycle with no fixed edge and a strict physical-difference certificate.

***

This finite author result refutes the proposed intermediate assertion that
full U, positivity, the slope band and a large minimum force a fixed edge
in the $(h,U)$ path. It does not refute a supplier of longer return blocks,
a weighted cut theorem, or an ordinary-source theorem. Ordinary S is absent.

[[research/g0_cycles/full_u_weighted_selection/constructions|The construction analysis explains the valid local rigidity lemma and why it needs a separate global supplier]].

## Proof and verification

The complete exponent list is the input to the adjacent `evidence/main.py`.
The driver evaluates
$\rho(w)=\sum_{j=0}^{n-1}3^{n-1-j}2^{w_0+\cdots+w_{j-1}}$
at every rotation, checks all literal recurrences and both source identities,
and tests all 612 inequalities between successive states, including the
cyclic seam. It checks primitivity, exact denominators, positive slope,
minimum and changing height. Exhausting physical pairs produces a strict
cut. All decisions use integers and exact fractions and remain active with
Python optimization.

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2725_full_u_without_fixed_edges/evidence/main.py`.
The check takes under a minute and 512 MiB and writes no files. This is the
finite proof at author standing; there is no independent review warrant.

## Roadmap

The finite construction is complete. A theorem forcing sufficiently long
matching contexts, rather than single fixed edges, would require a new
argument and is not inferred from this example.
