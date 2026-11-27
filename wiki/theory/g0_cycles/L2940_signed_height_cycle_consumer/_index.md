---
name: theory/g0_cycles/L2940_signed_height_cycle_consumer
desc: "Exact full-divisor and strict-value criteria for cyclic height changes, including the binary forcing-split consumer."
tags: []
sources: []
id: L2940
statement: |
  Let g>=3 be odd, c in {1,-1}, and e a positive exponent word of
  length K and sum A with Delta=2^A-g^K and c/Delta>0. Set
  B_i=sum_(j<i)e_j, W_i=g^(K-1-i)2^B_i, rho_e=sum W_i and
  G=gcd(abs(Delta),rho_e). Let x_i be the positive rational cycle
  of e, so x_0=c*rho_e/Delta. For any cyclic integer profile H with
  min H=0 and f_i=e_i+H_(i+1)-H_i>=1, put
  C_H=sum W_i(2^H_i-2^H_0). Then f has the same counts,
  2^H_0(rho_f-rho_e)=C_H, and its reduced cycle denominator
  divides that of e exactly when G divides C_H. Its starting
  value is strictly smaller exactly when C_H<0. Every positive
  exponent word f with these counts arises from a profile with
  max H<=A-K. In particular, for a nonconstant binary profile H,
  the unique cyclic solution of 2^e_i u_(i+1)=g*u_i+c*H_i has
  0<u_i<x_i, and y_i=(x_i+u_i)/2^H_i is the cycle with word f.
  Its admission condition is G dividing sum W_i H_i. If the
  source is ordinary this supplies an ordinary target, and a
  minimum phase with H_i=1 strictly decreases. For a nontrivial
  ordinary 3x+1 source, equal counts exclude the trivial target.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# theory/g0_cycles/L2940_signed_height_cycle_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2940_signed_height_cycle_consumer/_proof|_proof]]: Telescoping prefixes, full conductor containment and positive forcing splits for literal cyclic height changes.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a
full cyclic numerator calculation and a positivity argument. It proves
a conditional construction, not existence of a nonconstant admitted
profile on an ordinary source.

The [[research/g0_cycles/ordinary_cycle_surgery/profiles|mixed-height
construction]] uses the strict signed charge instead of requiring that
the initial height be maximal. Its finite variable-tail repair supplies
rational targets with the full source divisor; none is an ordinary
countercycle or an ordinary-source selection theorem.

**How to verify.** Read the proof and replay the exact profile and target
checks from the repository root with
`uv run --no-sync python wiki/research/g0_cycles/ordinary_cycle_surgery/evidence/main.py`.
The finite tests do not establish unbounded residue coverage.

## Roadmap

The consumer and representation theorem are complete at author standing.
The source-conditioned negative-charge supplier is the open link.
