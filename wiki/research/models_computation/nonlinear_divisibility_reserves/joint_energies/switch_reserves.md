---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/switch_reserves
title: "Literal switch guards and natural contrast failures"
desc: "Exact paths and weighted balances obstruct specified adjacent switch reserves; positive-part subtraction repairs six witnesses but not all edges."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Literal switch guards and natural contrast failures

***

Use the [profile and odd-exit conventions](_index.md). Every observation
comes from one canonical positive integer. For an even unit n set
F(n)=E(n/2) and k_e(n)=k(n/2), with F(1)=1 and k_e(1)=0. Define

```text
sigma(n)=1_(k_e(n)!=k_e(F(n))),
J_p(n)=sum_(h=2..H-1) h^p(P_h-P_(h+1))^2, p=0,1,2,
S0(n)=H(n)^2*v2(n+10).
```

All reserve features are set to zero at 1. This sigma compares two
successive compressed odd-run lengths; it is not the temporal GE_bin
switch count. Counting forward switches until the halt would require
termination in advance and is not used. All conclusions below retain
author standing; no global natural rank is constructed.

## Monotone and directed gradients

No nonnegative combination of
H,S0,J0,J1,J2,sigma*J0,sigma*J1,sigma*J2 can pay all compressed edges.
On 14 -> 7 -> 11 -> 17 -> 26, their endpoint differences are

```text
(-1,-2,-5,-15,-47,-5,-15,-47).
```

All are nonpositive, whereas the required payment is four. Independently,
[[theory/models_computation/L9905_separable_profile_obstruction/_index|L9905's positive source balance]]
has zero total on H,S0 and strictly negative totals on the six gradients.
It does not cancel arbitrary switch-guarded adjacent indicators: the
indicator (H,h,P_h,P_(h+1),sigma)=(22,4,0,2,1) has positive weighted
drop. Thus this is a cone obstruction, not an information obstruction.

The same balance also has strictly negative totals on all eighteen
directed pieces

```text
sum_(h=2..H-1) h^p [s(P_h-P_(h+1))]_+^d,
p=0,1,2, d=1,2,3, s=-1,1.
```

Together with the zero balance on every A(f), this excludes nonnegative
combinations of those pieces with arbitrary local A(f). The weighted
source demands have positive total, so their nonpositive feature sum
contradicts global payment. Exact integer signs are recomputed from the
retained 2713 literal sources and their positive weights. This statement
does not cover arbitrary nonlinear recovery of the features.

## Natural subtraction

Positive parts preserve a global natural lower bound while permitting
subtraction. Consider K=[S0-3J0]_+ and its odd lift R_K(n)=K(E(n))+k(n).
It pays the six literal regressions:

| Edge | Source rank | Target rank |
| --- | --- | --- |
| 514 -> 257 | 161 | 79 |
| 560 -> 280 | 13 | 0 |
| 517 -> 776 | 62 | 61 |
| 523 -> 785 | 169 | 168 |
| 14 -> 7 | 45 | 35 |
| 20 -> 10 | 19 | 17 |

It fails at 16 -> 8, with ranks 10 and 13. Its all-input payment is
therefore false despite totality and nonnegativity.

The source/target sigma pairs on the six listed edges, after the odd
lift, are respectively (0,0),(0,0),(0,0),(1,1),(1,1),(1,1). The four
original finite-fit failures are not all switches in this explicit
sense. The sigma*J0 terms worsen the S0 failures at 14 and 20.

## A bounded contrast family and the omitted thresholds

Take H and the 108 features

```text
1_guard [s*(H^p*S0-cJ_p)]_+,
p in {0,1,2}, c in {1,2,3,4,8,16}, s in {-1,1},
guard in {always,sigma=0,sigma=1}.
```

No nonnegative combination pays every compressed edge. On the actual
path 178 -> 89 -> 134 both endpoint heights equal 8 and sigma=1, with

```text
(S0,J0,J1,J2)(178)=(128,8,44,270),
(S0,J0,J1,J2)(134)=(256,15,69,373).
```

Every one of the 109 feature differences is nonpositive, so the demanded
payment two is impossible. This exact conclusion is restricted to the
displayed coefficient grid and guards. For example [17J0-S0]_+ takes
values 8 and 0 on this path, escaping the obstruction. On 14 -> 26 it
instead takes values 0 and 52. An extra threshold has not supplied
joint payment of the competing obligations.

## Evidence and remaining link

The [evidence entry point](evidence/_index.md) has components
`profile_switch` and `switch_contrasts`. They recompute all weighted
columns, the explicit native paths, the six payments, the omitted
threshold, and the four required signed 3x-1 and 5x+1 control cycles.
The finite contrast test covers 21864 even sources, including specified
long-creation examples. Its exact counterexamples suffice to refute the
stated families; no larger coverage or global success is inferred.

The [information-refinement construction](information_refinements.md)
still requires an all-height natural adjacent or Q2-mixed reserve paying
every compatible even edge. General joint thresholds, nonseparable
adjacent readouts and their literal common-trunk inequalities remain
unresolved. These cone failures do not exclude them. The signed integer
[block clock](switch_arithmetic.md) addresses a separate necessary
subproblem and has its own open uniform lower-bound obligation.
