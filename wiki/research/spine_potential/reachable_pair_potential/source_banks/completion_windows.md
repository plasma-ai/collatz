---
name: research/spine_potential/reachable_pair_potential/source_banks/completion_windows
desc: "Full-guard completion windows have increasing slack and unbounded partial-residue occupancy; the fixed-source exit estimate remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/source_banks/completion_windows

***

Fix one actual positive odd source y and its complete valuation prefix.
Write x_n=S^n(y), A_n=sum_(i<n)a_i and
2^A_n x_n=3^n y+B_n. For an integer cap Lambda>=y put
D_n=3^n Lambda-2^A_n x_n. All following algebraic statements are
proved at author standing in
[[theory/models_computation/pair_trace/L9200_completion_window_obstruction/_index|L9200]].

## The exact state and three failed closures

The complete source guard is modulo 2^(A_n+1), including terminal
oddness. Positivity of every admitted inverse step gives

```text
y<2^(A_n+1) iff x_n<2*3^n.
```

Thus least-source exhaustion and least positive endpoint are equivalent
for the word. Every fixed integer source eventually satisfies both;
they supply no second independent restriction after exhaustion.

While L_n<=Lambda, the exact slack obeys

```text
0<=D_n<=3^n(Lambda-y),
D_n=3^n Lambda-2^A_n (mod 2^(A_n+1)),
D_(n+1)=3D_n-2^A_n.
```

Raw integer slack need not decrease. Source 3 with cap 4 has
(x_n,A_n,D_n)=(3,0,1),(5,1,2),(1,5,4). Its normalized slack
D_n/3^n decreases, but the mesh tends to zero and does not force exit.

The window-length/modulus ratio equals (Lambda-y)c_n/2. On a
hypothetical divergent source at L6000's finite-completion scope,
choosing Lambda>L(y) makes c_n=x_n/L_n tend to infinity. This
window grows relative to its mesh. Unconditionally, the actual family
y=2^(k+1)-1, Lambda=2^(k+1), with k valuations equal to 1,
has x_k=2*3^k-1, A_k=k and D_k=2^k. Its residue-window
occupancy is floor((3^k+2^k)/2^(k+1)), which is unbounded.
These sources vary with k. The count uses the displayed partial
congruence; it does not assert that the other residues realize the
fixed full prefix, whose B_n specifies one actual D_n.

The dual d_n=D_n/2^A_n obeys d_(n+1)=(3d_n-1)/2^a_n.
When A_n>v2(Lambda), its reduced denominator is exactly
2^(A_n-v2(Lambda)). It is a rational shadow, not an integer
3x-1 orbit: source 3, cap 4 has d_1=1 and d_2=1/8.

Retaining the whole next segment gives

```text
D_(n+k)=3^k D_n-2^A_n B_seg.
```

**[GAP SOURCE-LATE]** remains an estimate forcing
B_seg>3^k D_n/2^A_n for some later segment. This is precisely
the unproved increase L_(n+k)>Lambda. The identities do not provide
that estimate. The failures above do not exclude nonlinear or
history-dependent estimates on the full state.

## Exact finite test

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared evidence entry point]]
recomputes every odd y<=2^20 through odd time 60 for both signs.
The plus count is exactly the number of y<=Lambda with
L_n(y)<=Lambda; monotonicity permits dropping a source after exit.
The minus scan keeps every source, preserving its ordinary cycles.

| n | Plus retained at Lambda=2^20 | Plus doubly minimal among retained | Minus retained at Lambda=2^20 |
| --- | --- | --- | --- |
| 10 | 522024 | 352258 | 524288 |
| 20 | 484601 | 484601 | 524288 |
| 40 | 309233 | 309233 | 524288 |
| 60 | 160609 | 160609 | 524288 |

At n=60 the plus counts for caps 32,256,1024,4096,65536 are
0,0,3,84,5535. These are finite observations, not a uniform
source-horizon theorem or an exclusion of divergent sources.

The actual source 665215 at n=60 and cap 2^20 has A_n=81,
x_n=11662952291 and partial-residue occupancy 3360652193.
The checker reconstructs all 60 valuations, every intermediate state,
B_n, D_n, interval and residue from this original source. The all-odd
family is checked through k=30; its unbounded statement has the
separate algebraic proof. No cached success output is a premise.

The 3x-1 cycle 5->7->5 has normalized completion tending to zero,
not a positive limit. The 5x+1 cycle and diagonal 3/2 are retained;
no five-map divergence is inferred. The original pair overlap and
clocks remain in the exact controls. The more general
[[research/spine_potential/reachable_pair_potential/source_banks/green_accounts|history-payment and reachable signed-excursion routes remain open]].
