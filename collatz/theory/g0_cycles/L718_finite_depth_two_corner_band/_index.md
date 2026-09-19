---
name: theory/g0_cycles/L718_finite_depth_two_corner_band
desc: |
  L718 (finite depth-two corner band, tier 0): exactly
  452,598,119,648 of band 20's 537,027,836,109 first-order
  candidates fire the depth-two L620(B) certificate. An exhaustive
  finite cylinder count and a uniform threshold bound leave
  84,429,716,461 candidates outside this event. Author-recorded;
  L620(B) is consumed provisionally. No whole-band clearance.
tags: []
sources: []
id: L718
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); on odd x use x -> (3x+1)/2^{v_2(3x+1)}. Fix the cell
  K = 205632218873398596256 odd steps and
  A = 325919355854421968365 halvings, Delta = 2^A - 3^K > 0,
  N = 3^K - 2^K, F = N/Delta and q = 2/3. Let
  b_r = floor(F(1 + q^r)). Band 20 is (b_21, b_20], with
  b_21 = 11237254149094126013277 and
  b_20 = 11238380378094678391265. Its first-order candidates are
  x == -1 mod 2^21, equivalently x = 2^21 v - 1 with
  5358340334460319 <= v <= 5358877362296427.
  For each candidate put g = v_2(v), s = 21 + g, u = v/2^g,
  d = v_2(3^s u - 1), y = (3^s u - 1)/2^d,
  h = v_2(y + 1), u' = (y + 1)/2^h, e = v_2(3^h u' - 1),
  D_2 = d + e and E_2 = 1 + g + h. Define
  alpha_2 = (2^d - 1)q^{1+g}
            + 2^d(2^e - 1)q^{1+g+h},
  H_2 = { (3/2)^{K-20} >= (2^{D_2} - 1)3^{E_2} }.
  THEOREM: H_2 holds on every first-order candidate of band 20.
  Exactly 452,598,119,648 of its 537,027,836,109 candidates satisfy
  alpha_2 > 1, hence exactly that many belong to the depth-two
  L620(B) certificate event {alpha_2 > 1} intersect H_2. Each is
  excluded as the minimum of a shortcut cycle with K odd steps
  and A halvings. The remaining 84,429,716,461 are outside this
  certificate event; neither their survival under other certificates
  nor their membership in cycles is asserted. The finite count has
  zero uncounted firing remainder. L2 and L369 supply the cycle
  equation, band form and crossing expansion; L620(B) is consumed
  provisionally at its author-recorded standing. [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L369, L620]
created: 2026-09-12T00:42:51Z
updated: 2026-09-12T00:50:34Z
---

# theory/g0_cycles/L718_finite_depth_two_corner_band

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L718_finite_depth_two_corner_band/_proof|_proof]]: Proof of L718: exact phase endpoints, invariant residue cylinders,
complete finite partition and integer count, band-wide bounds on all
crossing jumps, and the conditional certificate's cycle exclusion.
Author-recorded; L620(B) is used provisionally.

[[theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/_index|evidence/]]: Exact evidence for L718: invariant phase cylinders, an adaptive union
and bounded recount, complete candidate accounting, direct endpoint
walks, finite block checks and a uniform threshold bound, with three
planted controls and separately scoped small-cell and Haar comparisons.

***

**Standing.** Proved at tier 0, author-recorded. The finite partition and
the threshold bound establish the stated single-band result at that
standing. L620(B) is a provisional, author-recorded premise; its
depth-two identity is also derived in [_proof.md](_proof.md). Two
examiner reports have read the repaired L620 statement (one focused on
part (B), one whole-statement) with mixed scope findings and no accepted
grade (see L620's card); it has no accepted independent whole-statement
verification. This claim neither supplies that verification nor raises
L620's tier.

**Significance.** The result counts the actual integer firing event,
including exact endpoint corrections. Its finite disjoint construction
has 3,685 alpha-test cylinders, of which 1,594 meet the band and 260
contain one candidate. Every omitted firing cylinder misses the band.
The proof bounds all actual valuation jumps in the retained tails, so
the threshold holds throughout each cylinder's intersection with this
band.

| quantity | exact count |
| --- | ---: |
| first-order candidates | 537,027,836,109 |
| first-crossing firings | 230,153,615,701 |
| depth-two firings | 452,598,119,648 |
| additional firings at crossing two | 222,444,503,947 |
| outside the depth-two certificate event | 84,429,716,461 |

The last row is a complement of this event, not a census of candidates
surviving every exclusion method. The result supplies no whole-band
clearance, conclusion about another band, whole-window exclusion, or
closure of `m = 92`.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
cycle equation required of a cycle at the cell, at tier 1 on its filed
refutation review (kernel declaration retained; tier 2 open)]].
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 supplies the
tie-audited edges, first-order band form and nonnegative crossing
expansion, at tier 0 (author-recorded)]]; only those ingredients are
consumed, not a larger slice exclusion.
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(B)
supplies the displacement identity and conditional crossing certificate,
provisionally at tier 0]]. The Haar law and probability brackets in
L620(C) and (D) are unnecessary for this finite theorem.

**Research context.** The
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth2/_index|finite-band
lead relates the count to Haar probabilities and the forty-cylinder
calibration]]. Those comparisons distinguish the finite firing fraction
from `1 - sigma_2` and `1 - tau_2`; they do not replace integer endpoint
accounting.

## How to verify

Read [_proof.md](_proof.md) for the exhaustive congruence reduction,
uniform threshold bound and cycle-equation implication. From the
repository root run:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py
```

The default run takes about twenty seconds, depending on the machine.
It recomputes the adaptive cylinder construction and a bounded recount,
checks complete accounting and disjointness, walks cylinder endpoints,
and compares five fixed blocks of one million phases with direct
evaluation. Small-cell and Haar comparison legs are additional checks.
The [evidence page](evidence/_index.md) states their scope and the three
planted controls. Exit 0 means all 37 default checks passed; saved output
is not a replacement for rerunning the evidence.

## Roadmap

The finite statement is complete at author-recorded standing. The
provisional standing of the consumed L620(B) premise remains explicit.
Excluding the 84,429,716,461 candidates outside this event is beyond this
claim.
