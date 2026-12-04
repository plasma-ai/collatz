---
name: theory/models_computation/annular_gluing/L9332_rate_relaxed_binary_payment/_proof
title: "Stopped binary payment with an arbitrary positive clock rate"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Stopped binary payment with an arbitrary positive clock rate

***

## Replacing only the binary clock

The clock derivation in
[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_index|L9316]] starts the
native dictionary at the endpoint of the first complete binary block.
If N>=2 complete blocks occur, the remaining N-1 are legal y steps,
with y=128k-delta and k<=m+3. If N-1>=N_0, the present hypothesis
gives 2^(c(N-1))<y+1<=128(m+3)+1. If N-1<N_0, the count is
already bounded by N_0. In both cases N<=Ncap as defined. An
infinite initial binary prefix contradicts the same fixed-source bound.
The first incompatible edge, including a partial block, occurs by
T<=5(Ncap+1), unless 1 has already been reached.

## Mass, height and the stopped continuation

For completeness the rate-independent estimates from the proof of
L9316 are retained here. A complete block has scale 128/243 and
carry at most 287/243; partial carries are bounded by completion.
Thus the excess original mass E is below 287/115 through accepted
partial blocks. The exit edge adds at most 1/3, so S=m+E<m+3.
At positive integral endpoints, S+x<=2S<2(m+3). Each odd step
increases j by at most one, giving s+8j(n_s)<=45(Ncap+1)+8J
through the exit.

On the falling tail, W=x(n-1) has increment x(4-2^a)/3<=0.
For n>=3, x(n+1)<=2W_exit. If an edge reaches 1, its predecessor
is odd n>=5, giving terminal mass at most 8W_exit/3. A following
a=1 edge preserves x(n+1). Every mass on the stopped extension
is therefore below 3(m+3). Three falling edges halve n-1 strictly;
odd integrality then lowers j by at least one. A remainder adds
at most two clock units, and one rise adds at most nine. Hence
s+8j(n_s)<=45(Ncap+1)+8J+11 throughout the extension. The
falling tail is finite by positive integer descent.

The stated K leaves a spare unit and H_s-H_(s+1)=1+8 Delta j.
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283 supplies compatible centers and matched liabilities]]
at the funded endpoints. This proves exactly the stopped assertion,
conditional on the new source-clock premise; L9316's open GH
premise is not silently assumed as a proved result.

## Automatic renewal is not a consequence

At c=1/2,N_0=1, K(9)=1152. On the actual path 9->7->11,
s=2, x_s=8/9 and both local caps equal 23. Replacing the origin
in the sufficient price would request

```text
s+3x_s(n_s+3)+45(Ncap(n_s)+1)+8j(n_s)+12 = 3466/3,
```

which exceeds K(9) by 10/3. This refutes that sufficient renewal
rule, not actual solvency of K. Subsequent returns and arbitrary
language changes remain unfunded by this theorem. The
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/original_transport|same-original transport and native cycle checks]]
state the exact remaining whole-bank gap.
