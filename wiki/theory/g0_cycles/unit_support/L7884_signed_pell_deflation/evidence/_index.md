---
name: theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence
desc: |
  Rebuild literal controls, finite exchange domains and explicitly conditional product-deflation closures.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:27Z
---

# theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence

[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/_index|..]]

[[theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7884_signed_pell_deflation/evidence/main.py

The same command with `python -O` checks that optimization removes no
obligation. No saved output is an input. All exact control words and row
witnesses are embedded in `util/`; output is regenerated under ignored
`output/`. No external executable, private path or uncommitted data is needed.

The entry point checks L7884's square and odd-index reductions, L7885's
literal mean-kernel controls, L7886's finite phase lists and L7887's exact
exchange congruences. It reconstructs every finite domain in the
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/deflation_completion|product and deflation analysis]],
including the four doubled-word composition domains, signed triple
closures, the seventh-factor witness, 736 direct signed Pell rows and
120 lost-prime polynomial tests. The proofs, not these finite domains,
supply the universal statements.

**Conditional leg.** Full-support completeness uses section 3 of
[[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856's finite Pell reduction]],
loaded from its retained implementation. The M17 closure additionally takes
[[theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_index|L7878's complete coset list]]
as a conditional premise; its row indices and their deflations are checked
directly. A successful run does not establish either premise independently.
The elementary proposition statements do not depend on this leg.
