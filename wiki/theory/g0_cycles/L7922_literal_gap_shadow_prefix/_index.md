---
name: theory/g0_cycles/L7922_literal_gap_shadow_prefix
desc: "A source sign crossing gives an ordinary literal gap step; its finite shadow ends at an exact dyadic boundary, without a closure theorem."
tags: []
sources: []
id: L7922
statement: |
  Let a primitive ordinary positive literal 3x+1 cycle have
  odd-value period 2t, positive exponent word e of total 2a and a<2t.
  Use its coupled h,P,Q,U and alpha. There is a phase i with
  U_i=b>0>U_(i+1). At each such phase h_i=H>0, b is odd,
  0<3b+1<2^H, h_(i+1)>0 and e_i=alpha_i=nu_2(3b+1)<H.
  Writing c=-U_(i+1), the ordinary odd map satisfies
  T(b)=2^(H-e_i)-c>0, with c odd and H>=3. More generally, if
  x=b+2^H y with positive odd b,y and H>0, the literal unit paths
  from x and b have a common exponent prefix of total E<H and
  difference 3^j*2^(H-E)y after j common steps. At their first
  differing exponent, the smaller of the two cumulative totals is H
  and the larger exceeds H. This boundary is reached in at most H
  steps. In the stated cycle domain H<=a-t<t.
status: proved
tier: 0
depends_on: [L7907]
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:59:46Z
---

# theory/g0_cycles/L7922_literal_gap_shadow_prefix

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7922_literal_gap_shadow_prefix/_proof|_proof]]: A source sign crossing gives an ordinary literal gap step; its finite shadow ends at an exact dyadic boundary, without a closure theorem.

***

The [proof](_proof.md) produces an actual literal unit step and a
finite substitution with changed exponent total. Its endpoint is a
complement of the next gap, so this is not a closed target construction.

**Dependency roles.**
[[theory/g0_cycles/L7907_crossing_shift_reconstruction/_index|L7907 supplies the crossing coordinates and source height relations]].

**Standing.** Author-recorded, tier 0. Ordinary S is not used by the local
gap equation. A proof of the supplier still needs both ordinary modes.

**How to verify.** Read the proof and run [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/_index|the exact source-shadow evidence]]; it includes both
possible directions of the boundary exponent change and the named controls.

## Roadmap

The local and finite-prefix statements are proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/_index|cyclic completion and all-phase exponent repairs]] retain
the remaining full-D unit endpoint-selection gap.
