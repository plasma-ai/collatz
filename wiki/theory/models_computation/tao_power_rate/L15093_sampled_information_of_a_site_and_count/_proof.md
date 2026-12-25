---
name: theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_proof
desc: |
  Charge each comparison error at its current
  height. At the low stop a pair leaves boundedly
  many dates at a fixed cutoff.
tags: []
sources: []
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_proof

***

For [[theory/models_computation/tao_power_rate/L15093_sampled_information_of_a_site_and_count/_index|L15093]]
fix a large cutoff $r$. With $i$ fair steps taken let
$s=v-i+\theta A_i$ and $h=n-i$. Stop when $s\le r$
or $h\le s/4$. At a low stop take a uniform integer
through $2^s$ and complete $h$ actual steps, adding
the prefix count. Otherwise complete the fair bits.
For suffix count $b$ take the site uniformly through
$2^{s-h+\theta b}$ in the residue class modulo $3^b$
of the suffix offset. Denote this comparison pair by
$Z^*$.

At each node use the actual continuation from its
fresh uniform integer. Subtract the fair average
of the two child laws or at a stop the comparison
law. Weighted by the reaching probabilities $w$,
these differences telescope to the difference of
the final laws. Each has support $O(2^s)$ and first
norm $O_B(s^{-B})$ for every $B$. Internally this
uses L13897 or `eng_residue_lemma` in the article
to forget an odd image class modulo three in
$\lfloor s/8\rfloor$ steps. At a high stop each of
the $2^h$ words has $2^{s-h}+O(1)$ inputs and
translation moves the image interval by less than
one spacing. At a low stop there is no difference.

Match the common mass. For positive atom masses
$a,b$ the matched cost $\min(a,b)|\log(a/b)|^p$
is $O_p(|a-b|)$. Split the unmatched mass on each
side proportionally to the absolute weighted
differences at each atom. A node gets mass
$e\ll_B w s^{-B}$ on $M\ll2^s$ atoms. The mass
with information above $\log(M/e)+t$ is at most
$e2^{-t}$. Its total moment cost is therefore
$O_p(e(1+s+\log(1/e))^p)$, at most a constant times
$w s^{-p-1}(1+\log(1/w))^p$ for large $B$.
The walk visits a unit interval a bounded expected
number of times by `walk_averaging`. Up to $10v$
use the same support bound on $O(v^2)$ nodes per
interval. Later the sum of square roots of the
positive height weights decays exponentially in
the date by the binomial tail. Summation gives
$\|I(Z_n)-I(Z^*)\|_p\ll_p(1+\log v)/r$.

Conditioning on the type of stop costs bounded
moments by the chain rule for a binary indicator.
All moment estimates on an event include its mass.
At a high stop $A_n$ costs $g_n+O_{L^p}(1)$ by
the binomial peak and variance, since for $n>10v$
this stop has exponentially small mass. Given the
node and total count, read the $b$ ternary digits
of the offset from the right. In `eng_digit_lemma`
part (a) retain the duration through the $d$th one
from the right if it is at most $h$. Append the
count on the independent unused bits. Thus digit
$d$ given lower digits and count differs from
uniform by $O_B(d^{-B})$ in averaged first norm
on $b\ge d$. For probabilities $q_i$ on three points,
$\sum q_i|\log(3q_i)|^p\ll_p\sum|q_i-1/3|$.
Sum the norms for $B>p$. The uniform choice adds
$s-h+O(1)$ bits to $b\theta$, giving $V_n$.
Removing the node preserves the lower deviation
bound by convexity of $u(V_n+\log u)_+^p$ in the
site mass $u$. Support bounds the upper deviation.

At a low stop the crossing date fixes the count
at the crossing. Its atom is $O(1/\sqrt v)$.
The centered walk square martingale and bounded
overshoot give second moment $O(v)$ around
$(v-r)/\gamma$. As for a binomial count this gives
date information $g_n+O_{L^p}(1)$. The date leaves
at most $2^r$ pairs. For fixed restart and pair the
site determines the duration on escape. On a cycle
of length $l$ and count $k$, each extra lap changes
the stopping height by $l-\theta k>0$ in absolute
value. The unit overshoot interval permits only
$O_r(1)$ dates. The unused fair bits have negative
drift, so $(V_n)_+$ has bounded moments at fixed $r$.

Use increasing quantiles of the two scalar quantities
to minimize every convex power cost. Divide by
$\log v$, then send $v$ and next $r$ to infinity.
By L15091 and L14130 the chance of cycle entry by
$n$ is $a(n)(1-\delta)+o(1)$. Subtract the conditional
information in L15092. For $n<v/2$ its expectation
is $o(\log v)$ and otherwise $g_n=g+O(1)$. The central
value follows by the binomial absolute moment.
At late dates the positive height has exponentially
small moments. The chance of eventual but still
pending cycle entry is $o(1)$. This yields the
indicator law. By Theorem B(2) in the paper,
the invariant set of escaping starts has positive
density if nonempty.
