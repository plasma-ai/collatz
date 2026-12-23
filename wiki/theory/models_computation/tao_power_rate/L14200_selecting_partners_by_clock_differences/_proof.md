---
name: theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_proof
desc: |
  Pass from finite entrance marks to independent heads and
  phases. Separate the heads under rotations by cutting at two
  targets. Use extra arms to estimate the reference phase and
  predict the first successful block. Bound the entropy of
  its index by that of a mixture of geometric laws.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
created: 2026-12-22T23:03:44Z
updated: 2026-12-22T23:06:12Z
---

# theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_index|L14200]].
The product law for finite marks gives the probability of
success for any specified set. To attain the entropy bound
using just clock differences we also need the separation
of first-visit measures. Both inputs use the finite-place
rational Subspace Theorem.

## 1. Heads and phases on a fixed list

Write $h(x)$ for the first minimizing date of $2^{t/128}T^t x$
over all $t\ge0$ and $v(x)=T^{h(x)}x$. The minimum exists since
the expression is at least $2^{t/128}$. Restarting at the
minimum shows that $v(v(x))=v(x)$. Call $a$ a head if $v(a)=a$.
Every head is odd since a halving lowers the tilted value.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
the head on a uniform start through $X$ has a limiting law
$\pi$ in total variation. Its support consists of the heads
prime to three. The density of each component $C$ is
$p_C=\pi(C)$ since membership is invariant under $T$.
Every component contains an odd site, whose successor and
all later sites are prime to three. Taking the head from that
successor proves $p_C>0$. The masses sum to one, and
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902]]
gives $\sum_C p_C|\ln p_C|<\infty$.

Let $J_t(x)$ count odd departures before time $t$. Put
$\theta=\log_3 2$, $\xi=\log_3 5$ and work on the circle
$\mathbb T=\mathbb R/\mathbb Z$. With $h=h(x)$ write
$$
 D(x)=\frac{x3^{J_h(x)}}{2^h v(x)}
     =\prod_{\substack{0\le j<h\\T^jx\ \mathrm{odd}}}
          \left(1+\frac{1}{3T^j x}\right)^{-1},\qquad
 U(x)=\log_3(v(x)D(x))=\log_3 x-h\theta\pmod1 .                \tag{2}
$$
The product follows by multiplying the step ratios.
For $1\le s\le h$ the earlier site $T^{h-s}x$ exceeds
$2^{s/128}v(x)$ since ties go to the earliest date. In particular
$|\ln D(x)|\le\frac13\sum_{s\ge1}2^{-s/128}$.

For integer $B\ge2$ let $z_B(x)$ be the first entrance site
in $[1,B]$, or zero on a miss. Extend it by zero to nonpositive
integers. This is a bounded mark since it agrees at $x,Tx$
for $x>B$. On the event $v(x)\le B$ the entrance is no later
than $h$. Starting there at $z=z_B(x)$ gives the same head.
Each factor omitted in passing from $D(x)$ to $D(z)$ comes
from a site above $B$. Thus
$$
 0\le\ln D(z)-\ln D(x)
   \le\frac13\sum_{s\ge1}\min(B^{-1},2^{-s/128})
   \ll\frac{1+\ln B}{B}.                                     \tag{3}
$$
Split the sum at $\lceil128\log_2 B\rceil$.

Fix any finite list of distinct indices $i\ge0$. For the
polynomials $5^i n$ no two slopes have ratio in
$2^{\mathbb Z}3^{\mathbb Z}$. Hence
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives independent copies of the one-start limiting entrance
label at fixed $B$. Replace each label $z>0$ by $(v(z),D(z))$
and zero by a fixed dummy pair. On arm $i$ the upper limiting
probability of $v(x_i)>B$ is at most $5^i\pi((B,\infty))$,
by bounding the count by that for all inputs through $5^i X$.
Thus these approximations have vanishing error as $B$ increases
after the sampling limit.

More precisely the heads are tight on the discrete positive
integers and the products lie in a common compact subinterval
of $(0,1]$. On bounded Lipschitz tests the replacement error
in upper limit tends to zero by (3) and the finite sum of
the head tails. For a single arm any two subsequential limits
agree on these tests since both are approximated by the same
laws as $B$ increases. This gives the same law at every fixed slope.
The product of the approximate marginal limits tends to the
product of these laws. Applying the same error bound to the
whole list proves joint weak convergence to independent copies
of a pair $(V,D)$. This also gives the phases in (2) and the
component labels since the latter are functions of the discrete
heads. Write $U=\log_3(VD)\bmod1$ in the limit.

## 2. The common deadline

Put $\gamma=1-(\log_2 3)/2$ and fix $1/\gamma<c<5$.
Such a choice is possible since $3^5<2^8$.
Use the **finite-set** assertion of
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
for $[1,B]$. Its separate tilted assertion uses $1/16$.
Through height $Y$ only $o(Y)$ starts hit this set but first
hit it later than $c\log_2 Y$. Indeed the normalized cutoff
tends to positive infinity and the limiting mass counts all
hits. Taking $Y=5^i X$ transfers this exception to probability
$o(1)$ on arm $i$ for fixed $i,B$.

On $v(x_i)\le B$ there are at most $128\log_2 B$ further
steps from entrance to the head by comparison with the value
at entrance. For any tuple of such heads in one component
choose a common downstream site. One exists by successively
intersecting the common forward tail with the next orbit.
Only finitely many tuples and sublists arise at fixed $B$
and pool, so the additional times from the heads are bounded.
All these times fit by $t_X$ for large $X$ outside the entrance
exceptions, since $c\log_2(5^i X)=c\log_2 X+O_i(1)$.

Letting $B$ increase shows that with probability tending to
one, simultaneously on the fixed list, $h_i=h(x_i)$ and
success for each candidate set is equivalent to component
agreement with arm zero. The reverse implication from success
to agreement always holds. In particular the observed dates
give the circular differences
$$
 \Delta_i=i\xi-(h_i-h_0)\theta\pmod1,\qquad i>0.               \tag{4}
$$
Together with the component labels and the success indicators
on any fixed menu, these converge in law to $U_i-U_0$ and
the corresponding labels and agreement indicators from
independent copies $(V_i,D_i,U_i)$ of $(V,D,U)$.

## 3. A lower bound for every rule

Fix $k$ and the pool. Write $C_0$ for the component of the
sampled $n$ and $A$ for the indicator of success. For a fixed
component $C$ and a specified set $s$ of size $k$,
$$
 \Pr(S=s,A=1\mid C_0=C)\le p_C^k+o(1).                        \tag{5}
$$
Indeed all its labels must equal $C$, and $p_C>0$ permits
conditioning in the product limit. This argument imposes no
restriction on how $S$ is selected. The error is uniform over
the finite menu and any fixed finite list $\mathcal F$ of
components.

We have $H(S)\ge H(S,A\mid C_0)-\ln 2$. Retain only successful
atoms at $C\in\mathcal F$. By (5) each contributes at least
$k\ln(1/p_C)-o(1)$ per unit of joint mass. The lower limiting
mass of $\{C_0=C,A=1\}$ is at least $(p_C-e_k)_+$. Hence
$$
 \liminf_{X\to\infty}H(S_{k,X})
    \ge k\sum_{C\in\mathcal F}(p_C-e_k)_+\ln(1/p_C)-\ln2 .
$$
Divide by $k$, take the lower limit using reliability and
then exhaust the components. This proves the lower bound.

## 4. Separation of the head laws

For each supported head $a$ put $\nu_a(E)=\Pr(V=a,D\in E)$.
For any $y$ prime to three let $P(y)$ be the set of visitors
to $y$, including $y$. On this set let $D_x^{(y)}$ be the
product in (2) stopped at the first visit to $y$. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]],
$$
 \frac1X\sum_{x\le X,\ x\in P(y)}\delta_{D_x^{(y)}}
                \Longrightarrow\mu_y
$$
for an atomless finite measure $\mu_y$. The head is reached
on its first visit by the strict inequalities preceding (3).
Testing on nonnegative continuous functions before passing
to limits therefore gives $\nu_a\le\mu_a$.

Write $S_r$ for pushforward by multiplication by $r>0$.
We use two conclusions from
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_proof|L14174, Separating the measures]].
First $S_r\mu_a\perp\mu_a$ for $r\ne1$. Second,
$S_r\mu_u\perp\mu_{u'}$ for every $r>0$ if $u,u'$ are prime
to three and $P(u)\cap P(u')=\varnothing$. The second conclusion
in the proof is needed even though the indexed decoding
statement concerns one target.

Fix distinct supported heads $a,b$. Their visitor sets may
overlap. Use the partition of
[[theory/models_computation/tao_power_rate/L14172_rigidity_of_first_visit_counts/_proof|L14172, One partition for the whole list]]
with these two targets and no defects. Its finite set is
$$
 F=\{T^j y\mid y\in\{a,b\},\ j\ge0\}\cap(P(a)\cup P(b)).
$$
Each of the two orbits has a last visit to the targets or
repeats a target and is then finite as a set. Put
$\mathcal U=\{u\notin F\mid Tu\in F\}$. No point of $F$ can
reach such a $u$, since $u$ itself reaches a target and would
belong to $F$. Thus all visitors to $u$ enter $F$ first
from $u$, and the branches $P(u)$ partition the visitors
outside $F$. There are finitely many branches. Discard those
with $3\mid u$, each consisting only of $2^j u$ for $j\ge0$,
since a multiple of three has only an even parent. Together
with $F$ this costs $O(1+\ln X)$ starts through $X$.

For $y=a,b$ let $\mathcal U_y$ consist of the retained $u$
whose first target is $y$. All of $P(u)$ has this first
target. If the head of such a visitor is one of the targets,
it must be the first one. From that first target on, the
tilted minimum is already attained there, and earlier ties
win. On the branch with first target $y$ we have
$D_x^{(y)}=D_x^{(u)}D_u^{(y)}$. Thus, for each nonnegative
continuous test $f$ on $[0,1]$,
$$
 \frac1X\sum_{x\le X,\ v(x)=y} f(D(x))
 \le \sum_{u\in\mathcal U_y}
      \frac1X\sum_{x\le X,\ x\in P(u)}
                    f(D_x^{(u)}D_u^{(y)})+o(1).
$$
The weak limits give
$$
             \nu_y\le\sum_{u\in\mathcal U_y}
                                 S_{D_u^{(y)}}\mu_u .           \tag{6}
$$
This domination also holds for cyclic targets. The two sums
use disjoint branches, so L14174 separates them under every
positive dilation. Together with the single-target result,
$$
 S_r\nu_a\perp\nu_b\qquad\text{if }a\ne b\text{ or }r\ne1 .     \tag{7}
$$

Let $\rho_a$ be the image of $\nu_a$ by $d\mapsto\log_3(ad)$
modulo one, $\rho=\sum_a\rho_a$ the law of $U$, and $\tau_s$
translation of a measure by $s\in\mathbb T$. Each $\rho_a$
is atomless since each fiber is countable. For fixed $s$,
equality of the two phases after translating the first requires
$$
        \log_3(ad)+s=\log_3(be)\pmod1,\qquad
        e=3^{s+j}(a/b)d\quad\text{for some }j\in\mathbb Z ,
$$
using a real representative of $s$. If $a\ne b$ or $s\ne0$
on the circle, (7) separates $\nu_b$ from every one of these
images of $\nu_a$. Choose a Borel set of full $\nu_b$ measure
null for all the images. Its phase image is Borel by splitting
the logarithm into integer strips, and is null for
$\tau_s\rho_a$. Hence
$$
 \tau_s\rho_a\perp\rho_b\qquad\text{if }a\ne b\text{ or }s\ne0 .
$$
At $s=0$ the countably many head measures therefore have
disjoint Borel carriers, so $U$ determines $V$ almost surely.
For each fixed $s\ne0$ the countable sums give
$\tau_s\rho\perp\rho$. In particular only the identity
rotation preserves $\rho$.

## 5. Predicting a finite decision from differences

In the limiting experiment fix the candidate arms and add
$m$ separate probe arms. Conditional on $U_0=u$, their
differences $U_i-U_0$ are independent with law $\tau_{-u}\rho$.
The map $u\mapsto\tau_{-u}\rho$ is continuous for weak
convergence and injective by Section 4. Its inverse on the
image is continuous by compactness.

For example, take a metric for weak convergence and choose
the first point $j/m$, $0\le j<m$, on the grid minimizing the
distance from $\tau_{-j/m}\rho$ to the empirical probe law.
The empirical law
converges weakly almost surely given $u$, by the law of large
numbers on a countable dense set of continuous tests. The
grid approximates the true translate, so the chosen translate
converges to it too. The resulting estimate of $U_0$ converges
in probability. Adding the other observed differences then
estimates all the fixed candidate phases with the same error.

Retain finitely many heads and disjoint compact subsets of
their carriers with total probability arbitrarily close to
one, by inner regularity. With arbitrarily high probability
all candidate phases and the reference phase lie in the
correct compact sets, by a union bound. For two or more
nonempty sets their minimum separation is positive. Classifying
by the nearest set thus recovers all these labels with
arbitrarily small error for sufficiently large finite $m$.
With just one set use its label. This predicts any fixed
finite decision based on component agreement.

In particular, consider a list of $L$ blocks of $k$ candidates
each. Let $I_X$ be the index of the first successful block,
or $\bot$ if none succeeds. Its limiting version $I$ uses
agreement with the reference component. For any tolerance,
fix enough probes to predict $I$ within half the tolerance.
Approximate that finite Borel decision on the difference
vector by one constant on each of finitely many half-open
boxes, with arbitrarily small extra error. Indeed the algebra
of finite unions of boxes generates the Borel sets and
approximates each decision set in probability. Take a common
refinement and break ties in a fixed order. Each coordinate
has atomless law by independence and atomlessness of $\rho$,
so the box boundaries have probability zero. The joint weak
limit in Section 2 transfers this error to predicting $I_X$
from (4), with upper limit below the tolerance.

There is a finite rule achieving at least this accuracy
without knowing the limiting laws. For each $X$ tabulate,
over all $1\le n\le X$, the vector of integer clock differences
and $I_X$ computed by inspection through $t_X$. At each vector
return its most frequent answer in the table, with a fixed
tie order, returning $\bot$ at absent vectors. Under uniform
sampling this minimizes prediction error among functions of
that vector. The box decision is such a function by (4).
The table uses only finite paths to train and only the
observed differences to predict. For known $t_X$ the clocks
themselves use integer comparisons, by raising the tilted
values to the power $128$.

## 6. The entropy of the first successful block

For each $k$ take $L=\lceil\exp(k^2)\rceil$ disjoint blocks
of size $k$ among the first $kL$ positive indices. By Section 5
choose $m$ further indices so the table prediction $\widehat I_X$
satisfies
$$
       \limsup_{X\to\infty}\Pr(\widehat I_X\ne I_X)<k^{-3}.
$$
This fixes $M_k=kL+m$ before the sampling limit. Output the
predicted block as a set or the symbol $\bot$.

Given reference component $C$ in the limit, the block tests
are independent trials with probability $q=p_C^k$ of success.
Thus $I$ has the law of a geometric index starting at one,
with indices above $L$ replaced by $\bot$. For every $C$,
$(1-p_C^k)^L\to0$ since $Lp_C^k\to\infty$. Dominated convergence
in the mixture gives $\Pr(I=\bot)\to0$ as $k\to\infty$.
For each fixed $k$, $\Pr(I_X=\bot)\to\Pr(I=\bot)$, so the
prediction error bound proves reliability.

The geometric entropy before censoring is
$$
 -\ln q-\frac{1-q}{q}\ln(1-q)\le-\ln q+1 ,
$$
with value zero at $q=1$. Censoring can only decrease entropy.
Adding the reference component to the output in the limiting
law gives
$$
 H(I)\le H(p)+\sum_C p_C\big(k\ln(1/p_C)+1\big)
       =(k+1)H(p)+1 .
$$
At fixed $k$, $H(I_X)\to H(I)$ by continuity on the finite
alphabet. Adding an error bit gives
$$
 H(S_{k,X})=H(\widehat I_X)
   \le H(I_X)+\ln2+\Pr(\widehat I_X\ne I_X)\ln(L+1).
$$
The first equality uses the distinct block sets. The extra
cost in upper limit is at most $\ln2+k^{-3}\ln(L+1)=o(k)$.
Divide by $k$ and take the outer upper limit to prove (1).
