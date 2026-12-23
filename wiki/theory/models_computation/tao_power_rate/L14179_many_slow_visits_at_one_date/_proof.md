---
name: theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_proof
desc: |
  Build strict visits backwards in short blocks, leaving
  a final run of halvings. The target grows geometrically
  at the block boundaries, so the total correction is small.
tags: []
sources:
  - "J. C. Lagarias and A. Weiss, The 3x+1 problem: two stochastic models (1992), Conjecture 1 and Theorem 2.2"
  - "A. V. Kontorovich and J. C. Lagarias, Stochastic models for the 3x+1 and 5x+1 problems (2009), section 4.2"
created: 2026-12-22T19:48:21Z
updated: 2026-12-22T20:25:43Z
---

# theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_proof

***

For [[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
first observe that $p_*<\log_3 2$ since
$f(\log_3 2)=H_2(\log_3 2)-1<0$ and $f(1/2)>0$.

## From short blocks to a single visit

Reserve $2B$ final halvings from $Y=2^{2B}y$ to $y$. For
$Y\equiv1\bmod3$ try $g=2,4$, otherwise $g=3,5$. One gives
$2^gY\equiv4,7\bmod9$. Then $z=(2^gY-1)/3$ is prime to six,
$z>Y$ for large $B$, and the path from $z$ to $Y$ uses $g$
steps with one odd departure.

Let $M=H-2B-g$ and $K=n-1$. Divide the first $M$ times into
blocks of length $B$ to $2B$ and at cuts $j$ prescribe
$\lfloor jK/M\rfloor$ odd departures so far. A block of length
$l$ receives $u=lK/M+O(1)$ ones. All $u/l$ remain in a compact
subinterval of $(0,p_*)$. Work backwards from $z$ using L14148
on each block with constant profile $u/l$. This gives at least
$2^{lf(u/l)-o(l)}$ choices of odd source prime to three reaching
the block target strictly from above. They multiply since every
source recovers the cuts. The size errors sum to $o(H)$ by
uniformity. The main exponents sum to $Hf(n/H)+o(H)$ since
$f$ has bounded derivative on the chosen compact interval.
Every resulting arrival at $y$ is a first visit.

## Total correction

At a block ending at $w\ge z$, all its departures exceed $w$,
so the sum of $\ln(1+1/(3v))$ over its odd departures $v$ is
at most $l/(3w)$. By multiplying the step ratios, the log of
the block start divided by $w$ is at least
$l(\ln2-(u/l)\ln3-1/(3w))$. This exceeds $\delta l$ for some
fixed $\delta>0$ once $H$ is large. Hence the block targets
in backwards order grow by at least $\exp(\delta B)$ each
time. Including the one odd departure at $z$, the positive
sum of corrections is
$$
 \ll \frac{1+B}{z}\ll\frac{2^{-B}}{y}.
$$
This sum equals $\ln(2^H y/3^n)-\ln x$. The same upper bound
applies on every prefix. The discrepancy $J_j(x)-jn/H$ is
$O(B)$ by the prescription at cuts, the lengths of the blocks
and the $2B+g$ final steps. The prefix product identity now
gives the required bound for the logarithmic path.

## An arbitrary starting class

Write $m=2^dq\le2^B$ with $q$ odd, let $b$ be a positive
representative of the class and set $i=J_d(b)$ and $Q=3^iq$.
Each extra multiple of $2^d q$ in the start preserves its
first $d$ parities and adds $Q$ to its image after $d$ steps.
Since the sign of any integer is preserved by $T$ (including
zero), $T^d$ is a bijection from the positive class to the
positive class $T^db\bmod Q$. This includes $3\mid q$.
With $\theta=\log_2 3$,
$\log_2Q\le B+(\theta-1)d\le\theta B$.

Use the residue lemma T1 (`eng_residue_lemma` in
`paper/parts/p07_machinery/ternary_digits.tex`). For some
$0<\epsilon<1$ it gives the following estimate for a
uniform start in any interval of $D\ge2$ positive integers.
Conditioning on any class modulo an odd $Q\le2^{\epsilon u}$
changes the probability of any event determined by
$(T^t x,J_t(x))$ by $O(u^{-4})$, where
$u=\min(t,\log_2 D)$. Fix $C$ with
$\epsilon(2-\theta)C>2\theta$ and let $r=\lceil CB\rceil$.

Reserve $k=d+2r$ initial steps. In the first construction
use $H'=H-k$, $n'=n-i-r$ and the same $B$. The new ratio
stays in a slightly larger compact interval since $k=o(H)$.
Its exponent is $H'f(n'/H')=Hf(n/H)+O(B)$. This gives at
least $2^{Hf(n/H)-o(H)}$ distinct starts $w$ prime to six
for the last $H'$ steps. By the endpoint estimate and
$\ln2-p_*\ln3>0$ we have $w/y\ge\exp(\eta H)$ uniformly for
some $\eta>0$.

To reach $w$ after the forced prefix, use
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
at length $2r$ with $r$ odd steps. Write $D_0=(4/3)^r$
and $A=\sum_{j\ge1}2^{-j/16}/3$. The strict height bound
makes the sum of logarithmic corrections at most $A/w$.
Thus all $\gg D_0/\sqrt r$ starts supplied by the lemma
lie in $[(w-A)D_0,wD_0]$ since $e^{-A/w}\ge1-A/w$.
This interval contains $D\asymp D_0$ positive integers.
The event $(T^{2r}z,J_{2r}(z))=(w,r)$ for a uniform
integer $z$ there has probability $\gg r^{-1/2}$.
Now $u=(2-\theta)r+O(1)$, so $Q\le2^{\epsilon u}$ for large
$B$. T1 gives the event positive probability even in the
class $T^db\bmod Q$. There is no need to retain the height
bound when conditioning.

Pull one such $z$ back $d$ steps. The resulting $x$ has
the prescribed class and counts, and $T^kx=w$ distinguishes
the choices. As $T(v)\le2v$, all initial sites through time
$k$ are at least $2^{-k}w>y$. The extra correction is at most
$2^{k+1}/(3w)=o(2^{-B}/y)$. The additional $O(B)$ parities
change the discrepancy at each cut by $O(B)$, which preserves
the path bound. In both constructions every intermediate site
inserted by the ordinary map is $3v+1>v>y$, giving the ordinary
first date $H+n$.

## A prescribed date

For $H=\lceil a\ln R\rceil$ set
$n=\lceil(H\ln2-\ln R)/\ln3\rceil=pH+O(1)$. Then
$R/3<2^H3^{-n}\le R$. Taking
$B=\lceil\log_2\max\{H,M(R)\}\rceil=o(H)$
gives $\ln x=\ln X+O(1)$ and $y<x\le X$ in each class, with
$Hf(n/H)\ln2=a(\ln2)f(p)\ln R+O(1)$.
To put $x$ in $(cX,X]$, vary $H$ by a bounded nonnegative
integer and recompute $n$. The phase before rounding advances
by the irrational $\log_3 2$ per step. Density and compactness
give a bounded wait to put the phase in an open arc where
$2^H3^{-n}/R$ stays in a compact subset of $(c,1)$. This
preserves the exponent.

Both dates depend only on $a,R$ and, for the interval,
$c$. Take $a_j\uparrow\Gamma_*$ inside the open range. At
each fixed $a_j$ the exponent is positive. Thus we can take
thresholds $R_j$ strictly increasing to infinity so that
for every $R\ge R_j$ the construction supplies $K(R)$
starts per class in $(cX,X]$ with shape error at most
$(\ln R)/j$. Use the dates $H,H+n$ at $a_j$ throughout
$[R_j,R_{j+1})$. Since $H=a_j\ln R+O_c(1)$ and
$n/H=(\ln2-1/a_j)/\ln3+O_c(1/H)$ these dates have the
claimed limits.
