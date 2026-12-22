---
name: theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof
desc: |
  Split at a tilted minimum to obtain the correction measure.
  Sum reciprocal rows with a moving cutoff on each date.
  Gap endpoints give the least period, and comparing two
  cutoffs gives the conditional laws.
tags: []
sources: []
created: 2026-12-22T05:56:58Z
updated: 2026-12-22T06:00:31Z
---

# theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof

***

For [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
we use the strict arrivals and reciprocal rows of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
We derive the shortcut case of `arrival_profile` and the
required parts of `arrival_support` in
`paper/parts/p04_backward_tree/arrival_profiles.tex`.
Throughout $y$ is fixed and $3\nmid y$. Put $\kappa=\gamma\ln2$.

## The closure of all corrections

Multiplying the step ratios gives the product for $D_x$ on
the card. Corrections multiply on concatenating paths. We
first show that $K_y$ is null and contained in $[D_*,1]$
for some $D_*>0$, before taking any limit of measures.

Two starts belong to the same component if their orbits meet.
In each component with a cycle, let $c$ be the least odd site
of its cycle. Write $q(x)$ for the product of the same inverse
factors over odd departures up to the first visit to $c$,
excluding $c$. In a component without a cycle take the
product forever.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
gives a common positive lower bound on these products and
a null closure $K$ of their values over all odd starts.
Let $m$ be the odd part of $x$. The initial halvings contribute no
factors. In a cyclic component they can first reach $c$ only at
$m$, in which case $q(m)=1$. Thus $q(x)=q(m)$ in every component,
and the same $K$ works for all starts.

For $x\in P(y)$ in a component without a cycle we have
$q(x)=D_x q(y)$. The same holds in a cyclic component if
$x$ first visits $y$ at or before its first visit to $c$.
In the remaining case $y$ is on the cycle and
$D_x=q(x)D_c^{(y)}$. Thus all corrections belong to $K/q(y)$
or, when $y$ is on the cycle, to $K/q(y)\cup D_c^{(y)}K$.
The union of the applicable sets is compact, null and bounded
away from zero. Also $D_x\le1$, as required.

## A measure at the first visit

Call a path from $x$ to $z$ in $l$ steps strict if
$T^{l-i}x>2^{i/16}z$ for $1\le i\le l$. Include the empty
path. Let $\mathcal A_z$ be the set of these starts. A strict
path is a first visit. With $h=J_l(x)$ write
$U=z-3^h2^{-l}x$ for its offset, so $D_x^{(z)}=1-U/z$.

We use `strict_bands_measure` and `strict_size_law` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
For each positive integer $z$ there is a finite atomless
measure $B_z$ on $[0,8]$, with $z-U\gg z$ on its support.
For intervals $I$ of length $0<r\le1$,
$$
 B_z(I)\ll r(1+\ln(1/r)),\qquad
 B_z((0,\delta))\gg\delta
       \quad(3\nmid z,\ 0<\delta\le1/4).
$$
Uniformly in $z$ and $X>0$ there are $O(X/z)$ starts in
$\mathcal A_z$ through $X$. At each fixed $z$,
$$
 \frac1X\sum_{\substack{x\le X\\x\in\mathcal A_z}}\delta_U
          \ \Longrightarrow\ \frac{dB_z(U)}{\kappa(z-U)} .
$$

If $y$ lies on a cycle, set the finitely many starts on
that cycle aside. Group the others in $P(y)$ by their last
site $w$ outside the cycle. There are finitely many such $w$
since each site has at most two predecessors. If $y$ is
nonperiodic simply use $w=y$. Every $w$ used is nonperiodic.
Put
$$
 Z_w=\{z\in P(w):2^{i/16}T^iz\ge z\ (0\le i\le t_w(z))\},
 \qquad L_y=\bigcup_w Z_w .
$$
The estimate in `first_visit_minima` in the same file gives
$\sum_{z\in L_y,\ z>R}1/z\ll R^{-\eta}$ for $R\ge1$
and some $\eta>0$.

Cut each path at the earliest minimum of $2^{i/16}T^ix$
through its visit to $w$. The prefix is strict and the cut
site $z$ belongs to $Z_w$. Conversely, a strict prefix at
such $z$ followed by the suffix through $w$ cannot have
visited $w$ earlier, since $w$ is nonperiodic. Nor could
it have entered a cycle and left it. The strict and weak
comparisons recover the earliest minimum. This gives a
disjoint partition by $\mathcal A_z$, $z\in L_y$, apart
from the cycle starts. The suffix to $y$ gives the correction
$\psi_z(U)=D_z^{(y)}(1-U/z)$.

The omitted cycle starts cost $O_y(1/X)$ in mass. The terms
with $z>R$ cost $O(R^{-\eta})$ both before and after taking
the strict limits, by the count bound. Taking $X\to\infty$
at fixed $R$ and then $R\to\infty$ gives the weak limit in
`first_visit_series`,
$$
 \mu_y=\sum_{z\in L_y}\tau_z,\qquad
 \tau_z=(\psi_z)_*\left(\frac{dB_z(U)}{\kappa(z-U)}\right).
$$
Here the star denotes image measure. Each summand is atomless
by injectivity, and the limit is supported on $K_y$ since all
the empirical measures are. Testing with one gives mass $d(y)$,
which exists and is at least $c_0/y$ for an absolute $c_0>0$
by [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].

## Which starts generate the support

For a visitor $x\ge y$ prime to three, prepend strict paths
to $x$ with $0<U<\delta\le1/4$. They have positive density
by the two strict estimates and atomlessness. All earlier
sites exceed $x$, so the concatenation first visits $y$ with
correction $D_x(1-U/x)$. The closed interval
$[D_x(1-\delta/x),D_x]$ thus has positive $\mu_y$-mass
by weak convergence. Letting $\delta$ decrease shows that
$D_x$ is in the support.

Let $S_y$ be the closure of these corrections with $x\ge y$
and $3\nmid x$. Only finitely many starts lie below $y$.
If $3\mid x$, write $x=2^k m$ with $m$ odd. The path misses
$y$ through $m$ and next reaches $u=(3m+1)/2$, prime to three.
Thus for $u\ge y$,
$$
 D_x=\frac{3m}{3m+1}D_u,\qquad
 \operatorname{dist}(D_x,S_y)\le\frac1{3m+1}.
$$
For each $\epsilon>0$ the open set at distance greater than
$\epsilon$ from $S_y$ receives only $O_{y,\epsilon}(1+\ln X)$
starts through $X$, since only bounded $m$ can contribute
among multiples of three. It has zero limiting mass by weak
convergence. This proves $\operatorname{supp}\mu_y=S_y$.

For odd $y$, removing initial halvings from a generator of
$S_y$ leaves a visitor prime to six with the same correction.
Conversely a visitor prime to six can be doubled until it is
at least $y$. The extra even sites miss $y$ and preserve the
correction. This proves the stated identity even on a cycle.

## Dimension and variation

Let $\nu$ be the law of $[-\log_2u]_\theta$ on the circle
under $\mu_y/d(y)$. It is atomless with compact null support.
Indeed $u\mapsto-\log_2u$ is bi-Lipschitz on $[D_*,1]$, and
only finitely many lifts of an arc meet $[0,-\log_2D_*]$.

For each fixed $z\in L_y$ and each interval $I$ of sufficiently
small length $r$, the bound on $B_z$ gives
$$
 \tau_z(I)\ll_{y,z}r(1+\ln(1/r)).
$$
The preimage under $\psi_z$ has length $rz/D_z^{(y)}$, and
$z-U\gg z$ on the support. The same type of bound holds for
each summand after mapping to the circle, by the finite lift
observation. Thus both $\mu_y$ and $\nu$ are countable sums
of positive measures with this bound, allowing a different
constant for each summand.

Normalize either measure to a probability $\tau$ and rescale
the interval or circle to length one. At mesh $r=2^{-n}$,
fix $0<b<1<c$. At most $r^{-b}$ cells have $\tau$-mass
greater than $r^b$. These cells with their neighbors have
mass $O(nr^{1-b})$ for each fixed summand, summable in $n$.
The set covered infinitely often is therefore null for
each summand, hence for $\tau$. The cells of $\tau$-mass
less than $r^c$ have combined $\tau$-mass at most $r^{c-1}$,
also summable. Almost everywhere, eventually
$$
 r^c\le\tau(B(u,r))\le3r^b .
$$
The ball contains the cell of $u$ and reaches at most its
two neighbors up to null endpoints. Interpolate between
successive radii and take $b,c$ to one through sequences.
This proves exact dimension one for both measures.

Write $f(z)=(\ln3)2^{[z]_\theta}/2$. Then
$\Omega_y(z)=\int f(z-h)\,d\nu(h)$. The kernel is positive,
has integral $\theta$ over the circle and has only one jump.
Thus $\Omega_y$ is bounded below by $(\ln3)/2$, has mean
one and is continuous by dominated convergence and atomlessness.
The kernel has derivative $(\ln2)f$ off zero and a downward
jump of size $\ln3$ there. Convolution gives the derivative
as a signed measure on the circle,
$$
 d\Omega_y=(\ln2)\Omega_y(z)\,dz-(\ln3)\,d\nu(z).
$$
The positive measures on the right are mutually singular,
each of mass $\ln3$. Their difference has total variation
$2\ln3$, the variation of the continuous function $\Omega_y$
over one period. In particular $\Omega_y$ is nonconstant.

## Least period

For the shortcut case of `conditional_least_period` in
`paper/parts/p04_backward_tree/conditional_starts.tex`,
lift the support of $\nu$ to the real line. This gives the set
$$
 S=\overline{\{\ell(x)+k\theta:x\in P(y),\ x\ge y,\ 3\nmid x,\ k\in\mathbb Z\}},
 \qquad
 \ell(x)=-\log_2D_x .
$$
Indeed the continuous image of the compact support $S_y$ is
the circle support, and one can lift a small arc about any
point. The set $S$ is closed and null and contains
$\theta\mathbb Z$ by $x=y$.

Let $(r-\delta,r)$ be a component of its complement.
For $0<\epsilon<\delta$ choose a generator $\ell(x)+k\theta$
in $[r,r+\epsilon)$ with least $t_y(x)$. Existence follows
from the closure and the gap on the left. If $x\ge2y$ then
$Tx\ge y$ is prime to three and visits $y$ one step sooner.
Also $\ell(Tx)\le\ell(x)$. By minimality the generator
$\ell(Tx)+k\theta$ is below $r$, hence at most $r-\delta$.
Consequently
$$
 \delta\le\ell(x)-\ell(Tx)
       \le\log_2\left(1+\frac1{3x}\right).
$$
This bounds $x$ independently of $\epsilon$, as does $x<2y$
in the other case. Only finitely many lifts of these finitely
many starts meet $[r,r+\delta]$. Thus $r$ itself is a
generator, and $2^r=3^k/D_x$ is rational.

Any period $h>0$ preserves $\nu$ by the derivative identity,
so translation by $h$ preserves $S$. The translates of one
gap by multiples of $h$ on the circle are equal or disjoint.
Since each has length $\delta>0$, two of the translates
have the same right endpoint modulo $\theta$. Thus
$h/\theta=m/n$ in lowest terms with $n>0$.
The right endpoints $r$ and $r+h$ give $2^h\in\mathbb Q$.
Taking the exponent of three on both sides of
$(2^h)^n=3^m$ gives $n\mid m$. Thus $n=1$ and the least
positive period is $\theta$.

## The size cutoff at one date

For integer $H\ge0$ let $C_H(X)$ count starts through $X$
with $t_y(x)=H$. For each integer $j$ put $w=H-\theta j$
and take the full row without a size cutoff,
$$
 R_G(H,j)=\sum_{\substack{t_y(x)=H\\J_H(x)=j}}\frac{G(D_x)}x .
$$
Use `first_arrivals_uniform_row` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
For fixed $y$, uniformly in $0\le j\le H$ and tests on $[0,1]$
with a common bound on $\|G\|_\infty+\operatorname{var}G$,
as $w\to\infty$,
$$
 \sqrt w\,R_G(H,j)
  =2\kappa\sqrt\gamma\,
      \varphi\left(\frac{2j-H}{\sqrt{w/\gamma}}\right)
       \int G\,d\mu_y+o(1).
$$
For $w>0$ the only inadmissible possibility is $j<0$.
Then $H-2j\ge w$, so the same estimate holds with zero row.
Write $q_w=(H-w/\gamma)/b_w$ for $w>0$. The argument of
$\varphi$ above is $q_w$ since $H-w/\gamma=\sigma(2j-H)$.

The identity $x/X=2^{w-v}D_x$ gives the exact sum
$$
 \frac{C_H(X)}X
   =\sum_{j\in\mathbb Z}2^{w-v}R_{G_{2^{v-w}}}(H,j),
 \qquad G_z(u)=u\,\mathbf 1_{\{u\le z\}} .
$$
The tests have uniformly bounded variation and supremum.
Only $w\le v-\log_2 D_*$ contributes. The part $w<v/2$
costs at most $2^{-v/2}$ since every such start is below
$X2^{-v/2}$. Throughout the remaining range,
$$
 \sqrt{v/w}\,\varphi(q_w)
    =\varphi(q_v)+O(|w-v|/\sqrt v)
$$
uniformly in $H$. Indeed $dq_w/dw=-1/(\gamma b_w)-q_w/(2w)$,
and $\varphi(q),\varphi'(q),q\varphi'(q)$ are bounded.
The sum of $(1+|w-v|)2^{w-v}$ over $w\le v-\log_2D_*$
on this lattice of spacing $\theta$ is uniformly bounded.
Thus the row estimate and the last replacement together
cost $o(v^{-1/2})$. Extending the main term below $v/2$
costs $O(2^{-v/2}/\sqrt v)$ by geometric summation.

With $\xi=H-v+\log_2u$, this gives
$$
 \frac{C_H(X)}X=2\kappa\sqrt{\frac\gamma v}\,\varphi(q_v)
     \int\sum_{j\ge\xi/\theta}2^{\xi-\theta j}\,d\mu_y(u)
     +o(v^{-1/2}).
$$
The sum at each $u$ is
$$
 \sum_{j\ge\xi/\theta}2^{\xi-\theta j}
   =\begin{cases}
       2^{[\xi]_\theta}/2 & \xi\notin\theta\mathbb Z,\\
       3/2 & \xi\in\theta\mathbb Z .
     \end{cases}
$$
Equality at the cutoff contributes the term one in the
second case. The finitely many ties in $[D_*,1]$ have zero
$\mu_y$-mass. Since $2\kappa\sqrt{\gamma/v}=(\ln3)/b_v$,
this proves, uniformly over all $H\ge0$,
$$
 \frac{C_H(X)}X
   =\frac{d(y)}{b_v}\varphi(q_v)\Omega_y(H-v)+o(v^{-1/2}).
$$
Using $\lfloor X\rfloor$ in the denominator costs $O(1/X)$
even summed over dates, since each visitor occurs once.

## Summed error

Put $p_H=\varphi((H-v/\gamma)/b_v)$. For any consecutive
block $I$ of central dates with length tending to infinity
and any continuous $\theta$-periodic $A$,
$$
 \frac{\sum_{H\in I}p_H A(H-v)}{\sum_{H\in I}p_H}
    \longrightarrow\frac1\theta\int_0^\theta A(z)\,dz .
$$
Indeed $\theta$ is irrational since positive powers of two
and three cannot agree. Each nonconstant character along
these phases has bounded geometric sums uniformly in the
initial phase. Summation by parts against the bounded
unimodal $p_H$ keeps its weighted sums bounded, whereas
the denominator is at least $|I|\varphi(M)$. Uniform
trigonometric approximation gives the formula. For instance
convolve using normalized length with
$n^{-1}|\sum_{j=0}^{n-1}e^{2\pi i jz/\theta}|^2$.
This kernel has mean one and tends uniformly to zero away
from each neighborhood of zero.

On the full central window there are $O_M(\sqrt v)$ dates,
so the absolute errors there sum to $o(1)$. By the formula
with $A=\Omega_y$ and a Gaussian Riemann sum, the main
terms there sum to $d(y)\int_{-M}^M\varphi(q)\,dq+o(1)$.
The total probability of a finite visit tends to $d(y)$.
Thus the actual tail mass vanishes on letting $X$ and then
$M$ tend to infinity. The same holds for the main terms
outside the window by boundedness of $\Omega_y$ and the
Gaussian tail. These two masses bound the remaining sum of
absolute errors. This proves both asserted error estimates.

## Starting points at central dates

We specialize the argument of `conditional_start_law` in
`paper/parts/p04_backward_tree/conditional_starts.tex`.
For fixed $0<a\le1$, applying the date estimate at $aX$ gives
$$
 \frac{b_v C_H(aX)}{d(y)X}
       =a\,p_H\Omega_y(H-v-\log_2a)+o(1)
$$
uniformly over central dates. Indeed $v$ changes by $\log_2a$,
the scale ratio tends to one and the standardized date changes
by $O_{a,M}(v^{-1/2})$. At $a=1$ the main term is at least
$\varphi(M)(\ln3)/2$, proving eventual occurrence throughout
the window. Divide by the estimate at one. If $H-v\to s$
modulo $\theta$, continuity gives $F_s(a)$ on the card.
This function is continuous also at zero by boundedness of
the profile, and periodicity gives $F_s(a/3)=F_s(a)/3$.

For a growing consecutive block $I$ of central dates, sum the
two estimates before dividing. The errors are $o(|I|)$ against
a denominator of order $|I|$. The weighted averages of
$\Omega_y(z-\log_2a)$ and $\Omega_y(z)$ both tend to one by
the preceding rotation argument. The resulting distribution
function tends to $a$, giving the uniform limit.

## Singularity at one phase

Let $\xi_s$ be the law of $[s-h]_\theta$ for $h\sim\nu$.
The circle isometry $h\mapsto[s-h]_\theta$ preserves atomlessness,
singularity and exact dimension one. Draw $q\in[0,\theta)$
with probability measure $f(q)\,d\xi_s(q)/\Omega_y(s)$,
and independently draw $J$ with probabilities
$\Pr(J=j)=(2/3)3^{-j}$ for $j\ge0$. Put
$$
 U=2^q3^{-J-1}.
$$
For each $j$ the value $u_j=2^q3^{-j-1}$ has weight
$(\ln3)u_j/\Omega_y(s)$ against $d\xi_s(q)$. Except at the
null tie $q=[\log_2 a]_\theta$, the largest $u_j\le a$ is
$a\,2^{[q-\log_2a]_\theta}/3$. The geometric sum of weights
below the cutoff is therefore $a f(q-\log_2a)/\Omega_y(s)$.
Integrating gives $\Pr(U\le a)=F_s(a)$.

The weight $f(q)/\Omega_y(s)$ is bounded above and away
from zero. For $0<q<\theta$, sufficiently small balls in
the circle agree with those on the line. At fixed $j$ the
map $q\mapsto u_j$ is bi-Lipschitz from the real interval
$(0,\theta)$ onto $(3^{-j-1},3^{-j})$. These intervals are
disjoint and their endpoints and zero have no mass. Inside
each interval sufficiently small balls meet only that copy
of the measure, so exact dimension one passes to the law of
$U$. The copies are atomless and carried by null sets.
The resulting law is therefore singular continuous.

## Necessity of phase convergence

Every phase limit point gives a subsequence with the law
just derived. Suppose two phases give the same law. Setting
$a=2^{-r}$ in the two distribution functions gives
$$
 \frac{\Omega_y(s+r)}{\Omega_y(s)}
     =\frac{\Omega_y(t+r)}{\Omega_y(t)}
                        \qquad(0\le r\le\theta).
$$
Integrating over $r$ and using mean one gives
$\Omega_y(s)=\Omega_y(t)$. Thus $s-t$ is a period and the
two phases coincide on the circle by the least period result.
If the conditional laws converge, all phase limit points must
therefore agree. Compactness of the circle forces phase
convergence, completing the converse.
