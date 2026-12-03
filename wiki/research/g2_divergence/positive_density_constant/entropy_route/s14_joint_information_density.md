---
name: research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density
desc: |
  Joint information of total valuation and offset, the independent-tail
  identity, a joint floor on the favorable cylinder, the sum over all routing
  prefixes, their first-hit property and a local-limit count: lower density at
  least Delta = Lambda^N 3^-q 2^-K/(450 log(4/3)), with every deadline above
  (3/L) log n, half of it at the critical deadline, and a Gaussian profile.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 14: Joint information and the explicit density.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

We turn the favorable cylinder into an explicit lower natural density, without
using an asymptotic theorem about actual Collatz orbits. The ingredients are an
extension of our entropy argument that retains the total valuation, an exact
independent-tail identity, the common-total modular bridge, and the local limit
formula for a sum of geometric variables. The fixed-final-total transport and
independent-tail identity follow the architecture of (rStation paper 10, Section
4); we give the argument here, with our uniform cylinder and our entropy input.
The selected routing prefixes force a first hit at one, so the final count can
sum a widening weight window without repetitions of the same source.

Put

$$
a=\log2,\qquad b=\log3,\qquad L=2a-b=\log(4/3),\qquad
 q=3\,561\,250,
$$

$$
N_*=240000,\qquad d_*=2N_*=480000,\qquad
 \Lambda=2\cdot3^{327501},\qquad K=N_*(\Lambda+1).
$$

$$
\begin{aligned}
 \alpha(\kappa)&=\kappa\Lambda^{N_*}3^{-q}2^{-K}
 \quad(0<\kappa<1/900),\\
 \Delta&=\frac{\Lambda^{N_*}3^{-q}2^{-K}}{450L}.
 \end{aligned}
\tag{70}
$$

For a set of positive integers, write $\underline d$ for its lower natural
density.

**Theorem 14.1 (A stronger asymptotic coefficient).** Let $\mathcal B$ be the
set of positive integers reaching one. Then

$$
\boxed{\begin{aligned}
 \underline d(\mathcal B)&\ge\Delta
 =\frac{\Lambda^{N_*}3^{-q}2^{-K}}{450\log(4/3)}\\
 &>2^{-3^{327513}}>2^{-2^{2^{19}}}.
 \end{aligned}}
\tag{71}
$$

The same lower bound holds for the set reaching one within $10.46\log n$
ordinary steps. The odd-start subset, measured relative to all positive
integers, has lower density at least $\Delta/2$, and this holds simultaneously
with the deadline $3.4881\log n$ for odd Syracuse steps. These statements give
no explicit asymptotic onset. A separate certificate retaining the earlier
terminal census gives an explicit all-scale statement.

## 14.1 Retaining the total valuation in the information bound

For a fair length-$n$ word let $(L_n,Y_n)$ denote its total valuation and
offset. For $h\ge1$, define

$$
J_h^*(n)=\chi^2\!\left(
 \operatorname{Law}(L_n,Y_n\bmod3^h)
 \,\middle\|\,
 \operatorname{Lift}\operatorname{Law}(L_n,Y_n\bmod3^{h-1})
 \right),
$$

where the lift leaves the total coordinate unchanged and makes the new ternary
digit uniform conditional on all old coordinates. Equivalently, $J_h^*(n)$ is
the conditional digit information averaged over the original probabilities of
$L_n$. In particular $0\le J_h^*(n)\le2$.

The augmented transition

$$
(l,y)\longmapsto(l+g,\,2^{-g}(1+3y)),\qquad
 \mathbb P(g=e)=2^{-e},
$$

commutes with uniform one-digit lifting. This holds branch by branch: the new
input digit maps bijectively to the new output digit; merging branches with the
same new total preserves conditional uniformity. Chi-square data processing
therefore gives

$$
J_{h+1}^*(n+1)\le J_h^*(n).
\tag{72}
$$

Split a length-$n$ word after $r$ letters and condition on the independent
prefix and suffix totals $u,v$. The carry-aware convolution inequality of Lemma
2.1, applied before merging these totals, gives for $h>r$

$$
J_h(Y_n\mid L_r=u,L'_{n-r}=v)
 \le\tfrac12J_h(Y_r\mid L_r=u)
       J_{h-r}(Y'_{n-r}\mid L'_{n-r}=v).
$$

The unit multiplier $2^{-u}$ does not change digit information. Joint convexity
permits the pairs $(u,v)$ with the same sum to be merged. Averaging their
original product probabilities then factors the right side exactly:

$$
J_h^*(n)\le\bar k_{r,h}J_{h-r}^*(n-r),
 \qquad
 \bar k_{r,h}=\frac12\sum_u\mathbb P(L_r=u)
 J_h(Y_r\mid L_r=u).
\tag{73}
$$

There is no replacement of a posterior law by an independent law in this step.

Set $F_h=J_h^*(h)$. Equations (72)–(73) give $F_{h+1}\le F_h$ and
$F_h\le\bar k_{r,h}F_{h-r}$. The entropy budget (10) concerns this same
$\bar k_{r,h}$, so its proof gives the full row

$$
a_0\sum_{\ell>r}
 \left(\frac{F_\ell}{F_{\ell-r}}
       -\mathbb P(N(L_r)<\ell)\right)_+\le C(r),
 \quad
 C(r)=\tfrac12\log(40r)+3\log3+13/10.
$$

If a denominator vanishes, every later $F$ vanishes and the asserted bounds are
immediate. Otherwise the same $r=10m$ argument as before shows

$$
F_{12m}\le F_m\left(
 \frac{C(10m)}{a_0m}+e^{-5m/256}\right).
$$

The factor tends to zero. Given any $A>0$, it is at most $12^{-A}$ for all
sufficiently large $m$; iteration and monotonicity give $F_h=O_A(h^{-A})$. This
argument uses the initial bound two, not the stationary small-digit bootstrap.

For $n\ge h$, the residue $Y_n\bmod3^h$ depends only on the first $h$ letters,
while $L_n=L_h+L'_{n-h}$ adds independent noise to their total. Applying this
channel to the fine law and its lift gives $J_h^*(n)\le F_h$. The chain rule for
relative entropy, followed by Pinsker's inequality and $D\le\chi^2$, now proves
that for every $A>0$

$$
\begin{aligned}
 \mathcal O_{m,n}&:=
 \sum_s\Bigl\|\mathbb P(Y_n\bmod3^n=\cdot,L_n=s)\\
 &\hspace{3em}
 -\operatorname{Lift}_{m,n}\mathbb P(Y_n\bmod3^m=\cdot,L_n=s)
 \Bigr\|_1\\
 &=O_A(m^{-A})\qquad(1\le m\le n).
 \end{aligned}
\tag{74}
$$

Indeed the squared norm is at most $2\sum_{h=m+1}^nJ_h^*(n)\le2\sum_{h>m}F_h$;
choose the power in the bound for $F_h$ as large as necessary. Thus the joint
mixing input is obtained here without a Fourier-decay theorem.

## 14.2 The exact independent-tail identity

Write

$$
\pi_t(s)=\mathbb P(L_t=s)=\binom{s-1}{t-1}2^{-s},\qquad
 \pi_0(s)=\boldsymbol1_{s=0},
$$

and, for $k\le t$,

$$
R_k^{t,s}(z)=3^k\mathbb P(Y_t\equiv z\pmod{3^k},L_t=s).
$$

The Haar mean of this density is $\pi_t(s)$. For $k\le v\le t$, independence of
the letters after $v$ gives

$$
\mathbb P(Y_t=y\pmod{3^v},L_t=s)
 =\sum_u\mathbb P(Y_v=y,L_v=u)\pi_{t-v}(s-u).
\tag{75}
$$

Let $\operatorname{Osc}_{k,v}$ be the $\ell^1$ difference from uniform lifting
from $G_k$ to $G_v$. It is a seminorm. Thus for every finite set $W$ of totals,

$$
\sum_{s\in W}\operatorname{Osc}_{k,v}
 \bigl(\mathbb P(Y_t=\cdot\pmod{3^v},L_t=s)\bigr)
 \le\min\left(1,|W|\sup_u\pi_{t-v}(u)\right)
       \mathcal O_{k,v}.
\tag{76}
$$

To verify this, apply the triangle inequality to (75); for each fixed $u$, the
sum of $\pi_{t-v}(s-u)$ over $s\in W$ is bounded both by one and by
$|W|\sup\pi_{t-v}$.

We use only the following elementary consequences of Stirling's formula for the
displayed binomial probability:

$$
\sup_s\pi_t(s)\le C_1t^{-1/2},\qquad
 \inf_{|s-2n|\le C\sqrt n}\pi_n(s)\ge c_Cn^{-1/2}
\tag{77}
$$

for all sufficiently large $n$, with $c_C>0$; and, for fixed integers $d,u$,

$$
\frac{\pi_{n-d}(s-u)}{\pi_n(s)}\longrightarrow1
\tag{78}
$$

uniformly on $|s-2n|\le C\sqrt n$. In particular, no bound uniform in a growing
central window is required.

## 14.3 Conditioning at the final pair preserves the original cylinder

For this section write $U_{w,k}:=T_{w,|w|+k}$, so that the second index of $U$
is the input precision; the $T$ notation of Section 7 uses the output precision.
Use the fixed-length selected prefix family from the preceding construction.
Denote the family of all its words by $\Gamma_i$, their common length by $S_i$,
their degree half-width by $V_i$, and their selected density by

$$
g_i=\sum_{w\in\Gamma_i}U_{w,\delta_i}\rho_{\delta_i}.
$$

By (41), on every lift of the same depth-$q$ cylinder $y\pmod{3^q}$,

$$
g_i>\left(\frac1{30}\right)^2
 =\frac1{900}\qquad(i\ge0).
\tag{79}
$$

We will choose a late fixed generation to make the joint transport errors small.
Because (79) holds on every lift, doing so does not increase the depth $q$ of
this cylinder. Fix constants $0<\kappa<\kappa'<1/900$. The late generation and
the eventual onsets may depend on these constants and on the fixed
central-window width.

Fix $C>0$ and a final pair $(n,s)$ with $|s-2n|\le C\sqrt n$. Let $j=j(n)$ be
the largest index with $S_j+\delta_j\le n$, and put $t_i=n-S_i$ for $i\le j$.
Then

$$
\delta_j\le t_j<\delta_j+\delta_{j+1},\qquad
 n<13\delta_j,\qquad t_i\ge n/13.
$$

Here $S_j\le10\delta_j$ and $\delta_{j+1}\le1.1\delta_j+1$ suffice. Also
$t_i-\delta_i=t_{i+1}\ge n/13$ for $i<j$; if $i+1<j$,

$$
t_i-(\delta_i+\delta_{i+1})=t_{i+2}\ge n/13.
\tag{80}
$$

Define, on $G_{S_i+\delta_i}$,

$$
G_i^{n,s}=\sum_{w\in\Gamma_i}
 U_{w,\delta_i}R_{\delta_i}^{t_i,s-\deg w}.
$$

Exact joint transport gives $0\le G_i^{n,s}\le R_{S_i+\delta_i}^{n,s}$. For a
regular block at scale $\delta_i$, put $v_i=\delta_i+\delta_{i+1}$. Subtract the
lifted $G_i$ from $G_{i+1}$, condition on the selected prefix word, and insert
the full joint density $R_{v_i}^{t_i,\tau}$. The Haar $L^1$ error for a given
remaining total $\tau$ is at most

$$
\mathbb P(\mathrm{rej}_i,L_{t_i}=\tau)
 +\operatorname{Osc}_{\delta_i,v_i}
 \bigl(\mathbb P(Y_{t_i}=\cdot\pmod{3^{v_i}},L_{t_i}=\tau)\bigr).
$$

The rejection event depends only on the first $\delta_i$ letters and has
probability at most $\epsilon(\delta_i)$.

At a fixed prefix degree, the packing proof of (34) gives the constant $97/128$,
without its degree-count factor. Applying that bound separately to the degrees
therefore bounds the full increment by $97/128$ times the sum of the displayed
errors over

$$
W_i=\{s-\deg w:w\in\Gamma_i\},\qquad |W_i|\le2V_i+1.
$$

The rejection sum is at most $|W_i|\epsilon(\delta_i)\sup\pi_{t_i-\delta_i}$.
For mixing, apply (76). When $i+1<j$, (80) supplies a factor $O(|W_i|n^{-1/2})$;
division by $\pi_n(s)$ cancels this $n^{-1/2}$ by (77). At the last increment,
use the factor one instead; then $n<13\delta_j\le15\delta_i$ absorbs the
remaining $\sqrt n$ into $O(\sqrt{\delta_i})$. Consequently there are numbers
$\eta_i(C)$, independent of $n,s$, such that

$$
\|G_{i+1}^{n,s}-\operatorname{Lift}G_i^{n,s}\|_\infty
 \le\eta_i(C)\pi_n(s),\qquad
 \sum_{i\ge0}\eta_i(C)<\infty.
\tag{81}
$$

For clarity, a valid order bound is

$$
\eta_i(C)\ll_C
 (2V_i+1)\epsilon(\delta_i)
 +(2V_i+1+\sqrt{\delta_i})
       \sup_{v\ge\delta_i}\mathcal O_{\delta_i,v}.
$$

We have $V_i=O(\sqrt{\delta_i\log\delta_i})$,
$\epsilon(\delta_i)\le4\delta_i^{-19/10}$, and the joint oscillation decays
faster than any power. Since $\delta_i$ grows geometrically, the asserted
summability follows.

The final selected density on $G_n$ is

$$
G_{\rm fin}^{n,s}=\sum_{w\in\Gamma_j}
 U_{w,t_j}R_{t_j}^{t_j,s-\deg w}\le R_n^{n,s}.
$$

Since $t_j<v_j$, the same fixed-degree packing bound applies. Distinct prefix
degrees give distinct remaining totals, and the unconditioned joint oscillation
bounds their sum. Thus

$$
\|G_{\rm fin}^{n,s}-\operatorname{Lift}G_j^{n,s}\|_\infty
 \ll_C\sqrt{\delta_j}\,
       \sup_{v\ge\delta_j}\mathcal O_{\delta_j,v}\,
       \pi_n(s)=o_j(1)\pi_n(s).
$$

Finally, for every fixed $N$,

$$
\sup_{|s-2n|\le C\sqrt n}
 \|G_N^{n,s}/\pi_n(s)-g_N\|_\infty\longrightarrow0.
\tag{82}
$$

Indeed $\Gamma_N$ and its relevant finite groups are fixed. Expand each
remaining joint density using (75) at precision $\delta_N$. For a bounded prefix
total the probability ratio tends uniformly to one by (78). For larger totals
the ratio is uniformly bounded by (77), while the fixed-length geometric tail
has arbitrarily small probability. This proves the displayed uniform limit by
truncation.

Choose $N$ so that the tail in (81), together with the bound on the final error
for every $j\ge N$, is less than half of $1/900-\kappa'$; that bound depends only
on $j$ and tends to zero. Then let $n$ be large enough that $j(n)\ge N$ and that
(82) is smaller than the other half. Telescoping proves, uniformly on the original depth-$q$
cylinder,

$$
R_n^{n,s}(r)\ge\kappa'\pi_n(s)
 \qquad(|s-2n|\le C\sqrt n)
\tag{83}
$$

for all sufficiently large $n$.

## 14.4 Summing every successful common-total routing prefix

The Fourier estimate in the common-total routing theorem, Theorem 9.1, gives a
multiplicity bound as well as the existence of a route. It applies because
$q=3561250\le3570000$. Fix the favorable cylinder $y\pmod{3^q}$ and a unit
residue $r_0\pmod{3^{q+d_*}}$. Among the $\Lambda^{N_*}$ block-label words, let
$\mathcal W(r_0)$ consist of those with

$$
F_w(y)\equiv r_0\pmod{3^{q+d_*}}.
$$

The common slope is $3^{d_*}2^{-K}$, so this condition is independent of the
chosen lift of $y$. The Fourier-inversion bound gives

$$
M(r_0):=|\mathcal W(r_0)|>
       \Lambda^{N_*}3^{-(q+d_*)}.
\tag{84}
$$

Every successful word has length $d_*$, total valuation $K$, and source over the
same depth-$q$ cylinder at every higher target lift. Its offset is congruent to
$r_0$ modulo $3^{d_*}$, so by the validity criterion of Section 7 it is valid at
every positive odd integer target over $r_0$, including the target one when
$r_0=1$; its inverse path there consists of positive odd integers.

For $n\ge q+d_*$ and a residue $r\pmod{3^n}$ over $r_0$, write
$z_w=I_w(r)\pmod{3^{n-d_*}}$. Different block-label words give different gap
words, so their fair prefix events are disjoint; each has probability $2^{-K}$.
Retain the selected subdensity explicitly. Exact joint transport gives

$$
\begin{aligned}
 Q_n^s(r)&:=
 3^{d_*}2^{-K}\sum_{w\in\mathcal W(r_0)}
          R_{n-d_*}^{n-d_*,s-K}(z_w)\\
 &=3^n\mathbb P\{\text{the first }d_*\text{ gaps lie in }\mathcal W(r_0),
       \ Y_n\equiv r\pmod{3^n},\ L_n=s\}.
 \end{aligned}
\tag{85}
$$

In particular, $0\le Q_n^s(r)\le R_n^{n,s}(r)$.

Apply (83) with central width $C+1$. For $|s-2n|\le C\sqrt n$, the remaining
total has deviation

$$
(s-K)-2(n-d_*)=(s-2n)+(2d_*-K).
$$

The last summand is fixed, so it is eventually inside the enlarged central
window. The local likelihood ratio (78) gives
$\pi_{n-d_*}(s-K)/\pi_n(s)\ge\kappa/\kappa'$ uniformly on the stated window for
all sufficiently large $n$. This bound is independent of the chosen prefix and
target residue because all prefixes have the same length and valuation, and the
cylinder floor is uniform at every source lift. Summing all the prefix events
and using (84) now gives

$$
Q_n^s(r)\ge
 \kappa M(r_0)3^{d_*}2^{-K}\pi_n(s)
 >\alpha(\kappa)\pi_n(s).
$$

In particular, the selected joint floor is

$$
\boxed{Q_n^s(r)\ge\alpha(\kappa)\pi_n(s).}
\tag{86}
$$

for every fixed $0<\kappa<1/900$, every unit $r$, every fixed central width $C$,
and all sufficiently large $n$, uniformly in the unit and central total. To
obtain this statement for a given $\kappa$, choose any intermediate $\kappa'$
between $\kappa$ and $1/900$. The coefficient is explicit; no uniform onset as
$\kappa$ approaches $1/900$ is needed or asserted.

The subsequent integer count uses only the selected words represented by $Q$,
rather than all words represented by $R$. The prefix events are disjoint events
for actual full gap words. Their additional first-hit property will remove
repetitions across every word length.

## 14.5 First-hit selection and a widening counting window

At the target one, every selected routing prefix has a first pair of gaps with
total $A=\Lambda+1$, which is odd. Its first gap $e_1$ is even because
$(2^{e_1}-1)/3$ is integral. If $e_1=2$, the first inverse state is again one,
so legality forces the second gap to be even as well. That contradicts the odd
total $A$. Consequently $e_1\ge4$ and the first inverse state is greater than
one.

Every selected full word of length $k$ is therefore a first-hit word at one.
Indeed, if $x$ is its source, then $S^{k-1}(x)=(2^{e_1}-1)/3>1$ and $S^k(x)=1$.
An earlier hit would force $S^{k-1}(x)=1$, since $S(1)=1$. The forward orbit is
unique, so distinct selected words, even at different lengths, have distinct
source integers.

For a selected inverse word of length $k$ and degree $s$, its positive odd
source obeys

$$
1=\beta_w+3^k2^{-s}x,\qquad x<e^{as-bk}.
$$

By the exact selected-density identity (85), the number of these words is
exactly

$$
2^s3^{-k}Q_k^s(1).
\tag{87}
$$

All are genuine positive odd integer predecessor paths by the validity criterion
of Section 7, since each counted word has offset congruent to one modulo $3^k$. The count below uses only these selected words,
so its injectivity across lengths is available.

Fix an arbitrary real $W>0$, write $u=\log X$, and use the window

$$
u-W<as-bk\le u.
\tag{88}
$$

Every counted source is below $X$. Also restrict $|k-u/L|\le M\sqrt u$ for a
fixed $M>0$. For all $(k,s)$ in this range satisfying the window,
$|s-2k|\le C_{M,W}\sqrt k$ for a fixed constant $C_{M,W}$. Equations (86) and
(87) therefore bound the number of distinct odd sources below $X$ from below by

$$
\alpha(\kappa) X\sum_{|k-u/L|\le M\sqrt u}
 \sum_s e^{as-bk-u}\pi_k(s)
       \boldsymbol1_{\{-W<as-bk-u\le0\}}.
\tag{89}
$$

Here is the local-limit evaluation for each fixed $W$ and $M$. Put

$$
s_{k,j}=\left\lfloor (u+bk)/a\right\rfloor-j,\qquad
 \theta_k=\{(u+bk)/a\}.
$$

The admissible totals are exactly those with $j\ge0$ and $a(\theta_k+j)<W$.
Define the Riemann-integrable circle function

$$
\psi_W(\theta)=\sum_{j\ge0}e^{-a(\theta+j)}
                 \boldsymbol1_{\{a(\theta+j)<W\}}.
$$

This is a finite sum for each fixed $W$, and its mean is

$$
\int_0^1\psi_W(\theta)\,d\theta
 =\int_0^{W/a}e^{-at}\,dt=\frac{1-e^{-W}}a.
\tag{90}
$$

Stirling's formula, uniformly for $|s-2k|=O(\sqrt k)$, gives

$$
\pi_k(s)=\frac1{\sqrt{4\pi k}}
       \exp\!\left(-\frac{(s-2k)^2}{4k}\right)+o(k^{-1/2}).
$$

With $t_k=(k-u/L)/\sqrt u$, uniformly for $|t_k|\le M$ and all the finitely many
admissible $j$, this becomes

$$
\pi_k(s_{k,j})=u^{-1/2}\bigl(g(t_k)+o(1)\bigr),\qquad
 g(t)=\frac{\sqrt L}{2\sqrt\pi}
       \exp\!\left(-\frac{L^3t^2}{4a^2}\right).
$$

The rotation number $b/a$ is irrational: a rational relation would give
$3^v=2^w$ for positive integers. Averages of $\psi_W$ over consecutive blocks of
this rotation tend to its integral uniformly in the starting phase. This follows
first for trigonometric polynomials from the geometric-series formula, then for
continuous functions by approximation, and finally for $\psi_W$ by continuous
upper and lower approximations. Partitioning $[-M,M]$ into fixed short intervals
and refining that partition gives

$$
\lim_{u\to\infty}u^{-1/2}
 \sum_{|k-u/L|\le M\sqrt u}g(t_k)\psi_W(\theta_k)
 =\frac{1-e^{-W}}a\int_{-M}^{M}g(t)\,dt.
$$

The uniform local-limit errors sum to $o(1)$ for fixed $M,W$. Since

$$
\int_{\mathbb R}g(t)\,dt=\frac aL,
$$

taking the lower-density limit first and then $M\to\infty$ gives an odd-subset
lower density of $\alpha(\kappa)(1-e^{-W})/L$. Finally let $W\to\infty$. For
each fixed $0<\kappa<1/900$ the lower density of the selected odd sources is at
least

$$
\frac{\alpha(\kappa)}L.
\tag{91}
$$

All limiting windows are fixed before the density limit is taken; no estimate
uniform in a growing $W$ is required.

## 14.6 The deadlines survive this asymptotic count

For the selected words counted with fixed $M$ and $W$,

$$
k\le\frac uL+O_{M,W}(\sqrt u),\qquad
 s+k\le\frac{3u}L+O_{M,W}(\sqrt u).
$$

These are respectively the odd and ordinary numbers of steps along the counted
word, and by Section 14.5 they are its first hitting times. Discard sources below $X^{999/1000}$.
Their number is $o(X)$, while every remaining source satisfies
$\log x\ge(999/1000)u$. The strict inequalities

$$
3.4881\frac{999}{1000}L>1,
 \qquad10.46\frac{999}{1000}L>3
$$

follow already from $L>287682/10^6$. Hence, for large $X$, every remaining
counted source meets both stated deadlines.

Finally, the disjoint fixed dyadic dilations of these odd sources also converge.
For each fixed power of two, the extra ordinary steps are bounded and the strict
margin in the preceding estimates absorbs them. Summing finitely many dyadic
classes and then letting their number grow multiplies the lower density by
$\sum_{e\ge0}2^{-e}=2$. Thus, for every fixed $0<\kappa<1/900$, after the
density limit and then the same $M\to\infty$, $W\to\infty$ limits, the
all-positive-integer lower density, including the stated ordinary deadline, is
at least $2\alpha(\kappa)/L$. Only after these lower-density limits have been
taken, take the supremum over $\kappa$:

$$
\sup_{0<\kappa<1/900}\frac{2\alpha(\kappa)}L
 =\frac{\Lambda^{N_*}3^{-q}2^{-K}}{450L}=\Delta.
$$

The odd-subset bound similarly becomes $\Delta/2$. This proves (71) and its
stated deadlines. The dependence of the onset on $\kappa$ does not affect this
supremum argument.

For the numerical comparison retain the previously safe value
$\kappa_0=9/10000<1/900$. The routing multiplicity satisfies

$$
\frac{\Lambda^{N_*}3^{-q}}{3^{d_*}}
 =2^{240000}3^{78596198750}>1.
$$

Since $L<36/125$ gives $9/(20000L)>1/1024$, it follows that

$$
\Delta>\frac{\alpha(\kappa_0)}{2L}
 >\frac9{20000L}\,3^{480000}2^{-K}>2^{-K-10}.
$$

Also $K=1440000\cdot3^{327500}+240000$, and

$$
(3^{13}-1440000)3^6>240010
$$

proves $K+10<3^{327513}$. Finally $\log_2 3<317/200$ and
$327513(317/200)=519108.105<524288=2^{19}$ give $3^{327513}<2^{2^{19}}$. These
are the strict comparisons in (71).

## 14.7 Arbitrary supercritical deadlines and the critical endpoint

**Corollary 14.2.** Let $\Delta$ be the coefficient in (70), let $C(n)$ be the
ordinary first hitting time of one, and let $J(n)$ be its odd Syracuse first
hitting time for odd $n$. Infinite hitting times are allowed in these
definitions. For every fixed $c>3/L$ and $c_S>1/L$,

$$
\begin{aligned}
\underline d\{n:C(n)\le c\log n\}&\ge\Delta,\\
 \underline d\{n\text{ odd}:J(n)\le c_S\log n\}&\ge\Delta/2.
\end{aligned}
$$

The two deadlines can be imposed simultaneously on the odd subset. At the
critical endpoints one still has

$$
\begin{aligned}
\underline d\{n:C(n)\le(3/L)\log n\}&\ge\Delta/2,\\
 \underline d\{n\text{ odd}:J(n)\le(1/L)\log n\}&\ge\Delta/4,
\end{aligned}
$$

again simultaneously on odd starts. These are lower bounds; no existence or
equality assertion for an actual basin density is used.

*Proof.* For the first claim choose $\gamma<1$ so close to one that
$c\gamma>3/L$ and $c_S\gamma>1/L$. Discarding sources below $X^\gamma$ costs
$o(X)$. The bounded central-window estimates $k=u/L+O_{M,W}(\sqrt u)$ and
$s+k=3u/L+O_{M,W}(\sqrt u)$, with $u=\log X$, then give both deadlines for the
remaining sources. For each fixed $0<\kappa<1/900$, the same renewal limit, the
subsequent $M\to\infty$ and $W\to\infty$ limits, and the dyadic dilation
argument retain the coefficient $2\alpha(\kappa)/L$. Taking its supremum after
the lower-density limit gives $\Delta$.

For the endpoint, retain only the one-sided central window

$$
-M\le t_k:=\frac{k-u/L}{\sqrt u}\le-\varepsilon,
 \qquad M>\varepsilon>0.
$$

For fixed $W$, the counting window gives $s=(u+bk)/a-\theta_k-j$ with
$0\le\theta_k<1$ and $j\ge0$. Therefore

$$
k\le\frac uL-\varepsilon\sqrt u,\qquad
 s+k\le\frac{3u}{L}
       -\frac{a+b}{a}\varepsilon\sqrt u.
$$

Discard sources below $X\exp(-u^{1/4})$; there are $o(X)$ of them. For every
remaining source, $\log x\ge u-u^{1/4}$. The negative $\sqrt u$ margins exceed
the $u^{1/4}$ losses, so both critical deadlines hold for all sufficiently large
$X$.

For every fixed $W$, the renewal calculation now integrates $g$ over
$[-M,-\varepsilon]$. Letting $M\to\infty$ and then $\varepsilon\downarrow0$
retains exactly half of its integral, because $g$ is even. The phase mean is
still $(1-e^{-W})/a$. Letting $W\to\infty$ after these lower-density limits
gives the odd-subset coefficient $\alpha(\kappa)/(2L)$. For a fixed dyadic
dilation $2^e x$, the ordinary hitting time adds exactly $e$ and the critical
deadline adds $(3/L)e\log2\ge e$. Thus the disjoint dyadic dilation argument
also preserves the critical bound and multiplies the odd-subset lower density by
two. For each fixed $\kappa$, the resulting all-positive-integer coefficient is
$\alpha(\kappa)/L$, and the odd-subset coefficient is $\alpha(\kappa)/(2L)$.
Taking the supremum over $0<\kappa<1/900$ after these lower-density limits gives
$\Delta/2$ and $\Delta/4$, respectively. $\square$

## 14.8 Deadlines within a square-root window of the critical clock

**Corollary 14.3.** Let $\Phi$ denote the standard normal distribution function
and put

$$
\sigma_C^2=\frac{2(\log6)^2}{L^3}.
$$

For every fixed real $z$,

$$
\underline d\left\{n\ge2:C(n)\le
 \frac3L\log n+z\sigma_C\sqrt{\log n}\right\}
 \ge\Delta\Phi(z).
\tag{92}
$$

Consequently the lower bound $\Delta$ still holds with the ordinary deadline
$(3/L)\log n+w(n)$ whenever $w(n)/\sqrt{\log n}\to+\infty$. If
$w(n)=o(\sqrt{\log n})$, the lower bound $\Delta/2$ holds, with either sign
allowed for $w$. No monotonicity of $w$ is required. These are one-sided density
bounds, proved without a Gaussian theorem for actual Collatz orbits.

*Proof.* Write $a=\log2$, $b=\log3$, and $u=\log X$ as above. For fixed $z$, put

$$
A_C=\frac{a+b}{a},\qquad T_z=\frac{z\sigma_C}{A_C}.
$$

Use any fixed weight-window width $W>0$ from the preceding count. Retain
$-M\le t_k\le T_z-\varepsilon$, where $0<\varepsilon<1$ and $M>|T_z|+1$. The
counted word's ordinary clock obeys

$$
s+k=\frac{3u}{L}+A_Ct_k\sqrt u-\theta_k-j
 \le\frac{3u}{L}+z\sigma_C\sqrt u-A_C\varepsilon\sqrt u.
$$

Discarding sources below $X\exp(-u^{1/4})$ costs $o(X)$ distinct integers. On
the retained sources, replacing $u$ by $\log x$ costs $O(u^{1/4})$ in the linear
term and $O_z(u^{-1/4})$ in the square-root term. The strict negative margin
therefore proves the desired deadline for sufficiently large $X$, for either
sign of $z$.

The normalized renewal density $g(t)/(a/L)$ is Gaussian with variance
$2a^2/L^3$, and $T_z$ divided by its standard deviation equals $z$. For every
fixed $\kappa<1/900$ and $W$, take the lower-density limit, then $M\to\infty$
and $\varepsilon\downarrow0$. The odd-start lower bound is
$\alpha(\kappa)(1-e^{-W})\Phi(z)/L$. Now let $W\to\infty$ to obtain
$\alpha(\kappa)\Phi(z)/L$. For a fixed dyadic dilation $2^e x$, the deadline
gain minus the additional $e$ ordinary steps tends to

$$
e\left(\frac3L\log2-1\right)>0\qquad(e>0).
$$

Thus finite dyadic sums, followed by their limit, multiply this coefficient by
two. Taking the supremum as $\kappa\uparrow1/900$ proves (92).

If $w(n)/\sqrt{\log n}\to+\infty$, the requested deadline eventually exceeds
each fixed-$z$ deadline; let $z\to+\infty$. If $w(n)=o(\sqrt{\log n})$, it
eventually exceeds each fixed negative-$z$ deadline; let $z\uparrow0$. Finite
exceptions do not change lower natural density. $\square$
