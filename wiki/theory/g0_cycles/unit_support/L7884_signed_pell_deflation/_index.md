---
name: theory/g0_cycles/unit_support/L7884_signed_pell_deflation
desc: |
  Square splitting and odd-index Pell deflation preserve literal unit rows and prime support, with a linear pure-chain budget.
tags: []
sources: []
id: L7884
statement: |
  Let m be 3 or 5 and let mn+c=2^a v be a positive odd m-free integer
  unit row, c in {-1,1} and a>=1. Put t=min(mn,mn+c), and let j be the
  index of 2t+1+2*sqrt(t*(t+1)) in the positive integer norm-one units
  of the squarefree Pell discriminant. If j is even, c=1 and writing
  mn+1=s^2=2^(2b)*v0^2 gives u=(s-epsilon)/m, epsilon=s modulo m in
  {-1,1}, with mu+epsilon=2^b*v0 and n=u*(s+epsilon). If j>1 is odd,
  the fundamental pair supplies a smaller same-sign row with the same a,
  whose two endpoints divide the originals by odd squares. Neither reduction
  introduces a prime. Pure repeated reduction from k positive rows has at most
  2k+sum v_2(a_i)<=k+sum a_i distinct rows, originals included. For a positive
  unit-3 odd-index reduction, each large odd endpoint has a prime absent from
  its fundamental odd endpoint. Choosing one positive reduced row per original
  positive unit-3 cycle row, with some strict input reduction, cannot give a
  prime-balanced family when exponents do not increase.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:27Z
---

# theory/g0_cycles/unit_support/L7884_signed_pell_deflation

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_proof|_proof]]: Exact argument, boundary hypotheses and literal controls.

[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/_index|evidence/]]: Rebuild literal controls, finite exchange domains and explicitly conditional product-deflation closures.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
complete at its stated scope and has no independent verification warrant.
It does not prove a positive-cycle exclusion or a source-forced supply of
accepted rows.

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py

The elementary identities and literal witnesses are unconditional. The
executable separately labels its complete support-closure computations as
conditional on L7856 section 3; that premise is not used in this proposition.

## Roadmap

The stated result is complete at author standing. Its application and the
remaining supplier are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|the product and deflation analysis]].
