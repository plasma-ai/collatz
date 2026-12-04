---
name: theory/g0_cycles/L2702_signed_u_path_encoding
desc: "The unbounded signed-state graph exactly encodes primitive rational sources with full integer U; bounded graph samples imply no source coverage."
tags: []
sources: []
id: L2702
statement: |
  Consider the graph with vertices (h,u), h integral and u a nonzero
  integer, with u odd exactly when h is nonzero. Write ell=max(-h,0),
  r=max(h,0). An edge to (h',u') with integer alpha>=1 requires
  2^alpha*u'=3u+2^ell-2^r and positive integers
  e=alpha+ell'-ell, e'=alpha+r'-r. A length-t path from (h,u)
  to (-h,-u), with a=sum alpha and 2^a>3^t, gives a unique positive
  rational unit periodic source by concatenating its e word and e'
  word. This source has totals (2t,2a), its actual height and U follow
  the prescribed path, and its entire U is integral. Conversely every
  primitive positive rational unit source with even-even totals and
  entire integer U is represented by such a path. No primitivity of
  every constructed word or coverage by a bounded graph is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2702_signed_u_path_encoding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2702_signed_u_path_encoding/_proof|_proof]]: Telescoping physical exponents and uniqueness of the antiperiodic signed solution give the graph encoding.

***

The [proof](_proof.md) supplies an exact encoding with no fixed return
alphabet. **Standing:** author-recorded, tier 0. Ordinary S and leastness
are separate conditions.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
retains 300 graph-path records with 299 distinct rooted words, checks every signed edge, and
replays their shorter changed-forcing targets.

## Roadmap

The encoding is closed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/signed_bridge_tests|signed-bridge tests]]
do not establish finite graph coverage or a cut-selection theorem for
ordinary sources.
