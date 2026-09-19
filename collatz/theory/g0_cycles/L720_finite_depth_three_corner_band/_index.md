---
name: theory/g0_cycles/L720_finite_depth_three_corner_band
desc: |
  L720: exact depth-three firing and nonfiring counts on corner band 20,
  with a uniform threshold and local cycle-equation exclusion; tier 0.
tags: []
sources: []
id: L720
statement: |
  Map convention: T(x)=x/2 on even x and T(x)=(3x+1)/2 on odd x;
  its odd-to-odd map is y -> (3y+1)/2^{v_2(3y+1)}. Fix
  K=205632218873398596256 odd steps, A=325919355854421968365
  halvings, Delta=2^A-3^K>0, N=3^K-2^K, F=N/Delta and q=2/3.
  Set b_r=floor(F(1+q^r)). The first-order candidates in band 20,
  b_21<x<=b_20 with x=-1 mod 2^21, are exactly x=2^21 v-1 for
  5358340334460319<=v<=5358877362296427; the edges are
  b_21=11237254149094126013277 and b_20=11238380378094678391265.
  For each candidate define g=v_2(v), s=21+g, u=v/2^g,
  d=v_2(3^s u-1), y=(3^s u-1)/2^d, h=v_2(y+1),
  u'=(y+1)/2^h, e=v_2(3^h u'-1), z=(3^h u'-1)/2^e,
  t=v_2(z+1), u''=(z+1)/2^t and f=v_2(3^t u''-1).
  Put D_3=d+e+f, E_3=1+g+h+t and
  alpha_3=(2^d-1)q^{1+g}+2^d(2^e-1)q^{1+g+h}
          +2^{d+e}(2^f-1)q^{1+g+h+t}.
  THEOREM: H_3, the inequality
  (3/2)^{K-20}>=(2^{D_3}-1)3^{E_3}, holds on every candidate.
  Exactly 501465628781 of the 537027836109 candidates satisfy
  alpha_3>1, hence belong to {alpha_3>1} intersect H_3. Every
  one is excluded as the minimum of a shortcut cycle with K odd
  steps and A halvings. The remaining 35562207328 candidates
  are outside this event, with zero unclassified remainder.
  No survival under other certificates or membership in a cycle
  is asserted. The local implication uses L2's necessary cycle
  equation and L369's band form and crossing expansion; no Haar
  law or provisional L620(B) implication is a premise. [map: shortcut T]
status: proved
tier: 0
depends_on: [L2, L369]
created: 2026-09-13T06:20:00Z
updated: 2026-09-13T12:23:03Z
---

# theory/g0_cycles/L720_finite_depth_three_corner_band

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L720_finite_depth_three_corner_band/_proof|_proof]]: Proof of L720 by invariant residue cylinders, exact finite exhaustion,
a band-wide threshold bound and the necessary cycle equation.

[[theory/g0_cycles/L720_finite_depth_three_corner_band/evidence/_index|evidence/]]: Run the canonical depth-three finite construction, complete witness
comparison, separate recount and bounded direct checks for L720.

***

**Standing.** Author-recorded proof, tier 0. The finite partition, uniform
threshold and local cycle-equation contradiction are given in
[_proof.md](_proof.md). This statement supplies no independent verification
of itself or of the repaired whole L620 statement.

Exactly **501465628781** of band 20's **537027836109** first-order candidates
fire the depth-three crossing certificate. Its explicitly represented
nonfiring complement has **35562207328** members; the construction leaves
zero unclassified occupancy. The complement concerns this certificate,
not every possible exclusion method.

The [finite construction](../../../research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/_index.md)
rederives the first two counts as well: 230153615701 and 452598119648.
It therefore adds 48867509133 firings at the third crossing. L718 is the
reproduced predecessor, not an assumed count or implication in this proof.
The retained witness describes firing tails and whole exact-profile
supports; subtraction constructs the nonfiring set. It does not enumerate
all candidates individually.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
necessary cycle equation for the actual orbit word, at tier 1 on its filed
refutation review (kernel declaration retained; tier 2 open)]].
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 supplies the fixed
cell, tie-audited band edges, first-order candidate form and nonnegative
crossing expansion, at tier 0 (author-recorded)]]. Its larger-slice
exclusion is not needed for this local result. The required depth-three
displacement implication is proved here. L620(C)/(D) and L719 appear only
as separately qualified comparisons in the research account; none is a
logical premise.

## How to verify

Read the proof and the retained construction it cites. From the repository
root, with its prepared local environment, run:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L720_finite_depth_three_corner_band/evidence/main.py
```

The [evidence entry](evidence/_index.md) runs the complete retained
construction and compares every witness record, with a second bounded
recount and separately scoped direct evaluations. No cached output is
accepted as a check. The default run takes approximately a minute on a
prepared machine; it preserves partial state if interrupted.

## Roadmap

The stated finite theorem is complete at author-recorded standing.
Excluding the 35562207328-member complement, extending to another depth
or band, and controlling the cost of such extensions are separate open
questions. This result supplies no whole-band or whole-window clearance.
