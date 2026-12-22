---
name: theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_proof
desc: |
  Bound every count by its residue multiplicity.
  Reach the target through a larger odd unit.
tags: []
sources: []
created: 2026-12-17T10:29:53Z
updated: 2026-12-17T10:29:53Z
---

# theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_proof

[[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_index|..]]

***

## A bound at each count

Write $L=\log3$ and $f(t)=h(t)-Lt$. The ratio $h(t)/t$ decreases strictly from infinity to zero, so $\alpha$ exists and is unique. We have $\alpha>1/2$. For $t=j/n$ put
$$
 M(t)=\begin{cases} f(t)&0\le t\le1/3,\\
 (1-t)\log(3/2)&1/3\le t\le1 .
 \end{cases}
$$
Let $C_j(y)$ count all sources in $P_n(y)$ with $J_n=j$. Each parity word determines at most one source at a given target. A necessary condition is that its affine offset in $T^nx=3^j2^{-n}x+Y_j$ agree with $y$ modulo $3^j$. Thus [[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]] gives
$$
 C_j(y)\le 2^{nM(j/n)+o(n)}
$$
uniformly in $y,j$. This holds for either sign since the offset formula is the same. A uniform unit residue modulo $3^{n+1}$ has probability at most $(3/2)3^{-j}$ of satisfying the condition for any one word. Thus for any choice of representatives,
$$
 \mathbb E C_j(y)\le (3/2)3^{-j}\binom nj\le (3/2)2^{nf(j/n)} .
$$

## Uniform lower bound with first visits

For each fixed $0<t<\alpha$, take $j=\lfloor tn\rfloor$. Uniformly over all roots prime to three we claim
$$
 \#\{x\in A_n(y):J_n(x)=j\}\ge 2^{nf(t)-o(n)} .
$$
Two has order six modulo nine. Choose $2\le k\le7$ with $2^ky\equiv2\bmod9$. Then $z=(2^{k+1}y-1)/3$ is odd and prime to three. Its next $k+1$ steps through $2^ky$ reach $y$, with one odd departure. All sites before the end of this part have absolute value greater than $|y|$.

For $z>0$ take strict arrivals to $z$ with $j-1$ odd returns and $d=n-k-1$ shortcut steps. Since $d/(j-1)\to 1/t>1/\alpha$, [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848 (1)]] gives at least $2^{nf(t)-o(n)}$ such paths from odd sources prime to three. The minimum there is uniform over targets. Only six choices of $k$ occur. The strict inequalities keep all earlier sites above $z$.

For $z<0$ use a positive odd $z'\equiv z\bmod 3^j$. Each such strict arrival from $x'$ at $z'$ yields
$$
 x=x'+2^d(z-z')/3^{j-1}.
$$
The difference is an integer multiple of $3\cdot2^d$. Thus $x$ is prime to three and has the same $d$ departure bits by induction. Its endpoint is $z$, and distinct $x'$ give distinct $x$. Each nonempty suffix has a map $v\mapsto av+u$ with $a>0$ and $u\ge0$. At $z'$ strictness gives $(z'-u)/a>z'$, hence $a<1$. At $z$ the corresponding earlier magnitude is $(|z|+u)/a>|z|$. Appending the fixed final steps now proves the claim for both signs.

## Minimum and typical values

Put $F(t)=f(t)+t\log w$. The uniform lower bound gives the lower exponent $\max_{0\le t\le\alpha}F(t)$, by taking fixed interior fractions arbitrarily close to a maximizer before passing to the length limit.

For fixed $\eta>0$ with $\alpha+\eta<1$, the expected number of paths with $j/n\ge\alpha+\eta$ is exponentially small, because $f$ is strictly negative on that compact interval. With probability tending to one there is no such path. By Markov's inequality and a union bound, with probability tending to one simultaneously for every $j$,
$$
 C_j(y)\le (n+1)^2 (3/2)2^{nf(j/n)} .
$$
On the intersection, summing the weighted estimates over the remaining counts gives upper exponent at most $\max_{0\le t\le\alpha+\eta}F(t)+o(1)$. Let $\eta$ decrease. This gives the matching upper bound in probability, and hence for the minimum. The unconstrained maximizer of $F$ is $b=w/(3+w)$, with value $\log(1+w/3)$. It reaches $\alpha$ at $w=w_*$, after which the constrained maximum is $\alpha\log w$.

## Restricted weights

For the restricted duration ratios $20/11\le s\le19/4$, the
strict-arrival estimate has a direct proof using
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|L14048]].
In [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_proof|the proof of L13848, Sections 1 and 4 to 6]]
choose a fixed auxiliary mean $u<s$ sufficiently close to $s$.
At the lower endpoint fix a witnessing exponent greater than one
in the strict integral inequality of L14048. For this exponent
the margin is continuous in the mean, since the integrand is
continuous and bounded. Thus the inequality also holds just to
the left of $20/11$. The geometric law
of mean $u$ on gaps induces a measure equivalent to Haar on
ternary units by L14048. Thus a sequence of sets of unit
cylinders with Haar mass bounded below has probability bounded
below for this one law. Section 4 converts concentration of
duration and word probability into large lists on almost all
classes. Section 5 transfers these lists to every target by
[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|L13847]].
The positive slack $s-u$ pays for the first gap and the
two final gaps of Section 6. The strictness inequality follows
from $(127/128)u>\log_2 3$. Take the tolerance to zero before
letting $u$ increase to $s$. No uniformity in $u$ is needed.

Apply this argument at $s=1/t$ for each $4/19\le t\le11/20$.
These fractions lie below $\alpha$, since $20^{20}>33^{11}9^9$
gives $h(11/20)>(11/20)L$. The signed lift and final steps
above apply unchanged. For $4/5\le w\le11/3$ the unconstrained
maximizer $w/(3+w)$ belongs to $[4/19,11/20]$. By continuity
the supremum over the open interval gives the same lower
exponent even at the endpoint weights. All the upper bounds
use only the fixed-count estimates and the first moment.

## Maximum and concentration

The upper exponent for the maximum is at most $\max_t(M(t)+t\log w)$ by summing over $n+1$ counts. The second branch has slope $\log(2w/3)$ and the first is strictly concave with the derivative of $F$. Thus the bound is $\log(1+w/3)$ through weight $3/2$ and $\log w$ thereafter. Below the join one may average over positive representatives of all unit classes modulo $3^{n+1}$ chosen to avoid periods at most $n$. Only finitely many sites have such periods, since each word has slope different from one. For a word with $j>0$ ones the target lies in one unit class modulo $3^j$. Changing a representative by $3^j$ shifts the source by $2^n$, so exactly two of the three lifts give a unit source. An earlier visit would make the target periodic. Thus each word contributes with probability $3^{-j}$, including the all-even word at $j=0$. The mean of the first-visit weight is $(1+w/3)^n$, giving the lower bound. At and above the join take $x=3\cdot2^n-1$ and $y=3^{n+1}-1$. Every departure is odd and the path is strictly increasing, so this pruned first visit contributes $w^n$.

For $w<3/2$ there is a unique maximizing fraction $b$. Away from any fixed neighborhood the exponent loses a positive constant. The common lower bound for total weight therefore gives exponential concentration of $J_n/n$.

For the magnitude fix $0<\delta<1$ and put $l=\lfloor\delta n\rfloor$, $d=n-l$. If $T^d x$ is periodic then $y$ is periodic, and $T^d x$ is the unique site on that cycle $l$ steps before $y$. The weight of all such paths is at most
$$
 (1+w/3)^{d+o(n)}\max(1,w)^l .
$$
This uses the unrestricted upper bound at depth $d$ since the cycle site is prime to three. As $\max(1,w)<1+w/3$, this event has exponentially small probability. Otherwise the first $d$ departures are distinct, with one common sign. The identity
$$
 \log|x/y|=n-LJ_n(x)-
 \sum_{i<n,\ T^ix\ {\rm odd}}\log(1+1/(3T^ix))
$$
has correction of absolute value $O(\log(n+1))+l\log(3/2)$ by harmonic summation on the first $d$ terms. Choose $\delta$ so that $\delta\log(3/2)<\epsilon/3$ and use count concentration at tolerance $\epsilon/(3L)$. This proves the remaining claim.
