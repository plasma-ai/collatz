---
name: theory/models_computation/source_elimination/L10021_discounted_native_entrances
desc: "Two uniformly cheaper native entrances for the prescribed exponential family, an exact first-exit chart, and four paid binary guards."
tags: []
sources: []
id: L10021
statement: "For every integer j>=0 set A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5 and R=n+1. For the native shortcut map, the canonical head Q-1 with Q=(2^(N+1)-8)/3<R reaches 3^(A-2)-5 at clock N+1. The positive head h=n/3-2 has canonical rank Q_h=(h+1)*(2/3)^r<=(R-4)/3<R, where r=v3(h+1), and its canonical head Q_h-1 reaches 3^(A-1)-10 at clock N+36+r. The source reaches 3^A-10 at clock N+36. For x_t=T^t(3^A-10) and z_t=T^t(3^(A-2)-5), the relative-clock states satisfy x_t+1=81(z_t+1) for 2<=t<=k=2+v2(A-2), followed by x_(k+1)=81*z_(k+1)+40. The source meets this donor at relative clock26 on j=85 or155 modulo2^22 and at clock50 on j=150 modulo2^46. It meets the second donor at relative clock31 on j=68 modulo2^27. All meetings retain the original price R and the stated separate head clocks."
status: proved
tier: 0
depends_on: ["L5511", "L10014"]
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:15:14Z
---

# theory/models_computation/source_elimination/L10021_discounted_native_entrances

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_proof|_proof]]: Exact original prices, native entrances, the first forced exit and four complete meeting guards.

***

For every integer j>=0 set A=121033243190+125524238436*j, N=3(A-2)/2, n=(2^(N+36)+17*2^30)/3^23-5 and R=n+1. For the native shortcut map, the canonical head Q-1 with Q=(2^(N+1)-8)/3<R reaches 3^(A-2)-5 at clock N+1. The positive head h=n/3-2 has canonical rank Q_h=(h+1)*(2/3)^r<=(R-4)/3<R, where r=v3(h+1), and its canonical head Q_h-1 reaches 3^(A-1)-10 at clock N+36+r. The source reaches 3^A-10 at clock N+36. For x_t=T^t(3^A-10) and z_t=T^t(3^(A-2)-5), the relative-clock states satisfy x_t+1=81(z_t+1) for 2<=t<=k=2+v2(A-2), followed by x_(k+1)=81*z_(k+1)+40. The source meets this donor at relative clock26 on j=85 or155 modulo2^22 and at clock50 on j=150 modulo2^46. It meets the second donor at relative clock31 on j=68 modulo2^27. All meetings retain the original price R and the stated separate head clocks.

The [proof](_proof.md) is author-recorded, tier0; there is no independent
adversarial verification. The result supplies entrances and four infinite
guarded families, not universal payment.

**Dependency roles.** [[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 supplies the positive integral original and its entry]],
and [[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_index|L10014 extends each native finite certificate over its binary guard]].

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/main.py
```

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/evidence/_index|shared exact evidence]]
retains native word pairs, original representatives and all eight first-exit
charts. Finite replay supplements the symbolic uniform argument.

## Roadmap

The stated proposition is closed at author-recorded standing.
[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/_index|Pointwise continuation after the charts]] remains
open and is not asserted by this claim.
