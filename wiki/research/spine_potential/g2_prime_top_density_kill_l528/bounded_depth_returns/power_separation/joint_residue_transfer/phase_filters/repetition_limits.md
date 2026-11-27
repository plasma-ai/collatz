---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/repetition_limits
title: Limits of repetition removal and nonpower substitution
desc: A nearby nonpower violates the discarded-power bound, while a union bound shows that the permitted nonrepetitive language keeps full exponential entropy.
tags: []
sources: []
created: 2026-10-27T11:39:02Z
updated: 2026-10-27T11:39:02Z
---

# Limits of repetition removal and nonpower substitution

***

The repetition theorem
[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_index|L4755]]
retains the exact original power. The two attempts below identify its
scope: replacing that power is false, and deleting high repetitions alone
does not pay the full-joint counting cost. Neither failure rules out a
further arithmetic estimate on the remaining words.

## An explicit nonpower violating the weakened bound

Take a=333336, k=3a+2=1000010, m=96200, T=3m and
S=2^(T+5). Let Z be the greatest integer below
Z_a=7(3^k-1)/22 satisfying

```text
Z=-4 modulo S,   Z=0 modulo 7,
U=(22Z+7)/7.
```

The Chinese remainder theorem defines Z uniquely up to 7S; exact
arithmetic verifies

```text
0<Z<Z_a,   0<3^k-U<22S,
v_2(Z+4)=288606,
m>504 max{10,log(k+1)}^2.                              (1)
```

For every 0<=j<=m,

```text
f_2^j(Z)=9^j(Z+4)/8^j-4
```

is an ordinary integer of depth two: the term before subtracting four
has valuation at least six at the final j and greater valuation earlier.
Thus this nonpower survives m repeated depth-two blocks, violating the
false version of L4755 with 3^k replaced by a merely nearby U.
The quantities have respectively 1,584,977 root bits, 1,584,979 U bits
and 288,609 bits in 3^k-U. The [evidence](evidence/_index.md) constructs
the integers from these formulas rather than retaining a large decimal
asset. Its logarithmic comparison uses a certified rational upper bound.

Here T=288600 is still below 4a. This example refutes the weakened
repetition statement, not the exact-power boundary target.

The two retained nonpower controls give a second check at actual cuts.
Using their first sixteen depths and a prospective next period 2 gives

| Control | Actual prefix | T_0 | Actual bank valuation | Valuation after falsely substituting 3^k |
| --- | --- | ---: | ---: | ---: |
| Weak nonpower | 3223222322333323 | 56 | 62 | 5 |
| Strong nonpower | 3222332233332333 | 58 | 61 | 10 |

Thus the original-power precision identity already fails on those
substitutions. The full nonpower futures, of times 4,786 and 163,224,
remain accepted controls. The 3x-1 cycle has zero linearized form;
the literal 5x+1 prefix 332223 remains valid. No argument from real
convergence alone separates these controls.

## The nonrepetitive bulk retains the entropy

For a binary word of length L, a specified factor of period length p
repeated M times has 2^(L-(M-1)p) completions when its start is fixed.
A union bound over all starts and p gives

```text
#{words containing some Mth power}
 <= L*2^L*2^(-(M-1))/(1-2^(-(M-1))).                    (2)
```

For M comparable with (log L)^2, the right side is o(2^L).
Forbidding these repetitions leaves (1-o(1))*2^L words. The argument
needs no independence between overlapping factors.

This is not specific to balanced words. Under independent letter
probabilities p_0,1-p_0 with fixed 0<p_0<1, put
r=max{p_0,1-p_0}<1. After exposing the first period, the probability
of its repeats is at most r^((M-1)p). The union bound is
L*r^(M-1)/(1-r^(M-1)). Conditioning on a modal letter count loses
at most a factor L+1. Hence the same negligible exceptional fraction
holds at every fixed interior composition, including the weights relevant
to P5 counting.

More specifically, eliminate the actual valuation from L4755 to obtain
only its length inequalities. Put B_0=max{10,log(k+1)} and
M=floor(168B_0^2). Any word avoiding an Mth-power factor satisfies
all those inequalities. Indeed m<=M-1, o>=2t/3, T_0<=3O_0/2,
B>=B_0, and

```text
252(O_0+o+4)B^2
 >=168t B_0^2+252O_0 B_0^2+1008B_0^2
 >T_0+(M-1)t+1.                                      (3)
```

At consuming lengths comparable with a, M has order (log L)^2.
Equations (2)--(3) show that this particular length-only repair cannot
reduce the marginal exponential growth rate. They do not assert that
the formal words satisfy the actual power congruence, arise from small
ordinary parameters, or evade a stronger coupled phase estimate.

The complete length-16 test has 65,536 words. Avoiding fourth powers
leaves 19,454, including 5,766 of the 12,870 balanced words. Avoiding
sixth powers leaves 53,472, including 12,108 balanced words. These are
finite checks of (2)'s interpretation, not an asymptotic orbit theorem.

The repetition bound advances the repeated-period part of the boundary
sketch. The remaining next input must control the full nonrepetitive bulk
with the actual past residue and interval; a smaller exceptional-class
list cannot replace that input.
