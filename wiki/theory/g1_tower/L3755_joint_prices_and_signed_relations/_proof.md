---
name: theory/g1_tower/L3755_joint_prices_and_signed_relations/_proof
desc: Exact cumulative accounting, signed mixed moments, and the full price of concentrating one independent toll phase.
tags: []
sources: []
created: 2026-10-28T21:41:17Z
updated: 2026-10-28T21:41:17Z
---

# theory/g1_tower/L3755_joint_prices_and_signed_relations/_proof

***

## Joint retuning retains the inherited density

Use the L3753 setting. At each complete block cut W_i=1+|Z_i|^2,
K_i=W_(i-1) exp(g_i), and gbar_i=integral g_i=M_i-M_(i-1).
Start with S_0>0 almost everywhere, integrable log, ell=integral log S_0>=0,
and finite E_0=integral S_0 W_0. For arbitrary real constants theta_i,
the exact updates are

```text
S_i=S_(i-1) K_i/W_i exp[-theta_i(g_i-gbar_i)],
S_J W_J=S_0 W_0 exp(sum_i[(1-theta_i)g_i+theta_i gbar_i]).
```

Conditional integration of log W_i proves that every update preserves
ell. Multiplying the displayed identities, rather than replacing the
inherited measure, gives

```text
dnu_0=S_0 W_0/E_0,
Psi_J(theta)=log(E_J/E_0)
 =sum_i theta_i gbar_i+log E_nu0 exp(sum_i(1-theta_i)g_i).
```

Each g_i is bounded for the fixed finite graphs. The Hessian of Psi_J
is the covariance matrix of the vector (g_i) under the tilted measure,
so the price is convex. Jensen gives

```text
D_i=log E_i-ell-M_i >=0,
Psi_J=(M_J-M_0)+D_J-D_0.
```

All theta_i=1 gives exactly M_J-M_0. Any improvement over it is at most
D_0. This is not an H1 upper bound: the mass difference itself remains
uncontrolled. The normalization can be realized by the time-outer factors
of L3753, with no assertion of spatial analyticity in the additive chart.

## Exact signed terms from balanced products

Remove the first head character, which does not change the modulus, and
write the complete next graph G=B+eta P. All its N coefficients are one;
old time indices precede all new ones. Adjoin an independent circle
variable z and put G_free=B+z eta P. Scaling the L3753 factor gives

```text
W_lambda=1+lambda|B|^2,       U_lambda=lambda|P|^2,
Lambda_lambda=(W_lambda+U_lambda
  +sqrt((W_lambda-U_lambda)^2+4U_lambda))/2,
q_lambda=lambda conj(B)P/Lambda_lambda.
```

For finite fibre order m and zeta=eta^m, set
kappa_lambda=(2/m)log|1-(-q_lambda)^m zeta|; use zero for an
independent head. Conditional circle or finite-root integration proves

```text
integral kappa_lambda
 =integral log(1+lambda|G|^2)
  -integral log(1+lambda|G_free|^2).
```

Expand G^k in its time and rational-character monomials. The coefficient
of each monomial is the number of ordered k-tuples giving its time sum
and product label. In G_free^k, the extra z exponent records how many
rows came from the new block. Forgetting this exponent merges
nonnegative counts. Therefore

```text
Delta_k=integral |G|^(2k)-integral |G_free|^(2k) >=0
```

is an integer. At k=1 the distinct time rows give Delta_1=0. A mixed
relation with unequal new-row counts requires their difference to be a
nonzero multiple of m. Thus Delta_k=0 for k<m. At k=m such a difference
would place m new rows against m old rows. Their time sums are strictly
ordered, so equality is impossible and Delta_m=0 too. If the head is
independent no unbalanced relation exists at any degree.

Since |G|,|G_free|<=N, the logarithm series converges uniformly when
0<lambda N^2<1, and yields

```text
integral kappa_lambda
 =sum_(k>=1) (-1)^(k+1)lambda^k Delta_k/k.
```

Also Delta_k<=N^(2k). If d is the first nonzero degree, the absolute
tail after its term is at most
(lambda N^2)^(d+1)/((d+1)(1-lambda N^2)). The leading sign is negative
for d even and positive for d odd. Unsigned relation counts do not fix
the signed price.

## A complete original-source positive example

For the shortcut orbit from 27 let v_t=x_t+1. The new full block at
time65 has v_65=11 and length one. Its fibre order is one, as the exact
integer lattice calculation checks. The graph through cut66 includes
every row from time0 to time65. Direct product enumeration gives
Delta_1=Delta_2=0 and Delta_3=288. One of its four mixed keys is

```text
19+63+64 = 26+55+65 = 146,
264*41*21 = 168*123*11 = 227304.
```

The first triple uses old rows only, the second the new row. Each
coefficient is six, so the cross contribution is 72 at this key.
The exhaustive finite enumeration supplies the total 288. With
lambda=10^(-13), the leading term is 96 lambda^3. For N=66 it strictly
exceeds the rational tail bound above, proving a positive signed mean.
No sign at lambda=1 or all-level H1 example is asserted.

For clarity, the non-orbit polynomials 1+z+z^2 and 1+z+z^3 give
respectively Delta_2=4 and (Delta_2,Delta_3)=(0,6). The same rational
tail bound at lambda=1/10000 certifies their opposite signs. They are
separate analytic controls; the complete source-27 witness supplies the
ordinary-integer scope.

A shrinking scale cannot discard the full graph cost. For 0<lambda<=1,

```text
M_1(G)<=M_lambda(G)+log(1/lambda).
```

The series domain lambda N^2<1 is finite at any fixed positive lambda.
No uniform bound on its full signed continuation is established here.

## Sharp concentration cost for a real-small toll

For every nontrivial positive rational r, Haar orthogonality gives
integral|1-chi(r)|^2=2. In particular this holds for the actual even
toll r=(y+1)/y although r tends to one in the real topology as y grows.

Let tau be an independent circle variable and k=sum_(j>=0)a_j tau^j
be analytic, with a_0=1 and finite E=sum|a_j|^2. Put
Q=integral|1-tau|^2|k|^2. Cauchy-Schwarz for the unilateral shift gives

```text
Q=2E-2 Re sum_(j>=0) a_(j+1) conj(a_j),
|sum_(j>=0) a_(j+1) conj(a_j)|<=sqrt(E(E-1)),
Q/E>=2(1-sqrt(1-1/E)).
```

Equality is attained by k=1/(1-rho tau), 0<=rho<1. This factor has
integrated log modulus zero, E=1/(1-rho^2), and Q/E=2(1-rho).
Forcing Q/E<=delta, 0<delta<=2, therefore costs
E>=1/(delta-delta^2/4). The same proof works with coefficients in the
Hilbert space of old variables carrying their literal normalized energy
measure, provided the constant tau coefficient is one. It makes no claim
for dependent phases or arbitrary nonanalytic redistributions.

For the actual source41 take h_0=(1-w)(1+(w+w^2)/3). Its first even
input is x_1=62. Set

```text
tau=chi(64/63),
eta_1=s^2 chi(32/42),       eta_2=s^8 chi(122/42).
```

The columns for w,tau,eta_1 in the time,3,7 coordinates have determinant
-1, and eta_2 has a private 61-coordinate. These four joint characters
are independent. Consequently both full energies factor exactly:

```text
E_8(h_0/(1-rho tau))=(10/3+22/9)/(1-rho^2),
E_10(h_0/(1-rho tau))=(10/3+22/9+16/9)/(1-rho^2).
```

The summands include ||h_0||^2 and every graph row, including the last
even states of the deep block and its following complete block. At
rho=62/63 the factor is 3969/125 and the energies are 22932/125 and
29988/125. Finite geometric polynomials through degree d have norm
factor sum_(j=0)^d rho^(2j), zero logarithmic normalization, and the
same complete factorization. Exact trials at degrees0,1,2,8,16 verify
both cuts. These are character-Hardy corrections, not additive spatial
polynomials.

## Controls and conclusion

The moment and concentration arguments retain a and the toll sign in
the underlying graph definitions. Positive 3x-1 and 5x+1 cycles keep
their periodic multipliers, and the evidence includes their full products.
No favorable ternary-only signed gain follows from these identities.
Every actual example uses one original integer; the non-orbit examples
and varying finite sources are explicitly separated. The remaining
input is a cumulative signed estimate on the one hypothetical H1 source.
