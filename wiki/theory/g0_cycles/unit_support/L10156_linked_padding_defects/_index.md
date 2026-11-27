---
name: theory/g0_cycles/unit_support/L10156_linked_padding_defects
desc: |
  Linked seed-cut defects sum to the exact new-conductor test; cancelling the whole old conductor does not suffice on an ordinary offset control.
tags: []
sources: []
id: L10156
statement: |
  Let 3n_i+q=2^a_i n_(i+1) be a positive odd ordinary periodic
  source of length k, A=sum a_i. Insert b_i>=0 exponent-2 seeds after row i,
  and let B=sum b_i and D_B=2^(A+2B)-3^(k+B). Its normalized start x'_0
  satisfies the exact linked-cut identity (A) in the proof. For a word w
  and a fixed seed h=q/(2^s-m), the event polynomial K_w^(m,s) equals
  (2^s-m)C_w-D_w and (x_0-h)D_w=h*K_w^(m,s), whenever denominators are
  nonzero. These identities do not supply new-conductor divisibility.
  For offset 59, source word (1,2,2,2,2,1), D=295, and B=ord_295(4/3)=116,
  the three two-period seed splits (0,116),(58,58),(116,0) cancel the entire
  old factor 295 but have nontrivial reduced denominators of bit lengths
  244,121,244 respectively. This is a control over ordinary offset data,
  not a counterexample on a positive unit-3 periodic source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:21:12Z
---

# theory/g0_cycles/unit_support/L10156_linked_padding_defects

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10156_linked_padding_defects/_proof|_proof]]: Defect propagation and event telescoping, with an exact whole-old-conductor cancellation control.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
checks are retained; no independent review or whole-cycle exclusion is claimed.



**How to verify.** Read the proof and run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L10153_local_pell_screening/evidence/main.py

The shared entry point checks the literal witnesses and the finite domains
declared by its evidence page. It does not assume a complete S-unit list or
invoke an external integral-point theorem.

## Roadmap

The complete source-conditioned divisibility implication remains open in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/seeded_selector_limits|the seeded-selector sketch]].
