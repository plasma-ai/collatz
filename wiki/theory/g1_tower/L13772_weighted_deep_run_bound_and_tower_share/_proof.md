---
name: theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_proof
desc: |
  Proof of L13772. Between two selected runs the banks satisfy
  2^K m' = 3^S m + A with an odd toll A <= 2^G (3/2)^o. Evertse's
  Theorem 2 at the place 2 bounds a group of at most k bridges, at the
  price of the bank height where the group starts. Cutting at the
  residue class of indices with the least total bank height divides
  that price by k, and d >= eta h bounds it by the depths. The share on
  a tower follows from the exit inequality of pd runs, and the floor
  from counting runs by their even exits.
tags: []
sources: []
created: 2026-12-11T00:04:36Z
updated: 2026-12-11T00:04:36Z
---

# theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_proof

[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|..]]

***

This page proves
[[theory/g1_tower/L13772_weighted_deep_run_bound_and_tower_share/_index|L13772]].
It is author-recorded. It uses one theorem in print,
[[../library/evertse_1984_sums_of_s_units/theorem_2|Theorem 2 of Evertse (1984), a lower bound for a sum of integers with no vanishing subsum]],
once, at (1.8). It uses no other claim: the identities it shares with
earlier cards are proved here from the definitions.

$T$ is the shortcut map, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd
$x$. Fix $n\ge1$ and put $x_t=T^t(n)$ and $y_t=x_t+1\ge2$. A time $t$
is **odd** or **even** with $x_t$; $O_t$ and $E_t$ count the odd and
the even times among $0,\dots,t-1$; $b(n)$ is the bit length of $n$,
so that $n+1\le2^{b(n)}$. Throughout,

$$
\theta=\log_23,\qquad\beta=\theta-1,\qquad p=\frac\beta\theta=1-\log_32 .
$$

## 1. Bridges and groups

**1.1 The coordinate $y$.** An odd step is $y\mapsto\tfrac32y$ and an
even step is $y\mapsto\tfrac12(y+1)$. Since $y\ge2$, both give

$$
y_{t+1}\le\tfrac32\,y_t ,\qquad\text{so}\qquad y_t\le(n+1)\bigl(\tfrac32\bigr)^t . \tag{1.1}
$$

If $x_c$ is odd and $d=v_2(y_c)\ge1$, then $v_2(y_{c+1})=d-1$. So the
times $c,\dots,c+d-1$ are odd and the time $c+d$ is even. A **run** is
a maximal block of consecutive odd times. Its **start** $c$ is an odd
time with $c=0$ or $c-1$ even; its **depth** is $d=v_2(y_c)$, which is
its length; its **bank** is the odd integer $m=y_c/2^d\ge1$; its
**height** is $h=\log_2y_c$ and its **bank height** is
$H=\log_2m=h-d\ge0$; its **exit** is the even time $e=c+d$, where
$y_e=3^dm$. The run is **completed by** $t$ when $e\le t$.

**1.2 A stretch.** Let $e$ be an even time and $c'>e$. Put $G=c'-e$
and let $o$ be the number of odd times in $[e,c')$. For $0\le j\le G$
let $o_j$ be the number of odd times in $[e,e+j)$, and define $A_j$ by
$A_0=0$, $A_{j+1}=3A_j$ when $e+j$ is odd and $A_{j+1}=A_j+2^j$ when
$e+j$ is even. Then $2^jy_{e+j}=3^{o_j}y_e+A_j$ for every $j$, by
induction over the two step maps. With $A=A_G$,

$$
2^G\,y_{c'}=3^{o}\,y_e+A,\qquad
A=\sum_{\substack{0\le j<G\\ e+j\ \text{even}}}2^j\,3^{\,o-o_{j+1}} . \tag{1.2}
$$

The term $j=0$ is present, since $e$ is even, and equals $3^o$; every
other term is even. So $A$ is a positive odd integer. Also

$$
0<A\le2^G\bigl(\tfrac32\bigr)^{o} . \tag{1.3}
$$

Indeed $a_j=A_j/2^j$ is the image of $0$ under the first $j$ step
maps. $a_1=\tfrac12$; an odd step multiplies $a$ by $\tfrac32$; an
even step sends $a$ to $\tfrac12(a+1)\le\max(a,1)$. So
$a_j\le(3/2)^{o_j}$ for $j\ge1$.

**1.3 A bridge.** Take two runs of one orbit with starts $c<c'$, and
write $(d,m,e)$ and $(d',m')$ for their data. The times of $[c,e)$ lie
in the first run and $e$ is even, so $c'>e$. Put $G=c'-e\ge1$ and let
$o$ be the number of odd times in $[e,c')$; runs between the two are
allowed. By (1.2), with $y_e=3^dm$ and $y_{c'}=2^{d'}m'$,

$$
2^{K}m'=3^{S}m+A,\qquad K=G+d',\quad S=d+o, \tag{1.4}
$$

with $A$ odd and bounded by (1.3). $S$ is the number of odd times in
$[c,c')$.

**1.4 A group.** Take runs with starts $c_s<c_{s+1}<\dots<c_u$ and
data $(d_i,m_i,e_i)$, and for $s\le i<u$ the bridge from run $i$ to
run $i+1$, with $K_i,S_i,A_i,G_i,o_i$. Put $K=\sum_iK_i$ and
$S=\sum_iS_i$. Multiplying the bridge equations through,

$$
2^{K}m_u=3^{S}m_s+\sum_{i=s}^{u-1}2^{a_i}3^{b_i}A_i,\qquad
a_i=\sum_{s\le l<i}K_l,\quad b_i=\sum_{i<l<u}S_l . \tag{1.5}
$$

Since $G_i=c_{i+1}-c_i-d_i$,

$$
K=c_u-c_s+d_u-d_s . \tag{1.6}
$$

At an odd step $2x_{t+1}=3x_t+1\le4x_t$ and at an even step
$2x_{t+1}=x_t$, and $S$ is the number of odd times in $[c_s,c_u)$, so
$2^{c_u-c_s}x_{c_u}\le4^{S}x_{c_s}$. With (1.6) and
$y_{c_u}\le2x_{c_u}$,

$$
2^{K}m_u=2^{\,c_u-c_s-d_s}\,y_{c_u}\le2^{\,1-d_s}\,4^{S}x_{c_s}<2\,m_s\,4^{S}. \tag{1.7}
$$

**1.5 The theorem in print.** Over $\mathbb Q$, with the places
$\infty,2,3$ and with $T=\{2\}$ in the theorem's notation, Theorem 2
of Evertse (1984) gives: for every integer $\nu\ge1$ and every
$\varepsilon>0$ there is $C(\nu,\varepsilon)$ such that every vector
$(z_0,\dots,z_\nu)$ of integers with no vanishing nonempty subsum
satisfies

$$
\Bigl(\prod_{l=0}^{\nu}|z_l|\,|z_l|_2\,|z_l|_3\Bigr)\,\Bigl|\sum_{l}z_l\Bigr|_2
\ \ge\ C(\nu,\varepsilon)\,\max_l|z_l|_2\,\bigl(\max_l|z_l|\bigr)^{-\varepsilon}. \tag{1.8}
$$

The print does not say that the constant is positive, as the library
page notes; it is read here with $C(\nu,\varepsilon)>0$, the only
reading in which (1.8) says anything. The constant depends on $\nu$
and is not computed.

Apply (1.8) to the $\nu+1=u-s+1$ terms on the right of (1.5),
$z_0=3^Sm_s$ and $z_{i-s+1}=2^{a_i}3^{b_i}A_i$. They are positive
integers, so no subsum vanishes. $z_0$ is odd, so $\max_l|z_l|_2=1$.
Their sum is $2^Km_u$ with $m_u$ odd, so its 2-adic absolute value is
$2^{-K}$. For a positive integer $z$ the product $|z|\,|z|_2\,|z|_3$
is the part of $z$ prime to 6, so it is at most $m_s$ for $z_0$ and at
most $A_i$ for the term of bridge $i$. And $\max_l|z_l|$ is at most
the sum $2^Km_u$. So (1.8) gives
$m_s\prod_iA_i\cdot2^{-K}\ge C(\nu,\varepsilon)\,(2^Km_u)^{-\varepsilon}$.
Put

$$
C_{k,\varepsilon}=\max\Bigl(0,\ \max_{1\le\nu\le k}\log_2\frac1{C(\nu,\varepsilon)}\Bigr).
$$

Then for every group of at most $k$ bridges, with $H_s=\log_2m_s$,

$$
K\le H_s+\sum_i\log_2A_i+\varepsilon\log_2\bigl(2^Km_u\bigr)+C_{k,\varepsilon}. \tag{1.9}
$$

By (1.3), $\log_2A_i\le G_i+\beta o_i$, and $K-\sum_iG_i$ is
$\sum_{s<i\le u}d_i$. By (1.7),
$\log_2(2^Km_u)\le1+H_s+2S$. So every group of at most $k$ bridges has

$$
\sum_{s<i\le u}d_i\ \le\ \beta\sum_{s\le i<u}o_i+(1+\varepsilon)H_s+2\varepsilon S+C_{k,\varepsilon}+\varepsilon . \tag{1.10}
$$

The runs of the group are any runs of one orbit: (1.10) allows runs
between them and gaps of any length.

## 2. Clause (1)

Fix $0<\eta<1$ and $\zeta>0$. Choose, in this order,

$$
\varepsilon=\frac{\theta\zeta}6,\qquad
k\ge\frac{3(1+\varepsilon)(\eta^{-1}-1)}{\theta\zeta},\qquad
D\ge\max\Bigl(1,\ \frac{3(C_{k,\varepsilon}+\varepsilon)}{k\,\theta\zeta}\Bigr), \tag{2.1}
$$

with $k$ and $D$ integers. $D$ is chosen after $C_{k,\varepsilon}$ is
fixed, so the choice is not circular; it is not effective, since
$C_{k,\varepsilon}$ is not computed.

Fix $n$ and $t$. Call a run **deep** if it is completed by $t$ and has
$d\ge D$ and $d\ge\eta h$. Let run $0$ be the first run of the orbit;
its start is $c_0=v_2(n)$, where $x_{c_0}=n/2^{c_0}\le n$, so

$$
d_0+H_0=\log_2(x_{c_0}+1)\le b(n). \tag{2.2}
$$

Let runs $1,\dots,N$ be the deep runs other than run $0$, in order,
and put $F=\sum_{j=1}^{N}d_j$. If $N=0$ the left side of clause (1) is
at most $d_0\le b(n)$. Let $N\ge1$, take the bridges $i=0,\dots,N-1$
between consecutive selected runs, and put $U=\sum_{i<N}o_i$.

*Counting.* The odd times of run $0$, of the $N$ deep runs and of the
$N$ gaps are distinct and lie before $e_N\le t$. So

$$
d_0+F+U\le O_t,\qquad \sum_{i=0}^{N-1}S_i=d_0+(F-d_N)+U\le O_t,\qquad N\le\frac FD . \tag{2.3}
$$

*Bank heights.* For $j\ge1$, $d_j\ge\eta h_j$ gives
$H_j=h_j-d_j\le(\eta^{-1}-1)d_j$.

*The cut.* The indices $1,\dots,N-1$ fall into $k$ residue classes
modulo $k$, and the sums of $H_j$ over the classes add up to
$\sum_{j=1}^{N-1}H_j$. Choose a class $\rho$ with the least sum; its
sum is at most
$k^{-1}\sum_{j=1}^{N-1}H_j\le k^{-1}(\eta^{-1}-1)F$. Cut the sequence
of bridges at the indices $j\equiv\rho$ in $[1,N-1]$: the groups are
the maximal blocks of consecutive bridges between cuts, each starting
at run $0$ or at a cut. The first cut, if there is one, is at most
$k$; two successive cuts differ by $k$; and the last cut $j$ has
$j+k>N-1$. If there is no cut then $N-1<k$. So every group has at
most $k$ bridges, there are at most $N/k+2$ groups, and the bank
heights at the starts of the groups add up to at most

$$
H_0+\frac{(\eta^{-1}-1)F}{k}. \tag{2.4}
$$

*Summation.* Add (1.10) over the groups, and use (2.3), (2.4) and
$U\le O_t-F$:

$$
F\le\beta(O_t-F)+(1+\varepsilon)\Bigl(H_0+\frac{(\eta^{-1}-1)F}{k}\Bigr)+2\varepsilon O_t+\Bigl(\frac F{kD}+2\Bigr)(C_{k,\varepsilon}+\varepsilon).
$$

Since $1+\beta=\theta$ and $F\le O_t$,

$$
\theta F\le\Bigl[\beta+2\varepsilon+\frac{(1+\varepsilon)(\eta^{-1}-1)}{k}+\frac{C_{k,\varepsilon}+\varepsilon}{kD}\Bigr]O_t+(1+\varepsilon)H_0+2(C_{k,\varepsilon}+\varepsilon).
$$

By (2.1) each of the three small terms in the bracket is at most
$\theta\zeta/3$, so the bracket is at most $\beta+\theta\zeta$. With
(2.2),

$$
F\le(p+\zeta)\,O_t+\frac{(1+\varepsilon)\,b(n)+2(C_{k,\varepsilon}+\varepsilon)}{\theta}.
$$

Run $0$, if it is deep, adds at most $d_0\le b(n)$. Since $b(n)\ge1$,
clause (1) holds with this $D$ and
$B=1+(1+3\varepsilon+2C_{k,\varepsilon})/\theta$. $\square$

*Remarks.* The bound holds at every $t$, after a repeat too. For
$\zeta<1-p$ it needs $D>1$: on the orbit of $1$ every run has
$d=1=h$, and the left side of clause (1) with $D=1$ is $O_t$, which is
not bounded. The number of selected runs is not
bounded; what is bounded is $k$, the number of bridges in one
application of (1.8).

## 3. Clause (2)

**3.1 Scores.** $s_t=3v_2(y_t)-2t$. By (1.1),
$s_t\le3\log_2(n+1)+(3\beta-2)t$, and $3\beta<2$ because
$3^3<2^5$. So $s_t\to-\infty$, and for every $k$ the score has a
maximum over the times $u\ge k$. A time $c$ is **pd** when
$s_c\ge s_u$ for every $u\ge c$; this is the definition of L527, since
$s_c\ge s_{c+j}$ reads $3v_2(y_c)\ge3v_2(y_{c+j})-2j$. The first time
at which the maximum over $u\ge k$ is attained is pd. So pd times
occur beyond every index.

**3.2 Lemma (the first maximizer after an even time).** Let $e$ be an
even time that is not pd, and let $u$ be the first time at which the
score attains its maximum over the times from $e$ on. Then $u>e$; $u$
is pd and no time in $[e,u)$ is pd; $u$ is the start of a run; and
with $d'$ the depth of that run and $G=u-e$,

$$
3d'>2G . \tag{3.1}
$$

*Proof.* $s_e=-2e$, and since $e$ is not pd some later score is
larger; so $u>e$ and $s_u>s_e$. The maximum over the times from $u$ on
is at most the maximum from $e$ on, which is $s_u$: so $u$ is pd. A pd
time $w$ in $[e,u)$ would have $s_w\ge s_u$ and would attain the
maximum before $u$. From $s_u>s_e$, $3v_2(y_u)>2(u-e)>0$: so $u$ is
odd, and (3.1) holds once $u$ is a run start. If $u-1$ were odd, then
$v_2(y_{u-1})=v_2(y_u)+1$ by 1.1 and $s_{u-1}=s_u+5$, while
$u-1\ge e$: a contradiction. So $u-1$ is even and $u$ starts a run.
$\square$

**3.3 The exits of pd runs.** Assume $H1(n)$. Choose $K_0$ such that
every pd time $k\ge K_0$ has $v_2(y_k)\ge1$. Then no even time
$e\ge K_0$ is pd. Even times occur beyond every index, since every run
ends. By the lemma each of them is followed by the start of a pd run,
so there are infinitely many pd runs. Let $c_1<c_2<\dots$ be the
starts of the pd runs with $c_i\ge K_0$, with data $(d_i,m_i,e_i)$.
Apply the lemma at $e=e_i$. Its $u$ is the start of a pd run after
$e_i$, and no time in $[e_i,u)$ is pd. No run starts in $(c_i,e_i]$.
So $u=c_{i+1}$, and with $G_i=c_{i+1}-e_i$,

$$
3d_{i+1}>2G_i,\qquad e_{i+1}-e_i=G_i+d_{i+1}<\tfrac52\,d_{i+1}. \tag{3.2}
$$

Summing, for $i_0<j$,

$$
\sum_{i=i_0+1}^{j}d_i>\tfrac25\,(e_j-e_{i_0}). \tag{3.3}
$$

**3.4 The share.** Fix $D\ge1$, $0<\eta<1$ and $\zeta>0$, and let
$D_1$, $B_1$ be constants of clause (1) for $(\eta,\zeta)$. By $H1(n)$
there is $i_0$ with $d_i\ge\max(D,D_1)$ for every $i>i_0$. Let
$j>i_0$ and $t=e_j$. Each run $i$ with $i_0<i\le j$ is a pd run
completed by $t$. If $d_i\ge\eta h_i$ it is counted on the left of
clause (1) at time $t$ with the cutoff $D_1$; otherwise
$D\le d_i<\eta h_i$. Let $M(t)$ be the sum of $d$ over the pd runs
completed by $t$ with $D\le d<\eta h$. By (3.3), clause (1) and
$O_t\le t$,

$$
\tfrac25\,(t-e_{i_0})<(p+\zeta)\,t+B_1\,b(n)+M(t).
$$

Every exit of a pd run beyond $e_{i_0}$ is some $e_j$. Dividing by $t$
and letting $j\to\infty$, the lower limit of $M(t)/t$ along the exits
of the pd runs is at least $\tfrac25-p-\zeta$, for every $\zeta>0$.
And $\tfrac25-p=\tfrac1\theta-\tfrac35$, which exceeds $\tfrac1{40}$
exactly when $\theta<\tfrac85$, that is $3^5<2^8$. $\square$

The proof does not use that the orbit has no repeat; 4.1 shows that an
orbit with $H1$ has none.

## 4. Clause (3)

$\tau(n)$ is the least $\tau\ge1$ with $x_\tau=x_\sigma$ for some
$\sigma<\tau$, and $\tau(n)=\infty$ if there is none. For $D'\ge1$ let
$F_{D'}(n,t)$ be the sum of $d$ over the runs completed by $t$ with
$d\ge D'$, and let $M_{D,\eta}(n,t)$ be the sum over those with
$D\le d<\eta h$.

**4.1 Clause (3a).** Assume (U) with constants $(D,\eta,B)$, and
suppose $H1(n)$. By 3.1 pd times occur beyond every index, and by
$H1(n)$ their depths are unbounded; so $x_t$ is unbounded. An orbit
with a repeat is periodic from some time on and bounded. So
$\tau(n)=\infty$ and (U) holds at every $t$. The sum $M(t)$ of 3.4 is
over pd runs only, so $M(t)\le M_{D,\eta}(n,t)\le t/40+B\,b(n)$, and
the lower limit of $M(t)/t$ is at most $\tfrac1{40}$. This contradicts
clause (2). So no $n\ge1$ has $H1(n)$. L527 is this statement for the
$n$ whose orbit tends to infinity. $\square$

**4.2 Lemma (deep runs and even steps).** No outside theorem is used
here. Let $D'\ge1$, $0\le c'<1$ and $B'\ge0$, and suppose that
$F_{D'}(n,t)\le c't+B'\,b(n)$ for every $n\ge1$ and every
$t\le\tau(n)$. Then for every $n\ge1$ and $t\ge0$,

$$
E_t(n)\ \ge\ c\,t-(1+B')\,(1+b(n)),\qquad c=\min\Bigl(p,\ \frac{1-c'}{\theta D'}\Bigr). \tag{4.1}
$$

*Proof, for $t\le\tau(n)$.* If $t$ lies strictly inside a run, that is
$c_*<t<e_*$ for a run with start $c_*$ and exit $e_*$, put $t^*=c_*$;
otherwise put $t^*=t$. No run holds $t^*$ strictly inside. So a run
that holds an odd time before $t^*$ has its exit at most $t^*$, and
$O_{t^*}$ is the sum of $d$ over the runs completed by $t^*$. Their
exits are distinct even times, at most one of them equal to $t^*$, so
there are at most $E_{t^*}+1$ such runs, and those with $d<D'$ carry
at most $(D'-1)(E_{t^*}+1)$. The others carry at most
$c't^*+B'\,b(n)$, by the hypothesis at $t^*\le t$. With
$O_{t^*}=t^*-E_{t^*}$,

$$
(1-c')\,t^*\le D'E_{t^*}+D'+B'\,b(n). \tag{4.2}
$$

If $t^*<t$, the times of $[t^*,t)$ are odd, so $E_t=E_{t^*}$, and
$t-t^*<d_*\le\log_2y_{t^*}\le b(n)+\beta t^*$ by (1.1). In both cases
$E_t=E_{t^*}$ and $t\le\theta t^*+b(n)$. With (4.2),
$(1-c')(t-b(n))\le\theta D'E_t+\theta D'+\theta B'\,b(n)$, and since
$(1-c')/(\theta D')\le1$ and $D'\ge1$,

$$
E_t\ \ge\ \frac{1-c'}{\theta D'}\,t-(1+B')\,(1+b(n)).
$$

*For $t>\tau(n)$.* Let $x_\tau=x_\sigma$ with $\sigma<\tau=\tau(n)$
and $L=\tau-\sigma$; the orbit has period $L$ from $\sigma$ on. Over
one period the product of $x_{t+1}/x_t$ is $1$, and the factor is
$\tfrac12(3+1/x_t)$ at an odd time and $\tfrac12$ at an even time. So
a period with $K$ odd times has $2^L>3^K$, hence $K<L/\theta$, and its
number of even times is $E_{\rm cyc}=L-K>pL$. Write
$t-\sigma=qL+r$ with $q\ge1$ and $0\le r<L$. The times of
$[\sigma+r,t)$ are $q$ whole periods, so
$E_t=E_{\sigma+r}+q\,E_{\rm cyc}$, and $\sigma+r<\tau$. By the case
already proved and $c\le p$,

$$
E_t\ge c\,(\sigma+r)-(1+B')(1+b(n))+p\,qL\ge c\,t-(1+B')(1+b(n)). \qquad\square
$$

**4.3 Clause (3b).** Assume (U) with constants $(D,\eta,B)$. Let
$D_1$, $B_1$ be constants of clause (1) for $\eta$ and
$\zeta=\tfrac1{100}$, and put $D_2=\max(D,D_1)$. Let $t\le\tau(n)$. A
run completed by $t$ with $d\ge D_2$ either has $d\ge\eta h$, and is
counted in clause (1) with the cutoff $D_1$, or has
$D\le d<\eta h$, and is counted in $M_{D,\eta}(n,t)$. So

$$
F_{D_2}(n,t)\le\bigl(p+\tfrac1{100}\bigr)O_t+B_1\,b(n)+\frac t{40}+B\,b(n)\le c'\,t+(B+B_1)\,b(n),\qquad c'=p+\tfrac7{200}.
$$

Since $c'<1$, the lemma gives (4.1) with $D'=D_2$ and $B'=B+B_1$. It
remains to compare the constant with $1/(3D_2)$. Put
$w=1/\theta=\log_32$, so that $1-c'=w-\tfrac7{200}$ and
$(1-c')/\theta=w\,(w-\tfrac7{200})$. $2^{100}>3^{63}$ gives
$w>\tfrac{63}{100}$, and $w(w-\tfrac7{200})$ increases with $w$ there,
so it exceeds $\tfrac{63}{100}\cdot\tfrac{119}{200}>\tfrac13$. And
$p>\tfrac13$, because $3^2>2^3$ gives $\theta>\tfrac32$. So
$c\ge1/(3D_2)$ in (4.1), and $(LF_c)$ holds with $c=1/(3D_2)$ and the
constant $1+B+B_1$. $\square$

## 5. Controls: where the integers are used

These are not clauses of the claim. They show which steps fail for
rational starts with odd denominator, where $T$ acts by the parity of
the numerator. The evidence checks each of them exactly.

**5.1 Clause (1) fails for rationals.** For integers $K\ge1$ and
$N>K$ with $2^N>3^K$, the rational
$x=(3^K-2^K)/(2^N-3^K)$ is fixed by $K$ odd steps followed by $N-K$
even steps. The evidence verifies this for the pairs
$(5,8)$, $(8,13)$, $(20,32)$ and $(41,65)$;
[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|clause (b) of L13553 (tier 0) has the same rationals, and nothing is taken from it here]].
For $(K,N)=(5,8)$ the point is $x=211/13$, with
$x+1=2^5\cdot\tfrac7{13}$: one run of depth $5$ in each period, with
$h=\log_2(x+1)<5$. On each of the four cycles every odd step lies in a
run of depth $K\ge h/2$, so the left side of clause (1) is $O_t$ for
every $D\le K$ and $\eta\le\tfrac12$, and no bound
$(p+\zeta)O_t+B$ with $p+\zeta<1$ holds along the cycle, whatever is
put for $B$. The proof stops at 1.5. For $x=v/q$ the
bridge (1.4) for the numerators of the banks reads
$2^Kv'=3^Sv+qA$, and the part of $qA$ prime to 6 is not bounded by
(1.3): each toll carries the denominator. The bank $7/13$ is below
$1$, which no integer bank is.

**5.2 The real-size form of (U) fails in $\mathbb Z[1/5]$.** Let
$d\ge2$, $a=3^d$, $b=2^{d+1}$ and $\Delta=a-b>0$. A run of depth $d$
followed by one even step sends a bank $v/q$, with $q$ odd, to $v'/q$
with $bv'=av+q$, and then $\Delta v'+q=\tfrac ab(\Delta v+q)$. So if
$2b^r$ divides $\Delta v_0+q$, the start $x=2^dv_0/q-1$ follows the
word $(1^d0)^r$: for $j\le r$ the numbers
$\Delta v_j+q=(a/b)^j(\Delta v_0+q)$ are even integers, $v_j$ is an
integer because $\Delta$ is prime to $b$, and it is odd because
$\Delta$ and $q$ are odd. The banks increase, since $v'>v$ when
$\Delta v+q>0$, and two states of the segment with the same value of
$v_2(y)$ are at the same place in two blocks; so no state repeats.
Take $q=5^l>10\,b^r$ and an odd reference bank $m_*$. The interval
$[qm_*,q(m_*+1))$ contains a $v_0$ prime to $5$ in the residue class
modulo $2b^r$ that the divisibility asks for. For $d=6$ and
$m_*=2^{40}+1$ this gives, for every $r$, a start in
$\mathbb Z[1/5]$ with $2^{46}\le x<2^{47}$ whose first $7r$ steps hold
$r$ runs of depth $6$, each with $h>46$, and no repeat. So for
$D\le6$ and $\eta\ge\tfrac17$ the sum of (U) is $6r$ at $t=7r$, while
the real size of the start stays below $2^{47}$: (U) with the bit
length of the integer part in place of $b(n)$ fails for every $B$.
The same construction with $d\ge\max(D,2)$ and $m_*>2^{d/\eta}$ serves
any $D$ and $\eta$. For an integer start, $q=1$, following the word
$(1^d0)^r$ forces $2b^{r-1}$ to divide $\Delta v_0+1>0$, so
$n+1=2^dv_0\ge2^db^{r-1}/\Delta$. For $d=6$, where $\Delta=601$, the
start has at least $7r-10$ bits, and $6r\le7r/40+b(n)$ for $r\ge9$:
the inequality of (U) holds on this word with $B=1$. A proof of (U)
must therefore use that the start is an integer.

**5.3 The multiplier 5.** The comparison $\tfrac25>p$ of 3.4 is
$(3/2)^5<3^2$. For the map with $5x+1$ the corresponding share is
$\log_5(5/2)$, and $(5/2)^5>5^2$: there the exit inequality leaves no
surplus.
