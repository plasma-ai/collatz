---
name: theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials
desc: |
  Zeros concentrate on different circles under sampling by
  start and by degree. In every fixed residue class, finitely
  many disks meeting the annulus can all receive zeros with
  positive lower density. Prescribed paths give mixtures of circles.
tags: []
sources:
  - "M. Hohertz and B. Kalantari, Collatz polynomials: an introduction with bounds on their zeros, arXiv:2001.00482v2 (2020), definition"
  - "M. Hohertz, Bounds for zeros of Collatz polynomials, with necessary and sufficient strictness conditions, arXiv:2012.08006v4 (2022), section 5, questions 3 to 5"
  - "C. P. Hughes and A. Nikeghbali, The zeros of random polynomials cluster uniformly near the unit circle, arXiv:math/0406376v3 (2007), Theorems 1 and 5 (comparison)"
  - "Z. Kabluchko and D. Zaporozhets, Universality for zeros of random analytic functions, arXiv:1205.5355v1 (2012), Theorems 2.9 and 2.10 (comparison)"
id: L14503
statement: |
  Use T(2a)=a, T(2a+1)=3a+2. For x>1 reaching 1 for the
  first time at step n put P_x(z)=sum_(j=0)^n T^j(x) z^j.
  Count roots with multiplicities and give each mass 1/n in
  the normalized measure.
  (1) For x uniform among these visitors up to X, the normalized
  measure tends weakly in probability to uniform measure on
  the circle of radius R=2/sqrt(3). Jointly P_x(z)/x and
  (w/2)^n P_x(2/w) converge in law locally uniformly
  on |z|<R and |w|<sqrt(3) to A=sum_(j>=0) 3^(S_j) (z/2)^j
  and B=sum_(j>=0) V_j (w/2)^j. Here S_j counts ones in the first j
  bits of an independent fair binary sequence and V is the
  independent first-visit inverse path from 1 of L14174. On
  the two open sides of the circle the unnormalized root counts
  converge jointly in law against continuous compactly supported
  functions to the zeros of A and the images under w -> 2/w
  of the zeros of B, respectively. Almost surely these two
  limits give no mass at moduli <=2/3 and >=2 respectively.
  The same holds in any fixed residue class modulo 2^a q, q
  odd, on fixing the first a bits to its departure parities.
  (2) In every fixed class, given any finite list of open disks
  each meeting 2/3<=|z|<=2 and integer k>=1, visitors with at
  least k zeros in every disk have positive lower natural
  density. The set of accumulation points in each class is the
  closed annulus. Every zero has modulus at most 2 and a zero
  of modulus r<2/3 requires x<r/((1-r)(1-3r/2)).
  (3) For uniform x of degree n, the normalized measure
  converges weakly in probability to uniform measure on the
  circle of radius R0=2/3^(1/4), with exponentially small
  exceptional fraction for each fixed weak neighborhood.
  In (1) and (3), for v>0 fixed, (ln P_x(v)-(ln x+n ln v)/2)/n
  tends in probability and in mean to abs(ln(v/R))/2 or
  abs(ln(v/R0))/2 respectively.
  (4) Put p(r)=ln(2/r)/ln 3, f(p)=H_2(p)-p log_2 3 for binary
  entropy H_2. Let p_* be the positive root of f and g equal f
  up to 1/3 and (1-p)log_2(3/2) above 1/3. For any probability
  lambda on [2/3^p_*,2] there are sets E_n of degree-n starts
  with normalized measures tending weakly to the rotation
  invariant law of radius distribution lambda, uniformly over
  E_n, and (log_2 #E_n)/n tending to the lambda mean of f(p(r)).
  For any such convergence the limsup size exponent is at most
  the lambda mean of g(p(r)). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14148, L14149, L14158, L14174, L14302]
created: 2026-12-23T17:24:14Z
updated: 2026-12-23T17:24:14Z
---

# theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14503_zeros_of_collatz_polynomials/_proof|_proof]]: Read the orbit from both ends to locate the outlying zeros.
Extend a path by consecutive odd steps or reverse halvings to
place zeros. Count prescribed blocks for mixtures of circles.

***

## Statement

Let $T(2a)=a,T(2a+1)=3a+2$. On the first visit to one at
time $n$ from $x>1$ form
$$
 P_x(z)=\sum_{j=0}^n (T^jx)z^j.
$$
All zero counts include multiplicity. Write $\nu_x$ for the
probability measure giving mass $1/n$ to each zero.

**By starting value.** For a uniform visitor in $[2,X]$,
$\nu_x$ tends weakly in probability to uniform measure on the
circle of radius $R=2/\sqrt3$. Jointly
$$
 \frac{P_x(z)}x\ \Longrightarrow\ A(z)=\sum_{j\ge0}3^{S_j}(z/2)^j,
 \qquad
 (w/2)^n P_x(2/w)\ \Longrightarrow\ B(w)=\sum_{j\ge0}V_j(w/2)^j .
$$
The convergence is in law in the topology of uniform convergence
on compact subsets of $|z|<R$ and $|w|<\sqrt3$, respectively.
These are almost surely the disks of convergence. The variable
$S_j$ counts ones among the first $j$ independent fair bits.
Independently, $V$ is the inverse path at one of L14174.

Off $|z|=R$ the counting measures $n\nu_x$ converge jointly
in law on the two sides, tested against continuous functions
with compact support. Inside, the limit assigns unit mass
for each zero of $A$. Outside, it is
the corresponding measure of $B$ mapped by $w\mapsto 2/w$.
The two limits are independent. Almost surely the inner zeros
stay strictly above modulus $2/3$ and the outer zeros strictly
below modulus $2$. The least and greatest moduli converge jointly
in law to the corresponding extremes of the two limiting lists
with $R$ adjoined. For each fixed $P>0$ the phase
$[-\log_2 D]_P$ of the limiting correction $D$ determines the
outer list almost surely and is independent of the inner one.

The statements hold in any fixed residue class modulo $2^a q$,
$q$ odd, on prescribing the first $a$ bits in $A$ according to
the class.

**Open disks.** In each such class, fix any finite list of open
disks meeting the closed annulus $2/3\le|z|\le2$ and any integer
$k\ge1$. The visitors with at least $k$ zeros in every disk have
positive lower natural density. The accumulation set of the union
of zero sets in that class is the annulus itself. All zeros have
modulus at most two. A zero of modulus $r<2/3$ implies
$$
                     x<\frac r{(1-r)(1-3r/2)}.
$$

**By degree.** On the uniform set of visitors of degree $n$
the limiting probability is uniform on $|z|=R_0=2/3^{1/4}$.
The probability of missing any fixed weak neighborhood of this
measure is exponentially small in $n$. For either sampling law
the limit in probability and in mean for fixed $v>0$ is
$$
 \frac{\ln P_x(v)-(\ln x+n\ln v)/2}{n}
   \ \longrightarrow\ \frac12|\ln(v/r)|,
$$
where $r=R$ by starting value and $r=R_0$ by degree.

**Other radial laws.** Put $p(r)=\ln(2/r)/\ln3$ and
$f(p)=H_2(p)-p\log_2 3$ with binary entropy $H_2$. Let $p_*$
be its positive zero. Let $g=f$ through $1/3$ and
$g(p)=(1-p)\log_2(3/2)$ thereafter. For any probability
$\lambda$ on $[2/3^{p_*},2]$, nonempty sets $E_n$ of starts
of degree $n$ exist with
$$
 \nu_x\Rightarrow\int \sigma_r\,d\lambda(r)\quad
 \text{uniformly for } x\in E_n,\qquad
 \frac1n\log_2\#E_n\to\int f(p(r))\,d\lambda(r),
$$
where $\sigma_r$ is uniform probability on the circle of radius
$r$. For any sets with that weak convergence the upper limit
of the exponent is at most $\int g(p(r))\,d\lambda(r)$.
Thus the lower exponent is best possible for laws on
$[2/3^{1/3},2]$.

## Evidence and dependencies

The polynomial is that of Hohertz and Kalantari.
[Hohertz, Section 5](https://arxiv.org/pdf/2012.08006v4#page=8)
asks about zero-free regions, accumulation at one and a coefficient
criterion for clustering. Hughes and Nikeghbali give the criterion.
The inverse construction for radial measures in Kabluchko and
Zaporozhets uses random coefficient multipliers. These comparisons
supply no proof input.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
controls conditioning on odd moduli.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
gives the pieces of prescribed count uniformly over targets.
[[theory/models_computation/tao_power_rate/L14149_minimum_exponential_growth_of_first_arrivals/_index|L14149]]
counts all first visits of degree $n$.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
provides the density law and its proof gives the strict estimates.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
supplies the inverse path. Its recovery from the phase uses the
finite-place rational Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
bounds the entropy of a set of words reaching one.

## How to verify

Check the reciprocal estimate for strict arrivals before removing
the restriction by the cut at the first minimum. Check the order
of choosing radii in the disk construction. For the size exponent
in the last assertion, compare maxima on the positive axis with
the logarithmic potential of the whole zero measure.

## Roadmap

The disk result gives no finite decision procedure for all regions.
The mixture result does not classify all possible weak limits.
Neither sampling law assumes that all positive starts visit one.
