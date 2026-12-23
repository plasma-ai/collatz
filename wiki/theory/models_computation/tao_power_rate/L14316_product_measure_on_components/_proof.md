---
name: theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof
desc: |
  Exhaust an escaping component by visits to successive
  odd sites. The tilted minimum controls the unused mass,
  and the reciprocal tail controls the unused range.
  Disjoint branches give the annulus bound.
tags: []
sources: []
created: 2026-12-23T00:48:14Z
updated: 2026-12-23T00:49:45Z
---

# theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof

***

We prove
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
from the fixed-target comparison in L14313 (1). The passage
to a component needs two different controls on the starts
left out by a fixed target.

## 1. Small sites and first visits

All departure sites in the product are distinct. A repetition
before reaching the chosen cycle site would preclude that first
visit. Without a cycle there are no repetitions. By the octave
estimate in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 3]],
a distinct segment has at most
$$
                  j+O(2^{49j/50}+3^{3j/5})
$$
sites in $[2^j,2^{j+1})$. Multiplying by $2^{-j}$ gives a
summable bound independent of the segment, hence also valid
on infinite paths by truncation. Since
$\ln(1+1/(3u))\le1/(3u)$, we have an absolute $d>0$ with
$$
 d\le q(x)\le1,\qquad
 q(x)\ge 1-\epsilon_R
 \quad\text{if the path avoids }[1,R],
 \qquad \epsilon_R\longrightarrow0.                            \tag{4}
$$

Write $P(x)$ for the state at the earliest minimum of
$2^{i/128}T^i x$ over $i\ge0$. The law of $P(x)$ for uniform
starts through $X$ tends in total variation to a probability
$\pi$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]].
Thus the upper density of starts whose paths avoid $[1,R]$
is at most $\pi((R,\infty))$. Also $x$ and $P(x)$
are in the same component. For any union $A$ of components
its natural density is $\pi(A)$ as in L13778 (b).

For a target $y$ prime to three let $V_y$ be its visitors.
Write $D_y(x)$ for the product before the first visit to $y$,
$F_y$ for its closed range on $V_y$ and $\nu_y$ for its
limiting measure with divisor $X$. Each odd step from $u$
has multiplier $3/2$ times $(3u+1)/(3u)$, so this product
is the first-visit mark of
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313 (1)]].
For $d\le a\le1$ let $S_a\nu_y$ be its image under $u\mapsto au$.
For all Borel $E$,
$$
              H(E\cap aF_y)\asymp (S_a\nu_y)(E) .              \tag{5}
$$
Indeed $H(aF)=aH(F)$ by $h(ar)/h(r)\to a$ and comparison of
covers in both directions. Apply L14313 (1) on $a^{-1}E$.
The factor $a$ stays between absolute positive bounds.

## 2. One component

Every positive path has infinitely many odd departures if
continued indefinitely. After the first such step the sites
are prime to three. In a cyclic component $C$, its least odd
cycle site $y$ is therefore prime to three. Then $C=V_y$ and
$q=D_y$ there, so (5) with $a=1$ gives the claim.

In an escaping component $C$ choose successive odd sites
$z_0,z_1,\ldots$ on one forward path, starting after the
first odd departure. Put $a_i=q(z_i)$. We have
$$
          V_{z_i}\uparrow C,\qquad
          q(x)=a_iD_{z_i}(x)\quad(x\in V_{z_i}).
$$
Indeed each path in $C$ meets the chosen path and follows
it thereafter. Thus $F_i'=a_iF_{z_i}$ are increasing closed
sets. The measures $\nu_i'=S_{a_i}\nu_{z_i}$ are increasing
as well. For every nonnegative continuous test, the comparison
holds before taking the limit by inclusion of the visitor
sets. This gives the order of the finite Borel measures.

Fix $R$. For all sufficiently large $i$ the set $V_{z_i}$
contains every member of $C$ through $R$, hence every start
in $C$ ever visiting $[1,R]$. By Section 1 the omitted
empirical mass has limsup at most $\pi((R,\infty))$.
For continuous tests bounded by one this bounds the error
in restricting to $V_{z_i}$. Letting $R$ grow proves weak
convergence on $C$ to the increasing limit $\mu_C$ of
$\nu_i'$, of mass $\pi(C)$.

For the same $i$, (4) gives
$$
                 K_C\subseteq F_i'\cup[1-\epsilon_R,1].
$$
Hence closing the union of the $F_i'$ can add only one
point, namely $1$. Since $H(\{1\})=0$, continuity from
below on both sides of (5) gives
$$
           H(E\cap K_C)=\lim_i H(E\cap F_i')
                    \asymp \lim_i\nu_i'(E)=\mu_C(E) .
$$
The constants are independent of the ray and the component.

## 3. Unions

There are at most countably many components. Finite selections
in $A$ exhaust $\pi(A)$ by countable additivity of $\pi$.
The remaining union has that remaining mass as its natural
density. Thus the weak limit on $A$ exists and equals
$\mu_A=\sum_{C\subseteq A}\mu_C$, summing over components.

Only finitely many components meet $[1,R]$. In all the others
the products lie in $[1-\epsilon_R,1]$ by (4). Therefore
$K_A$ differs from the union of the $K_C$ in $A$ by at most
the point $1$. Subadditivity gives
$$
      H(E\cap K_A)\le\sum_{C\subseteq A} H(E\cap K_C)
                    \ll\sum_{C\subseteq A}\mu_C(E)=\mu_A(E).
$$
If $H(E\cap K_A)=0$, then $H(E\cap K_C)=0$ for each such
$C$, so (2) gives $\mu_A(E)=0$. This proves (1).

## 4. Annuli on escape

Write $Sx$ for the next odd site from an odd $x$. On the ray
of Section 2 put $s_i=1-q(z_i)$. The product converges and
its tails tend to one, so $s_i$ decreases to zero. We have
$$
          \Delta_i=s_i-s_{i+1}=\frac{q(z_i)}{3z_i},
          \qquad s_{i+1}>\frac23s_i .                         \tag{6}
$$
For the inequality put $f(x)=x/(x+1)$. Since $Sx\le(3x+1)/2$,
$$
                   \frac{3x}{3x+1} f(Sx)\le f(x),
$$
strictly if the odd step needs more than one halving. Every
tail has such a step since otherwise $z_{i+j}+1=(3/2)^j(z_i+1)$
would be integral for every $j\ge0$. Iterating, the partial
product times $f$ at the current site decreases strictly at
least once. Its limit is $q(z_i)$ since $z_j\to\infty$.
Thus $q(z_i)<f(z_i)$, giving $\Delta_i<s_i/3$.

Fix $0<\alpha<2/3$ and choose $\epsilon>0$ with
$2/(3(1+\epsilon))>\alpha$. For each $i\ge1$ choose
$$
           y_i=(2^g z_i-1)/3,\qquad 2^g z_i\equiv4\bmod9,
           \qquad y_i\ne z_{i-1}.
$$
For any positive integer $G$, two exponents in $[G,G+11]$
solve the congruence since $2$ has order six modulo nine.
At most one gives the excluded predecessor. Then $y_i$ is
odd, prime to three and satisfies $Sy_i=z_i$. It lies off
the ray since the ray never repeats. The visitor sets of
the $y_i$ are disjoint, as after any such visit all further
odd sites lie on the ray.

Take the odd strict arrivals $x$ at $y_i$, so $T^t x=y_i$
and $T^j x>2^{(t-j)/128}y_i$ for $0\le j<t$. Their natural
density is at least $b/y_i$ for some absolute $b>0$ by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with no extra residue restrictions. Summing $1/(3T^j x)$
before the visit shows
$$
         0\le 1-q(x)/q(y_i)\le C_0/y_i,\qquad
         C_0=\tfrac13\sum_{\ell\ge1}2^{-\ell/128}.
$$
Also $q(y_i)/q(z_i)=1-2^{-g}/z_i$ and $y_i\ge 2^g z_i/6$.
Hence
$$
       0\le q(z_i)-q(x)
          \le 3(1+6C_0)2^{-G}\Delta_i\le\epsilon\Delta_i
$$
upon fixing $G$ sufficiently large in terms of $\epsilon$.
Since $g\le G+11$, these arrivals have density
$\gg_\epsilon\Delta_i$.

For small enough $r>0$ let $l$ be the first index with
$s_l\le r/(1+\epsilon)$, so $l\ge1$. By (6),
$s_l>2r/(3(1+\epsilon))>\alpha r$. Let $m$ be the last
index with $s_m\ge\alpha r$. For $l\le i\le m$ all the
chosen arrivals satisfy
$$
          \alpha r\le s_i\le1-q(x)
                \le s_i+\epsilon\Delta_i\le r.
$$
For this fixed $r$ there are finitely many disjoint arrival
sets. Their combined density is at least a constant depending
only on $\epsilon$ times
$$
      \sum_{i=l}^m\Delta_i=s_l-s_{m+1}
                >\left(\frac{2}{3(1+\epsilon)}-\alpha\right)r .
$$
The mass of the closed interval under $\mu_C$ is at least
the limsup of its empirical masses. This proves (3).
