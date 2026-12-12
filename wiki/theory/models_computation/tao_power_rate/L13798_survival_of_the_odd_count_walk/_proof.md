---
name: theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_proof
desc: |
  A high point of a nonnegative parity walk permits a
  change of the starting distribution. The cost of a
  missed crossing is summable over all first high points.
tags: []
sources: []
created: 2026-12-12T14:01:16Z
updated: 2026-12-12T14:01:16Z
---

# theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_proof

[[theory/models_computation/tao_power_rate/L13798_survival_of_the_odd_count_walk/_index|..]]

***

Write $T(2x)=x$, $T(2x+1)=3x+2$, $J_i$ for the count of odd
departures in the first $i$ steps, and put
$$
 D_i=2J_i-i,\quad \theta=\log_2 3,\quad \gamma=1-\theta/2,
 \quad C=\sqrt{2\gamma/\pi}.
$$
For $X$ uniform among the first $2^b$ positive integers,
let $A$ require $h+D_i\ge0$ forever or through time $20b$.
Take integers $h,\ell\ge0$ with $h=o(\sqrt b)$, $\ell=o(b)$.
Denote by $U$ the first $\ell$ parity bits, by $G$ the
component of $X$ and by $I$ the indicator of $D_{20b}>b$.
For a word $u$ write $D_i(u)$ for the difference of its
one and zero counts through $i$ bits, and set
$$
 \nu(u)=2^{-\ell}\frac{h+1+D_\ell(u)}{h+1}
                  {\bf1}_{\min_{0\le i\le\ell}D_i(u)\ge-h}.       \tag{1}
$$
Let $\lambda$ be the law of a component drawn according to
natural density, paired with the indicator that it misses one.
This is a probability law by Section 3 of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790]].
Thus the component of a uniform integer up to $Z$ tends in
total variation to the component marginal of $\lambda$ as
$Z\to\infty$. Indeed this holds on each finite subset of the
countable partition and the limiting tail can be made small.

For every function $f$ bounded by one in absolute value we
prove, with error uniform in $f$,
$$
 \frac{\sqrt b}{h+1}\mathbb E[{\bf1}_A f(U,G,I)]
             =C\int f\,d(\nu\otimes\lambda)+o(1).                 \tag{2}
$$

## The initial segment

The sample has exactly fair independent parity bits through $b$
places by binary lifting. Let $W_i=h+D_i$ on that prefix.
The same notation is used for an infinite simple symmetric random
walk started at $h$ in comparisons. Write $\mathcal A_i$ for
survival at nonnegative sites through time $i$. Then
$(W_i+1){\bf1}_{\mathcal A_i}$ is a nonnegative martingale.
The reflection principle and the binomial peak give
$$
 \Pr_w(\mathcal A_i)\ll(w+1)/\sqrt i,\qquad
 \frac{\sqrt i}{h+1}\Pr_h(\mathcal A_i)\to\sqrt{2/\pi}.          \tag{3}
$$
The bound is uniform in $w\ge0$ and the asymptotic holds
also for $h=o(\sqrt i)$, by Stirling's formula on this range.
For example, with $B_i$ the walk from zero, the survival probability is
$\Pr(-w\le B_i\le w+1)$, counting only compatible parities.

Choose $A_0\ge1$ large but fixed and an integer $r\ge1$. Use
$r+1$ checkpoints
$$
       k_i=\lfloor 2^{i-r}b/100\rfloor,\qquad 0\le i\le r.
$$
Stop at the first of them with survival so far and
$W_{k_i}\ge A_0\sqrt{k_i}$. Call this a hit. For fixed $r$ all
of these times are proportional to $b$. There is a number
$p=p(A_0)>0$ such that
$$
 \Pr(\mathcal A_{\lfloor b/2\rfloor},\ \text{no hit})
          \ll (h+1)(1-p)^r/\sqrt b.                             \tag{4}
$$
Indeed weight the surviving paths at a checkpoint by
$(W_{k_i}+1)/(h+1)$. Under these consistent probability laws the
conditional chance of exceeding the threshold at the next
checkpoint is at least $p$. To see this, given a starting
value $w\ge0$ the new walk increments have their fair law
weighted by survival and the factor
$(w+1+\text{sum of increments})/(w+1)$ on survival, zero
otherwise. This is an increasing function of the increments,
of mean one. Hence the probability of every increasing event
is at least its fair probability, by positive association of
independent bits (or induction by conditioning on one bit).
The fair chance of a sum at least $A_0\sqrt{k_{i+1}}$ is bounded
below by the central limit theorem, since the block length is
asymptotic to $k_{i+1}/2$. Now (3) for the remaining time gives
(4). Also
$$
        \mathbb E[(W_k+1){\bf1}_{\rm hit}]\le h+1                \tag{5}
$$
where $k$ is the hit time, by optional stopping at the last
checkpoint if necessary. The total probability of a hit is
$O_r((h+1)/\sqrt b)$ from survival to $k_0$.

## Erasing the prefix at a hit

Given the exact hit prefix of length $k$, let $j=J_k$.
The state is uniform on one class modulo $3^j$ in
$(t,t+2^v]$, where
$$
   v=b-k+\theta j=b-\gamma k+(\theta/2)D_k,\qquad
   0\le t\le(3/2)^k .
$$
In fact each prefix specifies one class modulo $2^k$ and
the image affine slope is $3^j/2^k$. Replace the state by
a fresh uniform integer through $2^v$, leaving $W_k$ as is.
At time $k+d$ where $d=10k$, the upper time range of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
compares the joint laws of the additional odd count
and state to $o(1)$ in total
variation uniformly over these prefixes. Indeed
$\log_2(3^j)/\gamma\le\theta k/\gamma<8k$ and the excess is
at least $2k$, a fixed positive fraction of $v$ for fixed $r$.
The modulus is below $2^{v/2}$. The translation of the full
interval costs $O((1+t)2^{-v})$. Consequently any event
determined by the hit prefix, the count and state at $k+d$
and their future has total error
$o_{r,A_0}((h+1)/\sqrt b)$ over all hits.

To compare survival as well, first ignore the barrier at times
$k<i<k+d$. In either experiment the parity bits from the hit
through time $\lfloor b/2\rfloor$ are exactly fair.
For the replacement this uses $2^v=2^{b-k}3^j$.
Starting at $w=W_k$, the probability
of crossing below zero by time $d$ but staying nonnegative
from $d$ through the remaining comparison to $\lfloor b/2\rfloor$
is at most
$$
 \frac{O(1)}{\sqrt b}\,
  \mathbb E\big[(w+B_d+1)_+
        {\bf1}_{\min_{i\le d}B_i<-w}\big]
 \ll \frac{w+1}{\sqrt b}e^{-c_2 A_0^2}.
$$
Use (3), Cauchy-Schwarz, $\mathbb E B_d^2=d$, reflection and
the binomial tail bound, since $w\ge A_0\sqrt k$ and $d=10k$.
Here $c_2>0$ is absolute. By (5) the total cost of this
temporary deletion on either side is
$O((h+1)e^{-c_2 A_0^2}/\sqrt b)$, **independent
of the number of checkpoints in the leading term**.

## The remaining walk

For a hit prefix use the fresh sample at $v$ and Section 2 of
L13790. That section states the coupling at integer starting
height. Its proof holds unchanged at real $v>R$. The local
comparison in Section 1 is for real heights and the visit
bound in Section 2 is uniform in the starting height.
With independent fair bits from time $k$, continue
the walk $W$. Stop at the first $N\ge k$ with
$$
             b-\gamma N+(\theta/2)(W_N-h)\le R
$$
for large fixed $R$. Given the bits the restart $Y$ is uniform
through $2^{v'}$ where $v'$ is the left side at $N$ and
$R-1<v'\le R$. Continue unused bits independently. For each hit prefix with
$w/\sqrt b$ bounded, $N/b\to1/\gamma$ in probability, by
the maximal inequality for the centered walk. The comparison
errors are $O_L(R^{-L})$ in probability and, on success, at
most $O(b^{1/4})$ in the count up to $N$, with probability
tending to one. The comparison after $N$ is to
$W_N+D_{i-N}(Y)$, with count error $O(R^{1/4})$ and exact
agreement of counts and states beyond $O(R^{1/8})$ more
steps.

The survival condition on the fresh sample can thus be replaced
by nonnegativity of the fair walk from $k$ through
$n_b=\lfloor b/\gamma\rfloor$, at cost $o_b(1)+O_L(R^{-L})$
at fixed $R$. Here are details. Up to $N$ this follows by
the functional central limit theorem. The scaled minimum is
continuous under perturbing the terminal time by $o(b)$ in
probability, and its limiting law has no atom at zero by
Brownian reflection. This argument is uniform on bounded
ranges of $w/\sqrt b$ by taking subsequences with both
$w/\sqrt b$ and $k/b$ converging. After survival the value
$W_N$ also exceeds every fixed bound with probability tending
to one on that event, since the unconditional scaled endpoint
has no atom at zero. For fixed $R$ each of the finitely many
$Y$ has $\inf_i D_i(Y)>-\infty$. Indeed a visitor has bounded
counts after centering, and for a miss
$$
 D_i(Y)\ge (2/\log_2(10/3)-1)i
                  -2\log_2Y/\log_2(10/3)
$$
since every odd departure is at least three. Thus neither
the finite nor the infinite future loses survival except at
the stated cost. The same estimates show that $D_{20b}>b$
holds precisely on a restarted miss, apart from probability
$o_b(1)+O_L(R^{-L})$, since
$(20-1/\gamma)(2/\log_2(10/3)-1)>1$ and $W_N=O_{\Pr}(\sqrt b)$.
Eventual agreement also preserves the component label.
Given the entire fair walk, the restarted component and its
indicator of missing one have law $\lambda$ to within
$o_{R\to\infty}(1)$ in total variation uniformly in the walk.

## Combining the comparisons

Since $\ell=o(b)$ the initial word is known at every hit for
large $b$ at fixed $r$. Use the preceding comparison with
$f$ evaluated on this word and the two labels. The label of
the component can be read from any later state, so it was
retained when erasing the prefix. Restrict first to
$w\le M\sqrt b$. The other hits have probability at most
$(h+1)/(M\sqrt b)$ by (5). Every uniform conditional error
on the restricted hits is multiplied by a probability
$O_r((h+1)/\sqrt b)$ before scaling. At fixed $A_0,r$ let
$b$, then $R$, then $M$ tend to infinity.

Thus the left side of (2) can be replaced by
$$
 \frac{\sqrt b}{h+1}\mathbb E_h
 \left[{\bf1}_{\mathcal A_{n_b}}\int f(U,g,i)\,d\lambda(g,i)\right]
$$
on the fair walk, up to a limiting absolute error of at most
$$
                  O((1-p)^r+e^{-c_2 A_0^2}).
$$
Here (4) discards paths without a hit in both experiments.
Take $r\to\infty$ at fixed $A_0$, then $A_0\to\infty$.

It remains to compute the law on the first $\ell$ bits in
this last expression. The martingale gives total mass one
in (1). Under $\nu$ we have
$$
     \mathbb E_\nu (W_\ell+1)^2=(h+1)^2+3\ell.
$$
Indeed the average of $(z\pm1)^3$ is $z^3+3z$ for $z=W_i+1$,
and a killed step contributes zero to both moments. Sum this
identity along the surviving walk and use the martingale.
Thus $W_\ell/\sqrt b\to0$ in probability under $\nu$.
Relative to $\nu$ the mass on each word in the scaled
expectation has factor
$$
          \frac{\sqrt b}{W_\ell+1}
                    \Pr_{W_\ell}(\mathcal A_{n_b-\ell}).
$$
By (3) this is bounded and tends in probability to $C$.
This proves (2), hence both the probability and the conditional
law by taking first $f=1$ and then arbitrary indicators.

Finally take $h=0$ and keep just the label $I=1$. The limit
is $C(1-\rho)$ for $\rho$ the density reaching one. Any
exception has a positive odd iterate prime to three after
taking the odd part and one odd Syracuse step. Its component
has positive density by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]].
This gives both directions of the zero lower limit test.
