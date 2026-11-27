---
name: theory/spine_potential/L10836_diagonal_source_charge_identities
desc: "Exact finite-boundary identities and original seed/core payments reduce diagonal finiteness to uniform signed charges."
tags: []
sources: []
id: L10836
statement: |
  Use the original source and windows of L10835, w=v^p and sigma=7/20.
  Let B_K=[2^K,2^(K+1)) intersect the positive integers,
  H_sigma a(y)=sum_(R(x)=y)lambda_ell(x)(x)^sigma a(x),
  e_(K,g)=H_sigma^g(w 1_BK), E_(K,g)=||e_(K,g)||_1 and V_K=E_(K,0).
  For A_(K,n)=sum_(g<n)e_(K,g), H_sigma A_(K,n)=A_(K,n)-w 1_BK+e_(K,n).
  Let phi=[2^(-sigma)+(3/2)^sigma]/2<1 and
  delta_(K,g)=sum_(x>=2^H0)e_(K,g)(x)[lambda_ell(x)(x)^sigma-phi^ell(x)].
  If some fixed H0>=1 and C bound sup_n sum_(g<n)delta_(K,g)<=C V_K
  for every K, then D_K=sum_g E_(K,g)=O(2^(-3K/4)) and L529 follows.
  Alternatively set c=(3/4)^sigma and Delta_(K,g)=E_(K,g+2)-c E_(K,g).
  For every finite n, (1-c)sum_(g<n)E_(K,g)=E_(K,0)+E_(K,1)
  -E_(K,n)-E_(K,n+1)+sum_(g<n)Delta_(K,g).
  If Q_K=sum_g max(Delta_(K,g),0)<=C V_K uniformly in K, then
  D_K=O(2^(-eta K)), eta=3/4-(7/20)log_2(3/2)>0, and L529 follows.
  Both source-charge hypotheses remain open; all actual cycle futures are retained.
status: proved
tier: 0
lean: Collatz.L10836.claim
depends_on: [L10835, L8973, L529]
created: 2026-10-28T21:08:54Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L10836_diagonal_source_charge_identities

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10836_diagonal_source_charge_identities/_proof|_proof]]: Original seed and core payments make two exact finite-boundary charge identities sufficient for diagonal Green finiteness.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L10836.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and no independent examination is asserted, so the
tier stays as recorded. The Lean proof uses the Lean proof of L10835 for the
passage from the band bounds to eventual periodicity of every positive orbit,
and its statement imports L529's statement to state the conclusion.

**Dependency roles.** [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 defines the diagonal energy and consumes its finiteness]]; [[theory/spine_potential/L8973_calendar_window_green_consumer/_index|L8973 supplies the positive-cycle core argument, re-derived for the powered source]].

The [complete argument](_proof.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
