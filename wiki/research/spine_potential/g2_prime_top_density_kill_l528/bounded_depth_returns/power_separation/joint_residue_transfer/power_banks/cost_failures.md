---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/cost_failures
title: "Paid mergers and their remaining cost"
desc: "Explicit exceptional relations, complete-bank height, macro denominators and two generic counterfamilies identify the remaining global cost without refuting the literal power supplier."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# Paid mergers and their remaining cost

***

[[theory/g2_divergence/L4775_paid_switch_matching/_index|The matching theorem]] uses a fixed set
S={infinity,2,3,11}. Its open uniform input is
[[theory/g2_divergence/L4776_uniform_paid_power_bank/_index|W6]]. The following failures concern specific proposed
payment rules. They are not counterexamples to W6 on actual powers.

## Extra eleven-adic forms and their elimination

Keep terminal centre 81 and expose each maximal three-run. If its
start is (s,b) and its length is n, set

```text
A_j=-72*2^s*3^(O-b),
B_j=72*2^(s+4n)*3^(O-b-3n),
2^T(Y_end+81)=7*3^(N+O)+81*3^O+sum_j(A_j+B_j).
```

Here v_11(A_j+B_j)=1+v_11(n). At eleven, use (A_j+B_j,B_j)
instead of the pair's coordinate forms; at two replace the source
form by the full sum. For k>=1 three-runs, after division by the
common three-power the normalized product is

```text
7*2^(-q)*11^(-J)/X^(2k+2),
J=sum_j(1+v_11(n_j)).                                   (1)
```

The norms at two, three and eleven are one. The case of no three-run
has no such forms. At fixed n the pair also satisfies the exceptional
relation 16^n A_j+27^n B_j=0. Since gcd(16^n,27^n)=1, its saturated
integer kernel is (A_j,B_j)=(-27^n t,16^n t). The sum form on that
primitive parameter is -(27^n-16^n)t. Its outside-S coefficient is

```text
K_n=(27^n-16^n)/11^(1+v_11(n)).                         (2)
```

Changing to a saturated kernel basis does not erase K_n. Nor can
one keep the extra eleven-adic gain from (1) after using the same
eleven as a unit factor of the merged coordinate. At n=2, K_n=43.
The source N=1215047510 contains this literal run. At its accepted
endpoint of 2223322223222, Y_end+81 is 23 modulo 43: the new merger
prime cannot be charged to endpoint divisibility.

Six bits pay this first factor, since 32<43<64. The optimal paid
groups at that source are

```text
-473*2^12*3^19,        -11*2^32*3^8,
Phi_6=12+log_2(43).
```

Their sum has outside-S core 8665897. A further complete merger
costs 6+log_2(8665897), strictly more than the previous fee, because
8665897>64*43. Thus the rule that every subsequent elimination is
paid by the saved six-bit fee is false on this same ordinary source.
The source-height allowance and global geometry in W6 remain unspent.

Even two short three-run groups separated by a single two-block
produce core 11*(243+128)=11*7*53. The outside-S factor 371 exceeds
64. A fixed prime set obtained by adding only seven is not closed
under this merger.

A mixed variant merges only singleton three-runs and keeps the
pair forms for longer three-runs. If k is the number of three-runs
and r the number with length at least two, its coordinate count is
k+r+2. With J summed only over the unmerged long runs, its exact
product is 7*2^(-q)*11^(-J)/H^(k+r+2). A uniform five-bit price per
remaining bank coordinate is still an open premise. The extra place
and the reduced dimension cannot both be claimed for an eliminated
pair. The paid matching theorem also allows singleton two-runs and
pays length-two coefficients; it does not assume this mixed premise.

## Complete-bank and partial-group height

With terminal centre 81 the full non-source bank is

```text
B(w)=22E-7*3^O+88*2^T
    =81*3^O-sum_j 72*2^s_j*3^(O-b_j-3n_j)*(27^n_j-16^n_j).
```

Each subtracted term is positive and divisible by eleven. Also
v_2(B)=0 and B=81*3^O modulo eleven, so v_11(B)=0. The positive
centre interval gives

```text
9*3^O+72*2^T <= B <=81*3^O.                            (3)
```

For completeness, put u=2^T/3^O and h=E/3^O. Composition gives
h_new=h+u*2^d/3^d and u_new=u*2^(d+1)/3^d. The inequalities
h>=(8/11)(1-u) and h<=4(1-u) are preserved by both d=2 and d=3,
starting with h=0,u=1. Substitution into B/3^O=22h-7+88u proves (3).

If a three-run occurs, let ell be twice the length of a final
two-run, or zero when the word ends in three. The final three-run
term has the unique smallest three-valuation. Thus

```text
v_3(B)=ell+2,
3^(O-ell) < B/3^(ell+2) <=9*3^(O-ell),
gcd(B/3^(ell+2),66)=1.                                 (4)
```

An all-two word instead has B=81*3^O. Collapsing the entire bank
restores its odd-count height, up to the known final-run saving.

For a contiguous sum of positive magnitudes of three-run terms,
divide by its smallest two-power and three-power, obtaining C. If
Bspan is the odd span from the start of its first run through the
end of its last run, then

```text
(11/27)*3^Bspan <= C < (243/115)*3^Bspan,  gcd(C,6)=1.   (5)
```

After division by 3^Bspan, the first weight is
1-(16/27)^n>=11/27; ratios of successive start weights are at most
(16/27)(8/9)=128/243. Summing that geometric majorant proves (5).
The only further eleven-adic refund is the actual v_11(C), which
must be retained. This does not prohibit keeping multiple coordinates.

## Repeated-block repair and its denominator

For the macro 3^n 2^p its Y-centre is

```text
c_(n,p)=81-72*9^p*(27^n-16^n)/(27^n*9^p-16^n*8^p).
```

For n=1 and Q_p=27*9^p-16*8^p,

```text
c_(1,p+1)-c_(1,p)=2^(3p+7)*3^(2p+2)*11/(Q_p Q_(p+1)).
```

The numerator is an S-unit. Clearing denominators multiplies the
source coefficient and every other coefficient as well. In the
actual word 3232=(32)^2 at N=122420 the centre is 2187/115, giving
coefficients 805 and 2187 and outside-S charge log_2(805), independent
of the number of identical repetitions. This is a useful paid repair.
For the actual decomposition 22 | 322 | 32 at N=5334230 the least
common denominator is 133745; for 222 | 332222 | 3222 at the stress
source it is 42911909963. The checker retains the exact coefficient
lists and common-gcd reductions. Neither case has a cancelling
outside-S common factor. Unequal macros have no free denominator
telescope. [[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|The paid periodic comparison]]
also retains a nonempty prefix's target height.

## Generic price substitutes that fail

If moving primes are absorbed at only a fixed linear price in |S|,
take X=27^n, Y=-(27^n-16^n), so X+Y=16^n. Put all primes of
27^n-16^n into S. The source is an exact power, both coordinates
are S-units, q=4n and log_2 H=3n*log_2(3). If r distinct primes
divide the difference, r!<=27^n-16^n, hence r=O(n/log n).
For every fixed c,C and epsilon<4/(3log_2(3)), the generic inequality
q<=epsilon*log_2 H+c|S|+C therefore fails for large n. It lacks
the literal P5 bank and its large source/bank gap; it is not a
counterexample to the fixed-place W6.

A generic price 5/2 per coordinate at fixed S={infinity,2,3} also
fails, even with opposite valuation orders and nonzero subsums:

```text
9^m-sum_(j=0)^(m-1)8^j*9^(m-1-j)=8^m.
```

Here q=3m, log_2 H=2m*log_2(3) and all coefficient charges vanish.
At epsilon=1/10, subtracting (5/2)m leaves positive unbounded
excess (1/2-log_2(3)/5)m. This bank almost cancels the source at
infinity; it does not have the actual P5 dominance gap. Larger
generic linear prices are not proved here either: applying such a
bound to the binary expansion of 3^N would imply a linear lower
bound on its binary weight. That comparator has repeated
three-valuations and is not the P5 bank.

## Standing of the repair

Saturation and local coefficient payment are exact. Complete-merger
monotonicity, endpoint prime payment, and the two generic price rules
are false in the forms stated. W6 is open at a global exceptional-space
or carry bound on the fixed ordinary-power set. Repeated centres
repair only the identical-block case. The next attempt must preserve
the source-gap and literal structure and pay the later exceptional
coefficients; it cannot infer a uniform cost from finite dimension.
