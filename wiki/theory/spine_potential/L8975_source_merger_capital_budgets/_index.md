---
name: theory/spine_potential/L8975_source_merger_capital_budgets
desc: "Positive normalization gives finite original-capital and entropy budgets for newly created mergers."
tags: []
sources: []
id: L8975
statement: |
  For the positive shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x
  on the positive integers, let s=1/4, lambda_t(x)=3^o_t(x)/2^t with o_t(x)
  the number of odd states among x,...,T^(t-1)(x),
  v(x)=2^v_3(x+1)/(x+1)^(5/4), ell(x)=max(1,floor(log_2 x)),
  R(x)=T^ell(x)(x), r(x)=lambda_ell(x)(x)^s and
  (Ga)(y)=sum_(R(x)=y)r(x)a(x). For p>1 put
  b_g(x)=(G^g v)(x)/x^s, d(x)=r(x)(x/R(x))^s<=1, Z=sum_x b_0(x),
  (Q_p b)(y)=(sum_(R(x)=y)d(x)^p b(x)^p)^(1/p),
  D_g(y)=b_(g+1)(y)^p-(Q_p b_g)(y)^p and delta_g(y)=b_(g+1)(y)-(Q_p b_g)(y).
  Then sum_(g,y)D_g(y)<=Z^p-sum_x b_0(x)^p and
  sum_(g,y)delta_g(y)<=(1-1/p)[Z log Z-sum_x b_0(x)log b_0(x)]<infinity.
  The same inequalities hold for every finite original-source restriction,
  with its unchanged prices. These are unweighted injection budgets, not Green bounds.
status: proved
tier: 0
lean: Collatz.L8975.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L8975_source_merger_capital_budgets

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8975_source_merger_capital_budgets/_proof|_proof]]: Positive normalization gives finite original-capital and entropy budgets for newly created mergers. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L8975.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.
