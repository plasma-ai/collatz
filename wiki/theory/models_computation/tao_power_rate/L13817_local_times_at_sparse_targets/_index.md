---
name: theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets
desc: |
  The first visit to a sparse set has a Gaussian time
  law shifted by the remaining shortcut steps. The error
  is summable over sites and dates. The largest first-visit
  mass over single sites tests convergence.
tags: []
sources: []
id: L13817
statement: |
  For shortcut T, fix C>=1, 0<d<=1 and take any A with
  |A intersect [1,X]|<=C X^(1-d) for X>=1. Adjoin the sites
  minimizing their own tilted orbit 2^(j/128) T^j x at j=0.
  The law of the first site z in this union has a limit pi_A
  for uniform positive starts through X as X tends to infinity.
  Put theta=log2(3), gamma=1-theta/2, sigma=theta/(2 gamma),
  N=floor(b/gamma), B=sqrt(N). Weight positive integer starts
  2^b<x<=3*2^b by 1/(x ln 3). For each y in A and integer m,
  approximate the mass first hitting A at y at time m by summing
  pi_A(z) times the normal density at m with mean N+t and
  deviation sigma B over z first hitting A at y at time t.
  The absolute errors summed over y,m plus B times the sum over
  y of their suprema in m are O_(C,d,e)(B^(-1+e)) for every
  0<e<1 as integer b tends to infinity, uniformly in A.
  For singleton targets at m=N, the largest mass multiplied by
  sigma B sqrt(2 pi) tends to the largest component density.
  This is one iff all positive starts reach one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13790]
created: 2026-12-13T01:58:34Z
updated: 2026-12-13T01:58:34Z
---

# theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof|_proof]]: Keep the first target during
  the stopped comparison. Integrate the starting height over
  one period and retain the full time from the first site.

***

**At a single date, the largest first-visit mass over all
positive targets recovers the largest component density.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Put
$$
 D=\{z:2^{j/128}T^j z\ge z\text{ for every }j\ge0\}.
$$
Fix $C\ge1$, $0<d\le1$. Let $A$ be any set of positive
integers with $|A\cap[1,X]|\le C X^{1-d}$ for $X\ge1$.
Write $t_A(x)$ for the first time $T^j x\in A$, starting
at $j=0$, with value infinity on a miss. On a hit write
$y_A(x)$ for the site visited. The first site in $A\cup D$
always exists. Its law for uniform starts through $X$
converges in total variation to a probability $\pi_A$.

For a positive integer $b$ put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \sigma=\theta/(2\gamma),\quad N=\lfloor b/\gamma\rfloor,\quad
 B=\sqrt N,\qquad
 G(m)=\frac1{\sigma B}\varphi\left(\frac{m-N}{\sigma B}\right)
$$
with $\varphi$ the standard normal density. For $y\in A$
and $m\in\mathbb Z$ put
$$
 \begin{aligned}
 p_A(y,m)&=\frac1{\ln3}\sum_{\substack{2^b<x\le3\cdot2^b\\
                    t_A(x)=m,\ y_A(x)=y}}\frac1x,\\
 q_A(y,m)&=\sum_{\substack{z:\ t_A(z)<\infty\\y_A(z)=y}}
                  \pi_A(z)G(m-t_A(z)).
 \end{aligned}
$$
The first sum counts only hits. For $0<\epsilon<1$,
uniformly in $A$,
$$
 \sum_{y,m}|p_A(y,m)-q_A(y,m)|
   +B\sum_y\sup_m|p_A(y,m)-q_A(y,m)|
       \ll_{C,d,\epsilon} B^{-1+\epsilon}.                   \tag{1}
$$
The site and the date of maximum error may vary with $b$.
There is no upper bound on the delay $t_A(z)$ in the second sum.

A component consists of all starts whose paths meet a
given orbit, allowing different times. Write $d_E$ for
its natural density, and $\rho$ for the density reaching one.
Taking singleton sets at the central date gives
$$
 \begin{aligned}
 \sigma B\sqrt{2\pi}\ p_{\{4\}}(4,N)&\longrightarrow\rho,\\
 \sigma B\sqrt{2\pi}\ \max_{y\ge1}p_{\{y\}}(y,N)
               &\longrightarrow\max_E d_E .                  \tag{2}
 \end{aligned}
$$
The second limit equals one if and only if every positive
start reaches one. A lower bound of one on its upper limit
would suffice.

## Standing

The comparison covers first arrivals, sparse targets and
tilted minima in the ledger, theory, research and library.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
keeps two clocks and finds a sharp sparsity condition at
a scale defined using the target and both times. Here the
starting interval is fixed before the target and date are
chosen. The error in (1) is uniform over sets satisfying
the stated power bound. The proof uses the comparison in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
and the tilted minimum of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
It remains open whether the upper limit of the normalized
maximum in (2) is at least one.

## How to verify

Check hits before agreement in both experiments, the
reverse inequalities at the first crossing and the sign
of the boundary term in partial summation. Sum the local
errors using the single first date of each restart before
taking a maximum over targets.

## Roadmap

- [x] Sum the errors with arbitrary delays after the first site.
- [x] Recover the largest component density from a single date.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the matching lower bound.
