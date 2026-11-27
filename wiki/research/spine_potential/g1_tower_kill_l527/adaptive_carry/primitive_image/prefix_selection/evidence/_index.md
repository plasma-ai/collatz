---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/evidence
desc: Exact full-constraint polygon certificates, exhaustive valuation and frontier cosets, integer lifts and actual-root controls for twelve finite prefixes.
tags: []
sources: []
created: 2026-10-26T18:00:00Z
updated: 2026-10-26T18:12:18Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/evidence/main.py
```

The default invocation is the full check; there is no reduced mode. It uses
integer and rational arithmetic through the shared Checker harness and
continues to check obligations under Python optimization. It needs no network,
external executable optimizer, private input or cached success transcript.

`assets/cases.json` contains the twelve explicit finite parity prefixes,
exact residues, comparison values and twenty-five full integer lifts.
The checker regenerates each prefix from its mathematical family definition
and confirms that its last letter is exactly the stated kernel horizon.
The compressed polygon files contain every rational support primal and dual;
the selection and root files contain full coset bases, offsets, bounding
intervals and line minima. The three assets larger than one megabyte are
tracked by Git LFS under their exact paths.

`util/certificates.py` reconstructs the full coefficient constraints and
the two complete image rows. It checks every support dual against this
original row space, every edge against its support, and strict polygon
convexity. It calls neither a nullspace optimizer nor a hull search.
It then checks the determinant and congruence of each full coset basis,
every transverse line in the exact bound, every convex line minimum and
the actual-root exclusions. No lattice-reduction answer is trusted.

Coverage is twelve polygons, 2920 support witnesses, 1586 exact-valuation
coset minima, 26 formal frontier or root-excluded minima, and 25 integer
lifts with their full image gcds. The main entry point also verifies the
reported global dilation comparisons, the exact area/root-width bounds,
800 integral deflated coefficients, the actual root polynomial factor and
the sign/multiplier cycle controls. The formal next-bit partitions are
checked using only the retained prefix; no later observed bit is counted.

These are author checks. The infinite rank-return, transport, selector and
root-deflation claims have separate mathematical proofs; no finite table
establishes an all-H1 height estimate or an independent tier.
