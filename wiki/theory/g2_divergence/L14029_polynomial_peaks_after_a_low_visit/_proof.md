---
name: theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_proof
desc: |
  Cut at the first tilted minimum. Each small
  site contributes its own mass at the same pair of counts.
tags: []
sources: []
created: 2026-12-17T00:53:24Z
updated: 2026-12-17T00:53:24Z
---

# theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_proof

[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|..]]

***

Use the notation of the
[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_index|statement]]
and binary logarithms. Put $\sigma=1/128$.

## 1. Strict prefixes at two fixed counts

For an odd $u$, write $V_u(k,l)$ for the sum of $u/x$ over
starts reaching $u$ in $k$ steps with $l$ odd departures and
$T^i x>2^{\sigma(k-i)}u$ for $0\le i<k$. Include the empty
path. Write $p_k(l)=2^{-k}\binom kl$, zero outside its range
or for negative $k$.

Retain both variables in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1, strict arrivals]].
Its signed errors $E_i(a)$ at terminal $u$ have
$$
 E_i(a)=0\quad(a<i),\qquad
 \sum_{i,a\ge0}(1+a)|E_i(a)|\ll1
$$
uniformly, including at periodic terminals. With $s$ marking
duration and $r$ odd count the factor for initial halvings and
free gaps is
$$
 \frac1{1-s/2}\frac1{1-rs/(2-s)}
               =\frac1{1-s(1+r)/2}.
$$
Thus with $\kappa_u=\sum_{i,a} E_i(a)$ we have for $k\ge0$
$$
 V_u(k,l)=\sum_{i,a} E_i(a)p_{k-a}(l-i)
         =\kappa_u p_k(l)+O((1+k)^{-1}).                       \tag{2}
$$
Indeed consecutive binomial masses differ by $O((1+k)^{-1})$
by their ratio and the Gaussian bound. Pascal's identity gives
the same estimate for changing duration by one. For $a\le k/2$
the cost of replacing the atom is $O(a/(1+k))$. On the rest
use the first moment directly. In particular
$V_u(k,l)\ll(1+k)^{-1/2}$ uniformly.

On $D$, equation (6) there gives $\kappa_u/u=c\mu(u)$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778, the law of tilted minima]],
$\mu(u)\asymp1/u$ for $u\in D$ prime to three, and the
remaining sites have zero mass. Every member of $D$ is odd
since a halving strictly decreases the tilted value.

## 2. A sparse set of possible labels

For some fixed $d>0$,
$$
                  |T^a([1,2^a])|\ll 2^{(1-d)a}.
$$
The first $a$ parities run over all binary words since fixing
each next bit determines one of two lifts, by the odd numerator
of the slope. More than $0.55a$ odds occur on an exponentially
small fraction by the binomial bound. With at most that many,
the endpoint is at most $3^{0.55a}+(3/2)^a$ by iterating the
affine formula.

The union of cycles has $O(V^{1-d})$ sites through $V$ by
injectivity of each iterate on that union, taking
$a=\lceil\log V\rceil$. All possible exit labels from starts
through $B$ lie above $(2X-1)/3$ and there are at most $B$ of
them. Thus the set $A_X$ of these labels together with all
cycle minima in the box obeys the same bound uniformly in $X$,
decreasing $d$ if necessary. The time $t(u)$ from $u\le B$
to its recorded site is $O(X^{1-d})$. All sites through that
date are distinct and, from date $\lceil\log X\rceil$ onward,
lie in the image just bounded with $a=\lceil\log X\rceil$.

Keep a site $u$ if it visits $A_X$ at some date $t$ while
$2^{\sigma i}T^i u\ge u$ through $t$. By
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof of (8)]],
for some fixed $e>0$,
$$
 \sum_{u>R,\ u\ {\rm kept}}1/u+\sum_{u>R,\ u\in D}1/u
                    \ll R^{-e}.                                \tag{3}
$$
Indeed the first such visit also lies in this interval. The
bound for $D$ uses just the long initial tilt estimate there.

## 3. Cutting the retained paths

Cut at the first minimum of $2^{\sigma i}T^i x$ through date
$2n$. Write $k$ for the cut date, $u$ for its site and
$t=2n-k$. The prefix is strict. The suffix satisfies the tilt
inequality through $t$, so $u$ is kept. It is odd since the
terminal is odd and otherwise an immediate halving improves
the tilted value.

First suppose $u\le B$. The low visit has occurred by the cut.
If earlier, it was fewer than $128\log B$ steps before the cut
by strictness. The value plus one grows by a factor at most
$3/2$ per step and
$$
                (B+1)(3/2)^{128\log B+1}< X
$$
for large $X$. Thus there was no exit between the visit and the
cut. A cycle minimum could not have been passed earlier either.
If so, $u$ would lie on the cycle and be at least that earlier
value, contrary to strictness. Hence the label is $Y_X(u)$ and
$t=t(u)$. For an exit the same growth bound forces
$t>128\log B$. After that date the tilt inequality at $u$
holds automatically by positivity. For a cycle the unweighted
value never goes below its terminal minimum again. In both
cases $u\in D$.

Conversely for $u\in D$ through $B$, join any strict prefix
ending there to the path from $u$ to $Y_X(u)$. The same argument rules out a
prior exit after low entry or a prior cycle minimum. Any
repetition after low entry before the chosen minimum would
already include that minimum. The suffix tilt makes $u$ the
first minimum site through the recorded date. With $b(u)$
the number of odd departures during $t(u)$, these cuts give
the exact contribution at $y$
$$
 \frac{\sqrt{\pi n}}c
 \sum_{\substack{u\in D,\ u\le B\\Y_X(u)=y}}
       \frac{V_u(2n-t(u),n-b(u))}{u}.                           \tag{4}
$$
Here $k=2n-t(u)$, $l=n-b(u)$ satisfy $|2l-k|\le t(u)$.
Stirling's formula gives
$$
 \sqrt{\pi n}\,p_k(l)
 =\sqrt{2n/k}\exp(-(2l-k)^2/(2k))(1+O(1/n))
 =1+O(X^{-2d})
$$
using Section 2 and $n=X^2$, taking $d<1/2$. For $3\mid u$
there are no such prefixes since $l>0$ and an odd departure
makes all later states prime to three. At every other $u$
in (4), $\kappa_u\asymp1$. Thus (2) makes (4) equal to
$(1+O(X^{-2d}))P_X(y)$.

For $u>B$ no low visit can precede the cut since it would
have a smaller tilted value. Therefore the path from $u$
determines the first low visit and the recorded date, giving
only one pair of complementary counts for each $u$. These
contributions form $R_X(y)$. For $k\ge n/4$, (2) bounds the
scaled contribution per cut site by $O(1/u)$, giving a total
$O(B^{-e})$ by (3).

For $k<n/4$, the forward identity is
$$
 y=x(3/4)^n\prod_{i<2n,\ T^i x\ {\rm odd}}
                 (1+1/(3T^i x)).
$$
Before the first low visit every input exceeds $B$, and from
there at most $X$ steps remain. Thus the product is at most
$\exp(n/(3B)+X/3)=2^{o(n)}$. Consequently
$u\ge x2^{-k}>2^{0.16n}$ for all large $X$. Even the full
factor $\sqrt n$ in the scaled bound from (2) is absorbed
by (3) at this threshold. This proves (1) of the statement.

## 4. Heights and components

Suppose $M_X\ll X^{-\delta}$. If $a\le B$ is prime to three
and ever exceeds $X$, take its first global tilted minimum
$u\le a$. This occurs by $128\log a$, hence before exceeding
$X$ by Section 3. Then $u\in D$ is prime to three and gives
$M_X\gg1/u\ge1/a$. Thus any such start has $a\gg X^\delta$.
For $a>B$ already $a>X^{1/100}$. Take $X$ one less than
any sufficiently large attained height. This gives the
claimed peak bound for starts prime to three. Otherwise
halve to the first odd input and take one more step to a
site prime to three of size at most $2a$.

Conversely a polynomial peak bound $Cu^A$ forces every $u$
in (4) giving an exit to exceed $(X/C)^{1/A}$. Equations
(1) of the statement and (3) give power decay of $E_X$.
The inequality $M_X\le E_X$ completes the equivalence.

By L13778 each component has density equal to its $\mu$ mass.
It contains a member of $D$ prime to three, by taking the
first tilted minimum from the site after any odd departure.
Thus each density is positive. Truncate $\mu$ to finitely
many sites at arbitrarily small cost in total mass. For
large $X$ every retained site in a cyclic component gives
its cycle minimum, and the retained sites in any one escaping
component share an exit since they meet before leaving the
box. Different components cannot share a label. Apply (1)
of the statement and then remove the truncation to obtain
both limits of sums and both limits of maxima.
