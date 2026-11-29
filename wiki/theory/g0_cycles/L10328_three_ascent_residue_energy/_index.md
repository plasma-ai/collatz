---
name: theory/g0_cycles/L10328_three_ascent_residue_energy
desc: "A contracting residue energy and a large-source estimate reduce the three-ascent bound exactly to a tail valuation on one canonical integer source."
tags: []
sources: []
id: L10328
statement: |
  For integers a,b>=1 and e,f>=2 set P=3^(a+b+2), B=2^(b+e+f),
  C=3^(b+1)(2^(e-1)-1)+(2^(f-1)-1)2^(b+e).
  For c>=0 let v_c be the least positive residue of -C/P modulo M_c=B*2^c
  and w_c=(P*v_c+C)/M_c. Put R_c=(3/2)^(b+c-2a)/v_c^2 and J_c=R_c^5*w_c^3.
  Then J_(c+1)<=243 J_c/256, strictly at a residue lift.
  For c>=1, any positive integer solution P*v+C=M_c*w with v>=B/16
  satisfies J=R^5*w^3<1, hence R=(3/2)^(b+c-2a)/v^2<1.
  Writing r=v_0, W=w_0, ell=v_2(W), L10318 is equivalent to:
  whenever ell>=1 and d=b+ell-2a>0, 3^d<=2^d*r^2.
  Any failure of this equivalent assertion produces a failure with
  0<r<B/16 and 3 not dividing r.
status: proved
tier: 0
lean: Collatz.L10328.claim
depends_on: []
created: 2026-10-29T18:27:36Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L10328_three_ascent_residue_energy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10328_three_ascent_residue_energy/_proof|_proof]]: A contracting residue energy and a large-source estimate reduce the three-ascent bound exactly to a tail valuation on one canonical integer source.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L10328.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded. No independent verification is claimed.

[[theory/g0_cycles/L10328_three_ascent_residue_energy/_proof|The argument]] gives the full scope and proof.

This is a reduction of the open
[[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|three-ascent source estimate]],
not a proof of that estimate. The reduction retains the same positive
integer at both descent incidences. Its extension variable is a word's
final ascent length; a lifted residue can change the ordinary source.
It is not a potential evaluated along every edge of one orbit.

## Roadmap

The remaining input is the uniform bound
$\ell\le2a-b+2\log_{3/2}r$ on the relevant canonical small residues.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|research account]]
places this auxiliary gap inside the unresolved whole-cycle sketch.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/evidence/_index|shared exact evidence]] states the command, full finite domains and limitations. It recomputes the retained witnesses without reading cached results.
