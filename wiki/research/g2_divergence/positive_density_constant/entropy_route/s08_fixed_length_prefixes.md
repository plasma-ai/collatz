---
name: research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes
desc: |
  Selected blocks of fixed lengths with central valuations, their packing
  histogram and square-root propagation, and an initial mass above 89/50 from
  an exact enumeration of 22-letter words: one unit cylinder of depth
  q = 3561250 on every lift of which sqrt(Z_j) > 1/30 for all j.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 8: Fixed-length prefixes and a depth-twenty-two initialization.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

The fixed-length selected-block framework and its arithmetic packing bound
follow El Jaouhari (El Jaouhari, Sections 3–4). Our quantitative inputs are the
continuous-reference entropy profile, square-root transport, and the explicit
joint real/ternary initialization below. The present section constructs one
positive cylinder uniformly at every later observation depth. It does not use a
theorem about the density or the clock distribution of actual Collatz orbits.

Set

$$
d=385000,\qquad p=\frac{33}{4}d=3176250,\qquad
 h=\frac{11}{10},\qquad
 \delta_0=d,\qquad
 \delta_{j+1}=\delta_j+\left\lceil \delta_j/10\right\rceil.
\tag{27}
$$

For an integer $z\ge d$, put

$$
w(z)=\left\lceil \sqrt{16z\left\lceil \log_2z\right\rceil}\right\rceil.
\tag{28}
$$

The first selected block has exactly $p$ letters, total valuation in
$[2p-w(p),2p+w(p)]$, and real offset at most $3/4$. A regular selected block at
scale $\delta_j$ has exactly $\delta_j$ letters and total valuation in
$[2\delta_j-w(\delta_j),2\delta_j+w(\delta_j)]$. The bounded total valuations
make these finite families. The cuts into blocks are fixed.

Let $\Gamma_j$ be the selected words formed from the initial block and the first
$j$ regular blocks, and write

$$
S_j=p+\sum_{i<j}\delta_i,\qquad
 V_j=w(p)+\sum_{i<j}w(\delta_i).
$$

Every word in $\Gamma_j$ has length $S_j$ and total valuation within $V_j$ of
$2S_j$. At a positive odd root $t$, let $K_j$ be its positive transfer
functional over the words of $\Gamma_j$ valid at $t$, and put
$Z_j=K_j\rho_{\delta_j}$. Equivalently these are the corresponding finite-group
selected densities. The scale recurrence gives

$$
dh^j\le\delta_j<(d+10)h^j,\qquad
 10\delta_j-\frac74d-10j\le S_j\le10\delta_j-\frac74d,
 \qquad S_j\ge\frac{33}{4}\delta_j.
\tag{29}
$$

For the last inequality, the induction step follows from
$(33/4+1)z\ge(33/4)(1.1z+1)$ at these scales.

## 8.1 The physical rejection and offset bounds

For a fair geometric letter $g$, the centered logarithmic moment generating
function is

$$
\psi(t)=\log\mathbb E e^{t(g-2)}=-t-\log(2-e^t).
$$

For $|t|\le1/4$, one has $\psi''(t)=2e^t/(2-e^t)^2\le6$ and consequently
$\psi(t)\le3t^2$. On the interval $2^j d\le z<2^{j+1}d$, the bound $d<2^{19}$
gives $\left\lceil \log_2z\right\rceil\le20+j$. Since $(20+j)/2^j\le20$,

$$
16\cdot20\cdot(51/2)^2<d,
 \qquad d(1/25-2/51)>1
$$

imply, including the ceiling error, that $w(z)\le z/25$ for every $z\ge d$.
Chernoff with $t=w(z)/(6z)$, for either sign, gives

$$
\epsilon(z):=\mathbb P\{|L_z-2z|>w(z)\}
 \le2e^{-w(z)^2/(12z)}
 \le2\,2^{-\lfloor40\lceil\log_2z\rceil/21\rfloor}.
\tag{30}
$$

The last step uses $\log2<7/10$.

For a regular selected block $v$ of length $z$,

$$
0<\operatorname{off}(v)<(3/2)^z<2^{3z/5},\qquad
 \operatorname{wt}(v)\le(3/4)^z2^{w(z)}.
$$

Backward induction bounds the offset of any finite regular suffix starting at
scale $z$ by $2^{z+1}$. Indeed its next-block contribution is at most
$2^{(11/10-83/200+1/25)z+2}$, and $11/10-83/200+1/25<3/4$. The initial block
suppresses the whole regular suffix, since $(83/200)p-w(p)-d-1>8$. Thus

$$
0<\operatorname{off}(w)\le\frac34+2^{-8}<1,
 \qquad \operatorname{wt}(w)\le(3/4)^{S_j}2^{V_j}
 \qquad(w\in\Gamma_j).
\tag{31}
$$

## 8.2 Packing and square-root transport

Fix a prefix valuation $a$. Its length and weight are fixed. The sources of
distinct valid words at an odd root are distinct, because the odd forward orbit
is unique. By (31), they lie in an interval of length at most
$(3/4+2^{-8})/\operatorname{wt}(w)$. The weighted count in any one residue class
modulo $3^Q$, multiplied by $3^Q$, is at most
$3/4+2^{-8}+3^Q\operatorname{wt}(w)$. The same argument counts the offset
numerators in the finite-group formulation.

The precision needed for a regular comparison is exactly

$$
Q_j=\delta_j+\delta_{j+1}.
\tag{32}
$$

The certificate verifies

$$
\frac{83}{200}S_j-V_j-
 \frac{317}{200}(\delta_j+\delta_{j+1})>8
 \qquad(j\ge0).
\tag{33}
$$

Since $\log_2(4/3)>83/200$ and $\log_2 3<317/200$, this gives
$3^{Q_j}\operatorname{wt}(w)<2^{-8}$. There are at most $2V_j+1$ valuations and
only one word length. Therefore

$$
\boxed{K_jf\le H_j\,\operatorname{av}(f)\quad(f\ge0),
 \qquad H_j=\frac{97}{128}(2V_j+1),}
\tag{34}
$$

at any precision satisfying the packing gate. At a single fixed valuation the
constant is $97/128$. Both estimates apply to any subset of the prefix family.
The minimum gate margin for $0\le j<320$ is exactly $3233.25$; a uniform
argument for the remaining generations is given below.

At precision $Q_j$, transport the regular selected family against
$\rho_{\delta_{j+1}}$, obtaining $A_j$. Let $B_j$ be the uniform lift of
$\rho_{\delta_j}$. Every regular word has length exactly $\delta_j$, so $A_j$ is
an exact subdensity of $\rho_{Q_j}$ whose missing Haar mass is at most
$\epsilon(\delta_j)$. Consequently

$$
\left\|\sqrt{A_j}-\sqrt{B_j}\right\|_{L^2}
 \le\sqrt{\epsilon(\delta_j)}+\sqrt{E(\delta_j)}.
$$

For a positive functional $K$, reverse triangle inequality in its weighted
Euclidean space gives $|\sqrt{Kf}-\sqrt{Kg}|^2\le K((\sqrt f-\sqrt g)^2)$. Using
$K_jA_j=Z_{j+1}$, $K_jB_j=Z_j$, and (34), we obtain

$$
\boxed{|\sqrt{Z_{j+1}}-\sqrt{Z_j}|
 \le\sqrt{H_j}\bigl(\sqrt{E(\delta_j)}+
                         \sqrt{\epsilon(\delta_j)}\bigr).}
\tag{35}
$$

All comparisons are at the stated finite precision; no density is renormalized
and no pointwise mixing inference is used.

## 8.3 The finite profile and the infinite propagation tail

The continuous-reference certificate supplies integers $p_i$ and grid points
$x_i$ such that $J_s\le2/p_i$ on every integer bin $x_i\le s<x_{i+1}$ below
$H=2^{30}$. To bound $E(m)=\sum_{s\ge m+1}J_s$, sum the occupied bin lengths
times $2/p_i$, then bound the tail from $H$ by $2^{96}(H-1)^{-6}$. For
$m\ge H-1$, use $2^{96}m^{-6}$ directly. The checker rounds each bin
contribution upward to a multiple of $2^{-256}$ and each square root upward to a
multiple of $2^{-80}$.

The exact calculation for $0\le j<320$ gives the upper bounds

$$
\begin{array}{lc}
 \text{mixing contribution}&1.263877624803113,\\
 \text{central-valuation rejection}&0.035401088729648.
 \end{array}
$$

The displayed decimals are diagnostic; the acceptance comparisons are rational.
For $j\ge320$, the same elementary geometric sum using $d+10<750^2$, $h^7<2$,
and $21+j/7<j/4$ gives

$$
V_j\le34001\sqrt j\,h^{j/2},\qquad
 H_j<2^{16}\sqrt j\,h^{j/2}.
\tag{36}
$$

At320, the width bound is at most $\delta_j/10$; this persists because
$(j+1)/j<h$. Also $S_j\ge9.99\delta_j$ at320 and the scale recurrence preserves
this inequality. These two bounds establish (33) at every later generation.

Since $d^6>2^{110}$, the late mixing term in (35) is at most
$2j^{1/4}h^{-11j/4}$. Since $d^{19}>2^{340}$ and
$\epsilon(\delta_j)\le4\delta_j^{-19/10}$, the rejection term is at most
$2^{-8}j^{1/4}h^{-7j/10}$. Their successive ratios are below $4/5$ and $19/20$,
respectively. Their total tail is therefore less than
$5\cdot2^{-106}+20\cdot2^{-33}<2^{-28}$. The exact certificate proves

$$
\boxed{\sum_{j\ge0}\sqrt{H_j}
  \bigl(\sqrt{E(\delta_j)}+\sqrt{\epsilon(\delta_j)}\bigr)
  <\frac{13}{10}.}
\tag{37}
$$

The diagnostic total is $1.299278715861067$.

## 8.4 A larger initial conditional mean from twenty-two digits

Let $m=22$, $r=27758094806$, and let $\mathcal U$ consist of the positive gap
words $u$ of length $m$ with total $A\le60$, real offset $\beta_u<3/4$, and
ternary offset $r\pmod{3^m}$. Write $\omega_u=3^m2^{-A}$ and explicitly retain
the finite-prefix restriction in the initial joint event:

$$
\eta_{22}:=3^m\mathbb P\{Y_\infty\le3/4,
                 Y_\infty\equiv r\pmod{3^m},\ L_m\le60\}.
$$

Independence of the infinite suffix and the CDF lower bound $G$ imply

$$
\eta_{22}\ge3^m\sum_{u\in\mathcal U}2^{-A}
       G\left(\frac{3/4-\beta_u}{\omega_u}\right).
$$

The standalone integer checker `certify_joint_initial_mass_22.cpp` enumerates
these words using exact residue pruning and rounds each CDF term downward in
forty-eight binary places. It gives the explicit rational lower bound

$$
\eta_{22}\ge
 \frac{580942593925936926324790140478170}{2^{108}}
 =1.79016758017912999\ldots>\frac{89}{50}.
\tag{38}
$$

There are exactly $887246$ positive contributions, among $31390892$ visited
recursion nodes. The exact raw prefix mass is $3073038432137824815/2^{60}<3$,
although the simpler universal bound below is enough for the certificate.

It is unnecessary to pay $3^{22}$ for the initial valuation-window rejection.
Every selected word $u$ has $22\le A\le60$, hence $|A-44|\le22$. Conditional on
$u$, the remaining $p-22$ gaps are independent and fair. Thus rejection of the
full initial valuation window implies

$$
|L'_{p-22}-2(p-22)|>w(p)-22.
$$

The shifted Chernoff estimate gives

$$
\epsilon_{\rm shift}
 \le2\exp\left(-\frac{(w(p)-22)^2}{12(p-22)}\right)
 \le2^{-40},
$$

because the exponent is at least $41\log2$, as checked using $\log2<7/10$. The
normalized raw mass of the selected $m$-letter words is at most
$\rho_m(r)\le2^m$: the one-letter density operator has $L^\infty$ norm at most
two, and starts from density one. Therefore removal of the rejected extensions
costs at most $2^{22}2^{-40}=2^{-18}$.

On the event $Y_\infty\le3/4$, the first $p$ letters already have real offset at
most $3/4$. Each initial transfer branch has Haar mean $2^{-\deg w}$ and is
supported on the corresponding offset class modulo $3^{22}$. Consequently

$$
\operatorname{mean}_{r\bmod3^{22}}Z_0
 \ge\eta_{22}-2^{-18}
 >\frac{89}{50}-2^{-18}
 >\left(\frac43\right)^2.
\tag{39}
$$

The initial density has period dividing $3^q$, where

$$
q=p+d=3561250.
\tag{40}
$$

Thus some unit residue $y\pmod{3^q}$ has initial square root greater than $4/3$.
Uniform transport and (37) give, on every lift of this same cylinder,

$$
\boxed{\sqrt{Z_j(t)}>\frac43-\frac{13}{10}
  =\frac1{30}>\frac{31}{1000}\qquad(j\ge0).}
\tag{41}
$$

This is a finite conditional-mean selection followed by uniform transport. The
separately replayable checker `certify_fixed_length_startup_385000.py` verifies
all the finite inequalities and the late envelopes in this section, regenerating
the continuous-reference entropy profile from its guarded seventeen-digit
bootstrap.
