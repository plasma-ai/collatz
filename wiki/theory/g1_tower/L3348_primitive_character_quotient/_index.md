---
name: theory/g1_tower/L3348_primitive_character_quotient
desc: Complete odd image division reduces the best Euclidean coefficient lift with a primitive prime root guard to an exact two-dimensional lattice minimum.
tags: []
sources: []
id: L3348
statement: |
  Let K be an integer lattice with row basis B in Z^(r by v), and let
  T in Z^(v by 2) have J=BT of rank two. Put Lambda=Z^r J,
  Lambda_odd={w in Z^2: d w in Lambda for some positive odd d},
  Q=(J^t(BB^t)^(-1)J)^(-1), and fix an odd prime p. For z in K
  with nonzero image zT, let g(z)=gcd(zT)>0. Call z admissible if
  p divides (zT)_1/g(z) and does not divide (zT)_2/g(z).
  Then admissible z exist, and
  inf_admissible ||z||_2/odd(g(z))
    = min_{w in Lambda_odd, p|w_1, p not dividing w_2} sqrt(w Q w^t).
  The right side is a positive, attained lattice minimum mu. Its
  minimizers have power-of-two coordinate gcd. The corresponding
  one-norm infimum lies in [mu,sqrt(v)mu]. Every minimizing image
  direction admits integral lifts approaching its real fibre minimum
  by odd-denominator reconstruction, with primitive pair and dyadic
  gain unchanged. A reduced basis of the index-p lattice
  {w in Lambda_odd:p|w_1} computes mu exactly: take its first vector
  if its second coordinate is nonzero modulo p, otherwise its second.
  This supplies existence and an exact quotient norm, not a cofinal
  upper bound for a source family. Separately, if the leading n by n
  Hankel matrix of f_1,f_2,... over a field is nonsingular, n<N<=2n,
  and q_0!=0, then the full Pade space deg P<=n, C=[Pf]_(<=n),
  [Pf]_k=0 for n<k<N maps onto the two-dimensional space by
  (P,C)->(P(q_0),C(q_0)). L3346 supplies such orders at complexity jumps.
  The norm statement also holds for positive rational coordinate weights
  omega_i: replace BB^t by B diag(omega_i^2) B^t and use the weighted
  one-norm and Euclidean norm throughout, with the same sqrt(v) factor.
status: proved
tier: 0
depends_on: [L3346]
created: 2026-10-27T02:35:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3348_primitive_character_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3348_primitive_character_quotient/_proof|_proof]]: Odd saturation and real fibre minimization give the exact primitive-character quotient; Gauss reduction and a Pade division identity supply its finite consumers.

[[theory/g1_tower/L3348_primitive_character_quotient/evidence/_index|evidence/]]: Exact quotient metrics, reduced-lattice character minima and odd-denominator source reconstructions, with cyclic and multiplier-five controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
the quotient, its integral reconstruction, the two-dimensional reduction
and the full Pade rank statement. It supplies no independent verification
or asymptotic bound on the displayed minimum.

The [exact checks](evidence/main.py) construct complete source kernels,
compute the rational quotient metric, reconstruct integral witnesses,
and test actual integer and cyclic controls. Run with
`uv run --no-sync python -O wiki/theory/g1_tower/L3348_primitive_character_quotient/evidence/main.py`.
The full grid takes about two minutes; `--quick` uses smaller bands.

The [application](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/primitive_quotient.md)
retains the original source and all prefix costs. Its remaining input is
cofinal rank two in an affordable band and an upper bound for this exact
two-dimensional minimum. The older source-content character is a
sufficient guard; it is not required by the primitive guard here.

## Dependency roles

[[theory/g1_tower/L3346_linear_complexity_jump_escape/_index|The Hankel jump theorem]]
supplies the cofinal full-space rank criterion. The quotient theorem
itself is elementary lattice algebra and does not depend on a source
or an integer orbit.

## Roadmap

The stated two-dimensional primitive-quotient reduction is closed at author standing (tier 0; no independent review or Lean formalization). Establishing cofinal rank two in an affordable band and an upper bound on the two-dimensional lattice minimum remains open in the linked primitive-quotient application.
