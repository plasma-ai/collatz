---
name: theory/g0_cycles/L8635_ternary_free_paired_fuel
desc: "Exact phase-corrected fuel laws, an ordinary low-debt counterexample and unbounded native reset prices."
id: "L8635"
statement: |
  For a native positive-debt paired state (d,-M,p,q), M>0, use phases
  B,O1,O2,T and edges B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B.
  Put h=(73,101,143,103), cphase=(0,1,2,1),
  U=17M+h_p*2^d-h_q, f=v2(U), u=v3(U), S=U/3^u,
  lambda=log2(81/64)/6 and c=(1-lambda)/2.
  For each native row a,b, let kappa(B,2)=210, kappa(O1,2)=126,
  all other kappa zero, E(B,2)=2, E(O1,2)=1, all other E zero,
  and R=(3U+kappa(p,a)*2^d-kappa(q,b))/(3U).
  Then Phi=2d-log2(U)-lambda*log2(S)+cphase(p)-c*cphase(q)
  has increment E(p,a)-c*E(q,b)-(1+lambda)*log2(R)
  +lambda*log2(3)*(u'-u-1), and is invariant on rows with both
  kappa values zero. The ordinary seed pair (417,3337), with d=3,L=1
  and phases B,T, follows left 2212211 and right 2112222 to state
  (2,-13,O2,B), where Psi=2d-log2(M)-lambda*log2(S)<0.
  At a first negative crossing entrance Psi>(1-lambda)*d+1-8lambda.
  No persistence or uniform bound on later total fuel loss is asserted.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8635_ternary_free_paired_fuel

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8635_ternary_free_paired_fuel/_proof|_proof]]: Exact phase-corrected fuel laws, an ordinary low-debt counterexample and unbounded native reset prices.

[[theory/g0_cycles/L8635_ternary_free_paired_fuel/evidence/_index|evidence/]]: Exact replay of the stated L8635 domain.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent verification is claimed.

The table and both fuel identities are derived directly from the native recurrence; no open confinement premise is used.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8635_ternary_free_paired_fuel/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.

## Roadmap

The stated fuel laws, low-debt counterexample, and unbounded reset prices are closed at author standing (tier 0; no independent review or Lean formalization). Closing the cumulative-price gap and high-debt positivity in [[theory/g0_cycles/L8636_high_debt_paired_fuel_positivity/_index|L8636]] and [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] remains open.
