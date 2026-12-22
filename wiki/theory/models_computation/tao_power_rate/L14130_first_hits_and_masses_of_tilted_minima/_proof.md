---
name: theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_proof
desc: |
  Stop at the first fixed point of the label or an earlier
  target. Average in the starting height. Count strict arrivals
  for the lower mass bound and weight reverse gaps for the upper.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

***

For [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
we derive the two limits and mass estimates in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
Labels below refer to that file unless another is named. Write
$P_w$ for the uniform law through $2^w$, $\theta=\log_2 3$
and $\gamma=1-\theta/2$. The parity bijection and affine formula are given
in `paper/parts/front_matter/conventions_and_engines.tex`.

## The stopped label

Let $D=\{z\ge1:\Lambda(z)=z\}$. The time $t=t_\Lambda(x)$
exists and is at most $16\log_2 x$, since later tilted values
exceed $x$. Removing $k\le t$ steps divides all remaining
tilted values by $2^{k/16}$. Hence the label stays the same
and its time becomes $t-k$. A return to a site at positive
time costs strictly more than taking it at time zero, so every
point of $D$ has minimizing time zero. Thus $t$ is the first
entry into $D$. All members of $D$ are odd since halving
decreases the tilted value.

By `label_facts` (e), $\#(D\cap[1,N])\ll N^{1-\epsilon}$
for some absolute $\epsilon>0$. Indeed, `lemma_parity_bijection`
in the conventions file gives a fair word of length $n$ on
$[2^n,2^{n+1})$ by lifting each residue. This is the law in
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras, Theorem 1.2 and Corollary 1.3]].
If $J_n$ counts the odd departures in these $n$ steps, the
affine formula at `def_state_offset_correction` gives
$T^nx\le3\cdot3^{J_n}$. When $J_n\le57n/100$, the tilted
value at $n$ is below $2^n$ for large $n$, since
$57\theta/100+1/16<1$. The remaining fraction is exponentially
small by Hoeffding's bound for the fair bits. Summing the
counts gives the asserted saving.

Fix finite $F$. By `stopped_label`, the site $G$ at the earlier
of the minimizing time and the first visit to $F$ is the
first site in $D\cup F$. Thus $G(Tx)=G(x)$ off this set,
whose count through $N$ is $O_F(N^{1-\epsilon})$. For its
law $\alpha_w$ under $P_w$, `one_step_averaging` (b) with
exponent two gives
$$
 \left\|\alpha_w-\tfrac12(\alpha_{w-1}
                   +\alpha_{w+\theta-1})\right\|_1\ll_F w^{-2}.
$$
Here $G$ is countable-valued. In that estimate the odd branch
uses `eng_residue_lemma` (iii), proved in
`paper/parts/p07_machinery/ternary_digits.tex`, at delay
$d=\lfloor\sqrt w\rfloor$. The image interval through
$2^{w+\theta-1}$ contains at least $\max(3,2^d)$ integers
for large $w$. Exponent four suffices. Before time $d$, each
exceptional site has fewer than $2^d$ possible predecessors
by `early_defect_count`. All sites seen are below $2^{w+d+2}$,
so the cost of meeting an exception is
$O_F(2^{-\epsilon w+2d})$ with or without the class restriction.

## Convergence in height

We give the Cauchy argument of `landing_law` (a). For
$|u|\le1$ and $0<\delta<1$, choose integers $i,\ell$ from a
finite set depending only on $\delta$ such that
$|u-\ell+\theta i|<\delta$. This uses
`landing_law_and_densities_rotation`, since $\theta$ is
irrational by unique factorization. Iterate the last average
$n=\lfloor w/2\rfloor$ times from $w$ and $n+\ell$ times from
$w+u$. All heights stay above $w/3$ for large $w$, so the total
error is $O_F(1/w)$. The final heights have laws
$$
       w-n+\theta B_n,\qquad w+u-n-\ell+\theta B_{n+\ell},
$$
where $B_j$ has the fair binomial law of length $j$.

By unimodality a unit translation costs the largest atom in
total variation. This is $O(n^{-1/2})$ for the shorter law by
`lem_binomial_estimates` (ii) of
`paper/parts/p07_machinery/probability_and_analysis.tex`.
Adding $|\ell|$ bits mixes bounded translates, so one can
match $B_{n+\ell}=B_n+i$ except at cost $O_\delta(n^{-1/2})$.
On a match the heights differ by less than $\delta$. Comparing
integer cutoffs bounds the resulting distance of the input
laws by $O(\delta+2^{-w/3})$, and applying $G$ only decreases
it. Sending $w$ to infinity and then $\delta$ to zero gives
vanishing oscillation uniformly for $|u|\le1$.

Fix large $r$. The distance $m(w)=d_{\rm TV}(\alpha_w,\alpha_r)$
lies in $[0,1]$ and satisfies the same averaging inequality
by convexity, with nonincreasing error $C_Fw^{-2}$. Hence
`walk_averaging` (b) gives
$$
 \sup_{w>r}m(w)\le\sup_{r-1\le w\le r}m(w)+O_F(r^{-1})=o(1).
$$
Completeness of $\ell^1(D\cup F)$ gives a probability limit.
Since $\Lambda_F(x)=\Lambda_F(G(x))$ even on a miss, taking
this image gives $\varpi_F$. Taking $F=\varnothing$ gives
$\varpi$ for $\Lambda$. A multiple $z$ of three can be reached
only by halvings, so only $O(1+\log_2 X)$ inputs through $X$
can have that label. These sites form a countable null set.
For invariant $B$, $x\in B$ exactly when $\Lambda(x)\in B$.
Replacing $\lfloor X\rfloor$ by $X$ in the denominator leaves
the limit unchanged. This proves `landing_law` (b), (c) and (e)
in the required cases.

## Lower mass bound

Fix a head $z$. We use the modulus-one case of the argument
in `predecessor_density_bound` and `landing_law_lower_bound`.
Set $L=\log_2(X/z)$ and let $L$ grow. Among integers
$|n-L/(2\gamma)|\le\sqrt L$, retain those with fractional
part $b=\{L+\theta n\}\in(0,1/2)$. The rotation lemma gives
$\gg\sqrt L$ of them. With $H=\lfloor L+\theta n\rfloor$,
$$
       R=2^H/3^n=2^{-b}X/z,\qquad
       H-2n=L-2\gamma n-b=O(\sqrt n).
$$
Apply `eng_first_visit_supply`, proved in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
with the specialization `fa_trivial_class`. Take $j=0$, $q=1$,
empty prime set, $\epsilon=1/2$, $c'=1$, width $1/4$ and an
absolute bound on $|H-2n|/\sqrt n$. The prefix has zero
imbalance, $1\le R^{1/2}$, $2^{-\sqrt n}\le1/4$ for large $L$,
and $3\nmid z$. There are $\gg R/\sqrt n$ starts with
$T^Hx=z$, $J_H=n$,
$$
    (z-1/4)R<x<zR,\qquad
    T^ix>2^{(H-i)/16}z\quad(0\le i<H).
$$
These lie in $(X/2,X]$ since $3/(4\sqrt2)>1/2$. The strict
inequalities and $t_\Lambda(z)=0$ force $t_\Lambda(x)=H$
and $\Lambda(x)=z$. Thus $x$ determines $n$, so summation gives
$\gg X/z$ different starts with absolute implied constant.
Divide by $X$ and use the label limit.

## Upper mass bound

We give a separate proof of the upper estimate in
`landing_law_upper_bound` using reverse gaps. From
$x_0=z$ enumerate the odd departures before the minimum in
reverse order as $x_1,\ldots,x_j$. Let $g_i\ge1$ be the steps
from $x_i$ to $x_{i-1}$ and $s_i=\sum_{k\le i}g_k$. Put
$$
 W_i=3^i2^{-s_i},\quad Y_i=\tfrac13\sum_{k=1}^i W_k,\quad
 Y^*=\frac1{3(2^{1/16}-1)}.
$$
With $s_0=Y_0=0$ and $W_0=1$ this includes $j=0$.
Each gap gives $2^{g_i}x_{i-1}=3x_i+1$, hence
$z=W_i x_i+Y_i$. For $i\ge1$, $x_i>2^{s_i/16}z$ gives
$W_i<2^{-s_i/16}$ and thus $Y_j<Y^*$ since $s_i\ge i$.

For bounded nonnegative $f$ on $\mathbb Z$, define $K_p f(z)$
by summing $W_p f((z-Y_p)/W_p)$ over all positive gap lists
of length $p$ with $W_i<2^{-s_i/16}$ for $1\le i\le p$
and $Y_p\equiv z\bmod 3^p$, inverting two. The congruence
ensures an integral argument. The sum of unrestricted weights
is $3^p$. Put $K_0 f=f$.
For independent gaps of mass $2^{-g}$ at $g\ge1$, write
$\Pi_r(z)=3^r\Pr(Y_r\equiv z\bmod 3^r)$ and $\Pi_0=1$.
Removing the inequalities after gap $p$ gives
$K_{p+q}\Pi_r\le K_p\Pi_{q+r}$ for nonnegative integers
$p,q,r$, by factoring the weight and using
$Y_{p+q}=Y_p+W_pY'_q$ for the remaining list.

For $p\ge1$ and nonnegative $f$ of period $3^a$ with
$0\le a\le p/15$, we claim
$$
 K_p f\le9p(Y^*+1)\operatorname{av}f+(17/50)^p\max f,
$$
where the average is over one period. Indeed $N_i=2^{s_i}Y_i$
is odd, with $N_1=1$ and $N_i=3^{i-1}+2^{g_i}N_{i-1}$ for
$i>1$. At fixed $h=s_p$, the powers of two dividing
$N_i-3^{i-1}$ recover $g_p,\ldots,g_2$ recursively and the
total gives $g_1$. Each argument class $b\bmod 3^a$ requires
$N_p\equiv2^hz-3^pb\bmod 3^{p+a}$. In $[0,2^hY^*)$ this
allows at most $1+2^hY^*/3^{p+a}$ lists. Multiplying by
$3^p2^{-h}$ and summing against $f(b)$ gives at most
$(Y^*+3^{p+a}2^{-h})\operatorname{av}f$. Here
$h>16\theta p/15\ge\theta(p+a)$, so the second term in
parentheses is below one. There are at most $9p$ totals through $10p$.
Above that, Markov's inequality with
$\mathbb E(4/3)^{g_i}=2$ bounds the unrestricted weight by
$(6(3/4)^{10})^p<(17/50)^p$.

For integers $r>q\ge1$ use `eng_digit_lemma` (a), proved in
`paper/parts/p07_machinery/ternary_digits.tex`, with
$j=h=r$, $h_0=q$, $Q=1$ and exponent four. The modulus costs
zero bits and $h=j$ is admissible. Forgetting $s_r$ gives
$$
             \operatorname{av}|\Pi_r-\Pi_q|\ll q^{-3},
$$
since the low $q$ digits equal those of $Y_q$ and the estimate
fills the others uniformly. This is the oscillation in
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao, Proposition 1.14]],
here obtained from the paper's digit estimate.

Start at $p=64$ and repeatedly set $a=\lfloor p/64\rfloor$,
$p'=p+a$, $a'=\lfloor p'/64\rfloor$. For $a\le r\le a+a'$,
$a\ge p/128$ and $r\le129p/4096<p/15$. The operator bound
with period $3^r$ gives
$$
  \sup_z K_p|\Pi_r-\Pi_a|(z)
       \ll p a^{-3}+(17/50)^p3^r\ll p^{-2}.
$$
Dropping the last restrictions therefore gives
$$
 \sup_z K_{p'}\Pi_{a'}(z)\le\sup_z K_p\Pi_{a+a'}(z)
                 \le\sup_z K_p\Pi_a(z)+O(p^{-2}).
$$
The initial supremum is at most $3^{65}$ and the errors sum
since $p'\ge(1+1/128)p$. Every $p+a\le j\le p'+a'$ also has
$K_j1\le K_p\Pi_{j-p}$. These intervals and the trivial bound
$K_j1\le3^j$ for $j<65$ prove $M_*=\sup_{j,z}K_j1(z)<\infty$.

Finally $x=2^d x_j$ for $d\ge0$. For $z\ge2Y^*$ we have
$1/x\le2^{1-d}W_j/z$. Each list and $d$ determine at most
one $x$, and $j\le16\log_2 X$ for $x\le X$. Summing gives
$$
       \sum_{\substack{x\le X\\\Lambda(x)=z}}\frac1x
       \le \frac{4M_*}{z}(16\log_2 X+1).
$$
By partial summation of the label count, the left side is
$\varpi(\{z\})\ln X+o(\ln X)$ at each fixed $z$. This yields
the absolute upper bound $64M_*/(z\ln2)$. For $z<2Y^*$ use
$\varpi(\{z\})\le1$ and enlarge the constant.
