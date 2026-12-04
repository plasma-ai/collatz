---
name: theory/spine_potential/L11983_heavy_only_class_excess/_refutation
desc: "Author argument for L11983 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11983_heavy_only_class_excess/_refutation

***

[[theory/spine_potential/L11983_heavy_only_class_excess/_index|L11983]] states the precise claim.


Take the actual positive shortcut orbits with N=615 and m=20, retaining
all active runs M=1,...,8. Integer fourth-root enclosures certify

```text
1.2797 < S_20(615) < 1.2798,
0.05083 < sum_(active M)q_M(xi_M^20-1) < 0.05084,
0.039 < S_20(615)-S0(615) < 0.041.
```

Every atom of every active comparison pool has H_20 strictly below
five times that pool's mean. The proposed right side is therefore zero,
while the left side is strictly positive. These strict rational
inequalities are reconstructed by `capped_witness.py` in the evidence.
It follows every original for exactly 20 steps and encloses each weight
(3^o/2^t)^(1/4) between consecutive multiples of 2^-100, verifying the
fourth powers by integer arithmetic. No float decides an inequality.

The exact decomposition explains the missing input. If
 gamma_M(y)=3^M 1_(A_M)(y)-1,
then xi_M-1=D_M^-1 sum_(O_M)gamma_M H_m. Splitting H_m into
min(H_m,L_M)+(H_m-L_M)_+ leaves a capped signed pairing. It is this
pairing, not a heavy atom, that is positive in the witness. Empty classes
have xi=0 and contribute -q_M to the full-baseline deviation; they are
included in the displayed bound using the exact geometric S0.

This refutes only the zero-allowance heavy-only bound. In particular
S_20(615)<27/20, so the witness does not refute the actual weighted
coarsening supplier. A proof must pay the capped signed part or retain
more source/comparator correlation.
