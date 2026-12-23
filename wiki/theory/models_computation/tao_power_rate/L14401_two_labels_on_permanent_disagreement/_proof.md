---
name: theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof
desc: |
  Count the remaining departures from ties. Expose an
  initial block of bits and erase the resulting ternary class.
  On surviving pairs the two scales separate beyond the
  remaining square root fluctuations.
tags: []
sources:
  - "David Leen, Exact rates in Collatz synchronization, version 1, Theorems 7.2 and 7.3"
  - "David Leen, Late synchronization and the geometry of Collatz families, version 1, Theorem 9.4 and Corollary 9.5"
  - "u/lean_assurance_lab, The asymptotic frequency of permanent disagreements between affine Collatz starts, version 1, main display and C1358"
created: 2026-12-23T03:05:54Z
updated: 2026-12-23T03:05:54Z
---

# theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof

***

For [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
we use the fair pair chain and the positive-integer comparison of
`pair_law.tex` in Part II. The estimates below specify how the
proof for fixed parameters extends. The argument for fair bits
uses Leen's count of departures from a tie.

## 1. A relative tail for fair bits

Put $p_j=\Pr_{\rm fair}(\tau>j)$. In order of increasing
adjusted count the sites are $u,3^{g_j}u+I_j$ with
$g_j=|D_j|$. Break ties as in `eng_pair_chain`. Write
$\Gamma_j=\sqrt{|I_j|/(1+3^{g_j})}$. The signed difference
$D_j$ is a martingale with increments of size at most one.
Away from zero its absolute value has zero drift. At zero the
gain is one for a departure and zero otherwise. Thus
$\mathbb E g_j$ increases to the stated series $L$. For $d=0$
and $I\ne0$ the first departure is at $1+\nu_2(I)$, since
common parity removes one factor of two. Hence $L\ge1$.

The trials at ties in `two_paths_common_bits_integer` bound the
expected count of ties before absorption, uniformly up to any
bounded stopping time, by $O(1+\Gamma_0)$. Monotone convergence
gives finiteness. Restarting this estimate at $j$, and using the
drift of `eng_pair_chain` only on surviving paths, gives
$$
 0\le L-\mathbb E g_j\ll p_j+\mathbb E\Gamma_j,\qquad
 \mathbb E\Gamma_{j+1}\le\kappa_0\mathbb E\Gamma_j+p_j
 \quad(0<\kappa_0<1).
$$
Take $k=\lceil C\ln(2+\Gamma_0^2)\rceil$ with $C$ large.
Then $\mathbb E\Gamma_j\ll1$ for $j\ge k$. The square moment
bound $\mathbb E(D_k-d)^2\le k$ gives $L-d\ll\sqrt k$.
At $t\ge2k$ restart at $\lfloor t/2\rfloor$ in the upper bound
of Theorem C. Since $\sqrt{\ln(2+z^2)}\ll1+z$ for $z\ge0$,
$p_t\ll L/\sqrt t$. Iterating the drift from $\lfloor j/2\rfloor$
gives $\mathbb E\Gamma_j\ll L/\sqrt j$ and
$L-\mathbb E g_j\ll L/\sqrt j$ for $j\ge4k$.

For $j=\lfloor\eta m\rfloor$ with $0<\eta<1/2$ fixed, eventually
$j\ge4k$. Also $\operatorname{Var}(g_j)\ll L\sqrt j$.
Indeed for $d\ge h=\lceil\sqrt j\rceil$ use
$\mathbb E(g_j-d)^2\le j$. Otherwise the chance of hitting $h$
by $j$ is at most $L/h$ by the submartingale maximal inequality.
After a first hit the conditional second moment at $j$ is at
most $h^2+j$, and without a hit $g_j^2\le h g_j$.

Discard $\Gamma_j>m^3$ and $g_j>H\sqrt m$ at cost
$O(m^{-3}+L/(H\sqrt m))$. On retained surviving histories use
the limit in Theorem C at the restart. The normalized intercept
is at most $m^6$, so compactness of the scaled gaps gives
a uniform additive $o(1)$ error for fixed $H,\eta$. It multiplies
$p_j\ll_\eta L/\sqrt m$. On absorbed histories the formula is
exact. Letting $H$ grow after taking upper limits gives
$$
 p_m=\mathbb E\operatorname{erf}(g_j/\sqrt{m-j})
                    +o_\eta(L/\sqrt m).
$$
Expand about the mean of the argument. The linear term averages
to zero and the second derivative is bounded. The variance
bound gives an error $O(L\sqrt j/(m-j))$. Replacing the center
by $L/\sqrt m$ costs $O(\eta L/\sqrt m)+o_\eta(L/\sqrt m)$.
Now send $\eta$ to zero. Since $L/\sqrt m$ stays bounded, the
error function is comparable to its argument, as required.

## 2. A delayed restart for integers

Take $x$ uniform on the integers in $[2^w,2^{w+1})$ in one
class modulo $3^\ell$, including $\ell=0$. Put $b=\lfloor w\rfloor$,
$n=\lfloor(b-b^{0.90})/\gamma\rfloor$, $r=\lfloor b^{0.84}\rfloor$.
We need the comparison of `pair_law_cutoff` at deterministic
$b/2\le m\le n$, tested on the states and counts at $m+r$
and their future. Initially $\Gamma_0$ may be large. Take
$$
 j=\left\lceil\sqrt{b(1+\ln(2+|I|))}\right\rceil=o(b).
$$
On the fair paths require both odd counts through each date
$i\le m$ to be within $b^{0.54}$ of $i/2$, and require
$\Gamma_i\le b^{10}$ only for $j\le i\le m$. Denote this event
by $G_m$. The cost of its complement is $O(b^{-9})$ by
binomial tails, the drift since $j\gg k$ with $j/k\to\infty$,
and a union bound.

The first $j$ low bits are fair at cost $O(3^\ell 2^{j-w})$ by
counting in progressions. On each retained prefix at $j$ the
lower adjusted count $a_j$ is at most $j$. The smaller-count site
runs in steps of $3^{a_j+\ell}$ on a translation of the octave
of log height $w_j=w-j+a_j\log_2 3$. This follows from its slope
$3^{a_j}2^{-j}$. The translation is $2^{o(b)}$ in absolute value
since each update has slope at most $3/2$ and additive term at
most $1/2$. Removing it within the class costs $2^{-b+o(b)}$.

For $a_j+\ell=0$ this gives a uniform site. Otherwise erase the
$a_j+\ell=o(b)$ digits by `tracks_erasing_residue` with
$s=\lfloor b/4\rfloor$. We have $2s\le w_j$, $j+s<m+r$ and
$g_j+\log_2(2+|I_j|)=O(b^{0.54})\le s^{7/10}$. In that lemma
the proof of `eng_digit_lemma` part (b) is used with its two
conditions separate. Each of finitely many rounds of length
$s_i=\lfloor s/100^i\rfloor$ has the preceding parameter sum
at most $s_i^{3/4}$, while the gap plus the index of the extra
digit is $o(s)\le s_i/100$. Summing arbitrarily high power
savings over the digits costs $O(b^{-2})$.

Now use the one-step comparisons of `pair_law_cutoff` from $j$
to $m$ on the original dates. They test states at $m+r$, keeping
the adjusted counts. The error is $O(b^{-0.68})$ including the
discarded histories. On $G_m$ the restart uses a fresh uniform
integer $Y$ at log height $w_m=w-m+a_m\log_2 3$, with $a_m$
the smaller adjusted count. The other site is $3^{g_m}Y+I_m$.
Both heights exceed $b^{0.90}/3$ after $r$ further steps.
Observe the original paths at a grid of these dates spaced
by $r$ from $\lceil b/2\rceil+r$ to $n+r$, including the last
endpoint. They stay large up to the first observation by
$Tz\ge z/2$. A later visit to $F$ would give log height at most
$O_F(1)+r$ at the next observation, since $Tz\le2z$. Thus the
probability of a visit through $n+r$ is
$O(b^{0.16}b^{-0.68})=O(b^{-0.52})$.

## 3. Surviving histories and labels

Here $p_n\sim\operatorname{erf}(L\sqrt{\gamma/b})\gg b^{-1/2}$.
The fair event
$$
 E=G_n\cap\{b^{0.48}\le g_n\le b^{0.53}\}
$$
has mass $p_n+o(p_n)$. The upper cutoff costs an exponential
tail. For the lower one take $h=\lfloor b^{0.99}\rfloor$.
Part 1 gives $p_n-p_{n+h}=o(p_n)$. Good survivors below the
lower cutoff have conditional survival for $h$ further steps at
most $O((1+b^{0.48}+\sqrt{\ln b})/\sqrt h)=o(1)$ by Theorem C.
This bounds their mass by $(p_n-p_{n+h})/(1-o(1))$.

Test disagreement at $n+r$, then test its persistence from that
date. Both vanish on paths absorbed by $n$ and have comparison
error $o(p_n)$. On $E$ write $v=w_n=b^{0.90}+O(b^{0.54})$ and
$g=g_n$. Apply the continuation estimate of `pair_law_continuation`
from `pair_law_visit` onward to the two restarted sites.
The hypotheses used there are precisely the bounds on $v,g,I_n$
on $E$. Permanent disagreement has conditional probability at least
$1-2\eta-o(1)$ for every fixed $0<\eta<1/2$. Letting $\eta$
decrease to zero gives
$$
 \Pr(\tau=\infty)\sim p_n,\qquad
 \Pr(n+r<\tau<\infty)=o(p_n).
$$
By Part 2 the labels can be read at $n+r$ at cost $o(p_n)$.
In particular unequal labels with eventual agreement have
probability $o(p_n)$.

Multiply the persistence test by two fixed label indicators at
$n+r$. On $E$ persistence can be dropped at cost $o(1)$ per
history and the restarted sites cannot visit $F$ in $r$ steps.
As in `pair_law_continuation`, replace $I_n$ by an independent
uniform $R$ in $[0,3^g)$ on the integers. The two versions of
the upper site coalesce by $\lfloor v/3\rfloor$ outside a set
of probability $O(b^{-0.18})$, before a visit to $F$ is possible.
Thus this replacement preserves its label up to that error.

The law of $(Y,3^gY+R)$ is within $O(2^{-v})$ in total variation
of the floors of $(2^vz,2^v3^gz)$ for $z$ uniform on $[1,2)$ by
the two incomplete endpoint cells. Since $g/\sqrt v\to\infty$
and $g\le2v^{0.6}$, `lem_separated_scales` with zero translation
gives a centered product mean $o(1)$. This step uses the rational
Subspace Theorem. The marginals converge by
`tracks_label_densities` and subtraction at the interval endpoints. The errors multiply the mass of $E$. After division
by the probability of permanent disagreement this gives the
product law pointwise and hence in total variation, by truncating
to finite sets of limiting mass arbitrarily close to one.

Sum over $(X/2^{i+1},X/2^i]$ for $0\le i\le\lceil2\log_2 B\rceil$.
The omitted proportion is $O(B^{-2})$ even in the prescribed class.
Nonpositive second sites and endpoint rounding cost $2^{-B+o(B)}$.
On these intervals $b=B-O(\log B)$, which by concavity changes
the error function by a factor $1+o(1)$. Finally take $F$ to
contain the defects of a mark. The mark is determined by its
label and the mean square difference of independent copies is
twice the variance.
