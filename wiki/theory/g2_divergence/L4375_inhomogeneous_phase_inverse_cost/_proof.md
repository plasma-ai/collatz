---
name: theory/g2_divergence/L4375_inhomogeneous_phase_inverse_cost/_proof
title: "Proof: Integral cost of an inhomogeneous phase inverse"
desc: "A finite two-jump inverse gives primitive long zero rows and a unit or ternary first failure, but its integer denominator makes complete primitive surplus tend to minus infinity."
tags: []
sources: []
created: 2026-10-27T00:02:51Z
updated: 2026-10-27T00:02:51Z
---

# Proof: Integral cost of an inhomogeneous phase inverse

***

## Two jumps and a finite inverse

Use the phase rows N_s of L4368. Define periodic functions
g(theta)=3^(-frac(theta)) and
psi_R(theta)=floor(R 3^frac(theta))/3^frac(theta).
For 1<R<4/3 and b_0=log_3(2/R), direct evaluation on
1<=3^theta<3/2 and 3/2<=3^theta<3 gives

```text
psi_R(theta+b_0)=(3R/4)g(theta)+(R/2)g(theta+rho).       (1)
```

Equivalently, the column with phase x=2/R has lifted value 2 below
3/2 and 3 above it; its clock-boundary jump is zero in this range of R.
Multiplying translates of (1) by powers of -2/3 telescopes:

```text
(4/(3R)) sum_(j<N) (-2/3)^j psi_R(theta+b_0+j rho)
    =g(theta)-(-2/3)^N g(theta+N rho).                 (2)
```

The real inverse has bounded absolute coefficient sum. Its integer
denominator must still be paid.

Set n=N-1, K_j=floor(b_0+j rho),
x_j=(2/R)2^j/3^K_j, L=3^(N-K_n), and
gamma_j=(-1)^j 3^(n-K_n-j+K_j). All exponents are nonnegative since
j-K_j is nondecreasing. Also gamma_n=(-1)^n, so gamma is primitive.
For the lifted row N(y;x)=floor(Rxy) if xy<3, and
3floor(Rxy/3) otherwise, (2) gives exactly

```text
sum_(j<N) gamma_j N(y;x_j)
    = [L-(-1)^N 3^(floor(log_3 y+N rho)-K_n)]/2,
                                                    1<=y<3.       (3)
```

For C>0, xi=RC, the phase source is

```text
sum_j gamma_j x_j/C = (2L/(5xi))(1-(-2/3)^N).         (4)
```

These formulas follow as well by summing
gamma_j x_j=(2L/(3R))(-2/3)^j. Since 1<=x_j<3,
sum|gamma_j| is bounded above and below by positive R-dependent
multiples of L. Finally K_n=b_0+n rho+O(1), proving
log_2 L=(log_2 3-1)N+O_R(1).

## Exact zero rows and first failure

There are infinitely many lower records N for the irrational rotation;
convergent denominators approaching rho from below supply a subsequence.
For such N, put e_0=floor(N rho)-K_n. Since 0<b_0<rho,
e_0 is zero or one. Let t=(L-(-1)^N3^e_0)/2, an integer.
At y=H_s=3^ceil(s rho)/2^s, the exponent in (3) equals e_0
for 0<=s<N and e_0+1 at s=N. Indeed for 0<s<N,
frac(s rho)>frac(N rho). Subtracting t therefore gives zero before
N and J=-(-1)^N3^e_0 at N.

A sufficiently small positive common phase perturbation preserves all
these finitely many rows. Floors use right-hand values, and the lifted
clock jump is zero. The phases x_j follow the reverse rotation by rho.
L4367 gives arbitrarily long clean consecutive original-pd blocks in the
unbounded-depth branch under finite deposits. For each fixed N a long
enough such block has an endpoint T in the required open phase interval,
and all starts T,T-1,...,T-n clean through shift N. This gives actual
same-seed banks, without any quantitative upper bound on T(N).

On such a bank alpha'_(T-j)=alpha'_T 2^j/3^K_j, so

```text
S=alpha'_T (L/5)(1-(-2/3)^N).                         (5)
```

Here alpha'_T lies in a fixed positive compact interval. Thus S is
comparable to L and does not collapse.

## Full primitive height

The coefficient gamma_0 at the latest start is odd. Hence the cleared
source coefficient A_0 is odd: every other term contains 2^(T-t).
At first failure, A_N=3^ceil(N rho) A_0 stays odd. The full gcd is
therefore odd and divides |J|. If |J|=3, A_N has a factor three,
so the full gcd is exactly |J|. If |J|=1, it is one. Consequently
kappa=1 and the primitive precision is T+N, without a dyadic loss.

The scaled source at that same first failure is s=H_N S. L4360's full
content identity now gives

```text
2^sigma=|J|/(|s|+|J-z_0 s|) <= 3/|s|.
```

Equation (5) and 1<=H_N<3 yield the stated linear loss. This construction
has long zero rows, primitive coefficients, a surviving source, a first
value of absolute size one or three and no unpaid odd cofactor. Its
integer denominator still makes the height unfavorable. This is a
calculation of this family, not of every inhomogeneous relation.

## Controls and integrality

Exact rational phase tests use R=6/5 and N=2,8,65,485. Literal V seed
one realizes N=2,8,65 at latest starts 44,52,136; every full pair and gcd
is recomputed from that same seed. These are controls, not actual
divergent Collatz examples. At R=6/5, x=5/3, y=9/4, the ternary lifted
value is three and the five-fold value is four. The two-jump identity
is not transferred to the changed multiplier. Signed positive cycles
are outside the unbounded-depth divergent hypotheses.
