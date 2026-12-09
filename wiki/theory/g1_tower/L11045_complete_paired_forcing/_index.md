---
name: theory/g1_tower/L11045_complete_paired_forcing
desc: "The complete Thue-Morse source has an explicit paired forcing with no eventual constant-coefficient recurrence and an exact formal determinant face."
tags: []
sources: []
id: L11045
statement: |
  For r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
  c0=-51/5, c1=(56/5)(32/27)^5, c=16r^7, epsilon_k=popcount(k) mod2,
  E_j=sum_(i=0..j)epsilon_i and f_j=r^E_j q^binom(j,2)(c0 z0^j+c1 z1^j),
  set qbar=q^4, Q=1/qbar, t_k=(-1)^epsilon_k, alpha=(1+r)/2,
  beta=(1-r)/2, (a0,a1,a2,a3)=(rqz0^2,rqz1^2,rq^3z0^2,rq^3z1^2),
  A_k=beta(c0 a0^k+c1 a1^k), and
  B_k=alpha(c0 a0^k+c1 a1^k)+rc0z0 a2^k+rc1z1 a3^k.
  Then f_(2k)+f_(2k+1)=qbar^binom(k,2)g_k with g_k=B_k+t_k A_k.
  The real sequence g has no eventual nonzero constant-coefficient
  linear recurrence. The complete heads U_k(X)=Q^binom(k,2)
  (27X+35+c sum_(j<2k)f_j)/c obey U_(k+1)=Q^k(U_k+g_k).
  For the formal recurrence with Q independent and all a_i fixed,
  the coefficient of Q^[N(a+N-2)] in det(U_(a+i+j)) is
  det(g_(a+i+j-1)) for every N>=1 and a>=3.
status: proved
tier: 0
lean: Collatz.L11045.claim
depends_on: []
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11045_complete_paired_forcing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11045_complete_paired_forcing/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11045_complete_paired_forcing/_proof|proof]] has no independent whole-statement review. The declaration named in the
`lean:` field, `Collatz.L11045.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the
tier stays as recorded.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated paired-forcing non-recurrence and formal determinant face are closed at author standing (tier 0), with `Collatz.L11045.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Discharge the source-value, content, and original-height obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] and cofinal arbitrary-H1 acquisition in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|the complete-source sketch]].
