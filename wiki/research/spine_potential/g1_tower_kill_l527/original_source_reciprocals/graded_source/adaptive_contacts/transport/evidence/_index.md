---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence
desc: "Exact complete-image, integral-lift and finite minimum checks for prefix prices, jets, scalar sums, consecutive resets and formal controls."
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:40:36Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/transport/evidence/main.py
~~~

The default runs all ten groups in several minutes, mostly on the larger
formal-control matrices. It uses Python integers and exact
rationals, the declared repository environment and python-flint. No
private file, external input or cached summary is read. Every failed
obligation produces a nonzero exit, including under Python optimization.
The replay is finite; general assertions in L12226 and L12227 are proved
in their proof pages. It does not prove a cofinal H1 estimate.

The exact source integers, bands, cuts, orders and expected certificates
are inputs in the entry point. The two helpers implement:

- Every contact row, unit-pivot reconstruction of $Q_0$, and a saturated
  integer kernel from a verified unimodular HNF transformation and full
  nullity. Optional LLL is solely a checked unimodular change of basis.
- Full five-coefficient original image HNF, including deficient rank,
  odd saturation, and integral contact lifts with one explicit odd
  denominator. Joined-cut lifts also pay a common coefficient-degree
  clearing before they are combined.
- Exact source values, full coefficient contents, binary conductors and
  original weighted norms. Neither an image determinant nor a value gcd
  is substituted for the full coefficient gcd.
- Exact norm minima by a constant/value certificate or by intersecting
  the full image with the provably exhaustive low-degree subspace, then
  enumerating its triangular congruences. No reduced-basis output is
  called a minimum.

The ten groups check:

1. The complete literal staggered contact at $C_e=45,C_s=20$, whose
   primitive gain is $8\log_2 3$.
2. Full-prefix prices and all coefficients of composition on seed seven,
   a signed cycle, $C=11417944065$ and the multiplier-five source
   $C=282625$; homogeneous jet indices and exact odd-saturation equality;
   a primitive maximal-content jet that fails binary contact.
3. Three distinct complete scalar-tail cuts of $C=11417944065$,
   joined at precision 122.
4. The seed-seven joined image at precision 26, retaining $X-8$ and
   the root of $\Delta(s)=9(s-7)/4096$.
5. Three multiplier-five cuts at precision 74 with full $5^D$ clearing.
6. Four genuinely unequal non-scalar band images and their four specified
   sums at conductor 46; exhaustive affine minima.
7. The same source through its third reset: the four exact images in
   L12228, their minima, and the complete thirteen-point positive
   primitive-conductor certificate.
8. The square-support formal natural-boundary construction through
   thirty blocks and all 1361 letters.
9. The six declared finite critical-H1/bounded-depth image profiles
   and equality of every row at three common-prefix cuts.
10. Exhaustive rational-shadow decisions at the four declared critical
    prefixes and the two seed-seven controls.

All finite controls are distinguished from an acquired integer H1 source.
The analytic and geometric infinite statements, where used to test a
stronger hypothesis, retain their mathematical arguments in the
[controls page](../controls.md).
