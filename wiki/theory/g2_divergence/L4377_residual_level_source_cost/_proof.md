---
name: theory/g2_divergence/L4377_residual_level_source_cost/_proof
title: "Proof: Residual-level delay and local source cost"
desc: "Finite-prefix error identities, integer source spacing, full content and an expanding formal word establish the stated restricted barriers."
tags: []
sources: []
created: 2026-10-27T02:37:52Z
updated: 2026-10-27T02:37:52Z
---

# Proof: Residual-level delay and local source cost

***

Retain 2^t z_t=3^O(t)z_0+E_t, alpha_t=3^O(t)/2^t and
c_t=E_t/3^O(t). In this coordinate an odd original step sends z to
3z/2; an even original step sends z to (z+1)/2. Deposits are
nonnegative. No infinite sum is needed for the first two sections.

## Finite local source cost

Let xi_n=z_0+c_n and f_(i,n)=alpha_(t_i)(c_n-c_(t_i)). Exactly,

```text
xi_n alpha_(t_i)=z_(t_i)+f_(i,n).
```

For a common residual level a, put r_i=z_(t_i) mod 3^a and
u_i=(z_(t_i)-r_i)/3^a. The relation sum gamma_i u_i=0 gives

```text
xi_n S=sum gamma_i(f_(i,n)+r_i)/3^a.
```

Also, with B=n-b,

```text
S=alpha_b K/(3^a 2^B),
K=sum gamma_i 3^(O(t_i)-O(b)) 2^(n-t_i) in Z.
```

Nonzero S implies |K|>=1. Since f_(i,n) and r_i are nonnegative,
the absolute value of the right side is at most HM/3^a. Thus M>0
and H>=xi_n alpha_b/(2^B M).

An even step at time j contributes
2^(j-t_i)/3^(O(j)-O(t_i)) to f_(i,n). Consequently

```text
0<=f_(i,n)<=sum_(j=0)^(B-1)2^j=2^B-1,
0<=r_i<=3^a-1,   xi_n alpha_b=z_b+f_(b,n)>=z_b.
```

These give the stated coarse bound. With initial levels a_i in [0,A],
clear the source denominator by 3^A instead. Now
|xi_n S|<=H(2^B+3^A-2), while
|S|>=alpha_b/(3^A 2^B). This proves the weaker variable-level bound.
For bounded a,H on a divergent orbit, a source-nonzero bank must have
B>=(1/2)log_2 z_b-O_(a,H)(1). A growing B can make this bound vacuous.

## Full source divisibility and height

For each column choose a fixed refinement h_i of its canonical level
through the window. At the initial time its residual level is a_i<=A.
Write e_i(s)=O'_(t_i+s)-O'_(t_i), Omega=max_i e_i(m), and align by
lambda_i=3^(Omega-e_i(m)). Then its source exponent at shift m is

```text
O(t_i+m)-[ell_(t_i+m)-h_i]+Omega-e_i(m)
    =O(t_i)-a_i+Omega >= O(b)-A+Omega=d.
```

At T=n+m the complete integral source is therefore divisible by 3^d
when d>=0. Let its complete pair be (A_m,B_m), with
A_m z_0+B_m=2^T J nonzero, and gcd(A_m,B_m)=2^e h, h odd.
Integrality of z_0 implies h divides the odd part of J. The exact
primitive ratio is

```text
2^sigma=2^(T+v_2(J))h/(|A_m|+|B_m|).
```

If A_m is nonzero, its absolute value is at least 3^d, giving
2^sigma<=2^T |J|/3^d. Every common factor has already been included;
there is no additional odd-content bonus.

For unit J on a clean common clock profile, Omega>m rho-1. Hence

```text
sigma < B-log_2(alpha_b)+(A+1)log_2 3.
```

With finite deposits, alpha_b=z_b/(z_0+c_b). Reaching a fixed
neighborhood of log_2 z_0 with bounded residuals therefore requires
B>=log_2 z_b-O_(A,z_0,c_infinity)(1). Larger spans and values J are
outside this obstruction.

## Growing refinement retains a tail and a delay

Now assume finite deposits and divergence. Set
f_t=alpha_t(c_infinity-c_t), so z_t+f_t=xi alpha_t. At residual
level a, the actual quotient and the floor of its real shadow agree
exactly when

```text
(z_t mod 3^a)+f_t < 3^a.
```

Identifying the real shadow with the ideal rotation also requires a
clean clock. At an even original step the first deposit contributes one
to f_t. There are further even steps: an eventually all-odd positive
integer orbit would require its positive z coordinate to be divisible
by arbitrarily large powers of two. Thus f_t>1 at an even step, and
residual level zero is never clean there. A fixed-h shadow theorem
cannot be used with h growing to ell_t without this condition.

For two clean starts t and u=t+q at a common refinement h, let
x_v=C3^O'_v/2^v in [1,3). The ideal clock is nondecreasing, so
e=O'_u-O'_t>=0. Unique factorization gives

```text
|x_u-x_t|=x_t |3^e-2^q|/2^q >= 2^(-q).
```

If floor(3^h R x_t)=floor(3^h R x_u), their real arguments differ
by less than one. Therefore 2^q>3^h R, giving the delay bound.
If both residual levels are in [0,A], then |ell_u-ell_t|<=A.
The clean clock gives |e-q rho|<1. Since
O(u)-O(t)=(ell_u-ell_t)+e, the near-critical odd-count condition
follows. Neither positive pd density nor the fixed-h shadow theorem
supplies these increasingly long near-critical intervals.

## A formal countermodel to the phase-only inference

Consider the formal parity word 110 repeated forever, starting from a
positive rational z_0. The word is formal: its branch choices are not
asserted to be those of the rational states. Its affine recurrence gives

```text
z_(3n)=(9/8)^n(z_0+4)-4,
c_infinity=4,
f_(3n),f_(3n+1),f_(3n+2)=4,6,9.
```

The formal depths, defined as lengths of the forthcoming runs of ones,
are 2,1,0. Exactly the first two slots have score 3d_t-2t at least
every later score. They are the formal pd times, of density 2/3.
Each time class modulo three follows an irrational phase rotation;
the limiting pd phase submeasure is (2/3)dx/(x ln 3). The canonical
levels grow as (2/3-rho)t+O(1), with positive slope.

For a fixed residual cap A and common h, eligible times satisfy
ell_t in [h,h+A], and their time diameter is bounded independently
of h. The actual-clock phases still satisfy the integer-power spacing
bound; the canonical modified clock has increments zero or one.
At residual levels at least zero, the tail corrections have magnitude
at most nine. Equal quotients at two eligible times consequently imply
3^h R |x_u-x_t|<10 and hence 2^q>3^h R/10. This contradicts the
bounded time diameter as h tends to infinity. All sufficiently large
h therefore give singleton quotient occupancy in this fixed band.

There is no infinite positive integer realization. Such a realization
would require 8^n to divide z_0+4 for every n, impossible for positive
integer z_0. Distinct finite realizers do exist: x_0=8^N-5 realizes
N copies of 110, reaches z_(3N)=9^N-4, and has next actual bit zero.
The failure at the next bit keeps these refreshed seeds separate from
the fixed-seed premise.

## The per-column repair and its missing row

Choosing h_i=ell_(t_i)-a separately can make all initial residual
levels equal. Holding each h_i fixed preserves the canonical clock
increments. If all residual levels remain nonnegative, the exact
residue recurrence gives

```text
2u^-_(i,s+1)-3^e_(i,s)u^-_(i,s) in [-2,3].
```

Indeed a_(i,s+1)=a_(i,s)+epsilon_(i,s)-e_(i,s), with epsilon,e
in {0,1}. Substitute z=3^a u+r and 0<=r<3^a in the affine
step. The four choices give the displayed integer bound.

This does not preserve the common-period cancellation used in L4376.
In a clock sector put y_i=k_i+v_i. Then

```text
sum gamma_i floor(n_s y_i)
    =n_s K+sum gamma_i floor(n_s v_i),   K=sum gamma_i k_i.
```

Coefficient sum zero does not imply K=0 when periods differ. With
n=(4,6,3), v=(1/3+1/100,1/3-1/100,1/6+1/100,1/6-1/100), and
gamma=(1,-1,-1,1), equal zero periods give target (0,0,1).
Changing only the first period to one gives (4,6,4). A repair must
cancel or pay for this exact extra row.

The eighteen finite banks retained with the research account verify
the local bounds and full image lattices. Wide Collatz and quinary
banks have nearly critical unit images; this is consistent with the
ordinary prefix lattice and supplies no exclusion argument. Signed
cycles and the full-digit source-zero control retain their separate
nonvanishing obstructions. The fixed positive seed, not a density or
formal tape, is essential in the integral source and height sections.
