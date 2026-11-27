---
name: theory/g2_divergence/L9398_signed_carry_repayment
title: "Exact ternary repayment at a negative-level carry return"
desc: "Integral carry returns at negative level have an exact output-deposit divisibility condition and a length cost; a fixed paid adjacent pair realizes repayment beyond its initial bit length."
tags: []
sources: []
id: L9398
statement: |
  On an actual positive integer shortcut pair put k=q_x-q_y and
  R=3^k(y+1)-x. Start a segment with k=-K<0 and integral R=r.
  For its literal length-l words U,V with a,b ones define
  C_empty=E_empty=0, C_(we)=3^e C_w+e*2^|w|,
  E_(v delta)=3^delta E_v+(1-delta)*2^|v|.
  Then k_l=-K+a-b and
  R_l=(3^a r-C_U+3^k_l E_V)/2^l.
  If k_l=-K_l<0, R_l is integral iff 3^K_l divides E_V.
  If V contains a zero, 0<E_V<=3^b(2^(l-b)-1)<=3^(l-1);
  such an integral negative-level return requires l>=K_l+1.
  Fixed U,V with a zero in V and fixed initial and final carries
  admit at most one initial level. During an output odd run,
  a reduced denominator 3^h of R loses exactly one power at each
  source odd clock until integral; source even clocks preserve it.
  The paid pair n=2^29-5,m=n-1 realizes R=10,k=-6 at clock29
  and R=1,k=-7 at clock41, without original descent through41.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:06:10Z
---

# Exact ternary repayment at a negative-level carry return

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9398_signed_carry_repayment/_proof|_proof]]: Shifted output deposits isolate the exact ternary divisibility debt; a paid twelve-clock word clears it without changing the original output.

***

**Standing.** Author-recorded proof, tier 0; no independent or Lean warrant.
The [proof](_proof.md) separates exact return arithmetic from the
unproved recurrence and depth supplier.

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The paid carry sketch uses variable literal return words and retains the original source]].
The denominator-clearing lemma alone supplies neither a sufficiently
long output run nor a bounded amplitude at its end.

## Roadmap

The identities and finite witness are proved at author standing.
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence replays the twelve-clock repayment and exact divisibility tests]].
An all-length ordinary supplier remains open.
