---
name: theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs
desc: |
  Truncate the signed change of reciprocal mass before
  transport. A ternary digit controls the first norm error
  at large cutoffs, including the transition as the exponent
  approaches one. The component sums have a rapid error bound.
  No component density is shown to vanish.
tags: []
sources: []
id: L15104
statement: |
  On positive odds let Sx be the odd part of 3x+1, h(x)=1/x,
  L_z f(y)=sum_(Sx=y) (3x/(3x+1))^z f(x), Re(z)>=0,
  D_z=L_z h-h, d_n=L_z^n D_z, B_n(X)=L_z^n([x<=X]D_z).
  Write P_R for restriction to y<=R, extended by zero.
  Take independent gaps with Pr(g=k)=2^(-k), k>=1, and
  H_i their partial sums. Put Pi_j(y)=3^j times the probability
  that sum_(i=1..j) 3^(i-1)2^(-H_i) equals y modulo 3^j,
  using modular inverses, Pi_0=1. Let a_n be the mean over
  3^(n+1) residues of abs(Pi_(n+1)-Pi_n), L=max(0,ln(X/3^n)).
  For n>=1, X>=2, U=1+log_2(min(X,2^n)/(1+abs(z)))>=1,
  uniformly for 0<=q<=1 and every A>0, the sum over odd y
  of abs(B_n(X)-P_(3^n)d_n)^(1+q) is
  (a_n/2) integral_0^L exp(-qs) ds + O_A(U^(-A)).
  Also ||B_n(X)-P_max(X,3^n)d_n||_1=O_A(U^(-A)).
  At z=0 the sums of D_0 through X by component differ in
  first norm from (ln(4/3)/2) times the component densities
  among all positive starts by O_A((1+ln X)^(-A)).
  Components consist of paths meeting at arbitrary dates.
  The sum of B_n(X) over y>1 at z=0 tends to ln(4/3)/2
  times the density missing one as n and X tend to infinity
  at any relative rates. [map: positive odd returns S]
status: proved
tier: 0
depends_on: [L13897, L15020]
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T02:32:53Z
---

# theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_proof|_proof]]: Cancel the leading residue sign on each block of odd starts.
Above the output cutoff replace the phase by the real path
discount and sum the periodic remainder on odd sites.

***

**An arbitrarily slow increase in the cutoff on signed starts
suffices in first norm. A sufficiently fast increase can produce
an arbitrarily large error.**

## Statement

On positive odd integers write $Sx$ for the odd part of $3x+1$,
$h(x)=1/x$ and
$$
 L_z f(y)=\sum_{Sx=y}\left(\frac{3x}{3x+1}\right)^zf(x),
 \qquad D_z=L_z h-h,\quad d_n=L_z^nD_z.
$$
Here $z=s+it$ with $s\ge0$ and $s,t$ real. Powers use
natural logarithms. Include all
visits and site one. Write $P_R f(x)={\bf1}_{x\le R}f(x)$ and
$B_n(X)=L_z^n P_X D_z$. Norms use counting measure on the odd sites.

Take independent gaps with $\Pr(g=k)=2^{-k}$ for $k\ge1$ and
partial sums $H_i$. With modular inverses for powers of two, put
$$
 \Pi_j(y)=3^j\Pr\left(\sum_{i=1}^j3^{i-1}2^{-H_i}
                         \equiv y\pmod{3^j}\right),\quad \Pi_0=1,
 \qquad a_n=3^{-n-1}\sum_{y\bmod 3^{n+1}}
                    |\Pi_{n+1}(y)-\Pi_n(y)|.
$$
For integers $n\ge1$ and real $X\ge2$ set
$$
 Y=\max(X,3^n),\qquad L=\ln(Y/3^n),\qquad
 U=1+\log_2\frac{\min(X,2^n)}{1+|z|}.
$$
Whenever $U\ge1$, for every $A>0$ and uniformly for $0\le q\le1$,
$$
 \begin{aligned}
 \|B_n(X)-P_Y d_n\|_1&\ll_A U^{-A},\\
 \|B_n(X)-P_{3^n} d_n\|_{1+q}^{1+q}
    &=\frac{a_n}2\int_0^L e^{-qs}\,ds+O_A(U^{-A}).
 \end{aligned}                                                   \tag{1}
$$

At $z=0$ group starts by component $C$, meaning their paths meet
at possibly unequal dates. Write $d_C$ for the natural density
among all positive integers, placing each integer in the component
of its odd part. Let $\rho$ be the density reaching one and
$\kappa=\ln(4/3)/2$. Then
$$
 \sum_C\left|\sum_{\substack{u\le X\\u\in C,\ u\ {\rm odd}}}D_0(u)
                    -\kappa d_C\right|\ll_A (1+\ln X)^{-A},
 \qquad
 \sum_{y>1}B_n(X)(y)\longrightarrow\kappa(1-\rho).              \tag{2}
$$
The limit holds whenever $n,X\to\infty$ at any relative rates.

## What it says

As $U\to\infty$ the first norm error against $P_{3^n}d_n$
tends to zero exactly when $a_n\ln X\to0$. In fact $a_n>0$
and $a_n\ll_A n^{-A}$ for every $A$. At a fixed positive
$q$ the integral in (1) is bounded by $1/q$. At $q=0$ it is
$L$. Formula (2) keeps the signs and needs no upper bound on $X$.

## What it does not give

The estimate compares two finite arrays. It gives no cancellation
of the surviving component masses and no bound forcing $\rho=1$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
gives limiting norms above one for the unrestricted difference.
Its proof identifies the periodic term at large sites.
[[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|L15021]]
cuts both original reciprocal sums before taking their difference.
Here the signed source is formed first. The extra term in (1)
measures what happens when this cutoff grows beyond the output
range and the norm exponent approaches one.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research pages and library cards were searched for reciprocal mass,
signed cutoff, ternary density, $Lh-h$ and the consecutive difference
$M_{n+1}-M_n$. The comparison also includes the source and window
formulas in the paper's inverse mass section. No external literature
search was made.

## Standing

Proved, tier 0. Plasma AI derives the comparison and its transition
by summing over binary intervals and then over ternary periods.
A separate Astra reader contributed the transition in the norm
exponent. Another reader checked the extension to complex powers.
These checks do not change the standing of the inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
controls residues of the starting index on an odd progression.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
supplies the component totals for a single increment in (2).

## How to verify

Check the reconstruction of the odd return from a shortcut endpoint
and count. Sum the errors over the intervals crossing each cutoff.
The periodic term has one representative of every residue among
$3^{n+1}$ consecutive odd sites. Passing to all sites would change
the factor $1/2$.

## Roadmap

A vanishing bound for the signed sum outside one in (2) would
force density one for the basin of one. The cutoff comparison
does not supply such a bound.
