---
name: theory/spine_potential/L8959_labelled_second_window_bounds
desc: "Exact two-window boundaries and summable original-source second-window costs; complete incoming costs are paid on contracted first endpoints."
tags: []
sources: []
id: L8959
statement: |
  For positive shortcut Collatz put s=1/4, alpha=5/4,
  v(n)=2^v_3(n+1)/(n+1)^alpha, c=(3/2)^s,
  kappa=log_2(c), phi_beta=(2^(-beta)+(3/2)^beta)/2,
  and B_h={n:2^h<=n<2^(h+1)}. For every integer h>=1,
  sum_(n in B_h)v(n)sum_(t=h)^(2h-1)lambda_t(n)^s
   <= [4/(3-2^(3/2))]^(2/3)/(c-1)
      *2^(-(s-kappa)h)*phi_(3/4)^(h/3).
  For each late head with h=h(n), z=T^h(n)(n), and z<n,
  its complete late cost satisfies L(n)<=lambda_h(n)(n)^s g(z),
  and its second-window cost is at most n^kappa/(c-1).
  The complete b of L8953 therefore pays these second windows.
  All continuations retain the original threshold n/2; no bound for
  complete b on expanded endpoints z>=n or all later windows is asserted.
status: proved
tier: 0
depends_on: [L8953, L8955]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8959_labelled_second_window_bounds

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8959_labelled_second_window_bounds/_proof|_proof]]: The exact labelled split, a Holder source estimate, and the paid contracted-endpoint cohort.

***

**Dependency roles.**
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953 supplies b and its subcritical moments]].
[[theory/spine_potential/L8955_half_descent_power_rows/_index|L8955 supplies the canonical coasting rows used as a scoped control]].
Here g(z)=sum_(0<=t<sigma(z))lambda_t(z)^s, with infinity allowed.

The [proof](_proof.md) keeps the exact linked endpoint and original
price. It uses a complete first parity window followed by a worst-case
second window, without assigning fresh random bits to that second window.

**Standing.** Author-recorded, tier 0. The
[[research/spine_potential/late_source_green/labelled_windows/_index|complete proof sketch]]
keeps the lift from v to b as an open obligation.

**Verification.** The
[[research/spine_potential/late_source_green/labelled_windows/evidence/_index|shared evidence]]
checks finite boundary inventories, original-price controls and canonical
coasting paths. The analytic proof carries the infinite band estimate.

## Roadmap

The displayed estimates are proved. Bound the expanded
labelled cohort under complete b, with all subsequent boundary costs.
