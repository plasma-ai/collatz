---
name: theory/spine_potential/L1570_dyadic_defect_source_exclusion/evidence
desc: Exact four-function contact and determinant identities, same-source divisibility and full height, native intermediate guards, and negative controls.
tags: []
sources: []
created: 2026-10-29T16:20:00Z
updated: 2026-10-29T16:53:22Z
---

# theory/spine_potential/L1570_dyadic_defect_source_exclusion/evidence

[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/_index|..]]

[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/evidence/main.py|main.py]]: ...

***

Run the entry point from the repository root:

    uv run --no-sync python wiki/theory/spine_potential/L1570_dyadic_defect_source_exclusion/evidence/main.py

Using python -O in the same command retains every check. The only
input is assets/contact_rows.json, the complete sixteen polynomial
entries of the four rows in ascending coefficient order.

The checker verifies every contact coefficient through 63 and the entire
polynomial determinant, then independently specializes the four minors.
Thirty-two finite source panels cover both codings, four dyadic scales
and all three native ratios plus the three-halves control. Every native
residue class, intermediate parity and endpoint is checked, as are the
complete odd denominator, binary precision and real source price.
The finite sources vary with the maximum prefix length.

The written proof propagates the finite certificate to all scales and
keeps one ordinary source fixed in the infinite contradiction. A cached
success banner, the finite panel count or an unguarded formal word
supplies none of that implication.
