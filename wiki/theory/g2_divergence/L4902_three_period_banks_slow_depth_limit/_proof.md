---
name: theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_proof
title: Proof of three period banks slow depth limit
desc: A complete author-recorded argument with exact coefficient normalization and explicit
  scope.
tags: []
sources: []
created: '2026-10-26T05:50:25Z'
updated: '2026-10-26T05:50:25Z'
---

# Proof of three period banks slow depth limit

***

Use the raw pairs and cuts in
[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|the exact statement and conventions]].
Write `beta=log_2 3`, D=D_j and r=D+1. The deep depths are D,D+1,D+2,D+3,
with their middle two optionally interchanged at each stage.

## Formal construction

The four deep blocks have odd count 4D+6 and length 4D+10. Hence the
whole stage before its extra zeros has

```text
o=6D+8, b=7D+13,
e_max=floor((o+1)beta)-b-2,
e=e_max-((e_max-2) mod 6).
```

At D=8, e_max=19 and e=14. Increasing D increases e_max, so e is
positive throughout. By maximality within its congruence class,

```text
4/3<=lambda_j<256/3,
P_j=3^O_j/2^t_j=product_(i<j)lambda_i,
log_2 P_j>=j(2-beta).                                (1)
```

A formal depth is the consecutive run of ones remaining at a position.
A position t is pd when `3d_(t+s)-2s<=3d_t` for every s>=0; H2 means
cofinally many such positions have a fixed bounded depth. Each first
110 position is a depth-two pd anchor. The next stage starts at depth
at most D+1 after `3r+e` steps. Successive deep depths within a stage
increase by at most two after at least D+1 steps, so their future pd
scores decrease. Across a subsequent stage boundary the intervening
plateau makes the score decrease as well. Inside any odd run it drops
by five per step. These comparisons prove the infinite pd inequalities.

Every intermediate pure multiplier is at least its stage-start value:
the deep and shallow blocks expand, and the last even chain finishes
with multiplier at least 4/3. Thus P_t tends to infinity. If
`S_t=sum_(odd i<t)2^i/3^(O_(i+1))`, then S_t>=0 and
`P_t(1+S_t)->infinity`, which is DIV*. Unbounded depths and infinitely
many zeros rule out eventual periodicity. None of this asserts a
positive integer realization.

## Exact precision

For a prefix (t,O,E), the parity requirements give the unique residue
`z_0=-E/3^O mod 2^t`. Two tapes first differing at M therefore have
seed difference of exact valuation M. The all-ones continuation has
local seed zero, the first deep-period continuation has seed
`-2^D/(3^D-2^(D+1))`, and the shallow 110 continuation has seed -4.
Their first disagreements are at

```text
M_0=t+D,
M_D=t+2D+1,
M_S=q+3r.
```

For the middle formula, after the first D-run and its zero the second
run is longer than D. Its bit at offset `(D+1)+D` disagrees with the
zero expected from repeating `1^D0`. The other two mismatches are
the first zero after the initial deep run and the first extra zero
after the shallow plateau. All raw leading coefficients are odd, so
these are also exact nonzero form valuations. Odd gcd division preserves
them.

## Complete gcds

At the shallow cut the preceding deep run has length at least three.
Writing its earlier prefix data as (p,O_prev,E_prev),

```text
E_q+4*2^q=3^d E_prev+9*2^(p+d).
```

Its 3-adic valuation is exactly two. The leading coefficient is a
power of three, so the complete shallow gcd is nine.

For j>=1, refer to the previous stage's shallow cut by (q_-,E_-),
its plateau count by r_-, and its extra zeros by e_-. Put M=q_-+3r_-.
The full current stage-start deposit has the exact form

```text
E=9^r_-(E_-+4*2^q_-)+2^M(2^e_- -5),
t=M+e_-.
```

The first term has 3-adic valuation 2r_-+2. Since e_- is 2 modulo 6,
`2^e_-` is 4 modulo 9. Thus `2^e_- -5` is nonzero modulo three,
and E is a unit modulo three. The all-ones gcd is therefore one.

For the deep-period pair put `Delta=3^D-2^(D+1)`. Its B coefficient,
after the highly 3-divisible term is removed, has bracket

```text
Delta(2^e_- -5)+2^(e_-+D)
 =3^D(2^e_- -5)+2^D(10-2^e_-).
```

This bracket has valuation exactly one at three: D>=8, while
`10-2^e_-` is 6 modulo 9. The other term remains divisible by
`3^(2r_-+2)`. Hence the full B coefficient has valuation one.
Moreover any common divisor of Delta and B divides `2^(t+D)`, so
no prime factor of Delta contributes to the gcd. Since Delta is
coprime to three, the complete deep gcd is exactly three. At j=0,
E=O=t=0 gives gcd one directly in each of the first two banks.

## Primitive height bounds

The positive leading coefficients alone give lower height bounds.
For D>=3, `Delta>3^(D-1)`, and the three primitive surpluses satisfy

```text
Q_0 <= D-log_2 P_j,
Q_D < (2-beta)D+1+2beta-log_2 P_j,
Q_S <= (7-4beta)D+13-4beta-log_2 P_j.                  (2)
```

The final formula uses `q=t+4D+10`, `O_q=O+4D+6` and the complete
gcd nine. There is no raw-to-primitive inference without this gcd.
From `3/2<beta<5/3`, (1)-(2) put every surplus strictly below

```text
D+7-j/3 <=15+sqrt(j)-j/3 <=15+3/4 <16.
```

Each bound tends to minus infinity, since D is only of order sqrt(j).
This proves both the all-stage cap and the asymptotic failure of any
selection from these three banks.

## Scope and controls

Other cuts, other periods, periods spanning many stages, determinants
and adaptive combinations are not bounded by this argument. In particular
it neither proves nor refutes rationality of these tapes' two-adic seeds.
The obstruction is that these three fully primitive local banks cannot
pay the accumulated original-prefix cost. The construction is formal;
any claim about one positive integer still needs its own arithmetic
input. Nothing excludes a divergent 5x+1 orbit or a 3x-1 cycle.
