---
name: theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof
desc: |
  Taking consecutive differences at site 1 isolates the first
  visits. A bound for distinct paths confines late source terms
  to offsets away from the center of the gap law.
tags: []
sources: []
created: 2026-12-12T05:45:07Z
updated: 2026-12-12T05:45:07Z
---

# theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|..]]

***

Use the arrays and estimates of the
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|proof of L13783]].
Write $\theta=\log_2 3$, $h=2-\theta$ and $c=\tfrac12\ln(4/3)$.
Until Section 4 all starts are positive odd integers. Write
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_m(x)=\sum_{i<m}g(S^ix).
$$
Let $\tau(x)$ be the first $S$ time at 1, with value infinity
for a miss. For a finite arrival put $r(x)=2\tau(x)-G_{\tau(x)}(x)$.
The offset $2m-G_m(x)$ stays at $r(x)$ for $m\ge\tau(x)$.

## 1. First arrivals at site 1

Write $p_k$ for the law of $2k-H_k$ on the card, with
$p_0=\delta_0$ a point mass at zero. Put
$$
 W_m(t)=\sum_{\substack{\tau(x)\le m\\r(x)=t}}\frac1x,\qquad
 A_m(t)=\sum_{\substack{\tau(x)=m\\r(x)=t}}\frac1x .
$$
These measures on the integers have finite mass at each depth
by the fixed-site summability in Section 3 of the proof of L13783.
The latter sum agrees with the one on the card since a first
visit to 1 with $m$ odd departures has shortcut time $G_m$.

In (3) of that proof restrict the terminal site to 1. The term
$B_{m+1}$ vanishes there. For each atom $\sigma_j(y,v)$ with
$\tau(y)<\infty$, put
$$
       l=j+1+\tau(y),\qquad u=2(j+1)-v+r(y).
$$
Let $b_l$ be the sum of these signed masses at their offsets $u$
for a given $l$. Then
$$
                  W_{m+1}-p_1*W_m=\sum_{l=1}^{m+1} b_l .        \tag{1}
$$
Indeed the atom reaches site 1 just when $m-j\ge\tau(y)$.
At that site its offset is $2(m+1)-v-G_{m-j}(y)=u$.
The independent gap on the left adds an independent offset of
law $p_1$. Taking consecutive differences of (1) gives
$$
 A_m=\sum_{l=0}^m p_{m-l}*d_l,\qquad
 d_0=\delta_0,\quad d_1=b_1-\delta_0,\quad d_l=b_l\quad(l\ge2).
                                                                    \tag{2}
$$
Here $W_0=A_0=\delta_0$ and $A_1=W_1-W_0$. From the absolute
summability and the density formula of L13783,
$$
                \sum_l\|d_l\|_1<\infty,\qquad
                \sum_{l,u}d_l(u)=c\rho .                       \tag{3}
$$
For the second equality use the invariant indicator of eventual
arrival at 1.

For each fixed $l,u$, the difference of $p_{m-l}(\cdot-u)$
and $p_m$ tends to zero in $\ell^1$. Indeed $p_{m-l}$ is
unimodal with peak tending to zero by the negative binomial
formula. Each unit translation thus costs twice the peak.
Average translations against $p_l$, which has finite first
absolute moment. Equations (2) and (3) now give the first
limit of (2) on the card by dominated convergence.

## 2. The possible offsets of late contributions

For each $b>0$ we have
$$
       \sum_{j,y,v}(1+j+\log_2 y+v)^b|\sigma_j(y,v)|<\infty .   \tag{4}
$$
Here are details of the weighted version of the estimate for
(3) in L13783. At $j\ge1$ the mean over residues of the sum
of $|e_{j-1}(x,v)|$ over $v$, weighted by $(1+j+v)^b$, is
$O_{b,R}((1+j)^{-R})$ for all $R>0$. For $v\le10j$ use (1)
of L13783 with a larger exponent. At each $v$ the mean before
weighting is at most $2\Pr(H_j=v)$. Above $10j$ absorb the
polynomial into $O_b((4/3)^{v/2})$ and use
$\mathbb E (4/3)^{H_j}=2^j$, giving exponential decay since
$2(3/4)^5<1$.

For $(P-A)B_j$ in that proof, sum over shells
$2^s\le x<2^{s+1}$ with $2^{s+1}>3^{j-1}$. The reciprocal site
weight and covering by periods give the weighted mean bound
up to an absolute factor. The additional gap and logarithm of
the image sum to $\log_2(3x+1)=O(1+s)$, and $P-A$ supplies
$O(2^{-s})$. These bounds are summable with the required weights.
For the other crossing term at $j\ge1$ and gap $a$, the input
residues are distinct modulo $3^j$, with
$1/x\ll\min(3^{-j},2^{-a})$ and $Sx\le3^j$. These facts follow
from the gap progression and the cutoffs of Section 2 of L13783.
The weighted mean estimate thus bounds the mass by
$$
       O_{b,R}((1+j)^{-R}(1+a)^b\min(1,3^j2^{-a})).
$$
Sum first over $a$ and take $R$ large. The $j=0$ terms use
the factor $O(1/x)$ on departure in addition to the initial
reciprocal weight, and a correction at 1 with exponential gap
tail. This proves (4).

Next there is an absolute $K$ such that on every path to a
finite first visit,
$$
          0\le\kappa(y)=\sum_{i<\tau(y)}
             \log_2(1+1/(3S^i y))\le K .                       \tag{5}
$$
We give the finite path version of the argument in Section 6
of L13783. The sites before the first visit are distinct. For
large $X$ take $k=\lfloor(\log_2 X)/3\rfloor$. Among all odd
$z\le X$, at most $O(X\exp(-c_0k))$ have $G_k(z)<7k/4$
for some $c_0>0$. Indeed the test uses only the bits modulo
$2^{\lceil7k/4\rceil}$ by binary lifting. In a full period
the fraction is the independent gap probability, exponentially
small by the exponential Markov inequality. Cover by periods
of length at most $X$. Omit also the last $k$ departures
of the path. For all remaining sites $z\le X$ on it with
$G_k(z)\ge7k/4$ the images $S^k z$ are distinct and at most
$X(10/3)^k2^{-7k/4}$, since every departure before arrival
is at least 3. As $(10/3)^4<2^7$, this bounds the number of
visits through $X$ by $O(X^{1-\eta})$ for some absolute
$\eta>0$. Sum the reciprocals over dyadic shells to get (5).

Taking logarithms up to the first visit gives
$$
 r(y)=h\tau(y)-\log_2 y-\kappa(y),\qquad
 u-hl=\theta(j+1)-v-\log_2 y-\kappa(y).
$$
Thus (4) and (5) imply
$$
       \sum_{l,u}(1+|u-hl|)^b |d_l(u)|<\infty\quad(b>0).        \tag{6}
$$
This uses no moment bound on $\tau$.

## 3. Local limit

Fix $0<\gamma<h$. Choose $0<\epsilon<h$ and $0<\lambda<1$
with $\lambda(h-\epsilon)>\gamma$. In (2) take $t\le\gamma m$.
For $l>\lambda m$ the terms with $u<(h-\epsilon)l$ have
total absolute mass $O_R(m^{-R})$ for every $R>0$ by (6).
Every other term in this range requires
$$
           t-u\le-(\lambda(h-\epsilon)-\gamma)m .
$$
Its kernel $p_{m-l}(t-u)$ is exponentially small uniformly,
since the log moment generating function of $H_1-2$ is
$O(s^2)$ for small positive $s$. Apply the exponential Markov
inequality with fixed sufficiently small $s$ and use $m-l\le m$.

For $l\le\lambda m$ the kernels multiplied by $\sqrt m$ are
uniformly bounded. For each fixed $l,u$ the supremum of
$\sqrt m\,|p_{m-l}(t-u)-p_m(t)|$ over all $t$ tends to zero
by the lattice local central limit theorem for an increment of
mean zero, variance two and span one. Dominated convergence by
(3) gives the second limit in (2) of the card. At $t=0$ use
$p_m(0)\sim 1/\sqrt{4\pi m}$ to get the odd-input assertion.

## 4. All starts and the word formula

Removing the initial power $2^a$ from a positive input leaves
the same odd count and subtracts $a$ from the first-visit time.
Consequently the sum at time $2m$ with $m$ odd departures over
all positive inputs is $\sum_{a\ge0}2^{-a} A_m(a)$. The tail
above $\gamma m$ is exponentially small by the bounded masses
in (2) and (3) of this proof. Below that cutoff use the local
limit, the uniform scaled peak bound and $\sum_{a\ge0}2^{-a}=2$.
This gives the multiplier $\sqrt{\pi m}$ for all starts.

For any word $w$ on the card the equation for a visit is
$$
                         3^m x+C(w)=4^m .
$$
Conversely the congruence gives an integer solution. Reduction
modulo two forces the initial parity. Substituting the first
iterate and dividing by two gives the corresponding equation
for the remaining word. Induction gives the entire itinerary
and final 1. Nonpositive integers stay nonpositive, so $x>0$.
The state before 1 must be 2 and the preceding state is 1 or 4.
The last two bits are $00$ exactly when this preceding state
is 4. This excludes all earlier visits since $1,2$ form a cycle.

Finally $3^m x/4^m=1-C(w)/4^m=2^{-\kappa(y)}$ for $y$ the
odd part of $x$. This gives the claimed uniform bound by (5)
and proves (1) of the card by substitution. If any positive
input misses 1, removing powers of two and taking one odd step
gives an odd target prime to three that misses 1. By
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
a positive lower fraction of odd starts visit this target.
Thus $\rho=1$ exactly under full convergence.
