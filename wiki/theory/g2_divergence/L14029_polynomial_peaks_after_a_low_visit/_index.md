---
name: theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit
desc: |
  Power decay of the largest exit mass after
  a low visit is equivalent to polynomial bounds on all peaks.
  One duration and one odd count work for all labels.
tags: []
sources: []
id: L14029
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. For
  integer X>=2 put n=X^2, B=floor(X^(1/100)). On first
  visiting [1,B], follow the path to its first exit from
  [1,X] or first repeat from that visit onward. Record the
  last site before exit, or the minimum on the cycle at
  its first occurrence from that visit. Keep only date 2n
  from the original start x with n prior odd departures.
  At each label sum sqrt(pi n)/(cx), c=ln(4/3)/2.
  The sum and maximum over exit labels tend to the total
  and largest densities of escaping components. Over cycle
  labels other than 1 they tend to the total and largest
  densities of components entering other cycles. Components
  use arbitrary meeting offsets and empty maxima are zero.
  Power decay in X of either the sum or the maximum over
  exit labels is equivalent to sup_i T^i a << a^A for some
  A>0 on all positive starts a. From a maximum O(X^(-b)),
  b>0, one may take A=max(100,1/b).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006]
created: 2026-12-17T00:53:24Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_proof|_proof]]: Cut at the first tilted minimum. Each small
site contributes its own mass at the same pair of counts.

***

**Use the same two counts at every exit from a box. Power decay
of the largest exit mass is equivalent to a polynomial bound on
the height reached from every starting integer. The exit sum and
a separate cycle sum recover the two possible kinds of failure
to reach one.**

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Take integer
$X\ge2$ and put
$$
 n=X^2,\qquad B=\lfloor X^{1/100}\rfloor,\qquad
 c=\tfrac12\ln(4/3).
$$
From a start $x$ wait for the first visit to $[1,B]$, allowing
time zero. From this visit start checking for repetitions, and
follow the path until it leaves $[1,X]$ or repeats a site.

* On leaving, record the last site $y$ before the exit.
* On repeating, record the minimum $y$ on the cycle at its first
  occurrence from the visit onward.

Keep the path only if the recorded date from $x$ is $2n$, with
exactly $n$ odd departures before it. Write $F_X(y)$ for the
sum of $\sqrt{\pi n}/(cx)$ on the retained paths at $y$.
This is finite. Only $x\le X(4/3)^n$ can contribute, by the
forward formula. A path missing $[1,B]$ through $2n$ is discarded.
At most $X$ further steps suffice to determine the outcome.

Let $E_X$ sum the exit masses, and $C_X$ the cycle masses at
$y\ne1$. Write $M_X$ and $L_X$ for the corresponding maxima,
taking empty maxima to be zero. An exit site cannot also be a
recorded cycle minimum.

## Peaks

The following are equivalent.

* $M_X\ll X^{-\delta}$ for some $\delta>0$.
* $E_X\ll X^{-\delta}$ for some $\delta>0$.
* $\sup_{i\ge0}T^i a\ll a^A$ for some $A>0$ and all positive
  integers $a$.

The exponents in the first two conditions can differ. From the
first one may take $A=\max(100,1/\delta)$. A bound on peaks alone
allows additional cycles.

## Component masses

Use components under eventual meeting with arbitrary time offsets.
Write $d_U$ for the natural density of a component $U$. Let
$\mathcal E$ consist of the escaping components and $\mathcal C$
of the components with a cycle other than $\{1,2\}$. Then
$$
 E_X\longrightarrow\sum_{U\in\mathcal E}d_U,\qquad
 M_X\longrightarrow\sup_{U\in\mathcal E}d_U,\qquad
 C_X\longrightarrow\sum_{U\in\mathcal C}d_U,\qquad
 L_X\longrightarrow\sup_{U\in\mathcal C}d_U.
$$
Use zero for an empty supremum. In particular every start reaches
one if and only if $\liminf_X\max(M_X,L_X)=0$.

## A uniform lower bound at each exit

Let $D$ be the positive integers $u$ with $2^{i/128}T^i u\ge u$
for all $i\ge0$. Write $\mu$ for the probability law of the first
tilted minimum in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. For $u\le B$ let $Y_X(u)$ be the label
from $u$ before imposing the two counts. Set
$$
 P_X(y)=\sum_{\substack{u\in D,\ u\le B\\Y_X(u)=y}}\mu(u).
$$
For some absolute $\eta>0$ there are nonnegative $R_X(y)$ with
$$
 F_X(y)=\big(1+O(X^{-\eta})\big)P_X(y)+R_X(y),\qquad
 \sum_y R_X(y)\ll X^{-\eta}.                                    \tag{1}
$$
All bounds are uniform in $y$. In particular any $u\in D$ through
$B$ prime to three gives $F_X(Y_X(u))\gg1/u$ for large $X$.
The upper bound needed to exclude such contributions at exceptional
labels remains open.

## Roadmap

The uniform power bound for the largest exit mass remains to
be proved. Exceptional labels matter even at low density.
