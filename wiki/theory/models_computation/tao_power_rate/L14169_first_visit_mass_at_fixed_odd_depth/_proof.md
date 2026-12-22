---
name: theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof
desc: |
  Sum the strict arrival rows over durations at one odd count.
  Cut first visits at a minimum before cycle entry. The reciprocal
  tail controls large targets in the absence of escape. An escaping
  start gives a persistent atom at a moving target.
tags: []
sources: []
created: 2026-12-22T05:56:02Z
updated: 2026-12-22T05:56:02Z
---

# theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof

***

For [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
we use the strict arrival estimates in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
The argument below derives the comparison at odd depth from
these estimates, following `odd_column`, `odd_strict_columns`
and `odd_visit_partition` in
`paper/parts/p04_backward_tree/odd_first_visits.tex`.

## From shortcut time to odd depth

For any positive target $z$ write $P(z)$ for its visitors,
including $z$, and put $j_z(x)=J_{t_z(x)}(x)$ on $P(z)$.
Use the same first-visit mark $D_x^{(z)}$ as on the card.
Multiplying the step ratios gives
$$
 D_x^{(z)}=\prod_{\substack{0\le i<t_z(x)\\T^ix\ {\rm odd}}}
              \frac{3T^ix}{3T^ix+1}.
$$
For $y\in U$ and odd $x\in P(y)$ each return to the odd sites
uses one odd departure. Thus $j_y(x)=\tau_y(x)$ and the mark
is $1/Q_{\tau_y(x)}(x)$. The starts $2^r x$ for $r\ge0$
have the same count and mark since their initial halvings
cannot hit $y$. Their weights sum to $2/x$. Consequently
$$
 \eta_{n,y}=\frac12
    \sum_{\substack{x\in P(y)\\j_y(x)=n}}\frac{\delta_{D_x^{(y)}}}{x}.
 \tag{1}
$$
This grouping of nonnegative terms applies before proving
finiteness. In particular $\eta_{0,y}=\delta_1/y$.

## Strict arrivals at one count

Let $\mathcal A_z$ consist of starts first reaching $z$ at
some time $\ell\ge0$ with $T^{\ell-b}x>2^{b/16}z$ for
$1\le b\le\ell$. Include even starts and even targets.
At count $i$ place weight $3^i2^{-\ell}$ per such start at
the offset $v=z-3^i2^{-\ell}x$. Call this row $D_\ell(i)$,
as in `strict_bands_rows` of `first_arrivals_uniform.tex`,
suppressing $z$. Use zero outside $0\le i\le\ell$.
The mark is $u_z(v)=1-v/z$. By strictness,
$$
 0\le-\ln u_z(v)\le\sum_{b\ge1}\frac{2^{-b/16}}{3z}<\frac8z .
$$
Thus $0\le v\le8$ and $z-v\ge e^{-8}z$ on all rows.

Set $p_\ell(i)=2^{-\ell}\binom{\ell}{i}$ on the same count
range and zero elsewhere. With convolution in the count put
$E_\ell=D_\ell-p_1*D_{\ell-1}$, including $E_0=D_0$.
We use two estimates from `first_arrivals_uniform.tex`.
By `strict_bands_measure`, for fixed $z$ the sums
$\sum_i D_\ell(i)$ converge on every interval to a finite
atomless measure $B_z$ with the same support bounds.
By `strict_bands_variation` with exponent two, uniformly
in $z$ and $\ell\ge0$,
$$
 \sum_i\sup_{\|A\|_\infty+\operatorname{var}A\le1}
       \left|\int A\,dE_\ell(i)\right|\ll(1+\ell)^{-2}.
 \tag{2}
$$
The tests are on $[0,8]$ with arbitrary values at jumps.

For $h\ge0$ put
$$
 G_h(z)=\frac12\sum_{\substack{x\in\mathcal A_z\\j_z(x)=h}}
                 \frac{\delta_{D_x^{(z)}}}{x},\qquad
 G_\infty(z)=(u_z)_*\left(\frac{dB_z(v)}{z-v}\right)
$$
and take $G_h(z)=0$ for $h<0$. To evaluate $G_h(z)$ on an
interval $J$ use
$$
 A_J(v)=\frac{\mathbf1_{\{u_z(v)\in J\}}}{\max(z-v,e^{-8}z)} .
$$
Its supremum plus variation is $O(1/z)$ since the reciprocal
factor is monotone and the numerator is an interval indicator.
The row weight is $(z-v)/x$, so
$$
 G_h(z)(J)=\frac12\sum_{\ell\ge0}\int A_J\,dD_\ell(h).
$$
Iterate the recurrence to obtain
$D_\ell(h)=\sum_{a=0}^\ell\sum_i p_{\ell-a}(h-i)E_a(i)$.
For $k\ge0$ we have $\sum_{b\ge0}p_b(k)=2$ by taking the
coefficient of $s^k$ in
$\sum_{b\ge0}((1+s)/2)^b=2/(1-s)$. For $k<0$ the sum is zero.
Thus (2) bounds the expanded sum of absolute integrals by
$O(1/z)$ and permits the rearrangement
$$
 G_h(z)(J)=\sum_{a\ge0}\sum_{i=0}^h\int A_J\,dE_a(i).
$$
Taking all $i$ telescopes in $a$ to $\int A_J\,dB_z$.
Indeed the partial sum through $a=L$ tests $\sum_i D_L(i)$,
and the only possible jumps of $A_J$ are null for $B_z$.
The omitted indices have $a\ge i>h$. Hence
$$
 \sup_{J\in\mathcal I}|G_h(z)(J)-G_\infty(z)(J)|
   \ll\frac1z\sum_{a>h}(1+a)^{-2},\qquad
 G_h(z)(\mathbb R),\ G_\infty(z)(\mathbb R)\ll1/z .
 \tag{3}
$$

## The cut before a first visit

For any periodic $y$ let $\mathcal C_y$ be its shortcut cycle
and $\mathcal W_y$ the sites outside it mapping into it in one
step. Otherwise take $\mathcal C_y=\varnothing$ and
$\mathcal W_y=\{y\}$. Put
$$
 L_y=\bigcup_{w\in\mathcal W_y}
   \{z\in P(w):2^{i/16}T^iz\ge z\text{ for }0\le i\le t_w(z)\}.
$$
By `first_visit_minima` in `first_arrivals_uniform.tex`,
for some absolute $\epsilon>0$ and all $R\ge1$,
$$
 \sup_{y\ge1}\sum_{\substack{z\in\mathcal C_y\cup L_y\\z>R}}
                    \frac1z\ll R^{-\epsilon}.
 \tag{4}
$$
The same lemma partitions $P(y)$ into the cycle starts and
the disjoint sets $\mathcal A_z$ for $z\in L_y$. Indeed, for
a start off the cycle choose $w$ to be the last site before
cycle entry, or $y$ itself if $y$ is nonperiodic. Cut at the
earliest minimum of $2^{i/16}T^ix$ through the visit to $w$.
The inequalities before this cut are strict and those after
it through $w$ are weak. Conversely any such strict prefix
may be attached. An earlier visit to $w$ would make $w$
periodic, and a path entering a cycle cannot leave it.

Now take $y\in U$. Write $k_z=j_y(z)$ and let $P_a$ push a
measure forward by $u\mapsto au$. The suffix from $z$ through
the first visit to $y$ adds $k_z$ odd departures and multiplies
the mark by $D_z^{(y)}$. Thus (1) gives
$$
 \eta_{n,y}=
   \sum_{\substack{c\in\mathcal C_y\\k_c=n}}
                   \frac{\delta_{D_c^{(y)}}}{2c}
   +\sum_{z\in L_y}P_{D_z^{(y)}}G_{n-k_z}(z).
 \tag{5}
$$
The size-cutoff identity `first_visit_series` in
`first_arrivals_uniform.tex` gives, in this notation,
$$
 \kappa\mu_y=\sum_{z\in L_y}P_{D_z^{(y)}}G_\infty(z).
 \tag{6}
$$
In fact the offset law at $z$ contributes
$dB_z(v)/(\kappa(z-v))$ at $D_z^{(y)}u_z(v)$, and finitely
many cycle starts have zero density.

By (3) and (4) both sums are finite in mass. Discarding sites
above $R$ costs $O(R^{-\epsilon})$ in each formula uniformly
in $y,n$. At fixed $y,R$ the remaining cycle terms vanish for
large $n$ and each remaining $n-k_z$ tends to infinity.
Positive dilations preserve the interval supremum. Apply (3)
to the finite sums and then let $R\to\infty$ to get
$e_n(y)\to0$.

## Uniformity over units

Suppose no positive orbit escapes. For fixed $R$ the union
of the forward orbits from $1$ through $\lfloor R\rfloor$
is finite. Only targets in this union can retain a term of
(5) or (6) after discarding sites above $R$. The fixed-target
limit holds uniformly on this finite set of unit targets.
Everywhere else $e_n(y)\ll R^{-\epsilon}$ at every depth.
Letting $R$ increase proves uniform convergence. This is the
case without escape of `mass_uniform_first` in
`odd_first_visits.tex`.

Conversely, an unbounded orbit cannot repeat. Take any odd
site $x$ on it. For $n\ge1$, $y_n=S^nx$ belongs to $U$ and
$\tau_{y_n}(x)=n$. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
each $\mu_{y_n}$ is atomless. Thus already the singleton
$J_n=\{1/Q_n(x)\}$ gives
$$
 \sup_{y\in U}e_n(y)\ge
 \eta_{n,y_n}(J_n)-\kappa\mu_{y_n}(J_n)\ge1/x .
$$
This proves the converse in `mass_uniformity` directly.

## Closed supports

Fix $y\in U$. By
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|the support identity of L14158]],
`arrival_support` (a) in
`paper/parts/p04_backward_tree/arrival_profiles.tex`,
$K'_y$ is a nonempty compact subset of $(0,1]$ and equals
the closure of the marks from $P(y)\cap U$, even on a cycle.

As in `odd_depth_support` of `odd_first_visits.tex`, any unit
$v$ has arbitrarily large unit parents $(2^gv-1)/3$. Choose
$g>0$ with $2^gv\equiv4\pmod9$, possible since two has order
six modulo nine. Starting at $y$ and choosing each parent
larger than $y$ gives a first visit at every depth. Hence
$A_{n,y}$ is nonempty and compact, being the closure of the
atoms in $[0,1]$.

For $n>0$ every atom from $x$ has a successor $Sx\in U$ whose
first visit has depth $n-1$. Removing the first factor gives
$$
 0\le D_{Sx}^{(y)}-D_x^{(y)}
     =\frac{D_{Sx}^{(y)}}{3x+1}\le\frac1{3x+1}.
$$
The successor mark belongs to $K'_y$. The least source at
depth $n$ tends to infinity since each bounded set of sources
has only finitely many first dates. Passing to closures proves
$\sup_{u\in A_{n,y}}\operatorname{dist}(u,K'_y)\to0$.

Conversely cover $K'_y$ by finitely many open intervals of
diameter below any given $\delta>0$, each centered on $K'_y$.
Each has positive $\mu_y$ mass. By the interval limit each
meets $A_{n,y}$ for all sufficiently large $n$. This bounds
the opposite directed distance by $\delta$. The Hausdorff
limit follows, including convergence of the least support
point to $\min K'_y>0$. Appending a full lap at a periodic
$y$ would multiply the mark by a factor strictly below one.
The new endpoint would be a repeat visit to $y$.
