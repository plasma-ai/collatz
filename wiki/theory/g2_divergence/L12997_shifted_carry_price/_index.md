---
name: theory/g2_divergence/L12997_shifted_carry_price
title: "Complete prices as shifted carry times residual cores"
desc: "An exact signed-carry price identity couples cancellation to both endpoint cores; the plus-one shift has a positive carry floor."
tags: []
sources: []
id: L12997
statement: |
  On a positive ordinary shortcut-three orbit put P_i=3^(s_i)/2^i.
  Fix a reduced rational c=h/b, b>0, and t<u. Suppose
  Z_t=bX_t+h and Z_u=bX_u+h are positive. Set L=u-t,
  O=s_u-s_t, A=3^O Z_t, B=2^L Z_u, D=B-A!=0, g=gcd(A,B),
  U_t=non6(Z_t), U_u=non6(Z_u), g0=gcd(U_t,U_u), and
  I=U_t U_u/g0^2. The shifted carry W, started at zero at t,
  obeys W -> (3W+1-c)/2 at an odd step and W -> (W+c)/2
  at an even step, and ends at D/(b2^L). The complete comparison
  at u of originals q_i=(X_i+c)/P_i, i=t,u, has
  CS=U_t U_u non6(D)/g0^3, H=max(A,B)/g and
  Jstar=g CS/(b2^L). If gcd(|D|/g,6)=1, then Jstar=|W|I.
  This coprimality condition is forced by min(A,B)>=max(A,B)/2
  and CS/H<1/2. For c=1 and a segment containing an even step,
  D>0, v2(D)=v2(X_t+1)=d, W>=1/2, and the two leadings at u
  are 2^max(L-d,0) and 1. In its comparable small-price branch,
  Jstar=W I, so Jstar<=C_J X_u^eta implies I<=2 C_J X_u^eta.
  These statements impose neither source support nor acquisition
  or terminal payment of the originals.
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Complete prices as shifted carry times residual cores

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12997_shifted_carry_price/_proof|_proof]]: The recurrence, primitive core product, cheap-branch coloring and positive plus-one floor are derived explicitly.

[[theory/g2_divergence/L12997_shifted_carry_price/evidence/_index|evidence/]]: Exact recurrence and price checks on six birth-row families, full-H2 arithmetic controls, and the retained affine schedules.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is exact
algebra on one ordinary positive source. It imports no logarithmic theorem.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 fixes the original-row and complete-price conventions]].
[[theory/g2_divergence/L12994_full_pd_anchor_price_floor/_index|L12994 supplies additional window restrictions when the plus-one birth is full pd]].
Its full-pd premise is separate from this claim's price identity.

## How to verify

Read the [proof](_proof.md), including the native-defect condition and
the positive endpoint hypotheses. From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12997_shifted_carry_price/evidence/main.py
```

The [evidence account](evidence/_index.md) specifies the six shifted-birth
domains and the replay of the six affine edge occurrences. No absence
test on birth rows covers all affine combinations or all later payment cuts.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/carry_price_forcing|carry and source-forcing analysis]]
states the remaining joint selection problem. Small signed carry alone
does not control I or the terminal leading. The factorization identifies
that coupling without supplying a cofinal paid schedule.
