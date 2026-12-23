---
name: theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix
desc: |
  For k shortcut steps and fixed z>0, the probability of
  exactly floor((k-z sqrt(k))/2) odd departures oscillates
  relative to the fair binomial mass.
  Appending any diverging sublinear number of fair bits
  gives a limit determined by the positive cycles.
  A congruence on distinct rational word values gives the same ratio.
tags: []
sources: []
id: L14364
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Write J_k
  for the number of odd departures in k steps. Put theta=log_2 3,
  gamma=1-theta/2, c=gamma ln 2, b=floor(gamma k), X uniform on
  1,...,2^b and U_s independent of X with law Bin(s,1/2).
  For each positive cycle C let P be its least shortcut period,
  K its odd count, Lambda_C=P ln 2-K ln 3, a_C=Lambda_C/(cP)
  and delta_C its natural basin density. Let phi be the standard
  normal density. At y in C let nu_y be the weak limit, as M
  tends to infinity, of mass 1/M at ln(2^N y/(3^q x)) per
  visitor x<=M with first visit date N and q=J_N(x).
  Put F_v(t)=2c sum_C phi(v/a_C) sum_(y in C) integral
  sum_(l in Z) exp(w_l) 1_(w_l<=0) dnu_y(e),
  w_l=t+ln y-e-l Lambda_C. Uniformly for integers h with
  v=(k-2h)/sqrt(k) in any compact subinterval of (0,infinity),
  sqrt(k) Pr(J_k(X)=h)=F_v((k-b)ln 2-h ln 3)+o(1).
  Fix z>0 and put n=k+s, j=floor((n-z sqrt(k))/2).
  For nonnegative integers s=o(k) the ratio
  R=Pr(J_k(X)+U_s=j)/(2^(-n) binom(n,j)) tends, if s tends
  to infinity, to sum_C (delta_C/a_C) exp(-z^2(a_C^(-2)-1)/2).
  For each fixed s its limit points include the nondegenerate
  interval of values E F_z(t+U_s ln 3)/(2 phi(z)), 0<=t<=ln 2.
  For any fixed positive integer x put A=x+2^k, H=3^j A/2^n.
  Let Q count distinct values Y in [H,2H) after n free choices
  of y -> y/2 or (3y+1)/2 on rationals from A such that
  2^n Y=3^j(A-u) mod 2^k for some integer 1<=u<=2^b.
  Eventually R=2^(k-b) Q/binom(n,j).
  [map: shortcut T and its free branches]
status: proved
tier: 0
depends_on: [L13790, L13807, L13889, L14060]
created: 2026-12-23T00:43:02Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_proof|_proof]]: Keep the first-visit correction when deleting complete laps.
A stopped fair walk bounds the error from long periods.
The derivative of the remaining profile detects oscillation.

***

**An arbitrarily slowly growing fair suffix removes the oscillation
in one odd count. Every fixed suffix leaves a nondegenerate interval
of limit points.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write $J_k(x)$
for the number of odd sites $T^i x$ with $0\le i<k$. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 c=\gamma\ln2,\qquad b=\lfloor\gamma k\rfloor .
$$
Take $X$ uniform on $1,\ldots,2^b$ and $U_s$ independent of $X$
with law $\operatorname{Bin}(s,1/2)$. Let $\phi$ be the standard
normal density.

Count each positive cycle $C$ once. Write $P,K$ for its least
shortcut period and the number of odd departures in one lap.
Let $\delta_C$ be the natural density of starts eventually on $C$,
$\Lambda_C=P\ln2-K\ln3$ and $a_C=\Lambda_C/(cP)$.
For $y\in C$ and a visitor $x$ let $N$ be the first date
$T^N x=y$, allowing zero. Give mass $1/M$ to
$$
 e_y(x)=\ln\frac{2^N y}{3^{J_N(x)}x}
$$
for each such $x\le M$. Denote the weak limit by $\nu_y$.
It is atomless of mass $\delta_C$.

**One count.** For $v>0$ put
$$
 \begin{aligned}
 F_v(t)&=2c\sum_C\phi(v/a_C)\sum_{y\in C}
       \int\sum_{l\in\mathbb Z}\exp(w_l)\mathbf1_{\{w_l\le0\}}\,d\nu_y(e),\\
 w_l&=t+\ln y-e-l\Lambda_C .
 \end{aligned}
$$
As $k\to\infty$, uniformly over integers $h$ with
$v=(k-2h)/\sqrt k$ in a fixed compact subinterval of $(0,\infty)$,
$$
 \sqrt k\,\Pr(J_k(X)=h)=F_v((k-b)\ln2-h\ln3)+o(1).             \tag{1}
$$

**Adding fair bits.** Fix $z>0$. For integers $s\ge0$ with $s=o(k)$
put $n=k+s$, $j=\lfloor(n-z\sqrt k)/2\rfloor$ and
$$
 R_{k,s}(z)=\frac{\Pr(J_k(X)+U_s=j)}{2^{-n}\binom nj}.
$$
If $s\to\infty$ then
$$
 R_{k,s}(z)\longrightarrow R_*(z)
  =\sum_C \frac{\delta_C}{a_C}
      \exp\left(-\frac{z^2}{2}(a_C^{-2}-1)\right).             \tag{2}
$$
For every fixed $s$, including zero, the limit points contain the
nondegenerate interval
$$
 \left\{\frac{\mathbb E F_z(t+U_s\ln3)}{2\phi(z)}
                  \,\middle|\,0\le t\le\ln2\right\}.            \tag{3}
$$
This oscillation persists even if all positive starts reach one.

**Counting rational values.** Fix a positive integer $x$ and put
$A=x+2^k$, $H=3^j A/2^n$. Apply either $y\mapsto y/2$ or
$y\mapsto(3y+1)/2$ freely at each of $n$ steps from $A$.
Count the distinct rational results $Y$ in $[H,2H)$ for which
$$
 2^nY\equiv3^j(A-u)\pmod{2^k}
              \quad\text{for some integer }1\le u\le2^b .
$$
If $Q$ is this count, then for all sufficiently large $k$
$$
 R_{k,s}(z)=2^{k-b}Q/\binom nj .                               \tag{4}
$$

## What it says

Let $\delta$ be the density reaching one. The limit in (2) gives
$$
 \lim_{z\to\infty}R_*(z)=\delta,\qquad
 \int_0^\infty 2\phi(z)R_*(z)\,dz=\sum_C\delta_C .
$$
The difference between the integral and $\delta$ is the density
entering additional cycles. One minus the integral is the density
of escape. At $z=2$,
$$
 \delta\le R_*(2)\le\delta+2e^{-6}(1-\delta).
$$
Thus for any one diverging $s=o(k)$, a lower bound of one on
$\limsup_k R_{k,s}(2)$ would imply convergence to one for every
positive start.

## What it does not give

The results supply no such lower bound. The local estimate stays
away from the central count $v=0$ and does not cover positive
deviations. The suffix in (2) consists of independent fair bits.
Continuing the orbit of $X$ need not give these bits.

## What was on file and what is new

L13790 gives a cumulative law at the critical time. L14060 gives
a periodic profile for a balanced count at one terminal site.
L14158 fixes a first visit date and sums over counts. L14160 counts
distinct free word values, and L14161 uses a denominator restriction
to select one prefix. Here the time and count are both fixed in
(1), all terminal sites contribute to the sum, and (4) selects a
range of prefixes. The change between (2) and (3) occurs even for
suffix lengths negligible relative to the prefix length.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for critical odd counts,
negative deviations, balanced counts, lap phases, fixed and growing
suffixes and sums of odd and binomial counts. The comparison also
uses the word counts in `paper/parts/p02_two_starts/word_values.tex`.
No outside literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working notes
on shifted rational values. Two Astra readers separate from the
writer and the card's author independently reconstructed and
challenged the local estimate, the tail over periods, the two
suffix regimes and the count conversion. The card's author derived
(1) to (4) and the density consequences from the inputs below.
The imported estimates are used at their recorded standing.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies the stopped coupling in its proof (3), the component
densities and the criterion for full convergence.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (2)]]
gives the reciprocal local estimate at the first entry to a
fixed finite set.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction on simple paths and complete laps.
[[theory/g2_divergence/L14060_oscillation_of_balanced_counts/_index|L14060]]
supplies the limiting first-visit measures, their approximation
at a finite cut and their null supports modulo a lap.

## How to verify

In the [proof](_proof.md) check the centering of the two counters
after deleting laps. Sum the variation norms before passing to the
limit. In the restart estimate count possible times for each fixed
restart integer before summing over integers. Check both the
absolutely continuous and singular parts of the derivative in (3),
and the sign of the congruence in (4).

## Roadmap

A proof that $R_{k,s}(2)$ approaches one along a subsequence for
one diverging sublinear suffix would settle the conjecture.
