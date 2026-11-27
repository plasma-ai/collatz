---
name: theory/g1_tower/L3663_proportional_gap_rational_image
desc: Rational normalization gives an exact denominator, uniform dyadic lower value and rank-two
  affine image.
tags: []
sources: []
id: L3663
statement: 'For odd a>=3, eta in {1,-1}, t^20=2, r=t^26/a, z0=t^295/a^11,

  z1=z0*a/2 and b=(a/2)^10, use the Q-linear projection pi specified in

  the proof and L3650''s original bank rho. Let h>=1, ell>=0 and m>=2h+ell be integers; put N=2h
  and H(v)=product_(s=0,1;k=m+1..m+h)(v-r^(-k)/zs).

  For U in Z[t][v] of degree <=ell, define A_U and C_U as in the proof,

  and impose A_U(1) in Q. The exact common denominator of the rationality

  and output matrix is D=2^d*a^b0, where d=ceil((52hm+26h^2+596h+

  13ell(ell+1))/20), b0=max(0,m(m+21)/2+10-N(m+11)). Every resulting

  integer affine form Q=D*(A_U(1)*x-pi(C_U)) has

  v2(Q(rho))>=d+ceil((26*(k(k-1)/2-kL)+275*(k-L)-203)/20),

  where k=m+h+1 and L=N+ell. The integer image has rank two if ell>=1.

  These statements include zero output forms in the value inequality and

  supply no cofinal norm estimate.'
status: proved
tier: 0
lean: Collatz.L3663.claim
depends_on:
- L3650
created: 2026-10-27T12:29:05Z
updated: 2026-11-23T16:45:28Z
---

# theory/g1_tower/L3663_proportional_gap_rational_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3663_proportional_gap_rational_image/_proof|_proof]]: Rational normalization gives an exact denominator, uniform dyadic lower value and rank-two affine image. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a complete
argument at the stated scope. The declaration named in the `lean:` field,
`Collatz.L3663.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays author-recorded (tier 0).
Finite checks are supplied by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|re-runnable construction evidence]],
whose success does not establish a cofinal height theorem.

**Dependency roles.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the original-bank reset series and its exact clocks]]. The Lean proof uses the Lean modules of L3650 for the clocks and the bank series.

**Provenance.** The coefficient twist and root window adapt the classical
Tschakaloff–Szász Padé construction. $\Theta$ is the Tschakaloff series
$T_q$ with $q=1/r$, and identity (3) of the [proof](_proof.md) is the
coefficient-killing mechanism whose finite algebra is recorded in
[[../library/zudilin_2005_tschakaloff_irrationality/displays_3_10|Zudilin's displays (3)–(8)]],
going back to
[[../library/tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919)]].
Linear forms in $1$ and $\Theta$ at several points are the setting of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|the Väänänen–Wallisser SATZ]],
whose base and points are rational;
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_limits|the inspected-source limits record that this hypothesis does not automatically cover the present base over an extension field]],
and the SATZ is not applied. No external theorem is a premise: the
proof derives (3) directly.

## Roadmap

The image, denominator, lower value and rank are closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|Short escaping images are known only at finite orders; their cofinal ordinary norm remains open]].
