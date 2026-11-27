---
name: theory/g0_cycles/L2907_dyadic_hole_residue_barrier
desc: "Literal dyadic-hole returns obstruct fixed residue/valuation rankings and one fixed continuous profile of normalized hole height."
tags: []
sources: []
id: L2907
statement: |
  For H>=0 put I_H={u in Z: 2^H<=u<2^(H+1)}, ell(u)=2^v2(u),
  N(u)=3u+ell(u), d_H(u)=floor(log2(N(u)))-H, and
  F_H(u)=N(u)/2^d_H(u) when this quotient is an integer.
  Call the undefined vertices holes. For every H>=10 and every
  integer 1<=M<=2^H/1024, set b=2^H, t=floor(b/(64M)),
  h=96Mt-5, x=144Mt-7, w=108Mt-5. Then h<w are holes in I_H,
  h and w are both 1 modulo 3 and -5 modulo M, and the path
  2h -> x -> 2w under F_(H+1) is a first return to the lifted
  holes. Consequently no real-valued function depending only on H
  and h modulo a fixed positive modulus can decrease strictly on
  every such return at every level. The same obstruction holds
  when any fixed finite set of prime valuations of h is added.
  There is also no continuous f:[4/3,2]->R such that
  f(w/2^H)<f(h/2^H) on every first return h->w between lifted
  holes at every level H.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:30:42Z
updated: 2026-10-26T15:18:29Z
---

# theory/g0_cycles/L2907_dyadic_hole_residue_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/_proof|_proof]]: The exact dyadic map, its scale-lift law, a uniform increasing same-residue return, and the fixed-feature obstruction.

[[theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence/_index|evidence/]]: Exact dyadic conjugacy, hole and lift identities, same-residue return formulas and accepted signed/multiplier cycles.

***

The [proof](_proof.md) is elementary and source-free. The return is a literal
positive integer trajectory, with intermediate odd values h,x,w and odd-step
exponents 1,2. The residue obstruction therefore survives ordinary integrality
and the exclusion of multiples of three.

**Standing.** Author-recorded, tier 0. The executable evidence checks the
formulas and accepted alternate-map cycles; it is not an independent review.

**Scope.** The obstruction concerns strict descent on every return using the
specified finite features. It does not rule out growing arithmetic data,
height-dependent continuous profiles, combined real/arithmetic ranks,
path-dependent ranks, or an argument about the entire return graph. The
separate [[theory/g0_cycles/L2909_finite_adic_profile_obstruction/_index|L2909]]
rules out one fixed family of continuous normalized-height profiles with
any fixed finite residue modulus, including powers of two and three.
Neither result proves a nontrivial-cycle exclusion.

## Roadmap

Odd-part normalization conjugates cycles of F_H to ordinary odd cycles with
largest value below 2^(H+1). Thus absence of nontrivial cycles in every F_H is
equivalent to [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The cross-level identity in the proof makes an exact induction possible, but
uniform acyclicity is still the missing input. A compressed boundary graph
must account for cycles lying entirely in its new odd vertices;
[[theory/g0_cycles/L368_locked_block_exclusion/_index|L368(i)]] excludes that
case at its author-recorded standing. Uniform acyclicity of the resulting
old-hole return graph remains open. The tested residue rankings cannot
supply this input.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2907_dyadic_hole_residue_barrier/evidence/main.py`.
