---
name: theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks/_proof
desc: |
  Express each law by a progression of scales. Isolate each
  scale and average over a proposed progression to recover its
  weight. For sharpness use the Möbius function to cancel signed
  progressions with relatively prime clock costs.
tags: []
sources: []
created: 2026-12-22T07:32:07Z
updated: 2026-12-22T07:35:29Z
---

# theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks/_proof

***

For [[theory/models_computation/tao_power_rate/L14175_identifying_mixtures_of_clocks/_index|L14175]]
we first write the conditional laws using a common family of
measures indexed by a real scale parameter. Parts (1) and (2)
use a Borel test for each scale. Part (3) constructs a signed
sum vanishing at every scale. The label `decode_carrier` refers to
`paper/parts/p02_two_starts/decoding_first_visits.tex`. Other labels
beginning with `decode_` refer to
`paper/parts/p02_two_starts/clock_mixtures.tex`.

## The measures at individual scales

Fix $y$ as on the card. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the weak limit $\mu_y$ exists, has positive mass $d(y)$ and
is atomless with compact support in $(0,1]$. We can use an
absolute $D_*>0$ with $\lambda_y([D_*,1])=1$. Indeed
`lemma_reciprocal_bound_distinct_sites` in
`paper/parts/front_matter/conventions_and_engines.tex` at
cutoff one bounds the sum of reciprocals of sites above one
on any distinct orbit segment by an absolute constant $C$.
A repetition on a first visit would imply an earlier visit.
Multiplying the step ratios therefore gives
$$
 -\ln D_x^{(y)}
   =\sum_{\substack{0\le i<t_y(x)\\ T^ix\ {\rm odd}}}
            \ln\left(1+\frac1{3T^ix}\right)
   \le\frac{C+1}{3}.
$$
The extra one covers a departure from one. The bound
$D_x^{(y)}\ge D_*=\exp(-(C+1)/3)$ passes to the weak limit.

Let $S_r$ denote the image under multiplication by $r>0$.
For $t\in\mathbb R$ set
$$
 \beta_t(dx)=x\mathbf1_{(0,1)}(x)(S_{2^{-t}}\lambda_y)(dx),
 \qquad m=\int u\,d\lambda_y(u)>0 .
$$
For $t\ge0$ the mass is $2^{-t}m$, including $t=0$ by
atomlessness. Negative $t$ may also contribute.

Put $Q=2^P$, $\Omega=\Omega_{y,P}$ and
$\Lambda(P,z)=-z+P\mathbb Z$. We derive `decode_scales`,
$$
 F_{P,z}=\frac{P\ln 2}{\Omega(z)}
                \sum_{t\in\Lambda(P,z)}\beta_t .
 \tag{1}
$$
For $0<c\le1$ and fixed $u$, the candidate points are
$2^{z-nP}u$ for $n\in\mathbb Z$. Off the countable set of
$u$ for which some point equals $c$ or $1$, the largest
point at most $c$ is
$c\,2^{[z+\log_2 u-\log_2 c]_P}/Q$. The others decrease
in ratio $1/Q$. Thus the sum of their weights, including
the largest, is
$$
           \frac{c}{Q-1}\,2^{[z+\log_2 u-\log_2 c]_P}.
$$
Integrating over $u$ and multiplying by $P\ln 2/\Omega(z)$
gives the distribution function on the card, whose value
at $c=1$ is one. The excluded set is null. This also gives Borel
dependence on $z$ for every Borel event, by integrating the
weighted indicators of the candidate points in that event.

## A single test for all phases

Use the finite-place rational Subspace Theorem through the
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|single Borel test in the proof of L14174]],
which proves the existence of a test as in `decode_carrier`.
It supplies a Borel set $E_y$ with
$$
 \lambda_y(E_y)=1,\qquad (S_r\lambda_y)(E_y)=0
                            \quad(r>0,\ r\ne1).
 \tag{2}
$$
Pairwise singularity alone would give separate sets for
the different ratios. The proof there gives sets $E_j$ with
$\lambda_y(E_j^c)\le 2^{-j}$ and $(S_r\lambda_y)(E_j)\le2^{-j}$
throughout $1/j\le r\le j$, $|r-1|\ge1/j$. Every fixed
alternative ratio eventually lies in this range. Summability
gives (2) for $E_y=[D_*,1]\cap\liminf_j E_j$.

Each $\beta_s$ is carried by $2^{-s}E_y$ and gives zero
mass to $2^{-t}E_y$ for $t\ne s$, since membership before
weighting requires $2^{t-s}u\in E_y$. For fixed $P$ put
$$
 A_z=(0,1)\cap\bigcup_{t\in\Lambda(P,z)}2^{-t}E_y .
$$
Distinct phases give disjoint progressions. By (1) and (2),
$F_{P,z'}(A_z)=\mathbf1_{\{z'=z\}}$. The set $A_z$ and
its complement prove (1) of the statement. For any Borel
mixture of phases at this clock, restriction to $A_z$ thus
leaves exactly the atom weight at $z$ times $F_{P,z}$.
At different clocks the laws at phase zero share a positive
multiple of $\beta_0$.

## Recovering the weights

Allow a Borel probability $w$ on the pairs for the moment,
with $M_w=\int F_{P,z}\,dw(P,z)$. Write
$$
 c_w(P,z)=w\{(P,z)\}\frac{P\ln 2}{\Omega_{y,P}(z)} .
$$
For each $t>0$, (1) and (2) give `decode_lattice`,
$$
 H_w(t):=\frac{M_w(2^{-t}E_y)}{2^{-t}m}
       =\sum_{(P,z):\,t\in\Lambda(P,z)}c_w(P,z) .
 \tag{3}
$$
Indeed only the phase $[-t]_P$ contributes for each clock.
There are countably many clocks, so the right side depends
only on the atoms of $w$.

Fix any pair $(P_0,z_0)$, even one of zero weight. Average
$H_w(t)$ over $0<t\le R$ in $\Lambda(P_0,z_0)$. Its own
coefficient occurs at each of the $R/P_0+O(1)$ points.
Every other pair contributes at most once. For different
clocks, two intersections would make the period ratio
rational. But $\theta-1$ is irrational since positive
powers of two and three cannot coincide. Thus a rational
ratio forces proportionality of the two integer cost pairs.
Coprimality makes them identical, also when a cost vanishes.

At each contributing pair we have
$$
 \frac{P\ln 2}{\Omega_{y,P}(z)}
        \le\min(2^P-1,2^t/m).
$$
The integrand in the profile is at least one. Also the
single term at $t$ in (1) has mass at most one. Hence the
average minus $c_w(P_0,z_0)$ is nonnegative and bounded
for large $R$ by
$$
 \frac{C_{P_0,y}}R\sum_{P,z}2^{\min(P,R)} w\{(P,z)\}.
$$
Here the sum runs over atoms. Each factor
$2^{\min(P,R)}/R$ tends to zero and is bounded by $2^P/P$
for $R\ge2$. For $P\le R$ this is immediate, and for
$P>R$ use monotonicity of $2^s/s$ on $[2,\infty)$.
For the countably supported $w$ of part (2), $I_1(w)<\infty$
therefore gives convergence of the average to $c_w(P_0,z_0)$
by dominated convergence.

If $M_{w'}=M_w$, the same average is at least $c_{w'}(P_0,z_0)$
by positivity, without any moment bound on $w'$. This gives
$c_{w'}\le c_w$ at every pair. A strict inequality at one pair
would make the right side of (3) strictly smaller at any
positive $t$ of its progression. The sums there are finite
by the left side. Thus all atom masses agree. They exhaust
the mass of $w$, leaving no diffuse part for $w'$. This proves
part (2), even for a Borel competitor.

The same proof works if $S(R)=\sum_{P\le R,z}2^P w(P,z)=o(R)$.
Indeed the sum before division by $R$ is $S(R)$ plus a tail
bounded by $\sum_{j\ge0}2^{-j}S(R+j+1)$, by grouping
$R+j<P\le R+j+1$. For any $\epsilon>0$ and all large $R$
the tail is at most $\epsilon\sum_{j\ge0}2^{-j}(R+j+1)=O(\epsilon R)$.

## Canceling progressions

For part (3) choose $L\ge1$ with $2^{-L}<D_*$. For $s\ge1$
and $\tau>1$ write
$$
 R_{P,s}=\sum_{\ell\ge1}\delta_{s+(\ell-1)P},\qquad
 \|\rho\|_\tau=\int_{[1,\infty)}v^{-\tau}\,d|\rho|(v).
$$
For a sum of signed atoms we combine coefficients at each
point before taking absolute values in this norm.

For (3) we only need the powers $P^{-\sigma}$, $\sigma>1$.
We give an elementary construction for that range. The
stronger `decode_progressions` in the paper uses two averages
and a bound on rational approximation. Here we seek countably many
nonzero real coefficients $A_i$ of both signs, with the sign
determined by the allowed period $P_i$ alone, such that
$1\le s_i<P_i-L$ and
$$
 \sum_i A_i R_{P_i,s_i}=0,\qquad
 \sum_i |A_i|2^{P_i-s_i}P_i^{-\sigma}<\infty
                                    \quad(\sigma>1).
 \tag{4}
$$
The first sum will converge absolutely in each $\|\cdot\|_\sigma$.
Multiplying both costs of a clock by $k>1$ loses coprimality.
We adjust the odd cost and average to control the error this
causes in the divisor sum.

### One signed atom

Fix an integer $M\ge2$ and a real $C_0\ge0$. Take a prime
$D>M$ and define
$$
 h_1=0,\qquad h_k=D\prod_{1\le\ell\le M/k}(k\ell-1)
                                  \quad(2\le k\le M).
$$
To expand $e\delta_t$ with $e\in\{-1,1\}$ and $t\ge1$, take
the least integer $B>t+L+C_0$ congruent to $e$ modulo $D$.
For integers $n\ge0$ put
$$
 q_n=B+nD+\theta-1,\qquad
 s_{kn}=t+(k-1)q_n,\qquad P_{kn}=kq_n+h_k .
$$
The costs are $k$ and $b=k(B+nD)+h_k$. For $k>1$ all factors
of $h_k$ are prime to $k$, so $\gcd(k,b)=1$ in every case.

Let $\mu(k)$ be the arithmetic Möbius function, zero on
multiples of prime squares and $(-1)^r$ on products of $r$
distinct primes, including $\mu(1)=1$. With $N$ a positive
integer to be fixed, define the remainder by
$$
 e\delta_t=\frac eN\sum_{n=0}^{N-1}\sum_{k=1}^M
                      \mu(k) R_{P_{kn},s_{kn}}+\rho .
 \tag{5}
$$
For $d=k\ell$ the $\ell$th point is
$$
 s_{kn}+(\ell-1)P_{kn}
       =t+(d-1)q_n+(\ell-1)h_k\ge dt .
$$
The terms with $d=1$ give exactly $e\delta_t$. Thus $\rho$
is supported on $[2t,\infty)$. For any $\tau>1$ the sum
of the norms of the weighted progressions in (5) is at most
$$
 t^{-\tau}\sum_{k,\ell\ge1}(k\ell)^{-\tau}
       =\zeta(\tau)^2t^{-\tau}.
$$

For $2\le d\le M$ the point is $t+(d-1)q_{n+r}$, where
$$
 r=r_{k\ell}=\frac{(\ell-1)h_k}{D(d-1)}
                   \in\mathbb Z_{\ge0}.
$$
Indeed $r=0$ for $k=1$, and otherwise $d-1$ occurs in
the product defining $h_k/D$. Replacing $n+r$ by $n$ in
the average changes at most $2r$ end terms, costing at
most $2rt^{-\tau}/N$ in norm. At each $d$ the unshifted
averages cancel since
$$
 \sum_{k\mid d}\mu(k)=\prod_{p\mid d,\ p\ {\rm prime}}(1-1)=0 .
$$
Choose $N>8\sum_{2\le k\ell\le M}r_{k\ell}$. The end
terms and the tail give
$$
 t^\tau\|\rho\|_\tau\le\frac14+\sum_{k\ell>M}(k\ell)^{-\tau}.
 \tag{6}
$$
The sum tends to zero as $M\to\infty$ for every $\tau>1$.

For $0\le n<N$ we have $B\le t+L+C_0+D$, so
$$
 L<P_{kn}-s_{kn}=q_n-t+h_k\le C,\qquad
 C=C_0+L+DN+\theta-1+\max_{k\le M}h_k .
$$
Since $P_{kn}>s_{kn}\ge t$ and the absolute coefficients
in (5) sum to at most $M$, their contribution to the
second sum of (4) is at most $M2^C t^{-\sigma}$.

### One construction for all exponents

Use stages $j=1,2,\ldots$ with $M_j=j+1$, choosing $D_j,N_j$
as above. Start with $C_0=0$. At stage $j$ use $C_{j-1}$
as the input bound and call the output $C_j$. These choices
are independent of $t$ and $e$. Choose increasing thresholds
$1=T_1<T_2<\cdots$ tending to infinity with
$$
 M_j2^{C_j}\le T_j^{1/j}\qquad(j\ge2).
$$
Use stage $j$ at points $T_j\le t<T_{j+1}$.

Expand the two terms of $\delta_1-\delta_1$ separately.
At each generation expand each remaining $c\delta_t$ by
(5) with $e=\operatorname{sgn}(c)$, multiplying by $|c|$.
Keep the progressions with nonzero coefficients. Combine
coincident points within each remainder and pass its nonzero
atoms to the next generation.

**The sign at a clock.** Irrationality of $\theta-1$ makes
$P=k(\theta-1)+b$ determine both integers $k,b$. Since
$q_n>t+L+C_{j-1}$ and $q_n-t+h_k\le C_j$,
$$
 T_j+C_{j-1}<q_n+h_k/k=P/k<T_{j+1}+C_j .
$$
The intervals for different stages are disjoint. Thus $P$
determines $j$. Now $b\equiv ke\pmod{D_j}$ since $D_j$ divides
$h_k$. The prime $D_j>M_j\ge k$ is odd, so the residues
$k,-k$ are distinct and determine $e$. The coefficient has
sign $e\mu(k)$, hence the sign is fixed by $P$ regardless
of the starting point or generation. Both signs occur for
$k=1$ in the initial expansions.

**Convergence.** Fix any $\sigma>1$ and put $\tau=(1+\sigma)/2$.
For all sufficiently large $j$ the right side of (6) is at
most $1/2$ and $1/j\le\sigma-\tau$. Then each unit expansion
at stage $j$ has remainder norm at most $t^{-\tau}/2$ and
contributes at most
$$
 M_j2^{C_j}t^{-\sigma}\le t^{1/j-\sigma}\le t^{-\tau}
$$
to the second sum of (4). At the finitely many earlier stages
this contribution is bounded by a constant times $t^{-\tau}$,
and the remainder norm by $(1+\zeta(\tau)^2)t^{-\tau}$.

Let $B_g$ sum $|c|t^{-\tau}$ over incoming atoms at generation
$g$, starting with $B_0=2$. Every such $t$ is at least $2^g$.
Thus each $B_g$ is finite by induction, and eventually
$B_{g+1}\le B_g/2$ by the bound on the combined remainders.
Consequently $\sum_g B_g<\infty$. This proves the cost bound
in (4). The sum of the norms of all weighted progressions is
at most $\zeta(\tau)^2\sum_g B_g$ at exponent $\tau$, hence
also finite at exponent $\sigma$. Summing (5) through any
generation leaves remainder norm at most the next $B_g$.
It tends to zero. Since the two initial atoms sum to zero,
this proves (4) for the family chosen before fixing $\sigma$.

## Two probability laws

Replace each $\delta_t$ in (4) by $\beta_t$. This operation
is bounded from the weighted norm at exponent two to total
variation, since $m2^{-t}=O(t^{-2})$ for $t\ge1$. For
$1\le s<P-L$, the progression $\Lambda(P,[-s]_P)$ is
$s+P\mathbb Z$. Its term at $s-P$ and all earlier terms
vanish because $2^{P-s}D_*>1$. Thus (1) and the total
mass of the remaining terms give
$$
 \sum_{\ell\ge0}\beta_{s+\ell P}
       =\frac{m2^{-s}}{1-2^{-P}}\,F_{P,[-s]_P}.
$$
Cancel the common positive factor $m$. With
$z_i=[-s_i]_{P_i}$ we obtain
$$
 \sum_i b_i F_{P_i,z_i}=0,\qquad
 b_i=\frac{A_i2^{-s_i}}{1-2^{-P_i}} .
$$
The coefficients are absolutely summable by the total
variation bound on the substituted progressions. Since
$P_i>s_i+L\ge2$, for every $\sigma>1$ we have
$$
 \sum_i |b_i|\frac{2^{P_i}}{P_i^\sigma}
 \le 2\sum_i |A_i|2^{P_i-s_i}P_i^{-\sigma}<\infty .
$$
Taking total masses shows that the positive coefficients and
the magnitudes of the negative ones have the same finite sum.
It is positive since both signs occur. Divide each part by
that sum, adding weights at equal pairs. The resulting
probabilities give equal mixtures and use disjoint clocks by
the sign calculation. This proves (3). Only $L$ used the
correction bound, which is absolute, so the two probabilities
are independent of the target.
