---
name: theory/spine_potential/L8936_nonstrict_exterior_comparison/_refutation
desc: "One exterior source refutes the entire depth-16 row bound by exact integer replay."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8936_nonstrict_exterior_comparison/_refutation

***

Use the actual shortcut map and size clock in
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933]].
Set m=193750432677795965819. Its seventeen renewal points, including
the original source, are

```text
193750432677795965819,
430969885580213676701,
1972490402219161214,
2311121821636824731,
36556494735738687529,
24093229221210288865,
142911766746732232703,
70641468353179799041,
69836335589314342070,
7671153254188485203,
6741085912102261403,
159942112972043860219,
1067304467520585419147,
21982081579042670473,
43463083706883533951,
3480384938069648191013,
39191921826368811259324.
```

The finite replay counts O=661 odd inputs and T=1040 ordinary steps.
Writing y for the last point, a(m)=2 and a(y)=1. All points are at least
three. The fourth power of this single source contribution divided by
the allowed row mass is

```text
[v(m)L_16(m)/v(y)]^4
  = 3^661 * 2^4 * (y+1)^5 / [2^1040 * (m+1)^5] > 1.
```

The final inequality needs no floating calculation: y>m, and
3^12=531441>524288=2^19 implies
3^661=3*(3^12)^55>3*2^1045>2^1040.
Every other contribution to the same incoming row is nonnegative. Thus
the whole row exceeds v(y), refuting the statement, not merely its
half-factor sufficient condition or a guard-free majorant.

The source also belongs to the finite window m<=196(y+1)^3, so NSW16's
half-factor bound fails there. This does not contradict the complete
incoming-row estimates at endpoints 3 through 40.

From the repository root, replay the exact source-depth certificates:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/evidence/main.py --section witnesses
```

The required input is
`wiki/research/spine_potential/late_source_green/evidence/assets/single_term_witnesses.json`.
Its 66 source-depth pairs certify failures at depths 12 through 17; the
depth-16 witness above alone refutes L8936. The checker recomputes every
actual orbit, odd count, valuation and strict inequality. Stored decimal
ratios are diagnostic and are not used in a decision.

This refutation is author-recorded, tier 0. The same original positive
integer appears at every horizon. No residue mean, changed representative,
or killed trajectory enters the argument.
