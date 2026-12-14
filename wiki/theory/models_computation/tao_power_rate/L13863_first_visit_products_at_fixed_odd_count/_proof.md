---
name: theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_proof
desc: |
  Stop at the first site in a finite interval to
  approximate the product. Rule out an atom by a
  sparse set of first targets. Sum the binomial
  convolution in the date at fixed odd count.
tags: []
sources: []
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_proof

[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|..]]

***

Use the notation of the statement. The first site
in $[1,K]$ determines whether the start visits one.
On visitors it also determines the product up to a
uniformly small error. This lets us use the unmarked
first-arrival arrays of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, §§1–4]].

## 1. The product on all visitors

Multiplying the shortcut steps through first arrival
at one gives the product formula for $D$. Initial
halvings contribute no factors. For an odd visitor
$x$ the cycle site chosen in
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
is one, so $q(x)=D(x)$. Thus
$K_D$ is a closed subset of the null set there and
lies in $[b_0,1]$ for an absolute $b_0>0$.

Before first arrival at one all states are distinct.
For some absolute $0<\eta<1$ the sum of $1/v$ over
states $v>K$ on such a segment is $O(K^{-\eta})$.
Indeed the shell estimate in
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, §1]]
bounds the number of states in $[2^p,2^{p+1})$ by
$$
     O\big(p+2^p e^{-c_0p}+3^{3p/5}+(3/2)^p\big)
$$
for some $c_0>0$. It counts the states with more
than $3p/5$ odd departures in the next $p$ steps by
their parities and the rest by their distinct images,
apart from the last $p$ states. Since $3^{3/5}<2$,
division by $2^p$ and summation give the estimate.
Consequently if $y$ is any site through first arrival
and all sites before $y$ exceed $K$, then
$$
  0\le D(y)-D(x)\le \ln\frac{D(y)}{D(x)}
                 \le C K^{-\eta}.                             \tag{3}
$$
Here each omitted odd departure costs at most $1/(3v)$
in the logarithm.

For an integer $K\ge1$ write $z_K(x)$ for the first
site in $[1,K]$, if there is one. By
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (1)]]
the label has a limiting law for uniform starts
through $X$, with a separate label for no hit.
Write $d_{K,z}$ for the limiting mass at $z$.
Every visitor has such a site, and a start with a
site visits one exactly when its site does. Thus
$$
 \frac1X\sum_{\substack{x\le X\\x\in V}}\delta_{D(z_K(x))}
     \ \Longrightarrow\
 \nu_K:=\sum_{z\in[1,K]\cap V}d_{K,z}\,\delta_{D(z)} .
$$
Thus $\nu_K$ has mass $\rho$, the density of $V$.
The set $V$ is invariant, and by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
its density is at least the positive limiting mass
of the tilted minimum at one.

By (3) the replacement of $D(x)$ by $D(z_K(x))$
costs at most $C K^{-\eta}$ against any test with
Lipschitz constant one, uniformly in $X$. On the
compact set $K_D$ this proves weak convergence of
the original measures to a measure $\nu$ and of
$\nu_K$ to the same limit. Indeed any two subsequential
limits of the original measures agree on Lipschitz
tests by letting $K$ increase. The constant test
gives $\nu(K_D)=\rho$.

## 2. One sparse set for each possible atom

Fix $a\in K_D$. In each shell $2^p\le y<2^{p+1}$,
$p\ge0$, take the visitors satisfying
$$
     h_0(y)\le129(p+1),\qquad
     |D(y)-a|\le (1+C)2^{-\eta p}.                            \tag{4}
$$
Let $A$ be their union over all shells. There are
$O((1+p)^2)$ pairs $0\le l(y)\le h_0(y)\le129(p+1)$.
At a fixed pair, $D(y)$ is linear in $y$ with slope
at least $b_0 2^{-p-1}$ if there is any such visitor.
Hence the number $m_p$ of targets in the shell is
$$
    O\big((1+p)^2(1+2^{(1-\eta)p})\big).
$$
This gives $\sum_p\sqrt{(1+p)m_p/2^p}<\infty$.
By [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (1)]]
the first-site law for this fixed $A$ converges in
total variation. Denote its limiting masses at
$z\in A$ by $d_z$, omitting the no-hit label.

Let $u$ be the first date minimizing $2^{i/128}T^ix$
over $i\ge0$, and put $v=T^u x$. The law of $v$
converges to a probability $\pi$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
On visitors $u\le h_0(x)$, since every later
state is at least one and the tilt increases.
Fix an integer $M\ge1$ and restrict to $v\le M$.
Put $H_M=\max_{v\in[1,M]\cap V}h_0(v)$.

Take $p$ with $2^p>M$ and $p\ge H_M$. For a visitor
$x\ge2^{p+1}$ let $t$ be the first date with
$y=T^t x<2^{p+1}$. Then $t\le u$ and $y\ge2^p$
since a step can at most halve the state. Minimality
gives $2^{(u-t)/128}v\le y$. Therefore
$$
      h_0(y)=u-t+h_0(v)\le128(p+1)+H_M\le129(p+1).
$$
If $|D(x)-a|<2^{-\eta p}$, (3) with $K=2^p$ gives
the other condition in (4). Thus $y\in A$. Any hit
before $y$ is at least $2^{p+1}$, so the **first**
hit of $A$ is at least $2^p$.

For each such $p$ the open interval of radius
$2^{-\eta p}$ about $a$ has $\nu$-mass at most
the lower limit of the input fractions as $X$
increases. Starts below $2^{p+1}$ cost a vanishing
fraction. The two limiting label laws give
$$
 \nu(\{a\})\le \nu((a-2^{-\eta p},a+2^{-\eta p}))
       \le \pi((M,\infty))+\sum_{\substack{z\in A\\z\ge2^p}}d_z .
$$
Let $p$ tend to infinity and then $M$ tend to infinity.
This proves absence of atoms.

## 3. Sum over dates at a fixed count

Fix $K$ and count all positive starts. For $1\le z\le K$
let $F_z(h,j)$ be the sum of $1/x$ over starts first
hitting $[1,K]$ at $z$ after $h$ steps with $j$ odd
departures. Include date zero. Set impossible entries
to zero and put
$$
 E_z(h,j)=F_z(h,j)-\tfrac12 F_z(h-1,j)-\tfrac12 F_z(h-1,j-1).
$$
The absolute moment, convolution and mass calculation
of [[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|L13807, (2), (4) and §4]]
give
$$
 \begin{aligned}
 \sum_{z,a,i}|E_z(a,i)|&<\infty,\qquad
 \sum_{a,i} E_z(a,i)=c\,d_{K,z},\\
 F_z(h,j)&=\sum_{a,i}E_z(a,i)p_{h-a}(j-i),\\
 p_k(r)&=2^{-k}\binom{k}{r}\quad(0\le r\le k),
 \end{aligned}                                                 \tag{5}
$$
with $p_k(r)=0$ otherwise. The constant there is
$(1-\theta/2)\ln2=c$.

For $z\in V$ the remaining date and odd count are
$h_0(z)$ and $l(z)$. In row $l$ the contribution
from $(z,a,i)$ uses
$$
       r=l-l(z)-i,\qquad k=h-a,\qquad
       h_0(x)=a+k+h_0(z).
$$
For $r<0$ the kernel vanishes. For $r\ge0$,
$$
 \tfrac12p_k(r)=
    \Pr(G_1+\cdots+G_{r+1}=k+1),\qquad k\ge0,                 \tag{6}
$$
where the $G_j$ are independent with
$\Pr(G_j=g)=2^{-g}$ for $g=1,2,\ldots$. Indeed the
sum on the right has $\binom{k}{r}$ compositions
of that length, each of mass $2^{-k-1}$. Thus
$\sum_k p_k(r)=2$. This justifies summation of (5)
over dates even with absolute values on the source.
Taking $K=1$ bounds every row in (2) by
$2\sum_{a,i}|E_1(a,i)|$.

For each fixed $z,a,i$ we have $r=l+O(1)$ as
$l\to\infty$. Under (6) the variable
$$
              U_l=\frac{a+k+h_0(z)-2l}{\sqrt{2l}}
$$
tends in law to $\mathcal N$. Indeed on bounded
ranges of $s=(k-2r)/\sqrt{2r}$ Stirling's formula gives
$$
    \sqrt{2r}\,p_k(r)/2=e^{-s^2/2}/\sqrt{2\pi}+o(1)
$$
uniformly. On each fixed range $U_l=s+o(1)$.
The Riemann sums exhaust the mass in (6) as these
ranges expand.

For a bounded continuous test of both coordinates
the absolute contribution is at most twice its
supremum norm times $|E_z(a,i)|$. Thus at fixed $K$
we can pass to the limit in (5), summing only over
$z\in[1,K]\cap V$. This gives
$$
 \sum_{\substack{x\in V\\l(x)=l}}\frac1x\,
 \delta_{\left(D(z_K(x)),\,(h_0(x)-2l)/\sqrt{2l}\right)}
           \ \Longrightarrow\ 2c\,\nu_K\otimes\mathcal N .
$$
On this row
$$
      \log_2 x-\beta l=h_0(x)-2l+\log_2 D(x).
$$
By (2), (3) and $D(x)\ge b_0$, using $D(x)$ and the
desired log coordinate costs $O(K^{-\eta}+l^{-1/2})$
against bounded tests with Lipschitz constant one.
Let $l$ tend to infinity and then $K$ tend to infinity.
This proves the all-input limit.

Finally the even visitors are precisely the doubles
of all visitors. Doubling leaves $l(x)$ and $D(x)$
unchanged, halves $1/x$ and shifts the second
coordinate by $1/\sqrt{2l}$. By (2) that shift costs
$o(1)$ on bounded Lipschitz tests. Subtracting the
even inputs leaves (1).
