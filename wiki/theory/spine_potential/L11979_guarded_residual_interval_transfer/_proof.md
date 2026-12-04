---
name: theory/spine_potential/L11979_guarded_residual_interval_transfer/_proof
desc: "Author argument for L11979 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11979_guarded_residual_interval_transfer/_proof

***

[[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] states the precise claim.


Use the complete notation in
[[research/spine_potential/late_source_green/class_coarsening/definitions|the definitions]].
For x=2^M v-1, direct iteration gives
T^j(x)=3^j 2^(M-j)v-1 for 0<=j<=M. The first M inputs are odd.
T^M(x)=3^M v-1 is even, so its next image is y=(3^M v-1)/2.
The R guard makes y odd. Splitting the finite Green sum at M+1 gives
the stated identity, including every n inside the block.

The guard is v=1 mod4 for odd M and v=3 mod4 for even M, giving the
two stated image residues. Requiring additionally x=s mod3^k fixes
v=2^(-M)(s+1) mod3^k and hence one compatible image class modulo
2*3^(M+k). This is an exact CRT guard, not a fresh average. For B_K
and M<=K-2 there are 2^(K-M-2) selected sources; complete early parity
averaging extends at most through m<=K-M-1 by this count alone.
It says nothing about their complete later H_m.

The affine formula for y maps J_N to
[(c_M N-1)/2,c_M N-1/2). Its inclusion in J_(N_M) keeps both ends
correctly. In particular source 27 with M=2 maps to 31, the lower
endpoint of its exact image interval; replacing [low,high) by
(low,high] would lose this atom.

Let e_i=N^-1 #(J_N intersect Ei), dC=N^-1 sum_(J_N intersect C)D_M,
and cR=N^-1 sum_(J_N intersect R)P_M. The transfers are

```text
F_E0^n(N) <= e0+r(1+1/N)(F_E0+F_E2)^(n-1)(N_E),
F_E2^n(N) <= e2+r(1+1/N)(F_C+F_R)^(n-1)(N_E),
F_C^n(N)  <= dC+r(F_E2+F_R)^max(n-1,0)(N_C),
F_R^n(N)  <= cR+r sum_M q_M xi_M^m (F_C+F_R)^m(N_M).       (1)
```

Even x maps to x/2 in J_(N_E). Its parent is even for E0 and odd
for E2. The guarded C deletion of L11974 maps x to (x-1)/2 in
J_(N_C), with parent mask E2 or R. Its exact factor a and the ratio
N_C/N give r. These steps prove the first three rows, with positive
extra parents allowed only in the displayed enclosing intervals.

For R, first use H_max(n-M-1,0)(y)<=H_m(y) on each selected integer,
since M>=1. Only then form xi at the common clock m. Multiplication by
N_M gives the exact scalar coefficient

```text
(a b^M/N) (N_M/3^M)=r(b/2)^M[1+(2/3)^M/N]=r q_M.
```

This proves the final row. No monotonicity of a ratio of Green sums is
claimed. Empty classes contribute zero, and every clock on the right is
less than n. All statements hold before taking an infinite-horizon limit.
