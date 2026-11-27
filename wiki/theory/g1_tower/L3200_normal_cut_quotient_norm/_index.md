---
name: theory/g1_tower/L3200_normal_cut_quotient_norm
desc: Cofinal balanced even cuts make the full carry quotient norm the explicit coefficient norm of a unique rational preimage.
tags: []
sources: []
id: L3200
statement: |
  Let f be a nonrational formal power series over Q in q. In the reduced two-row module
  M_N={(P,B) in Q[q]^2: Pf-B=0 mod q^N}, with distinct leading
  positions and row degrees summing to N, call a cut N=2n with n>=1
  normal when both row degrees equal n. Normal cuts are cofinal. At each normal cut,
  K={P in Q[q]: deg P<=n, [Pf]_k=0 for n<k<2n} has dimension two,
  and pi(P)=3^n(P(2/3),P(2/3)+[Pf]_{<=n}(2/3)) is an isomorphism
  onto Q^2. Put D(P)=sum_{i=0}^n 2^i 3^(n-i)|p_i|. For every
  z in Q^2 the quotient norm h(z)=min_{pi(P)=z}D(P) equals D(P_z),
  where P_z is the unique rational preimage. If f has integer
  coefficients, z is a primitive integer pair, and L is any positive
  integer clearing P_z, then LP_z is an integral kernel row,
  pi(LP_z)=Lz, gcd(pi(LP_z))=L, and D(LP_z)/L=h(z).
status: proved
tier: 0
lean: Collatz.L3200.claim
depends_on: [L3184, L3187]
created: 2026-10-27T01:24:55Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3200_normal_cut_quotient_norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3200_normal_cut_quotient_norm/_proof|_proof]]: Overlap of low-degree approximants forces cofinal balance, after which evaluation has no kernel and primitive clearing pays the exact norm.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md)
specializes the existing overlap construction to the even diagonal. It
does not prove growth of a nonvanishing primitive gain. The declaration
named in the `lean:` field, `Collatz.L3200.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). It states every part of the claim, the
cofinality of normal cuts, the dimension and isomorphism at each normal cut,
the unique preimage with the least quotient norm, and the integral clearing
statement, and its proof builds the reduced basis by a least-degree-sum
choice among row pairs with determinant a multiple of `q^N` instead of
citing L3187. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

**Dependency roles.**
[[theory/g1_tower/L3187_cofinal_rank_two_returns/_index|L3187 supplies the reduced module, predictable degree and overlap argument]].
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 supplies the rational-lattice quotient-cost interpretation]];
the present injective case makes its minimizing lift explicit. The
rational-lattice qualification is essential and is preserved.

For a carry series, unbounded odd runs and infinitely many subsequent
zero inputs imply nonrationality by L3187's finite-recurrence argument.
This includes hypothetical H1 orbits with shallow bursts. Normal cuts
need not occur at pd times. All image coordinates above are at the
original shortcut seed $x=M$, not at a newly selected local bank.

## How to verify

Read the proof and its module input. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/evidence/_index|finite evidence]]
checks 224 direct constraint-matrix dimensions, including 95 normal
full-kernel cases, and exact lifts in the larger applications. Those
computations test implementations; they do not establish cofinality.

## Roadmap

The stated reduction is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/_index|remaining selection estimate]]
asks for unbounded gain after actual-root exclusion on these cofinal cuts.
