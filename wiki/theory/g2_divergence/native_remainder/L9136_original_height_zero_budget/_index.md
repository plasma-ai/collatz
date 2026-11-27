---
name: theory/g2_divergence/native_remainder/L9136_original_height_zero_budget
title: L9136 Original-height budget for the binary remainder's zero clock
desc: An open joint-residue inequality charging every comparable zero-event displacement to the least positive original representative.
tags: []
sources: []
id: L9136
statement: |
  For every N>=2 and s_0,...,s_{N-1} in {0,1}, let r be the least
  positive shifted native source modulo 2^(7N) whose first 7N letters
  are M_{s_0}...M_{s_{N-1}}, where M_0=1101110, M_1=1110110, and
  letter 1 means S(z)=3z/2, letter 0 means S(z)=(z+1)/2.
  Put R=(13r-(172-36s_0))/128. Let U_k and V_k be the positions
  immediately before zero letters in the literal orbits S^t(r) and
  S^t(R), with both zero sequences indexed from k=0.
  For every k with U_k<7(N-1) and V_k<7(N-1),
  2^(2|7V_k-6U_k|)<=r^7.
status: open
depends_on: []
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# L9136 Original-height budget for the binary remainder's zero clock

[[theory/g2_divergence/native_remainder/_index|..]]

***

The inequality is equivalently
$|V_k-(6/7)U_k|\le\tfrac12\log_2 r$. The residue is native only;
no extra class modulo nine is imposed. Each native word fixes exactly one
residue modulo its power of two by successive parity lifting. Its first
block has residue 92 or 40 modulo 128, so both $r$ and $R$ are positive
ordinary shifted sources, with $3\le R<r$.

**Standing.** Open. Exhaustion of all 524284 cylinders at block lengths
2 through 18 and a structured periodic search found no failure. These
finite tests are reproducible in the
[[research/g2_native_remainder/evidence/_index|native remainder evidence]];
they give no tier and no infinite conclusion.

The seven bits of lookahead matter. Replacing $r$ by
$r+h2^{7N}$, $h\ge0$, changes its initial remainder by
$13h2^{7(N-1)}$, so it preserves every parity tested in the statement.
The allowed height budget increases. Thus testing the least representative
also tests every larger positive lift at that same finite precision.

## Roadmap

Prove the joint-residue inequality with the carry retained at every zero
event, or produce a positive ordinary counterexample. A bound on an exponent
from divisibility alone is insufficient: the numerator contains a growing
intercept, not just the original source. The
[[research/g2_native_remainder/_index|research argument]] explains how a
proof would supply
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_index|zero-event transport]]
for one fixed infinite binary source, and why arbitrary H2 coverage would
remain open.
