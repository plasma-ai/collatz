---
name: theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_proof
desc: |
  Compare information with a running minimum, restart at an
  intermediate height and retain the first correction to the
  Gaussian clock.
tags: []
sources: []
created: 2026-12-17T22:23:46Z
updated: 2026-12-17T22:23:46Z
---

# theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_proof

[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|notation of the statement]].
All estimates involving a free date below are uniform in
that date. Put $Y_i=T^iX$, $h=Y_M$ and $p=p_{Y_t}(t)$.
Thus $S_t(1+\delta)=\mathbb E p^\delta$.

## The tilted site and its date

Write $D$ for the sites attaining their tilted minimum at
zero. Then $M$ is the first visit to $D$. Every earlier
date has a strictly smaller tilted value ahead. Also
$M\le128(b+2)$. For each $i\le M$, with $J_i$ the count of
odd departures before $i$,
$$
             \log_2 Y_i=b-i+\theta J_i+O(1).                    \tag{6}
$$
Indeed at $j<M$ the state exceeds $2^{(M-j)/128}h$, so the
logarithms of the factors $1+1/(3Y_j)$ at odd departures
have bounded sum.

In octave $[2^j,2^{j+1})$, a site of $D$ has at least
$127j/(128\theta)-O(1)$ odd departures through $j$ steps.
Its states up to then are at least $2^{127j/128}$, so the
same bounded correction argument applies. Parity words of
length $j$ are in bijection with residues modulo $2^j$
by successive lifting. Since the binary entropy at
$127/(128\theta)$ is below $0.96$, there are $O(2^{0.96j})$
such sites.

Apply [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
(1) to $D$. For a probability $\pi$ on $D$,
$$
 \Pr(h=y,M=m)=\pi(y)\phi((m-N)/R)/R+e(y,m),
 \qquad
 \sum_y\left(\sum_m|e(y,m)|+R\sup_m|e(y,m)|\right)
                  \ll R^{-3/4}.                               \tag{7}
$$
The exact normalizing factor changes the weights by
$1+O(2^{-b})$. This proves the joint convergence asserted
in the statement. The same $\pi$ is the limit in total
variation for uniform initial intervals, so its mass on
any invariant set is that set's density. Every component
has positive density by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at a downstream odd site prime to three. Such a site is
obtained by removing powers of two and taking an odd return.
Consequently $\xi=0$ precisely when there is no escape.

## The information estimate

For $i\le Cb$ and $H_i=j$ there are $O_C(b2^j)$ possible
values of $Y_i$, by specifying the minimizing site and date.
Each joint cell $(H_i,Y_i)=(j,y)$ has mass
$O_C(b^2 2^{-j})$. In fact for fixed $J_i$ the product
formula confines $\log_2 X$ to an interval of length
$O_C(b2^{-j})$, since every factor in the correction has
logarithm $O(2^{-j})$. Its mass costs
$O_C(b2^{-j}+2^{-b})$. Sum over counts and use $j\le b+1$.

If the full mass at an endpoint is below $2^{-j-v}$ use
the support bound. Above $2^{v-j}$ there are at most
$2^{j-v}$ endpoints, so use the cell bound. Summing over
the $O_C(b^2)$ choices of date and octave proves (3).
Integration starting at $4\log_2 b$ gives the asserted
mean bound.

## Deviation estimates

For $u\ge0$,
$$
 \Pr\left(|gM-b|+
     \max_{i\le M}|\log_2 Y_i-b+gi|>u\sqrt b\right)
                   \ll e^{-c u^2}.                            \tag{8}
$$
Here and below $c>0$ in a tail estimate denotes an
absolute constant. To see this, remove $r$ initial halvings,
where $\Pr(r>v)\ll 2^{-v}$ for $v\ge0$. Given $r\le b/4$,
the law of the odd part is dominated at constant cost by
uniform odd integers on $(2^B/5,2^B)$ with $B=b-r+2$.
The tilted values decrease through the initial halvings.
Apply [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]
(3) with one prescribed odd bit, no trits and auxiliary
height $2^{B/2}$. With parameter $w$ between $\sqrt B$ and
$B$, outside mass $O(\exp(-c w^2/B))$, the minimum site's
log is $O(w)$ and $|J_i-i/2|\ll w+r$ through $M$.
Use (6) at all these dates, in particular at $M$.
Take $w$ a sufficiently small constant times $u\sqrt b$
and discard $r>\min(b/4,w)$. This gives (8) for $u$
above a large constant up to the deterministic limit
$O(\sqrt b)$, taking the constant in $w$ small enough.
Smaller $u$ are trivial. The same argument works with
$b$ replaced by $B$ for uniform starts on $(2^{B-1},2^B]$.

In particular $\sup_{i\ge0}|H_i-(b-gi)_+|$ has the same
tail at scale $\sqrt b$. Through $M$ take running minima,
and later use $0\le H_i\le\log_2 h$.

Also $\Pr(h=y)\ll1/y$. The site $y$ is odd since an even
site decreases at the next tilted step. After the initial
halvings the arrivals are strict in the sense of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]].
Difference (2) there across the factor-three interval of
possible odd parts, truncating below $y$ and including
$y$ directly when needed. This costs $O(1/y)$, to be
multiplied by $2^{-r}$ and summed over $r$.

## Restart before the minimum

Let $B$ be an integer with $(\ln b)^4\le B\le b^{3/4}$.
Write $r$ here for first entrance into $[1,2^B]$.
Outside probability smaller than every inverse power of $b$,
$$
 r\le M,\quad g(M-r)=B+O(\sqrt B\ln b),\qquad
 H_i=g(M-i)+O(\sqrt B\ln b)\quad(r\le i\le M).                  \tag{9}
$$
Indeed $r>M$ requires $h>2^B$ and costs $O(2^{-0.04B})$
by the site estimates. On $r\le M$, the entrance state
lies in $(2^{B-1},2^B]$, with $H_r=B-1$ or $B$.
Summing the cell bound over both values and dates shows that an
exceptional fraction $f$ of that octave costs $O(b^3 f)$.
Apply (8) there with $u=\ln b$. The restarted minimum
has date $M-r$. Earlier states before entrance exceed
$2^B$, so taking running minima gives (9).

Take $B=\lfloor b^{2/3}\rfloor$. Equations (7) and (9)
put any fixed compact range of standardized dates after
$r$ with probability tending to one. Beyond $M$ use
$H_i\le H_M$. Thus (3) and (9) give the stated profile in
supremum norm. For bounded standardized dates the maximum
of $H_i/R$ has Gaussian tails by (8). By (3) the maximum
discrepancy divided by $R$ has bounded exponential moments
of each fixed order for all sufficiently large $b$.
Cauchy-Schwarz gives uniform integrability for (4), which
follows from (7) and the profile.

## After arrival

Let $A=\{M\le t\}$ and $E=\{X\text{ escapes}\}$. Write
$W=-\ln p/\ln R$. We claim, for fixed $s>0$,
$$
 \mathbb E[1_A|W-1_E|^s]=o(1),\qquad
 \mathbb E[1_A(Rp)^{-0.02}]\ll1 .                            \tag{10}
$$
For the second estimate, replace $p$ on $A$ by the
probability of the individual pair $(h,M)$, which can only
increase this negative power. In the group
$\lfloor\log_2 h\rfloor=j$, $\lfloor|M-N|/\sqrt b\rfloor=l$
there are $O(2^{0.96j}R)$ pairs. Their total probability
is $O(\min(2^{-0.04j},e^{-c l^2}))$ by (8) and the site
estimates. With $q=0.98$, concavity bounds the group
contribution by
$$
 O\left(2^{0.96j(1-q)}\min(2^{-0.04j},e^{-c l^2})^q\right).
$$
Taking the geometric mean inside this minimum leaves a
negative exponent $0.0192-0.0196$ in $j$, giving summability.

On $A\cap E$, each head reaches a given endpoint at most
once. Its arrived mass summed over heads at that endpoint
is $O(1/R)$ by (7). Therefore $A\cap E$ with $Rp>e^u$
costs $O(e^{-u})$ by counting endpoints. The other tail
follows from the second bound of (10). Thus $W$ tends to
one there in probability. On $A\setminus E$ keep finitely
many heads at arbitrarily small probability cost using (7).
Their combined forward range is finite. For any $\eta>0$
the probability of observing any of these sites with
$p<R^{-\eta}$ vanishes. Thus $W$ tends to zero on this
part. The second estimate gives uniform integrability of
every fixed power on $A$, proving (10).

For $t\ge5b$, the complement of $A$ costs $O(e^{-c b})$
by (8), while $-\ln p=O(b)$ by the initial weights.
This gives the late information assertion. Also
$\exp(\epsilon W\ln R)$ is uniformly integrable on $A$
for $\epsilon\ln R$ bounded, by the second estimate of
(10), and the omitted part still costs $o(1)$. This proves
(5).

## The two terms near order one

For (2) put $v=\delta\ln R$ and $D_b=\min(1,v)+1/(R\delta)$.
In particular $D_b\gg a$. On $A$, (10) gives
$$
 \mathbb E[1_A p^\delta]
   =\Phi(z)[1-\xi(1-e^{-v})]+o(D_b).                           \tag{11}
$$
For bounded $v$ the exponential on the nonnegative axis
has Lipschitz constant $v$ in $W$, so the replacement by
$1_E$ costs $o(v)$. The Gaussian mesh in (7) costs
$O(R^{-3/4}+1/R)=o(a)$, also when restricted to escaping
heads. For $v\to\infty$ the escape term tends to zero by
(10). For the periodic part, retain finitely many heads
as before. On their finite range the expected deficit
$1-p^\delta$ tends to zero since
$\sup_{0\le p\le1}p(1-p^\delta)=O(\delta)$. These cases
suffice by passing to subsequences.

For the part before $M$ first suppose
$\delta\le(\ln b)^{-5}$. Use
$B=\lceil(\ln b)^2/\delta\rceil$ in (9), which is in
range since $R\delta\to\infty$. Then
$\delta\sqrt B\ln b=o(1)$. By (3) the maximum information
error through $128(b+2)$ is at most $8\log_2 b$ except on
probability $O(b^{-4})$. For $t<r$ both $p^\delta$ and
$2^{-\delta g(M-t)}$ are negligible there by
$\delta B\ge(\ln b)^2$. For $r\le t<M$ they have ratio
$1+o(1)$ by (9). Hence, up to a relative $o(1)$ and an
additive $o(a)$, the prearrival expectation equals, by (7),
$$
 \sum_{k\ge1}e^{-\lambda k}\frac{\phi(z+k/R)}R
 =\frac{\phi(z)}{R\lambda}
      +O(R^{-1}+(R\lambda)^{-2}),\qquad
               \lambda=\delta g\ln 2 .
$$
This uses the geometric series and bounded derivative of
$\phi$. The error is $o(D_b)$. For larger $\delta$, bound
the prearrival part by monotonicity at $(\ln b)^{-5}$.
It and the displayed main term are then $o(a)$.

Adding (11) proves (2). In $4S_t(1+2d)-S_t(1+d)-3S_t(1+3d)$
the leading terms cancel since $4-1-3=0$, and the
prearrival terms cancel since $4/2-1-3/3=0$. The result
is $2a\xi\Phi(z)+o(a)$, giving (1) at $z=0$.

## Removing transient delays

For (12) we need errors $o(u)$ in two power sums.
Replace each sum by that on the subprobability already
arrived at $N$. At any endpoint $y$, the prearrival part
costs $O(1/R)$ in mass, since $Y_N=y$ and $M>N$ force
$M=N+M(y)$ with $M(y)$ the tilted minimum date from $y$.
Use the date cap in (7). On endpoints of full mass above
$1/(Ru^2)$ this costs $O(u^2)$ in total. On all others
the entire sum of powers costs at most $(Ru^2)^{-u}=o(u)$.
This proves the replacement by bounded derivatives.

Now take a head with law $\pi$ and an independent standard
normal $V$. For $V\le0$ display the head after
$\lfloor -RV\rfloor$ steps. Discard the other draws.
Denote the masses by $w_y$. This costs $O(R^{-3/4})$
in first norm by (7), since integrating the Gaussian in
mesh cells costs $O(1/R)$ by integrability of $\phi'$.
The powers have uniformly bounded derivatives on $[0,1]$
and $R^{-3/4}=o(u)$. Consequently
$$
 B_b=\sum_y w_y w_y^u(1-w_y^u)/u+o(1).
$$

Nonperiodic sites have $w_y\ll1/R$ since each head gives
at most one date. Together they contribute
$O(R^{-u}/u)=o(1)$. Each site on a fixed cycle has mass tending to
$d_C/(2\ell_C)$. For each fixed head in its component,
ignore its finite entry delay at vanishing cost. Summing
Gaussian cells in each residue class modulo the period gives
the same limit $1/(2\ell_C)$ by Riemann sums. Sum over
heads by domination. Since $w^u(1-w^u)/u\to\ln(1/w)$
locally uniformly for $w>0$, this gives the summand of $H$.

For every cycle the contribution is nonnegative and at most
$m_C\ln(\ell_C/m_C)$, by $w^u(1-w^u)/u\le\ln(1/w)$
and concavity of entropy, where $m_C$ is the total mass on
its sites. This upper bound increases on $[0,d_C/2]$
since $\ell_C\ge2$, and $m_C\le d_C/2$. Use domination
if $H$ is finite, Fatou otherwise. The limit for $S_1$
follows directly from (2), proving (12).

The only cycle of period at most two is $1,2$ by direct
substitution. Subtracting $(D_0/2)\ln(4/D_0)$ leaves
$\frac12\sum_C d_C\ln(\ell_C D_0/(2d_C))$. Each extra cycle
contributes at least $\frac12 d_C\ln(3/2)$, proving the
claims since every component has positive density.
