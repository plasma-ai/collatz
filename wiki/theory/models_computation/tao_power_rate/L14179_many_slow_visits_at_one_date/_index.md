---
name: theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date
desc: |
  Many starts in each residue class reach a given target
  prime to three on the same two dates under the shortcut
  and ordinary maps. Their logarithmic paths stay near
  the straight line between endpoints.
tags: []
sources:
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 and Theorem 2.2"
  - "A. V. Kontorovich and J. C. Lagarias, Stochastic models for the 3x+1 and 5x+1 problems (2009), section 4.2"
  - "A. Skryl, Uniform inverse pressure from the carry argument (2026), section 5"
  - "A. Skryl, Common long Collatz stopping times in every ternary unit class (2026)"
  - "A. Garcia-Labiad, Exact totals and moment spectra for Collatz inverse trees (2026), Theorem 5.1"
id: L14179
statement: |
  On positive integers take T(2v)=v, T(2v+1)=3v+2.
  Write t_y for the first visit to y, infinity for a miss,
  and J_H for the number of odd departures before H.
  Set f(p)=H_2(p)-p log_2 3 with binary entropy, p_* its
  root in (1/2,1), Gamma=1/(ln 2-p_* ln 3). Let H,n be
  integers with n/H in a fixed compact subset of (0,p_*)
  as H tends to infinity and B=B(H) a positive integer
  tending to infinity with B=o(H). Uniformly in positive y
  prime to three, at least 2^(H f(n/H)-o(H)) positive x
  prime to six have t_y(x)=H, J_H(x)=n,
  0<ln(2^H y/3^n)-ln x=O(2^(-B)/y), and
  max_(0<=i<=H) abs(ln(T^i x/y)-(1-i/H) ln(x/y))=O(B).
  Every earlier site exceeds y. The same count holds
  uniformly if membership in any class modulo any m<=2^B
  replaces being prime to six. In both cases the ordinary
  first visit is at H+n. Fix 2/ln(4/3)<a<Gamma and set
  p=(ln 2-1/a)/ln 3. As R=X/y tends to infinity, in every
  class modulo each m<=M(R)=R^o(1) at least
  R^(a ln(2) f(p)-o(1)) starts in (y,X] first reach y at
  ceil(a ln R). One may require x>cX for fixed 0<c<1 at
  one common date between this date and O_c(1) steps later.
  For each K(R)=R^o(1) and all large R one can choose two
  first dates h,h' with h/ln R tending to Gamma and h'/ln R
  to (1+p_*) Gamma for the shortcut and ordinary maps.
  For every such y and class at least K(R) starts in (cX,X]
  realize both dates with path error o(ln R) at H=h. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14147, L14148]
created: 2026-12-22T19:48:21Z
updated: 2026-12-22T20:25:43Z
---

# theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_proof|_proof]]: Build strict visits backwards in short blocks, leaving
a final run of halvings. The target grows geometrically
at the block boundaries, so the total correction is small.

***

**The lower exponent predicted for an entire slow tail occurs
at one date. The path can be required to stay near a line on
the logarithmic scale.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Put
$t_y(x)=\inf\{j\ge0:T^jx=y\}$ with empty infimum infinite,
and $J_H(x)=\sum_{i<H}(T^ix\bmod2)$. Write $H_2$ for
binary entropy and set
$$
 f(p)=H_2(p)-p\log_2 3,\qquad f(p_*)=0,\quad 1/2<p_*<1,\qquad
 \Gamma_*=(\ln2-p_*\ln3)^{-1}.
$$
Let $H,n$ be integers with $n/H$ in a fixed compact subinterval
of $(0,p_*)$ as $H\to\infty$. Let $B=B(H)$ be an integer
tending to infinity with $B=o(H)$. At every positive $y$
prime to three, at least $2^{Hf(n/H)-o(H)}$ positive integers
$x$ prime to six satisfy
$$
 t_y(x)=H,\quad J_H(x)=n,\qquad
 0<\ln(2^Hy/3^n)-\ln x\ll2^{-B}/y,
$$
$$
 \max_{0\le j\le H}\big|\ln(T^jx/y)-(1-j/H)\ln(x/y)\big|
     \ll B .
$$
Every earlier site exceeds $y$. The same count holds
if we replace the condition that $x$ be prime to six by
$x\equiv b\bmod m$ for any $m\le 2^B$ and any $b$. The
estimates are uniform in the target, ratio, modulus and
class. Under the ordinary map, which sends an odd $v$ to
$3v+1$ and halves an even $v$, the first visit is at $H+n$.

For fixed $2/\ln(4/3)<a<\Gamma_*$ put
$p=(\ln2-1/a)/\ln3$ and $R=X/y$. Let $M(R),K(R)\ge1$
have logarithms $o(\ln R)$. As $R\to\infty$, uniformly
for $m\le M(R)$ and $b\bmod m$,
$$
 \#\{y<x\le X:x\equiv b\bmod m,\ t_y(x)=\lceil a\ln R\rceil\}
 \ \ge R^{a(\ln2)f(p)-o(1)}.
$$
For fixed $0<c<1$ one may also require $x>cX$ by increasing
the common date by at most $O_c(1)$. In both cases we can
require a common first date under the ordinary map as well.

For every sufficiently large $R$ there are two dates $h,h'$
with
$$
 h/\ln R\to\Gamma_*=41.677647\ldots,\qquad
 h'/\ln R\to(1+p_*)\Gamma_* .
$$
For each such target, modulus and class, at least $K(R)$
starts in that class in $(cX,X]$ first reach $y$ at these
dates under the shortcut and ordinary maps respectively.
The path error above is $o(\ln R)$ for $H=h$.

## What it says

At one this gives the lower exponent for the slow tail
$t_1(x)\ge a\ln x$ predicted by the
[[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias and Weiss random walk]].
For the shape prediction see
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich and Lagarias]].

[Skryl, section 5](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md)
attains both limiting ratios at one. His [common-time theorem](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzLongClocks.md)
gives many odd starts per invertible class modulo $3^g$
with $3^g=o(\ln X)$. [Garcia-Labiad, Theorem 5.1](https://doi.org/10.5281/zenodo.25466522)
counts prescribed totals at odd targets with bounded real
offset in odd classes modulo $2^q3^b$ for $q\ge1$ and
$3^{q+b}=o(n)$. An offset below $1/4$ already forces
first visits under both maps in those classes. Indeed with
partial inverse offsets $Y_i=\sum_{j=1}^i3^{j-1}2^{-s_j}$
at cumulative gap lengths $s_i$, the odd predecessor is
$(y-Y_i)/(3(Y_i-Y_{i-1}))>y$. Here the starting modulus
can have arbitrary prime factors, and we bound the deviation
from the straight line throughout the path.

## What it does not give

The upper tail, the reverse inequality for the limit superior
and a shape theorem for every sequence at the limiting ratio
remain open. The construction needs no estimate uniform up
to the endpoint $p_*$. It does not force a prescribed
rounding of $\Gamma_*\ln R$.

## Standing

Proved, tier 0. The [proof](_proof.md) controls the correction
one block at a time. See `ph_slow_paths` and `ph_slow_date`
in `paper/parts/p04_backward_tree/prescribed_histories.tex` for
the proof using a strict height estimate inside each block.

**Dependency roles.** Constant profiles from
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
give the number of strict visits on each block, uniformly
in its terminal unit. The central count from
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
and the paper's residue lemma T1 allow any initial class.

## How to verify

Check the total at the cuts and the cost of the final
halvings. Round the odd count up at the chosen date. Keep
the growth ratio fixed before passing to a diagonal sequence.
Check the forced binary prefix before using the odd modulus.

## Roadmap

The lower bound and the existence of paths with this shape are proved.
