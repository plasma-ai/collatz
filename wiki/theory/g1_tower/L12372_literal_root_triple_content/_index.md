---
name: theory/g1_tower/L12372_literal_root_triple_content
desc: A literal actual-root triple has an exact primitive boundary direction and a fixed evaluated-content loss.
tags: []
sources: []
id: L12372
statement: |
  Let a positive shortcut orbit start at x0, put C=x0+1 and w=2/3, and
  let F_N be the complete literal source through N>=1 odd steps, each preceded
  by its entire even block. Let E_N be the number of those even steps and x_N
  the endpoint immediately after the last odd step. For 1<=n<=N let integral
  Q,R satisfy deg Q<=n, deg R<n, QF_N-R=z^N S, CQ(w)+R(w)=0 and Q(w)!=0.
  Set g0=gcd(3,2^E_N(x_N+1),C), P=(3,2^E_N(x_N+1),-C)/g0,
  g=gcd(3^n Q(w),3^(n-1)S(w),3^(n-1)R(w)),
  M=max(|Q(w)|,|S(w)|,|R(w)|) and L3(P)=max(|P1|,3|P2|,3|P3|).
  The primitive evaluated triple is P up to sign; its content is
  g=(g0/3)gcd(3^n Q(w),3^n R(w)); and g/M=3^n/L3(P), where
  L3(P)=(3/g0)(3/2)^N(C+F_N(w)). If the N positive odd states are distinct,
  C+F_N(w)<=(8*x0/3)(N+1)^(1/6). Thus at N=2n+O(1),
  log2(g/M)>=(2-log2(3))n-O_C(log(n+1)).
status: proved
tier: 0
lean: Collatz.L12372.claim
depends_on: []
created: 2026-10-29T12:20:23Z
updated: 2026-11-25T01:24:40Z
---

# theory/g1_tower/L12372_literal_root_triple_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12372_literal_root_triple_content/_proof|_proof]]: A literal actual-root triple has an exact primitive boundary direction and a fixed evaluated-content loss.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite evidence support the stated scope. The declaration named in the
`lean:` field, `Collatz.L12372.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. No independent examination or whole-L527 conclusion is claimed.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|declared exact evidence coverage]]. From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py`.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|The direct-quotient sketch]] explains
how this result affects the selected nonroot-value construction.

## Roadmap

The stated identity and conditional estimate are closed. A direct output estimate may exploit cancellation beyond this rooted-anchor upper-bound method.
