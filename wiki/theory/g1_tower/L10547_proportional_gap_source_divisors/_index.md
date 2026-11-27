---
name: theory/g1_tower/L10547_proportional_gap_source_divisors
desc: "Single-source divisors and field action bound both A-null minimum bands."
tags: []
sources: []
id: L10547
statement: "In the setting of L10546, put r=h-D, n_0=r, n_1=r-1, Pi_s=product_(j=1..n_s)(a^j-t^(26j)), and n_h=floor min v2(R_s,delta) as in L10543. If d_h is the away-2a part of the least positive rational integer in I_A, every actual A-null pair obeys d_h b_s in 2^n_h Pi_s O. Consequently log2 lambda1(Q_0)>=(871/360)log2(a)h^2-o(h^2). The field action gives log2 lambda1(Q_0)+log2 lambda40(Q_0)=(83/15)log2(a)h^2+o(h^2), hence log2 lambda40(Q_0)<=(1121/360)log2(a)h^2+o(h^2). For T_prime={(d_h b0/(2^n_h Pi_0),d_h b1/(2^n_h Pi_1)):b in T}, L0(w)=Fw intersect O^2 and Lh(w)=Fw intersect T_prime, its ordinary coefficient-Euclidean minimum satisfies log2 lambda1(T_prime)=inf_w(log2 covol L0(w)+log2[L0(w):Lh(w)])/20+O(1), uniformly over all projective F-lines w. Neither A-null flatness nor the full Q55 bound is asserted."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L10542
- L10543
- L10546
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:01:00Z
---

# theory/g1_tower/L10547_proportional_gap_source_divisors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10547_proportional_gap_source_divisors/_proof|_proof]]: A one-source determinant pays each coordinate divisor and sharpens the A-null input lower bound.

[[theory/g1_tower/L10547_proportional_gap_source_divisors/field_lines|field_lines]]: Bounded multiplication compresses the forty A-null minima into two field bands.

***

**Standing.** Author-recorded proof, tier0. The stated premises retain their
own standing. No independent examination, whole-tape proof or strict keystone
ruling is claimed.

The [proof](_proof.md) gives the argument and its exact scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the two truncated theta sources and consecutive-root identities]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 supplies the original quotient metric and its field-linear source map]].
[[theory/g1_tower/L10542_proportional_gap_first_source_ideal/_index|L10542 supplies the scalar first-source ideal price]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies both local and ordinary remainder estimates]].
[[theory/g1_tower/L10546_proportional_gap_quotient_layers/_index|L10546 supplies the exact A-null covolume and flat A factor]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --mixed-gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page gives explicit finite subdomains, runtime and limitations]].
All-order bounds follow from the proof and its named premises, not finite tables.

## Roadmap

The auxiliary statement is proved at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform integral A-lift bound and Q55 as open]].
The fixed tape, the other X_c words, K_c and L527 remain open.
