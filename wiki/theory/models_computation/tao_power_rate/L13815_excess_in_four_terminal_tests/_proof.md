---
name: theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests/_proof
desc: |
  Four terminal digit tests have a common lower bound
  for their excess in terms of the squared masses of
  tilted minima. Two of the tests taken together force
  a larger excess than their separate bounds give.
tags: []
sources: []
created: 2026-12-13T00:41:21Z
updated: 2026-12-13T00:41:21Z
---

# theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests/_proof

[[theory/models_computation/tao_power_rate/L13815_excess_in_four_terminal_tests/_index|..]]

***

## 1. The terminal formula

Put $\theta=\log_2 3$, $\gamma=1-\theta/2$.
For $f$ the indicator of any of the four tests, subtract
the mean $p_j$ of $f(T^j x)$ over a full period of length
$9\cdot 2^{j+2}$. Indeed a word of $j$ parities fixes one
input class modulo $2^j$. Adding $2^j$ to the start then
increases the endpoint by $3^k$ for the given number $k$
of odd departures. This also gives the parity bijection by
induction as it flips the next bit.

In the order $A,B,C,F$ we have
$$
      p_j=p+O((1+j)2^{-j}),\qquad
      p=\tfrac12,\ \tfrac23,\ \tfrac14,\ \tfrac{22}{63}.
$$
For the binary tests the means are exact. For the others
read the fair word backwards from the endpoint. Count
steps to the most recent odd departure, including that
departure, then to the preceding one. These gaps have the
law of independent draws with masses $2^{-g}$ on $g\ge1$
up to failure to find two ones, of probability $(1+j)2^{-j}$.
They determine the residue modulo nine, since each odd
step introduces a factor of three on the input. The last
gap must be odd to end at two modulo three. To end at eight
modulo nine the last gap must be one modulo six if the
preceding gap was odd, five modulo six if it was even.
This gives $((2/3)2^{-1}+(1/3)2^{-5})/(1-2^{-6})=22/63$.

We use Sections 1–3 of
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_proof|the proof of L13789]]
with $M$ in place of $N$. Here are the changes needed for the
trits and the larger range of times. Put
$$
 \begin{aligned}
 E_j(v)&=2^{-v}\sum_{1\le x\le2^v}(f(T^jx)-p_j),\\
 Lg(v)&=(g(v-1)+g(v+\theta-1))/2,\qquad R_j=E_{j+1}-LE_j .
 \end{aligned}
$$
For $v$ large and $j\le v/2-2$, periodicity gives
$R_j(v)=O(2^{j-v})$ by bounding each term separately.
For larger $j$ the comparison of residue classes after
$\lfloor(v+\theta-1)/4\rfloor$ steps in Section 1 there
allows any bounded test on the later state. The cost of
changing centers is $O((1+j)2^{-j})$. This proves the
same envelope $|R_j(v)|+|E_0(v)|\ll_D(1+|v|)^{-D}$
for every $D>0$, since the terms vanish for $v<-1$.

In Section 2 the displacement in the binomial mass at
height $y$ is $(y-(b-\gamma M)-\gamma(j+1))/\theta$.
The extra shift $b-\gamma M=o(\sqrt M)$ vanishes after
normalization in the central range $j=O(\sqrt M)$ and
bounded $y$. For $j>C\sqrt M$ and $|y|\le\gamma j/2$
the displacement is still $\gg j$ in absolute value.
The other tails use just the envelope. In Section 3 the
limiting center is again $p$, since any fixed finite set of
remaining times has vanishing weight.

Explicitly, along a further subsequence of any sequence,
use a common phase $\alpha$ and the simultaneous weak limits
on the circle of length $\theta$
$$
   \sum_{j\ge0}p_{M,j} f(T^j x)\,\delta_{j\bmod\theta}
               \ \longrightarrow\ q_x^f(t)\,dt/\theta,\qquad
                      0\le q_x^f\le1 .
$$
Here $p_{M,j}$ are the decreasing Gaussian weights of
Section 2 there, proportional to
$\exp(-2\gamma^2j^2/(\theta^2 M))$ and summing to one.
Domination by the unmarked limit gives the density bound.
Include all four tests and all positive integers by diagonal
extraction. With $w(u)=(\ln2)2^u/2$ on $0<u\le\theta$,
extended periodically, set
$$
 H_x^f(v)=\int_0^\theta w(u)q_x^f(v-u)\,du,\qquad
                    v_x=\log_2 x-\alpha+1 .
$$
The terminal formula (3) there gives
$$
 \lim\mathbb E f(T^M X)=\frac p2+
    \frac12\lim_{Y\to\infty}\frac1{Y\ln2}
                  \sum_{x\le2^Y}\frac{H_x^f(v_x)}x .           \tag{4}
$$
The shift identity $q_{Tx}^f(t)=q_x^f(t+1)$ follows by
reindexing, at cost at most $2p_{M,0}$. Hence for $T^n x=z$
$$
 H_x^f(v_x)=H_z^f(v_z-L_n(x)),\quad
 L_n(x)=\sum_{i<n,\ T^i x\ {\rm odd}}\log_2(1+1/(3T^i x)),    \tag{5}
$$
using $\log_2 z=\log_2 x-n+\theta J_n(x)+L_n(x)$ for $J_n$
the number of odd departures.

## 2. The cost of two different shifts

Suppress $f$ where clear. For an eventually periodic
trajectory the profile is constant by equidistribution on
each arithmetic progression. On the cycle through one the
four values are $h=1/2,1/2,0,0$. On any other cycle the odd
frequency is at least $1/\log_2(22/7)>3/5$ by multiplying
step ratios, since the odd sites are at least seven and
$(22/7)^3<32$. One odd departure forces output two modulo
three and two consecutive odd departures force output
eight modulo nine. The pair frequency is at least twice
the odd frequency minus one. Thus on other cycles the
four profiles exceed
$$
                    m=\tfrac12,\ \tfrac12,\ \tfrac16,\ \tfrac16
$$
by absolute positive amounts.

On escape $L_n(x)=o(n)$, so $\liminf J_n(x)/n\ge1/\theta$.
There are at least $2J_n(x)-n-1$ pairs in the prefix.
These lower bounds on frequencies pass to the weighted
averages by partial summation since the decreasing weights
are mixtures of prefix means with vanishing weight at
bounded lengths. Losing at most two boundary terms for
the trit tests has no effect. Thus $\int q_x\ge a$ for
$a=1,1,2-\theta,2-\theta$ respectively. For any $v$,
$$
 H_x(v)-m\ \ge\
  \int_0^\theta(w(u)-w(a))(q_x(v-u)-[0<u<a])\,du\ge0 ,
$$
since $m=\int_0^a w$ and both differences have the same sign.

For $0<d\le1/10$ the jump of $w$ gives
$$
               H_z(t)+H_z(t+d)-2m\gg d                         \tag{6}
$$
on every escaping path, uniformly in $t$. In the second
integral use $0<u<d$. Its cost there is at least
$(w(a)-w(1/10))(1-q_z(t+d-u))$. In the first integral use
$u'=u-d+\theta$, costing at least
$(w(\theta-1/10)-w(a))q_z(t+d-u)$. Both coefficients are
bounded below by positive absolute constants. Integrate.

## 3. Disjoint groups for all minima

Write $P(x)$ for the label of the first tilted minimum,
as in [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Thus $\pi$ is supported on odd $z$ prime to three with
$P(z)=z$, and the mass of an invariant set is its density.
Take such a $z$ on an escaping path. Choose $\ell$ among
six consecutive integers starting at a sufficiently large
absolute constant so that $2^\ell z\equiv4\bmod9$.
Put $\ell'=\ell+6k$ for a large absolute integer $k$.
For $j=\ell,\ell'$ the odd unit $y_j=(2^jz-1)/3$ reaches
$z$ in $j$ steps. Each earlier state on this segment
strictly exceeds $2^{i/128}z$ with $i$ steps left, since
the initial gap is large and the intervening states are
$2^i z$.

Every $x$ in the strict arrival set $\mathcal A_{y_j}$ of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
therefore has $P(x)=z$ by concatenating the inequalities.
The two groups are disjoint, since the next odd site after
either $y_j$ is $z$ and $z$ never repeats. Groups for
different labels are disjoint by $P$. Each group has
density $\gg1/y_j\gg1/z$ among all starts by L13814 (1).
For its arrival time $n$ at $z$ we have
$$
              c_1/y_j\le L_n(x)\le C_1/y_j .
$$
Use the term at $y_j$ for the lower bound and sum the
geometric bound on earlier reciprocals for the upper
bound. The constants are absolute. Take the initial
lower limit on $\ell$ to make the upper bounds below
$1/10$, then $k$ so the smaller upper bound is less than
half the larger lower bound. For any pair of starts,
one in each group, the two corrections differ by $\gg1/z$.

By (5)–(6) on one entire group $H_x(v_x)-m\gg1/z$.
Indeed if one member of the first group contributes less
than half the guaranteed sum, all members of the second
contribute at least half. Sum first over finitely many
escaping labels in (4), using their group densities also
for logarithmic averages. Then increase the finite set.
Since $\pi(z)\asymp1/z$ on its support by L13814, the
gain is $\gg\sum_{z\ {\rm escaping}}\pi(z)^2$. For the
other cycles the uniform strict bound suffices since
$\pi(z)^2\le\pi(z)$. This proves (1) using $(p+h)/2$ and
$(m-h)/2$ as constant and coefficient of $\delta$.
The formula also gives equality under full convergence.

For (3), L13814 (4) at exponent parameter one gives the
reciprocal square comparison. Apply (2) of
[[theory/models_computation/tao_power_rate/L13813_one_pattern_of_leading_bits/_index|L13813]]
with $s=4J$ and use dominated convergence and existence
of the limit in its (1). For $\delta>0$ use the tail
$\sum_{z>Y}\pi(z)\ll Y^{-\beta}$ for some $\beta>0$
from L13814, proof (11). Take $Y=C\delta^{-1/\beta}$
to retain at least $\delta/2$ in $E$ up to $Y$. On the
retained support $\pi(z)\gg1/Y$, giving $K=1+1/\beta$.
Any exception has $\delta>0$ by L13789.

## 4. Using the two trit tests together

After the first odd departure only units modulo three
occur. Two successive residues one are impossible.
Two successive residues two force the second to be
eight modulo nine, since an even step would change two
to one and an odd step from two gives eight.

On escape fix $v$ and put $Z(u)=1-q_x^B(v-u)$, the
profile of residue one. Its previous value has profile
$Z(u+1)$ by reindexing. The finite initial exception
drops out. Testing the pointwise inequalities against
nonnegative continuous functions gives almost everywhere
$$
      Z(u)+Z(u+1)\le1,\qquad
      q_x^F(v-u)\ge1-Z(u)-Z(u+1).
$$
Also $\int Z\le s=\theta-1$ by Section 2.
Hence
$$
 \begin{aligned}
  H_x^B(v)/2+H_x^F(v)&\ge\tfrac32-\int_0^\theta W(u)Z(u)\,du,\\
  W(u)&=\tfrac32 w(u)+w(u-1)
   =\begin{cases}
       3w(u)&0<u\le1,\\
       2w(u)&1<u\le\theta .
     \end{cases}
 \end{aligned}
$$
Put $h'=1-s$. Pair $u\in(h',1)$ with $u+s\in(1,\theta)$.
The weights agree since $2^s=3/2$, and the two values of
$Z$ sum to at most one. All remaining weights are at most
$\lambda=3w(h')=2w(1)$. Thus
$$
 \int WZ\le\lambda s+\int_{h'}^1(W(u)-\lambda)\,du
          =3\int_{h'}^1w(u)\,du=1 .
$$
The late contribution before halving is at least $1/2$.
This holds on other cycles too, since for odd frequency
$r>3/5$ it is at least $5r/2-1$. On the cycle through
one it equals $1/4$. Substitution in (4) gives (2).
