---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds
desc: Exact digit margins and the finite gap left by an abc first-cost tail.
tags: []
sources: []
created: '2026-10-29T23:48:52Z'
updated: 2026-10-29T23:55:35Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/evidence/_index|evidence/]]: Exact finite reductions and scoped diagnostic checks.

***

On the least-residue branch put t=b+e and X=(1-2^(e-1))*3^(-a-1) in Z_2. The quotient in the first-descent equation is odd exactly when bit t of X is one, with r=X mod 2^t. If p is the preceding set bit, 2^p<=r<2^(p+1). This correspondence concerns least representatives; arbitrary positive rows also have lifts. The failure cone in L10342 justifies this normalization for a possible cost counterexample.

The elementary estimates in [[theory/g0_cycles/L10347_conditional_first_cost_tail/_proof|the conditional-tail proof]] give, unconditionally,

    log_2(U)<(24t-39e-6a-35log_2(r)+30)/5.

Hence 24t<=35p+39e+6a-30 is a safe integer sufficient test. It is not an equivalence. At (a,b,e,r,v)=(11,5,5,1,519) that test fails while U=13222943861023/35184372088832<1.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/first_residue/digit_bounds/evidence/_index|complete stated finite test]] covers a=1..2500, e=2..min(48,a+1), b=1..floor((50(a-e+2)-1)/11): 327784431 set-bit states. All but three pass the sufficient integer margin. Exact costs settle the remaining states (1,4,2,7,1), (4,4,2,5,19), (11,5,5,1,519). For a>=257 the minimum integer margin is 1479 at (a,e,t,p)=(267,5,12,0). This does not cover e>48, except through the separately retained all-e slice a<=256.

[[theory/g0_cycles/L10347_conditional_first_cost_tail/_index|The abc implication]] is an explicit eventual bound with threshold 88+40*log_2(kappa). It supplies neither a numerical abc constant nor the remaining finite check. No equivalence to abc or exclusion of other Diophantine methods is asserted. The [[theory/g0_cycles/L10343_uniform_first_descent_cost/_index|uniform cost]] remains open.
