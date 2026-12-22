---
name: theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time
desc: |
  At every fixed target prime to three a periodic factor
  modulates the Gaussian first-visit probabilities. Along
  central dates the conditional law of the scaled start converges
  exactly when the phase converges. Each limit is singular continuous.
  Growing consecutive central intervals give the uniform law.
tags: []
sources: []
id: L14158
statement: |
  On positive integers let T(2n)=n and T(2n+1)=3n+2. Fix a
  positive integer y prime to three. Put t_y(x)=min{t>=0: T^t x=y},
  with infinity on a miss, and P(y)={x:t_y(x)<infinity}.
  On P(y) let t=t_y(x), j count odd T^i x for 0<=i<t and
  D_x=x 3^j/(2^t y). As real X tends to infinity, the sum of
  unit atoms at D_x for x in P(y) through X, divided by X,
  converges weakly to an atomless singular finite measure mu_y
  of mass d(y)=lim #(P(y) intersect [1,X])/X>0. The closure of all D_x
  is a compact Lebesgue null subset of (0,1] containing the
  support of mu_y. For odd y the support equals the closure
  of the D_x for visitors x prime to six. The measure has exact
  dimension one, meaning ln(mu_y([u-r,u+r]))/ln r tends to one
  as r decreases to zero for mu_y-almost every u.
  Put theta=log_2 3, gamma=1-theta/2, sigma=theta/(2 gamma),
  v=log_2(X/y), b_v=sigma sqrt(v/gamma). For P>0 write
  [z]_P=z-P floor(z/P) and define Omega_(y,P)(z) as
  (P ln 2)/((2^P-1)d(y)) times the integral of
  2^([z+log_2 u]_P) against mu_y(du). Omega_y=Omega_(y,theta)
  is positive, continuous and nonconstant with mean one,
  least positive period theta and total variation 2 ln 3 per period.
  For real X>y take x uniform on the integers in [1,X]. With
  phi the standard normal density, for every integer H>=0,
  Pr(t_y(x)=H)=d(y) phi((H-v/gamma)/b_v) Omega_y(H-v)/b_v
  +r_X(H), where sqrt(v) sup_H abs(r_X(H))+sum_H abs(r_X(H))
  tends to zero over all integers H>=0.
  Fix M>0 and call H central when abs(H-v/gamma)<=M b_v.
  All central dates occur for all sufficiently large X.
  Along any sequence of central dates with X tending to infinity
  the conditional law of x/X given t_y(x)=H converges weakly
  iff H-v converges modulo theta. For limiting phase s the
  conditional distribution functions converge on [0,1] to
  F_s(0)=0, F_s(a)=a Omega_y(s-log_2 a)/Omega_y(s) for 0<a<=1.
  This law is singular continuous of exact dimension one and
  F_s(a/3)=F_s(a)/3. Given t_y(x) in any interval of consecutive
  central dates of length tending to infinity, x/X converges
  in distribution to the uniform law on [0,1]. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13826, L14132]
created: 2026-12-22T05:55:01Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|_proof]]: Split at a tilted minimum to obtain the correction measure.
Sum reciprocal rows with a moving cutoff on each date.
Gap endpoints give the least period, and comparing two
cutoffs gives the conditional laws.

***

**At a single central date the limiting phase determines the
law of the starting point, and the law determines the phase.**

## Statement

Take $T(2n)=n$, $T(2n+1)=3n+2$ on the positive integers.
Fix a positive integer $y$ prime to three, possibly even or
on a cycle. Put
$$
 t_y(x)=\min\{t\ge0:T^tx=y\},\qquad
 P(y)=\{x\ge1:t_y(x)<\infty\},
$$
with $\min\varnothing=\infty$. For $x\in P(y)$ take
$t=t_y(x)$ and $j=J_t(x)$, the number of odd $T^ix$ for
$0\le i<t$. The correction is
$$
 D_x^{(y)}=\frac{x3^j}{2^t y}
 =\prod_{\substack{0\le i<t\\ T^ix\ {\rm odd}}}
       \left(1+\frac1{3T^ix}\right)^{-1}.
$$
In particular $D_y^{(y)}=1$. Write $D_x=D_x^{(y)}$ at this target.

**Correction measure.** As $X\to\infty$ through the reals,
$$
 \frac1X\sum_{\substack{x\le X\\x\in P(y)}}\delta_{D_x}
       \ \Longrightarrow\ \mu_y,\qquad
 \mu_y(\mathbb R)=d(y)=\lim_{X\to\infty}
             \frac{\#(P(y)\cap[1,X])}{X}>0 .
$$
Here $\delta_u$ is a unit atom and convergence is weak.
The limit is atomless and singular with compact support in
$(0,1]$. The closure $K_y=\overline{\{D_x:x\in P(y)\}}$
of all visitor corrections is itself a compact set of Lebesgue
measure zero in $(0,1]$. For odd $y$ we have the further identity
$$
 \operatorname{supp}\mu_y
   =\overline{\{D_x:x\in P(y),\ \gcd(x,6)=1\}} .
$$
The measure $\mu_y$ has exact dimension one. For a finite
measure $\tau$ this means
$$
 \lim_{r\downarrow0}\frac{\ln\tau([u-r,u+r])}{\ln r}=1
             \quad\text{for }\tau\text{-almost every }u .
$$

**Exact dates.** Set
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 \sigma=\frac{\theta}{2\gamma},\qquad
 v=\log_2(X/y),\qquad b_v=\sigma\sqrt{v/\gamma}.
$$
For $P>0$ write $[z]_P=z-P\lfloor z/P\rfloor$ and put
$$
 \Omega_{y,P}(z)=\frac{P\ln2}{2^P-1}
        \int 2^{[z+\log_2u]_P}\,\frac{d\mu_y(u)}{d(y)},
 \qquad \Omega_y=\Omega_{y,\theta}.
$$
The function $\Omega_y$ is positive, continuous and nonconstant.
It has mean one, least positive period $\theta$ and total
variation $2\ln3$ over one period.

For real $X>y$ take $x$ uniform on the integers in $[1,X]$.
Let $\varphi$ be the standard normal density. For every integer $H\ge0$,
$$
 \Pr(t_y(x)=H)
   =\frac{d(y)}{b_v}\varphi\left(\frac{H-v/\gamma}{b_v}\right)
          \Omega_y(H-v)+r_X(H),
 \qquad
 \sqrt v\sup_{H\ge0}|r_X(H)|+\sum_{H\ge0}|r_X(H)|\longrightarrow0 .
$$

**Conditioning on dates.** Fix $M>0$. Call a date central when
$|H-v/\gamma|\le M b_v$. Every central date occurs for all
sufficiently large $X$. Along any sequence of central dates
with $X\to\infty$ the law of $x/X$ given $t_y(x)=H$ converges
weakly if and only if $H-v$ converges on $\mathbb R/\theta\mathbb Z$.
For limiting phase $s$,
$$
 \Pr(x/X\le a\mid t_y(x)=H)\longrightarrow
 F_s(a)=a\,\frac{\Omega_y(s-\log_2 a)}{\Omega_y(s)}
                         \qquad(0<a\le1).
$$
With $F_s(0)=0$ this gives a singular continuous law of exact
dimension one on $[0,1]$, with $F_s(a/3)=F_s(a)/3$.
Given $t_y(x)\in[H,H+L)$ for $L$ consecutive central dates
with $L\to\infty$, the law of $x/X$ converges weakly to the
uniform law on $[0,1]$.

## What it says

At a fixed date, changing the odd count by one changes the
inferred start $2^H y/3^j$ by a factor of three. The cutoff
on the actual start retains the phase of that geometric sequence.
Even at the center, $H=n$ and $X=y2^{\gamma n}$ give alternating
phases $0$ and $\theta/2$.

## What it does not give

The error is absolute. The estimate gives relative asymptotics
on each central window and makes no such assertion in the tails.
The target stays fixed. The value of $d(1)$ and the Collatz
conjecture remain open.

## What was on file and what is new

Among the ledger entries for first visits, L13863 gives the
atomless limit and null closure at one. L14131 gives a cumulative
Gaussian limit. At prescribed time and odd count L14146 allows
earlier visits and L14147 imposes a strict height bound.
The comparison in `paper/parts/front_matter/related_work.tex`,
“First visits at an exact date”, describes Leen's preprint
at one, including the periodic factor and summed error.
Here the uniform error controls conditioning on even one
central date for each fixed $y$ prime to three.

## Standing

Proved, tier 0. The exact-date law and phase criterion are
`theorem_arrival_profile` and `single_date_convergence` in
`paper/parts/front_matter/introduction.tex`. The odd-target
support identity is from `arrival_support` (a) in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
`Collatz.Paper.Arrival.ExactDateLaw` and
`Collatz.Paper.Arrival.PhaseCriterion` state the two results
from the introduction. The support identity is separate.
The definitions carry no formal proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the positive visitor density, using only modulus one
in its lower bound.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
gives a compact null set of products stopped at a common
cycle site or continued forever on escape.
The [proof](_proof.md) derives the correction law, profile,
date estimates and conditional laws from these results and
the paper's strict arrival estimates, minimum cut and
reciprocal row estimate. The least period follows from the
right endpoints of gaps in the phase support.

## How to verify

Check the cut before cycle entry and the two possible orders
of visits to the target and the chosen cycle site. Check the
cutoff equality in the geometric sum and both error norms.
For the least period check why each right endpoint of a
gap comes from an actual visitor, including at even targets.
For necessity compare the distribution functions on $[1/3,1]$.

## Roadmap

The exact-date law, support identity and phase criterion are proved.
