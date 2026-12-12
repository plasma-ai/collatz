---
name: theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_proof
desc: |
  Sum the errors in the recursion for the powered losses.
  Follow the resulting probability on trits and the mass
  on ordinary positive integers separately.
tags: []
sources: []
created: 2026-12-12T21:26:53Z
updated: 2026-12-12T21:42:25Z
---

# theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_proof

[[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|..]]

***

We prove [[theory/models_computation/tao_power_rate/L13808_losses_on_ternary_lifts/_index|L13808]].
Use (1)–(4) from the statement. The [record estimate](records.md)
proves the norm bounds below order two and gives
$\sum_q D_q\ll B$, where $B$ sums the contributions from
prefixes attaining a strict record of the tilted multiplier.

## Comparison on the first gap

Write
$$
 L_g f(v)=u_g[2^gv\equiv1\bmod3] f((2^g v-1)/3),
 \qquad u_g=3\cdot2^{-g},\qquad L=\sum_g L_g .
$$
Here the term is zero outside its indicated cylinder.
For all three choices,
$$
                   0\le D_{q+1}\le L D_q .                     \tag{5}
$$
Indeed, for each fixed length of further continuation, splitting
off the first gap computes the comparison term exactly and bounds
the infimum below by the sum of the infima. As a lift
modulo $3^{q+1}$ varies, the branch argument ranges over all
lifts modulo $3^q$ of the corresponding target. For the last
choice in (1) use the translation $h\mapsto h-g$ separately
for every gap. Sum the deficits before taking the supremum
over the further length.

For $p\ge2$ put $M_p(f)=(Lf)^p-\sum_g(L_gf)^p$. We claim
$$
             \sum_q a_p^{-q-1}\int M_p(D_q)\,dm <\infty .      \tag{6}
$$
For $p=2$ this follows by expanding the ordered cross products,
using $\sum_q D_q\ll B$ and
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (8)]], which gives
$\int\sum_{g\ne h}L_gB\,L_hB<\infty$. For $p>2$, $M_p$ is
increasing on nonnegative functions by the partial derivatives
for finite lists and passage to the limit. Replace $D_q$ by
$R_q$ and telescope using $LR_q=R_{q+1}$ and
$\int\sum_g(L_gf)^p\,dm=a_p\int f^p\,dm$. The normalized
moments of $R_q$ are bounded by L13779 (1).

## The limiting mass and its location

Write $d_{p,q}=a_p^{-q}\int D_q^p\,dm$. Its upward increments
are summable by (5)–(6). Nonnegativity gives convergence and
summability of the downward increments too. In particular
$$
 \sum_{q\ge0}a_p^{-q-1}\int\left((LD_q)^p-D_{q+1}^p\right)dm
                        <\infty .                             \tag{7}
$$
On any parent cylinder the three child differences $R_{q+1}-R_q$
sum to zero and none lies below $-D_q$. Their maximum absolute
value is at most $2D_q$ and the mean of their squares is at
most $2D_q^2$, by maximizing on the triangle of such triples.
For $p=2$ the integral of the mean square is the collision
increment, proving the stated lower bound. For $p>2$ use
$2\|D_q\|_p\ge\|R_{q+1}\|_p-\|R_q\|_p$. The latter difference
divided by $a_p^{q/p}$ tends to a positive constant by L13779 (6).

On finite measures on the ternary integers let $K_p$ choose $g$
with probability $u_g^p/(3a_p)$ and map $v$ to $2^{-g}(1+3v)$.
The probabilities are $(2^p-1)2^{-pg}$, as on the card.
The density of $K_p(f^p\,dm)$ is $a_p^{-1}\sum_g(L_gf)^p$.
Thus for $\omega_q=a_p^{-q}D_q^p\,dm$,
$$
             \sum_q\|\omega_{q+1}-K_p\omega_q\|_{\rm TV}
                                                      <\infty  \tag{8}
$$
by (6) and (7). After $k$ steps the first $k$ trits are
those of $Y_k$ with the chosen gaps read in reverse order.
The order reversal preserves their law. The total error in
replacing $\omega_q$ by $K_p^k\omega_{q-k}$ is bounded by the
tail of (8) starting at $q-k$. Normalizing proves the claim.

## The logarithm

Extend the kernel to pairs $(v,t)$ by adding $\log u_g$ to
$t$ in each step. Extend $\omega_q$ by putting $t=\log D_q$
on its positive support. Use bounded tests of modulus at most
one and Lipschitz constant at most one in $t$, with arbitrary
measurable dependence on $v$. The kernel preserves this class.
For $0<y\le x$, $y^p\log(x/y)\le (x^p-y^p)/p$. This pays
for the change in the test when comparing $D_{q+1}$ with
$LD_q$ using (7). For a list $x_g\ge0$ with $x=\sum_g x_g$
use
$$
 \sum_{g:x_g>0} x_g^p\log(x/x_g)
 \le\sum_g x_g^{p-1}(x-x_g)
 \le x^p-\sum_g x_g^p .
$$
The last inequality uses $\sum x_g^{p-1}\le x^{p-1}$.
For $x_g=L_gD_q$ this costs (6). With the mass differences
also paid by (6) and (7), the errors in the extended equation
are summable in this test norm.

Fix a large starting index $r$. Replace the extended measure
at $q$ by $q-r$ kernel steps applied to the one at $r$. The
error is at most the tail starting at $r$, uniformly for the
tests in (3) with bounded Lipschitz functions of the normalized
logarithm of norm at most one, also multiplied by any fixed
cylinder indicator. For fixed $r$ the ordinary independent
central limit theorem for the increments $\log u_g$ gives
(3) with total mass $d_{p,r}$. The mean and variance of the
increments are $\mu_p$ and $\sigma_p^2$. Independence holds
since the last fixed number of steps determines the cylinder
and contributes $o(1)$ to the scaled logarithm. Send $r$ to
infinity and divide by the limiting mass.

## Positive targets

Let $Sx$ be the odd part of $3x+1$ on positive odds, and define
$$
 \lambda_q(v)=[v\le3^q]D_q(v)/v,\quad
 r(v)=3v/(3v+1),\quad
 A\delta_v=r(v)\delta_{Sv}.
$$
Use positive odd indices only, with $\delta_v$ unit mass at $v$.
For each choice of $D$ we have
$$
          \sum_{q\ge0}\|\lambda_{q+1}-A\lambda_q\|_1<\infty .          \tag{9}
$$
Indeed at any positive odd target, each allowed inverse is a
positive odd integer $x=(2^gv-1)/3$ with $Sx=v$. The branch
weight after dividing by $v$ is $r(x)/x$. Thus by (5) the
positive part of the error is bounded in mass by
$$
           \sum_{x>3^q,\ Sx\le3^{q+1}}r(x)D_q(x)/x .
$$
Up through $2^{2q}3^q$ drop $r(x)\le1$ and use complete
periods of $D_q$ without the parity or image condition.
Their total is
$O((1+q)\int D_q\,dm)$. Above this bound $g>2q$ and for each
$v\le3^{q+1}$ and $g$ we charge at most $3\cdot2^{-g}2^q/v$,
using $D_q\le R_q\le2^q$ by the parity of $g$ in each branch.
This costs $O((1+q)2^{-q})$. Both bounds are summable by
the first norm estimate.
Since $A$ contracts mass the negative parts are summable too.

In particular the total masses have a limit $M$, and
$$
                 M=0\quad\Longleftrightarrow\quad
                        \text{there is no escape}.              \tag{10}
$$
If all paths end in cycles then $A^k$ sends any fixed finite
measure to zero in norm, by decay on each cycle and domination.
Starting at any fixed $q$, all later errors together cost at
most the tail of (9).

In the other direction let $E$ be any escaping component of
positive odds, with density $\rho_E$ relative to the odds.
It consists of all paths eventually meeting a fixed escaping
path, allowing different times. Each target $v$ in $E$ is
visited at most once from any start. Consequently, with
$\epsilon_Q$ the tail in (9) starting at $Q$,
$$
          \sum_{q\ge Q}\lambda_q(v)\le\lambda_Q(E)+\epsilon_Q .
$$
This follows by iteration from $\lambda_Q$ and all positive errors,
counting at most one visit per source. Write $J=\lceil\log_3 v\rceil$.
For $J\ge Q$, sum $R_{q+1}(v)-R_q(v)\le2D_q(v)$ from $q=J$
to infinity. With $R(v)=\lim_q R_q(v)$ this gives
$$
      R(v)/v\le 2^J/v+2\lambda_Q(E)+2\epsilon_Q .
$$
Along the path as $v\to\infty$,
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797 (5) and its proof]] give
$$
 \lim R(v)/v=c\rho_E-\sum_{v\in E}R(v)/(v(3v+1))>0,
 \qquad c=\ln(4/3)/2 .
$$
Taking the limit in $Q$ gives half this positive gap as a
lower bound on the limiting mass in $E$. The componentwise
limits exist by (9) and invariance. Summing over finitely many
components then taking the supremum proves
$$
           M\ge\tfrac12\left(c-\sum_{v\ {\rm odd}}
                                      R(v)/(v(3v+1))\right) .  \tag{11}
$$
For the equality of the summed gaps with the gap on all odds,
use the absolutely summable source in the proof of L13797 (5),
supported after multiplication by the limiting discount on the
escaping components only. This avoids assuming countable
additivity of natural density.

One can test just the largest atom instead of the sum. Start at
$Q$ and iterate $A$. All but an arbitrarily small mass comes
from finitely many initial atoms with a total error bounded
by the tail of (9). Among these atoms each pair either merges
at a common time or remains distinct, and all weights have
limits. Thus the maximum atom has a limit as well. When $M>0$
one can take the combined truncation error below $M/4$, so a
bounded number of atoms carry at least $M/2$ for all large
times. This proves positivity of the limiting maximum.

In fact $\sum_q\lambda_q(v)<\infty$ for every fixed $v$.
In the one-visit estimate a periodic target merely costs
the extra factor $1/(1-\prod_{x\ {\rm on\ the\ cycle}}r(x))$
by geometric summation.

In each escaping component a single moving target
$v_{q+1}=Sv_q$ can carry a positive limiting mass. Indeed
the negative increments of $\lambda_q(v_q)$ are bounded by
$(1-r(v_q))\lambda_q(v_q)+\|\lambda_{q+1}-A\lambda_q\|_1$.
The sum of the first terms is bounded by the sum of
$\|\lambda_q\|_1-\|A\lambda_q\|_1$, finite by (9) and
telescoping. The values on each such path are bounded and
therefore converge. Apply the finite approximation above
inside the component. Its positive limiting mass forces
one of the finitely many paths to have positive limit.
