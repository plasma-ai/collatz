---
name: theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_proof
desc: |
  Bound the tail of the late labels on each shell.
  Sum the early labels by exit time. Control the
  overlap after normalization even as the order
  approaches one arbitrarily quickly.
tags: []
sources: []
created: 2026-12-13T06:32:57Z
updated: 2026-12-13T06:32:57Z
---

# theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_proof

[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|..]]

***

Use the notation of the statement. In particular $L_Y(x)$
is the least integer in the cut component of $x$. For
$s>1$ the normalized weights of the components sum to one.
The expression in (1) is $Z^{1/s}/(1-Y^{1-s})$ times the
excess of the sum of their $1/s$ powers over one.

## Late labels have uniformly small tails

Write $s=1+\epsilon$ and $\alpha=1/s$. Take $1<s\le3/2$.
Call $x$ early if it exits $[1,Y]$ by date
$l=\lfloor\log_2 x\rfloor$, otherwise late, as in
[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof|L13824]]. On each shell $2^l\le x<2^{l+1}$
restricted to $x\le Y$, the following holds.
$$
 2^{-l}\#\{x\text{ late}:L_Y(x)>K\}\ll_A(1+\ln K)^{-A}
                         \qquad(K\ge1)                         \tag{3}
$$
for every fixed $A>0$.

Assume $K$ large and less than $2^{l+1}$. Use
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790 §2]]
on the entire interval through $2^{l+1}$, at input height
$B=l+1$ and stopping threshold $R=(\log_2 K)/3$.
Specifically let $H_j$ count the ones in $j$ fair bits,
and stop at the first $\tau$ with
$B-\tau+H_\tau\log_2 3\le R$.
The failure probability is $O_A(R^{-A})$. At date
$\tau+O(R^{1/8})$, taking the specified delay rounded up,
the ordinary trajectory agrees with that of an input
at most $2^R$ advanced by just that delay. The state
therefore does not exceed $K$ for large $K$.

It suffices to keep the trajectory inside $[1,Y]$ until
it first reaches $[1,K]$ or that agreement date. Up to
date $l$ this is exactly the late condition. Except on
a further set of probability $O(e^{-c l})$, the fair stop
$\tau$ is at most $C l$ and the fair counts at every date
$j\ge l$ are at most $.54j$, by the binomial bound.
Indeed the fair height is at most $B-j(1-.54\log_2 3)$
under this count bound.
Before the stop the actual count error is $O(l^{1/4})$
by the cited coupling since the fair heights are $O(l)$.
Between the stop and agreement we can bound additional
counts by the number of intervening steps. Thus if the
agreement date exceeds $l$, at every date $j$ from $l$
through agreement the ordinary odd count is at most
$.55j$ for large $l$. If $\tau<l$ use the fair count
at $l$ to bound the fair count at $\tau$. While no
earlier state has been at most $K$,
$$
 \log_2(T^j x/x)
     \le -j+.55j\log_2 3+j\log_2(1+1/(3K))<0 .
$$
This proves (3) as the full interval has length twice
the untruncated shell.

Index labels by their numerical minima $z$. Put
$$
 p_z=Z^{-1}\sum_{\substack{x\le Y\text{ late}\\L_Y(x)=z}}x^{-s},
 \qquad
 q_z=Z^{-1}\sum_{\substack{x\le Y\text{ early}\\L_Y(x)=z}}x^{-s}.
$$
By (4) of [[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof|L13824]] there are $O(2^{(1-d)l})$
late labels on shell $l$ for some $d>0$. By (3) the raw
late mass with label $>K$ on it is
$O_A(2^{-\epsilon l}(1+\ln K)^{-A})$. Hölder on this
shell, then subadditivity over shells, gives
$$
 \sum_{z>K}p_z^\alpha\ll_A
 \frac{(1+\ln K)^{-A\alpha}}{Z^\alpha}
       \sum_{l\le\log_2 Y} 2^{-d\epsilon\alpha l}
 \ll_A (1+\ln K)^{-A\alpha}.                                  \tag{4}
$$
Indeed $Z\asymp\min(\ln Y,1/\epsilon)$ and $Z^{1-\alpha}$
is uniformly bounded. Thus the estimate is uniform even
when $\epsilon\ln Y\to\infty$.

## Early labels and the fair maximum

Let $w_z=Z q_z$. In the joint limit,
$$
                \sum_z w_z^\alpha\longrightarrow b.            \tag{5}
$$
The contribution from exits after date $m$ to this sum is
bounded by the sum of $1/x$ over such early exits. For an
exit at $j\le l$ the bound in [[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof|L13824]] gives an
exponentially small fraction on the shell for large $j$.
The inequality $x+1\ge(2/3)^j(Y+1)$ leaves only $O(j+1)$
shells. Thus the error decays exponentially in $m$,
including for $s=1$.

At fixed $m$ each label of an exit by $m$ covers at most
$2^m$ such starts. The sum of the norms on them lies
between $2^{-m(1-\alpha)}$ and one times their total
reciprocal mass. That mass tends to
$\mathbb E\ln\max_{0\le j\le m} A_j$. In fact fix the
first $m$ parities. They specify one class modulo $2^m$
and each state is $A_j x+O_m(1)$. First exit by $m$
therefore tests $x>Y/\max_{0\le j\le m} A_j+O_m(1)$.
Here all these starts have $l\ge m$ for large $Y$.
Integrating $1/x$ on the class and summing proves the
assertion. This proves (5) and $\sum q_z=O(1/Z)$.

For fixed $z$, the late mass $p_z$ tends to the density
$d_z$ of the full component with least site $z$, or zero
if there is none. Indeed the full component labels have
the density law by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. Partial summation transfers it
to the current weights since $Z\to\infty$. Full and cut
labels agree whenever the cut label is bounded by a fixed
$K$ and $Y$ is sufficiently large for those $K$ sites.
Each such site has a fixed finite path to its true minimum.
Use (4) and the early mass bound. This proves the assertion
and the total limiting mass is one.

## The entropy scale

By (4),
$$
       \sum_z\frac{p_z^\alpha-p_z}{1-\alpha}
                      \longrightarrow H((d_z)_z)<\infty .      \tag{6}
$$
For detail the summand is at most $p_z^\alpha\ln(1/p_z)$.
On $2^j\le z<2^{j+1}$, write $M_j$ for the sum of
$p_z^\alpha$. Concavity bounds the sum of this majorant by
$\alpha^{-1}M_j\ln(2^j/M_j)$. By (4) with large $A$, these
bounds have a uniformly summable tail. Pointwise passage
at zero also follows from the majorant. By integral comparison
$Z=(1-Y^{-\epsilon})/\epsilon+O(1)$ and $Z\to\infty$.
Hence $Z^\alpha(1-\alpha)/(1-Y^{-\epsilon})\to1$.

Separating the early labels from the late ones costs $o(1)$
on this scale. For $u,v\ge0$,
$$
 0\le u^\alpha+v^\alpha-(u+v)^\alpha
         \ll (1-\alpha)(uv)^{\alpha/2}.
$$
Divide by $(u+v)^\alpha$ if the sum is positive. Each
difference $t^\alpha-t$ on the probability pair is bounded
by $(1-\alpha)t^\alpha\ln(1/t)$. For the smaller entry
use $t^{\alpha/2}\ln(1/t)\ll1$, for the larger use
$-\ln(1-t)\ll t$. Apply Cauchy–Schwarz to the products for $u=p_z$
and $v=q_z$. By (4), $\sum p_z^\alpha$ is bounded,
including the term at one, and (5) gives
$\sum q_z^\alpha=O(Z^{-\alpha})$. Multiplication by
$Z^\alpha/(1-Y^{-\epsilon})$ thus gives an error
$O(Z^{-\alpha/2})$.

Finally the early contribution is
$$
 \sum_{w_z>0} w_z^\alpha
         \frac{1-(w_z/Z)^{1-\alpha}}{1-Y^{-\epsilon}}.          \tag{7}
$$
Every fraction is bounded by $1+\ln Z/\ln Y$ since
$w_z\ge Y^{-s}$ and $1-e^{-t}$ is concave on $t\ge0$.
We may truncate to exits by $m$. The resulting change
in (7) is $O(\sum_{\text{omitted}}1/x)$ uniformly.
To see this, for $q=q'+q''$ the increase of $q^\alpha-q$
from $q'$ is at most $(q'')^\alpha-q''$ by subadditivity,
and is at least $-(1-\alpha)q''$ by the derivative on
$[0,1]$. Apply the same fraction bound to the omitted list.
At fixed $m$ all nonzero truncated $w_z$ are between
$Y^{-s}$ and $C_m Y^{-s}$. The fractions tend uniformly
to one, even if $\epsilon\ln Y\to0$, by the same concavity
bound in both directions. Hence (7) tends to $b$ by (5).
Combining with (6) proves (1). At fixed $Y$ the stated
extension follows by differentiating the finite sum or by
letting $\alpha\uparrow1$ with the label probabilities
continuous. A diagonal choice of $s$ at each $Y$ gives (2).

Every component has positive density. Follow an odd
departure to a site prime to three and halve until odd.
For that fixed odd target use [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with ternary precision zero. All the visitors counted
there are in this component. Thus entropy zero for
the full law is equivalent to a single component,
which is equivalent to all starts reaching one.
