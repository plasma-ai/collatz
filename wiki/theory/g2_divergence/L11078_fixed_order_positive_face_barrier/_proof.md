---
name: theory/g2_divergence/L11078_fixed_order_positive_face_barrier/_proof
title: "One binary word defeats every fixed difference bank \u2014 argument"
desc: "The complete author argument and its exact limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# One binary word defeats every fixed difference bank — argument

***

Author derivation. This is a barrier to a universal word supplier, not an
exclusion or construction of an infinite ordinary integer source.

## Statement and exact scope

Let

```text
e_n = floor(sqrt(n+2)) - floor(sqrt(n+1)), n >= 0.
```

For every finite D >= 1 and every finite lambda > 0, there is K0 such that,
for every integer K >= K0, there is a rational vector s=(s_0,...,s_(K-1))
with

```text
sum_(k=0)^(K-1) s_k Delta^d e_(m+k) > 0
```

simultaneously for 1 <= d <= D and 0 <= m <= floor(lambda*K).
Here Delta is the forward difference. Consequently there is no nonzero
nonnegative kernel vector in the combined contact matrix with those
columns. The same word defeats every fixed finite D and lambda, though
its separating vector and threshold depend on them.

The result includes the mixed {1,2} supplier U_mix* and the fixed {1,2,3}
repair. In particular their selected-scale versions over ALL infinite
binary words are false, not just their every-window versions. This does
not decide the corresponding assertion restricted to one hypothetical
ordinary sparse source. Each finite prefix has positive CRT realizers,
but they are different sources and do not supply an infinite one.

A fixed factor (1-X)^d P_1 with nonzero nonnegative P_1 is a nonnegative
sum of shifted d-th difference columns. Increasing lambda by a fixed
amount absorbs its finitely many shifts. Thus the same obstruction covers
every finite family of such factors, with both parities permitted.

The same proof works for floor(rho*n+sqrt(n+1)) differences whenever their
increments remain in [0,1], for example rho=1/2. The constant density
contribution disappears after any positive order difference. The
obstruction is therefore not merely long zero runs or zero density.

## 1. A signed smoothing kernel with prescribed derivative signs

Put alpha=1/2 and beta=alpha+1. Fix 0<c<l<u<1 (u=1 is also permitted
with the vanishing endpoint convention below). Choose a nonzero bump
psi >= 0 supported in [l,u], with enough derivatives vanishing at both
endpoints. For an integer m to be chosen, define

```text
S(t) = - sum_(j=0)^m binom(m,j)*(-c)^j/(alpha)_(j+1) * psi^(j)(t),
F(z) = integral S(t)*(z+t)^(-alpha) dt.
```

The rising factorial is (alpha)_j. Repeated integration by parts gives

```text
F(z) = - sum_(j=0)^m binom(m,j)*(-c)^j/(alpha+j)
                   * integral psi(t)*(z+t)^(-alpha-j) dt,
F'(z) = integral psi(t)*(z+t)^(-beta)*(1-c/(z+t))^m dt.
```

For q >= 0 write

```text
d^q/du^q [u^(-beta)*(1-c/u)^m]
  = u^(-beta-q)*(1-c/u)^(m-q)*P_(q,m)(c/u).
```

Direct differentiation yields

```text
P_(0,m)=1,
P_(q+1,m)(v) = (-(beta+q)+(beta+m)*v)*P_(q,m)(v)
               - v*(1-v)*P'_(q,m)(v).
```

For fixed q, induction in this recurrence shows

```text
P_(q,m)(v) = m^q v^q + O(m^(q-1))
```

uniformly on any fixed compact v-interval. The constant is independent
of m because P is a polynomial in m. For 0 <= z <= lambda and
l <= t <= u, v=c/(z+t) belongs to [c/(lambda+u),c/l], a compact
subinterval of (0,1). Therefore one sufficiently large integer m makes
P_(q,m)>0 simultaneously for q=0,...,D-1 throughout that interval.
It follows that

```text
min_(0<=z<=lambda) F^(d)(z) = mu_d > 0, 1 <= d <= D.
```

For D=2 no asymptotic argument is needed: F' is positive and F'' is
positive if (beta+m)c > beta*(lambda+u).

For rational c,l,u choose explicitly

```text
psi(t) = ((t-l)*(u-t))^N on [l,u], zero otherwise,
N = m+D+3.
```

Then S is a rational polynomial on its support, is C^(D+2) after
extension by zero, and all s_k=S(k/K) are rational. This suffices for
every integration by parts and finite-difference estimate below.

## 2. The floor error is smaller than the smooth signal

Let Phi(x)=sqrt(x+1), eta_n=floor(Phi(n))-Phi(n), so |eta_n|<=1 and
e_n=Delta Phi(n)+Delta eta_n. Put s_k=S(k/K), zero outside 0<=k<K.
Since the support of S stays away from zero, every derivative of Phi
used below is evaluated at a positive argument comparable with K.

For the smooth part, the integral formula for forward differences gives

```text
sum_k S(k/K)*Delta^(d+1)Phi(m+k)
  = kappa*K^(1-alpha-d) * (F^(d)(m/K)+O(1/K)), kappa=1/2,
```

uniformly for m in [0,lambda*K] and d=1,...,D. Indeed
Phi^(d+1)(x)=kappa*(-1)^d*(alpha)_d*(x+1)^(-alpha-d);
its unit-step integral is a Riemann sum for F^(d), and its d+1
integration shifts and the +1 in x+1 are bounded independently of K.
Only finitely many d occur, so every error constant is uniform.

For the floor part, shift all d+1 differences onto S by summation by
parts on Z (S has compact support). This gives

```text
|sum_k S(k/K)*Delta^(d+1)eta_(m+k)|
  <= sum_k |Delta^(d+1) S(k/K)|
  <= 2*||S^(d+1)||_infinity*K^(-d)
```

for K >= 2(D+2). Thus the combined column value is at least

```text
kappa*mu_d*K^(1-alpha-d)
  - kappa*C_d*K^(-alpha-d) - E_d*K^(-d),
```

where E_d=2*||S^(d+1)||_infinity. With alpha=1/2 the signal wins by
the factor sqrt(K). Taking K above the finitely many thresholds makes
every column pairing strictly positive. Clearing the common denominator
of the rational s_k gives an integer separator with the same signs.

If C>=0 were a nonzero contact kernel vector, its pairing with this
separator would be both zero and strictly positive. This proves the
statement without a rank, normal-index, independence or source assumption.

## 3. Exact first tests of the construction

signed_smoothing.py reconstructs all P polynomials with rational
arithmetic, converts them to the Bernstein basis on [c/(lambda+1),c/l],
and checks that every Bernstein coefficient is strictly positive.
It uses c=1/2, l=3/4, u=1, and the polynomial bump above. It bounds
derivatives of S by the l1 norm of their rational polynomial coefficients.

If A_j bounds ||S^(j)||_infinity, an explicit Riemann/shift error bound is

```text
C_d=(alpha)_d [A_1*l^(-d-1)
                +(d+3)*(alpha+d)*A_0*l^(-d-2)].
```

The exact bump integral is

```text
I=(u-l)^(2N+1)*(N!)^2/(2N+1)!.
```

If p_d is the verified lower bound for P_(d-1,m), a rational lower
bound for mu_d is

```text
I*(lambda+u)^(-d-1)*(1-c/l)^(m-d+1)*p_d.
```

The script chooses a power of two strictly above

```text
max_d { (4 E_d/(kappa mu_d))^2, 4 C_d/mu_d, 2(D+2) }.
```

All inequalities are exact. Resulting sufficient thresholds are:

| lambda | D | m | N | sufficient K0 |
| --- | --- | --- | --- | --- |
| 2 | 2 | 8 | 13 | 2^308 |
| 3 | 2 | 11 | 16 | 2^379 |
| 3 | 3 | 30 | 36 | 2^833 |
| 3 | 4 | 52 | 59 | 2^1353 |
| 8 | 3 | 71 | 77 | 2^1759 |

These are conservative analytic thresholds, not enumerated word lengths.
No finite binary prefix of these lengths was stored or searched. They
explain why feasibility at K<=120 gives no evidence against this barrier.

A polynomial expansion in K/x is not uniform as x/K approaches zero.
It cannot rule out the sign-changing smoothing kernels constructed here.
Boundedness of the digit density does not force compatibility between
separately chosen separating kernels at different K.

## 4. What the barrier leaves open

It does not exclude any ordinary source, prove L528, prove a universal
failure for orders growing at a specified rate, or bound a nonzero
source-class representative. A finite positive-support cone can still be
useful on source-selected words or with a growing order budget.

One can even diagonalize the thresholds: after replacing K_D by their
running maxima, D(K)=max{D:K_D<=K} tends to infinity, yet the same word
has no face using orders <=D(K). Hence the mere assertion D(K)->infinity
does not repair the universal supplier. This does not refute
D(K)=ceil(log2(K+1)) or any specified faster growth rule.

The credible changed construction is to let orders grow while paying their
source positivity threshold and 2^(d-1) tail charge. Its exact first tests
are in growing_faces.py; its quantitative supplier remains open.

**Verification record.** Complete author argument, not independently reviewed. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|finite executable checks]] reconstruct the stated fixtures and full contents. They do not certify the source-selection estimate.
