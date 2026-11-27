---
name: theory/g1_tower/L10574_proportional_gap_real_first_pair/_proof
desc: An explicit real remainder estimate pays the first Taylor pair; a bounded-digit counterfamily prevents a generic radial value inference.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10574_proportional_gap_real_first_pair/_proof

***

## Sources and normalization

Use the direct deformation of
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]],
not the grouped unit parameter. Thus $t^{20}=2$, $a\in\{3,5\}$,
$\eta\in\{-1,1\}$, $r=t^{26}/a$, $\beta=a/2$,
$z_0=t^{295}/a^{11}$ and $z_1=\beta z_0=t^{275}/a^{10}$.
The projection $\pi$ has weights $1,1,2,2,2,2$ at coordinates
$0,3,8,11,15,16$. Write

```text
m=floor(18h/5), D=floor(h/6), -D<=delta<=D+1, h>=6,
S_delta=2hm+h^2+h-delta^2,
P_delta=z0^(h+delta) z1^(h-delta) (ur)^S_delta A_delta,
C_delta^pol=z0^(h+delta) z1^(h-delta) (ur)^S_delta C_delta,
F0=pi sum U_delta P_delta, G0=pi sum U_delta C_delta^pol,
F=2a^Emax F0, G=2a^Emax G0.
```

The inputs $U_\delta\in\mathbb Z[t][u]$ have degree at most $d$,
total power-basis coefficient one-norm $H$, and satisfy the five formal
descent equations. The entire common multiplier $2a^{E_{\max}}$ is
retained. [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|L10562 identifies it with the complete original-source price]], and
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 proves its integrality, coefficientwise precision and first-order height bound]].
No source is divided by its individual content.

Let $j=\operatorname{ord}_1 F$ when $F\ne0$, and let $f_j,g_j$ be
the coefficients of $(u-1)^j$ in $F,G$. Let $\rho_\infty$ be the
coefficientwise real evaluation of $\rho(u)=\pi X(u)$ at $1$.
It is not an identification of the dyadic bank with a real number.

## Real remainder theorem

Put

```text
k0=m+h+1, s=1+1/h, qbar=s*2^(13/10)/a, z=2^(55/4)/a^10,
kappa=binom(k0,2)-h(h+1)-(D+1)^2.
```

Then

```text
|f_j rho_infty-g_j| <=
  2a^Emax * 4H s^d h^j/a^10 * (1+beta^10)
  * (1+beta*qbar)^(2h) * qbar^kappa z^k0
  / (1-z*qbar^(k0-2h)).                              (RT)
```

Give the field the weighted coefficient norm
$\|\sum c_et^e\|=\sum |c_e|2^{e/20}$. It is submultiplicative:
reduction by $t^{20}=2$ preserves each monomial weight. The projection
has norm at most $2$, and an integral power-basis input has norm at
most twice its coordinate one-norm. On $|u-1|=1/h$, these two costs
give $4Hs^d$; no multiplicativity of $\pi$ is assumed.

The normalized remainder for one theta term, supplied by L10563, is

```text
sum_(k>=k0) (ur)^[binom(k,2)-2hk+S_delta]
  z0^(h+delta) z1^(h-delta) z_s^(k-2h)
  product_(j,K in window j) [1-(z_s/z_j)(ur)^(k-K)].    (1)
```

Every $k-K\ge1$, so each factor is bounded by $1+\beta\bar q$.
All three exponents in the $z$ product are nonnegative, and its norm
is at most $z^k$. The first $q$ exponent is at least $\kappa$;
successive leading terms have ratio at most $z\bar q^{k_0-2h}$.
Sum that geometric majorant, pay $(1+\beta^{10})/a^{10}$ for the
combined two theta terms, and pay the original multiplier.
Cauchy's coefficient estimate supplies the remaining $h^j$.

These estimates are convergent: $2^{13/10}/a<5/6$, $s\le7/6$,
so $\bar q<35/36$, and $z<1/3$. The same bounds prove absolute
convergence of the formal scalar identity on
$|u|<a/2^{13/10}$, which contains $1$. Its coefficient at order $j$
is exactly $f_j\rho_\infty-g_j$, since all lower $F$ coefficients
vanish. This proves (RT).

Since $\kappa=(8597/900)h^2+O(h)$, for $d,j,\log_2H=O(h)$,

```text
log2 |f_j rho_infty-g_j|
 <= Emax log2(a)+log2 H-tau_a h^2+O(h log h),
tau_a=(8597/900)(log2(a)-13/10).                       (2)
```

At $a=3$, $\tau_a=2.7220251318\ldots$. The bound also applies with
$j=0$ and $d,\log_2H=o(h^2)$, with error $o(h^2)$ in (2).

## A sufficient degree and rank condition

L10572 gives $D_hF_0(av)\in\mathbb Z[v]$, where
$D_h=2^{10}a^{B_h}$ and $B_h=11(m+D+1)+10$. If
$\deg F_0\le\ell$, every Taylor coefficient at $1$ has denominator
dividing $D_ha^\ell$. Its first nonzero coefficient therefore has
absolute value at least $2^{-10}a^{-B_h-\ell}$.
For cheap inputs with $d,\log_2H=O(h)$, the paid order theorem gives
$j=O(h)$. Consequently

```text
log2 (|f_j rho_infty-g_j|/|f_j|)
 <= ell log2(3)-tau_3 h^2+O(h log h).                  (3)
```

Thus a nonzero output of degree at most $\sigma h^2$, with
$\sigma<\tau_3/\log_2(3)=1.7174066456\ldots$, supplies a ratio
tending to zero. In particular $\sigma=17/10$ is permitted. The
inequality follows exactly from $3^{12}>2^{19}$, so rounded constants
are not a premise.

Here is a sufficient coefficient-selection lemma. Let an integer matrix
$A$ in $n$ variables have rank $r$ and entries bounded by $B$. Let
$s=\operatorname{rank}[A;J]>r$ and $\Delta=s-r$. There is an integer
$v$ with $Av=0$, $Jv\ne0$, $\|v\|_\infty\le T$ whenever

```text
T^Delta > (3nB)^r 3^(n-s).                            (4)
```

Indeed an $A$-fiber in $\{0,\ldots,T\}^n$ has at least
$(T+1)^n/(2nBT+1)^r$ points after choosing $r$ independent rows.
Subtract one point to get distinct kernel vectors in $[-T,T]^n$.
The subspace $\ker[A;J]$ has dimension $n-s$ and an injective
projection onto that many coordinates, so contains at most
$(2T+1)^{n-s}$ such vectors. Condition (4) makes the former count
larger. No bound on the entries of $J$ is needed.

Apply this to the five descent equations and the coefficients of $F_0$
above degree $\ell$, with $J$ selecting its remaining coefficients.
The row scaling in L10563 also applies to the scalar rows. For
$d=ch$, fixed $c$, it gives $n,r=O(h^2)$ and $\log_2B=O(h)$.
A rational rank gain $\Delta\ge\epsilon h^2$ would therefore give
$\log_2H=O(h)$ and a nonzero output. Such a uniform rank gain is
**not proved**. The necessary conditions in
[[theory/g1_tower/L10575_proportional_gap_two_theta_constraints/_index|L10575]]
exclude some specified finite instances.

## Why the radial multiplicity lemma is not a value bound

Put $p=2^{13}$, $q=3^{10}$. For every $N\ge1$ there are integers
$b_0,\ldots,b_N$, with $b_0\ne0$ and $|b_i|\le q/2$, such that

```text
sum_(i=0..N) b_i p^i q^(N-i)=1.                       (5)
```

Start with $c_N=1$. Downward for $i=N,\ldots,1$, choose the centered
residue $b_i\equiv c_i(p^i)^{-1}\pmod q$ and set
$c_{i-1}=(c_i-b_ip^i)/q$. Set $b_0=c_0$. Telescoping proves (5).
The downward bound $|c_i|\le qp^{i+1}/(2(q-p))$ gives
$|b_0|<q/2$, since $p<q/2$; all other digits are centered.
Reduction modulo $p$ in (5) proves $b_0\ne0$.

For $R=2^{-13/10}$, the polynomial
$B_N(v)=\sum b_i2^{13i}v^{10i}$ satisfies

```text
v2([v^n]B_N)>=13n/10 whenever the coefficient is nonzero,
sum |[v^n]B_N|R^n <= (N+1)q/2,
B_N(1/3)=3^(-10N),  ord_(1/3) B_N=0.                 (6)
```

The smallest example is $B_1(v)=-615+4433\cdot2^{13}v^{10}$.
Thus a small radial norm and the same dyadic staircase allow a value
exponentially small in degree. A root count does not bound other roots'
distances from $1/3$. This refutes a generic inference, not a
source-specific value bound: no cheap source realization or accompanying
bank numerator is asserted for $B_N$.

## Integer consumer, controls and finite scope

For $\eta=1$, [[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682 gives]]
$-1/2<\rho_\infty<0$. A relative error less than $1$ makes the
same integer polynomial $f_jM-g_j$ nonzero for every positive integer
$M$. For $\eta=-1$ use the error tending to zero and
$0<\rho_\infty<1/2$. L10572 then compares its original dyadic
precision $K_h$ with complete ordinary height. At $a=3$ their leading
difference is
$[111761/9000-(4673/600)\log_2(3)]h^2>0$.
The contradiction requires one fixed integer $M$ equal to the dyadic
bank at all prefixes. Real evaluation, a changing finite realizer, and
a pair merely known to be nonzero do not supply that hypothesis.

At $a=5$ the price surplus is negative. The charts for the controls
are $x=(2^dM-\eta)/(a-2)$, so $5x+1$ requires
$2^dM\equiv\eta\pmod3$. The cyclic resets $8=9-1$ and $32=25+7$
have bounded depths, outside this increasing-depth tape.

The retained finite evidence reconstructs three direct $h=6$ inputs,
checks (RT) by rational upper bounds $r<821/1000$, $z<234/1000$,
and checks their opposite scalar signs and rational Rouché inequalities.
It also reconstructs (5) for $N=1,2,6,21,88,200$. These tests neither
prove the missing uniform selection bound nor improve the author tier.
