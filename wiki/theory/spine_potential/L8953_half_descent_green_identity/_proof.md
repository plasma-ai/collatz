---
name: theory/spine_potential/L8953_half_descent_green_identity/_proof
desc: "The first actual half descent gives a contracting completed transfer, a summable incoming source measure, and an exact full Green identity. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8953_half_descent_green_identity/_proof

***

Let T be the positive shortcut map, lambda_t(n)=3^o_t(n)/2^t,
v(n)=2^v_3(n+1)/(n+1)^(5/4), and s=1/4. This construction keeps v fixed. It changes the renewal clock,
not the starting price or the orbit. Its purpose is to replace the
expanding complete ordinary-time operator by a contracting completed
transfer with an explicit unpaid head. It does not claim that the head
is already paid.

For each n>=1 define

```text
sigma(n)=inf{t>=1: T^t(n)<=n/2}, allowing infinity,
D(n)=T^sigma(n)(n) when sigma(n)<infinity,
q(n)=lambda_sigma(n)(n)^s when sigma(n)<infinity,
g_h(n)=sum_(0<=t<=h, t<sigma(n))lambda_t(n)^s,
g(n)=sum_(0<=t<sigma(n))lambda_t(n)^s.
```

If sigma is infinite, g contains the full actual future. In particular
g(1)=(1+(3/2)^s)/(1-(3/4)^s); its cycle is not killed. An unknown cycle
or a nonhalving divergent orbit would also remain in g in full. No
assertion that sigma is finite for n>=2 is made or needed below.

## Completed transfer, guards, and contraction

Define the nonnegative operator

```text
(Q a)(y)=sum_(n:sigma(n)<infinity,D(n)=y) a(n)q(n).
```

Every completed reset ends on an even step.
Immediately before it the state is 2y>n/2; at its endpoint y<=n/2.
Consequently

```text
2y<=n<4y,             lambda_sigma(n)(n)<=y/n<=1/2.
```

The coefficient inequality is positive affine carry x=lambda*n+B,
B>=0, on the same actual path. Thus

```text
||Q||_(l1->l1)=2^(-s).
```

The upper bound is a column bound, not a rowwise comparison to v;
equality is attained by every even input atom n>=2. A source in dyadic
band k can enter only band k-1 or k-2. The source 1 has no outgoing
completed reset.

No odd predecessor has been added by averaging: every odd edge to x
uses x=2 mod3 and the positive odd predecessor (2x-1)/3, and every
even edge uses 2x. If Q is conjugated with h(n)=(n+1)^(-alpha), alpha=5/4, its
individual completed-path term is exactly

```text
lambda_sigma(n)(n)^s ((y+1)/(n+1))^alpha a(n).
```

Factoring this along inverse edges gives the original odd factor
(3/2)^(alpha+s) with its guard, and the even factor

```text
2^(-alpha-s) ((2x+2)/(2x+1))^alpha.
```

The positive even correction has not been removed. The l1 contraction
uses completed actual paths and positive carry, not a conjugated mean.

## Exact finite-horizon boundary accounting

For a fixed original m, put n_0=m, d_0=0. If its current half descent
completes, set n_(j+1)=D(n_j) and d_(j+1)=d_j+sigma(n_j). Each
completed reset halves n_j. There are at most floor(log_2 m) completed
resets; the final source has sigma=infinity. This statement does not
assume boundedness of its ordinary future.

For every finite H,

```text
sum_(t=0)^H lambda_t(m)^s
  = sum_(j:d_j<=H) lambda_(d_j)(m)^s g_(H-d_j)(n_j).       (HD)
```

If a reset completes exactly at H, its endpoint appears as time zero
of the new head, and is excluded from the old head. A reset beyond H
is not performed. A never-completing head is truncated only at the
actual remaining horizon. Thus there is no lost outgoing or terminal
boundary in (HD). Multiplication by the unchanged v(m), summing over
any finite original-source set, proves the finite-box identity.

The exact first tests compare the (original m, ordinary time, odd-count)
inventories on its two sides. They do not compare rounded fourth-root
sums and do not forget the original-source labels after a reset.

## The complete incoming source measure is already summable

Set

```text
b = sum_(j>=0) Q^j v.
```

Since v is summable and ||Q||_1=2^(-s),

```text
||b||_1 <= ||v||_1/(1-2^(-s)),       b=v+Qb.
```

This is the unique l1 solution and exists even if some actual half
descents never complete. Its construction only uses completed finite
paths. It does not infer their completion from contraction.

Let V(R)=sum_(m>=R)v(m). A contribution surviving j resets at n>=R
comes from an original m>=2^j R with ordinary multiplier at most 2^(-j).
Consequently

```text
sum_(n>=R)(Q^j v)(n) <= 2^(-sj) V(2^j R).
```

The source divisor expansion gives
2^v_3(k)=1+sum_(1<=j<=v_3(k))2^(j-1), and hence
sum_(m<=M)2^v_3(m+1)<=2M+1. Each interval [M,2M) therefore has
v-mass at most 4M^(-s). Dyadic summation, with ceilings for real R,
gives V(R)<=C0 R^(-s), C0=4/(1-2^(-s)). Therefore

```text
sum_(n>=R)b(n) <= C0 R^(-s)/(1-2^(-2s)).                 (BT)
```

This is a complete infinite source tail, not an extrapolation of the
finite test. The b-budget is paid before any estimate for g.

There is also an explicit original-source band statement. Put
b_k=sum_j Q^j(v 1_[2^k,2^(k+1))). A given original source visits a
dyadic reset band at most once. At an entry to band l<=k, its total
coefficient is at most min(1,2^(l+1-k)). Hence

```text
sum_(n in band l)b_k(n)
  <= min(1,2^(s(l+1-k))) sum_(m in band k)v(m).          (BB)
```

For l>k the mass is zero. (BB) retains each original source's price;
it is not a replacement by new free binary digits at the lower band.

## Whole Green identity and the exact open estimate

Let F_s(m)=sum_(t>=0)lambda_t(m)^s, without killing any cycle tail.
Taking increasing horizons and original-source sets in (HD) gives the
extended nonnegative equality

```text
M=sum_m v(m)F_s(m) = sum_n b(n)g(n).                   (HG)
```

Neither side is assumed finite. The source measure b is finite in l1,
but g can be infinite. There is no subtraction of infinities or
uniform-integrability assumption in (HG).

**OPEN [HEAD]:** establish sum_n b(n)g(n)<infinity. One sufficient
quantitative form is

```text
sum_(2^k<=n<2^(k+1)) b(n)g(n) <= C 2^(-delta k)
for every k>=0, with delta>0.
```

This complete statement includes the low bands and the full unclosed
heads. If it holds, (HG) proves the full fixed-v norm and hence its L7773 late part; [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|L8952 supplies]]
the direct L529 consumer and its polynomial height consequence.

HEAD is equivalent to the original complete norm by (HG), not a
strict weakening. Its new operation is the exact, strictly downward
band transfer with a paid source resolvent (BT), unlike the expanding
ordinary operator or the unpaid size-renewal resolvent. The missing
estimate concerns the correlation of that incoming measure with the
cost before the next half descent, including a nonhalving final head.
There is no such correlation bound proved here.

## Subcritical source moments

For theta>=0 use the norm

```text
||a||_theta=sum_n n^theta |a(n)|.
```

At any completed half descent, D(n)<=n/2 and q(n)<=2^(-s). Therefore

```text
||Q||_(theta->theta) <= 2^(-s-theta),
||b||_theta <= ||v||_theta/(1-2^(-s-theta))             (BM)
```

whenever ||v||_theta is finite. This holds for every 0<=theta<1/4.
Indeed, with alpha=5/4 and p=alpha-theta>1,

```text
||v||_theta
  <= sum_(k>=1) 2^v_3(k) k^(-p)
  <= zeta(p)/(1-2/3^p) < infinity.
```

For the explicit theta=3/20, p=11/10 and zeta(p)<=11, so

```text
||b||_(3/20)
  <= 11/[(1-2/3^(11/10))(1-2^(-2/5))].
```

This bound includes all completed-reset ancestry, not merely a finite
ordinary-time prefix or a truncation of b. The endpoint theta=1/4
cannot hold: b>=v>=(n+1)^(-5/4), and the corresponding moment
dominates a divergent harmonic tail. This is the exact limit of the
unconditional power-moment input, not of HEAD itself.
