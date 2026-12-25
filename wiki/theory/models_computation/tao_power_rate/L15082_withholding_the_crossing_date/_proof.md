---
name: theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date/_proof
desc: |
  No top level of positive measure exists for the
  density with zero overshoot. An optimal list without
  the date would have to miss an entire real strip.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date/_proof

***

For [[theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date/_index|L15082]]
## Removing the date

In L15080 first replace $g_v$ by the mean at depth $d$
and keep $d$ fixed. Before optimizing sum the masses over
counts. At $y$ the resulting mass is
$2^{-r}G^{(d)}(y/2^r,y)$ up to vanishing summed error,
where the superscript uses cylinder means throughout.
The rotation average (3) there applies uniformly in the
endpoint of integration in $v$. Indeed the weighted sums
are monotone in the cutoff with continuous limits and
there are only finitely many trit classes.

For each binary row the pairs $(y/2^r,y\bmod3^d)$ tend
to uniform product measure uniformly over the rows by
counting progressions. The cylinder functions are
continuous in the first coordinate. For a bounded
nonnegative function $F$ on a probability space, the
top fraction $\beta$ of mass, allowing fractional ties,
equals
$$
          \inf_{0\le t\le\sup F}
                \left(\beta t+\int(F-t)_+\right).
$$
Take an upper quantile for equality. Row convergence
holds uniformly in $t$ by the Lipschitz bound. Use
$\beta=\min(s/N,1)$. Product measure allows splitting
ties. Let $d$ grow by first norm convergence.

## Strict comparison

The density $g_0$ cannot attain its essential supremum
$M$ on a set of positive measure. We need only consider
finite $M$. Take $j\to\infty$ with $n=\lceil\theta j\rceil$
and $\delta=n-\theta j\to0$. After $n-j$ zeros and $j$
ones, all tests at zero pass and the last margin is
$\delta$. Delay the last one by two or four zeros for
two further disjoint prefixes. Each prefix admits every
tail surviving at zero. For the first prefix the final
offset has the form $P+3^{j-1}2^{-n}(1+3w)$.
Keeping that offset for the other prefixes gives the tail
coordinates $4w+1,16w+5$. Each prefix embeds Haar measure
with density $3^j$ on the image cylinder, so a.e.
$$
 M\ge2^{-\delta}
          (g_0(w)+g_0(4w+1)/4+g_0(16w+5)/16).
$$
Take the countable limit. For any unit $w$ one of the
other arguments is a unit. Both maps preserve Haar
measure. Thus $g_0(w)<M$ almost everywhere by L15080.

Choose an optimal set $E$ for $G$ by thresholding.
At fixed $v$ the best mass of $1_{x\le2^{-v}}g_v(z)$
is $2^{-v}G_v(2^v\alpha)$ by the notation in L15080,
since integration in $x$ permits ties to be split.
Equality in the comparison therefore requires optimality
at almost every $v$. Choose such a $v>0$ with
$\alpha<(2/3)2^{-v}$. Positivity forces $E$ to lie
inside $x\le2^{-v}$ up to measure zero. It must also be
optimal at zero by taking optimizing parameters down
to zero. Indeed the reversed margins $l-\theta B_l$
tend to infinity and
the positive minimum on surviving paths gives first
norm continuity from the right at zero. The omitted strip
contains every positive measure upper level set of $g_0$
in the same proportion. Hence $E$ can optimize at zero
only by attaining $M$ almost everywhere, a contradiction.

## Short lists

Keep the tests through the $n$th one and spread mass
uniformly in the resulting cylinders of depth $n$. Write
$h_{n,v}$ for this density. Each multiplier
$A_i=3^i2^{-t_i}$ at a one is below $2^{-v}$.
For fixed $t=t_n\le8n$, the integer
$2^t\sum_{i=1}^n A_i/3$ determines the word by successive
valuations at two and lies in one residue class modulo
$3^n$ for a given cylinder. Its size is at most $n2^t/3$
and each word contributes $3^n2^{-t}<1$. This gives
$O(n+1)$ per duration. Beyond $8n$ the moment of the
duration at $\sqrt2$ bounds the contribution by
$(3(1+\sqrt2)/16)^n$. Thus $\|h_{n,v}\|_\infty\ll(n+1)^2$.

Keep the tests in both densities only through the first
$\lfloor n/2\rfloor$ ones. The error is exponentially small
since $\mathbb E\sqrt{A_i}=(\sqrt3/(2\sqrt2-1))^i$.
Conditional on that prefix, use L13756 proof of (E2)
at zero excess on the remaining fair suffix. At trit
$h$ iterate $\lfloor(\log_{12}h)/2\rfloor$ times.
Each squared information factor is $O(\ln h/\sqrt h)$.
Taking square roots and summing the resulting first
norm bounds from the remaining precision to infinity
gives $\|h_{n,v}-g_v\|_1\ll\exp(-c_0\ln^2(n+2))$ for
some $c_0>0$. Interpolate the successive differences
with their polynomial supremum bound and sum to get
all finite moments.

Using $h_{n,v}$ in the list formula costs at most a
constant times this error in first norm by translation
invariance. Its contribution is $O((s/N)(n+1)^2)$.
Take $n$ just above $\exp(C'\sqrt{\ln(eN/s)})$ with
large $C'$. The lower bound uses the number of nonzero
entries in each row. For (2), replacing every entry by
the supremum gives the upper bound. Averaging $g_v$ on
cylinders of any fixed depth $d$ can only lower the
integrated best sum by convexity under a common random
translation in $3^d\mathbb Z_3$. Once $N/2\ge(s+1)3^d$
every row meets each cylinder at least $s$ times. Thus
the scaled lower bound is the integral of the cylinder
maximum with weight $2^v/\gamma$. These maxima increase
to the essential supremum by cylinder differentiation.
