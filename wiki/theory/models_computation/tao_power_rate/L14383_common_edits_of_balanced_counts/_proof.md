---
name: theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_proof
desc: |
  Reduce both counts to one binomial weight. Couple state and
  count through a passage of a fair walk, also for offset five.
  The two passage parities give equal visiting masses. Averaging
  an exponent gives strict loss at each positive fixed multiple.
tags: []
sources: []
created: 2026-12-23T00:45:15Z
updated: 2026-12-23T00:45:15Z
---

# theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14383_common_edits_of_balanced_counts/_index|L14383]].
Put $T_\lambda(y)=y/2$ for even $y$ and
$T_\lambda(y)=(3y+\lambda)/2$ for odd $y$, with $\lambda=1,5$.
Use $J_n^{(\lambda)}$ for the number of odd departures in the
first $n$ steps and $D_n^{(\lambda)}=2J_n^{(\lambda)}-n$.
Omit the superscript at $\lambda=1$ and write $T=T_1$.
We use the digit bounds of L13756 and L13814, the coupling
argument of L13790 and the density law of L13778.

## 1. The free bits

For either map, adding $2^t a$ to a start leaves its first $t$
parities unchanged and adds $3^{J_t^{(\lambda)}}a$ at time $t$,
by induction. The numerator is odd, so changing input bit $t$
flips parity $t$. Thus each length $t$ word gives exactly one
class modulo $2^t$.

Write $p=N-r$, $l=p-k$. The first $r$ parities are all ones for
$x=2^r z-1$ and all zeros for $x=2^r z$, each for exactly
$1\le z\le2^{b-r}$, since $r<b<N-k$ eventually. For either
condition $z$ is uniform there. The count $j$ of initial ones
and the unedited low state $y$ after these $r$ steps are
$$
 (j,y)=(r,3^r z-1)\quad\text{or}\quad (0,z)
$$
for $S_N$ and $A_N$ respectively. Put
$$
 C=J_l(y),\qquad V=T^l y,\qquad W=2C-l .
$$
The state for the low part after $N-k$ steps with the edit is
$V+3^{j+C}u$. For each low part the $2^N$ choices of $a$ give all
$N$ subsequent parity strings once. The two specified ends each
cost $2^{-r}$ and their centered counts cancel. After fixing the
last block there are $p$ free parities. Thus each normalized count
is exactly
$$
 \sqrt{\pi N}\,\mathbb E K_p\big(W+D_k(V+3^{j+C}u)\big),
 \qquad K_p(s)=2^{-p}\binom p{(p-s)/2},
$$
with impossible entries zero. The argument has parity $l+k=p\bmod2$.
Uniformly on this lattice, since $p/N\to1$, the normalized count is
$$
 \mathbb E f\left(\frac{W+D_k(V+3^{j+C}u)}{\sqrt N}\right)+o(1),
 \qquad f(v)=\sqrt2\exp(-v^2/2).                             \tag{1}
$$
Indeed Stirling's formula gives the uniform local estimate on
$|s|\le\sqrt{10p\ln p}$. Outside it the binomial tail bound
suffices. Changing $p$ to $N$ in the Gaussian costs $o(1)$
uniformly by scaling. In particular a comparison in total variation
applied in (1) costs at most a constant times its error.

## 2. Removing prescribed ternary digits

At real height $H$ a uniform start is uniform on the integers
in $(0,2^H]$. For both maps we need to compare this law with
its restriction to any one class $a\bmod3^e$, retaining the
joint law of the state and odd count after $h$ steps. We use
two ranges as $H\to\infty$.

* For $h=\lfloor H/2\rfloor$ the error is $o(1)$ uniformly for
  $0\le e\le\epsilon_0 H$ with a sufficiently small absolute
  $\epsilon_0>0$.
* For $e=1$ and $h$ of order $H^{1/8}$ the error is
  $O_A(H^{-A})$ for any fixed $A>0$.

Here are details extending
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]].
A word of length $h$ selects one input residue modulo $2^h3^e$.
Hence the word law can be replaced by fair bits at cost
$O(2^{h-H}3^e)$. For a word with $i$ ones let $t_1<\cdots<t_i$
be their positions in reverse reading order numbered from one.
Put
$$
 U_i=\sum_{j=1}^i3^{j-1}2^{-t_j},\qquad F=3^i2^{H-h}.
$$
Given this word, composition of the affine branches gives a
uniform endpoint on the integers in
$(\lambda U_i,\lambda U_i+F]$ congruent to
$\lambda U_i+3^i2^{-h}a\bmod3^{i+e}$. The fractions in the
congruence use inverses of two. Move the interval to $(0,F]$
at cost $O((\lambda U_i+3^{i+e})/F)=O(2^{h-H}3^e)$ by spacing,
since $U_i\le(3/2)^i$. All rounding costs vanish exponentially
in $H$ by the choice of the ranges.

Discard $i<h/4$ at exponentially small cost in $h$. For each
remaining $i$ the fair subprobability of words of this count
is obtained by taking $t_j$ to be successive sums of independent
gaps of mass $2^{-g}$ at $g\ge1$, weighted by
$\mathbf1_{t_i\le h}2^{t_i-h}$. This gives $2^{-h}$ for each word.
In the first range use
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (6)]]
with length $i$, $e$ extra digits and translation parameter zero.
It permits replacing the $e$ high digits of $U_i\bmod3^{i+e}$
by uniform digits jointly with the lower $i$ and $t_i$ at cost
$O(i^{-10})$ in absolute mass. Here $i\ge H/8-O(1)$, so we may
choose $\epsilon_0$ to fit its allowed linear range. In the second
range use
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
with length and retained precision both $i$ and one extra digit,
giving $O_K(i^{-K})$ for every fixed $K$.

The weight depending on $t_i$ is at most one. Multiplication by
$\lambda$ permutes the lifts of each lower class onto the lifts of
the multiplied class. The subsequent shift $3^i2^{-h}a$ just
permutes these lifts. Thus the resulting law no longer depends
on $a$, even retaining $i$ and then sampling the endpoint from
its progression. Summing the errors over $i$ gives the asserted
bounds since the full interval law is a mixture of the restricted
laws. An agreement of the pair persists at every later date.

## 3. Comparison with a stopped walk

We give the version of
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 2]]
needed here. At height $v$ replace the first parity by a fair bit
$\xi$ and start afresh uniformly at height $v-1+\theta\xi$,
carrying the count $\xi$. The even branch already has that law.
The odd branch has one class modulo three up to a bounded number
of endpoint discrepancies, also for $\lambda=5$ since the outputs
start at $4$ and increase by three. Matching parity and dropping
the discrepancies costs $O(2^{-v})$. By Section 2 the original
and replacement experiments can be coupled to agree in state and
total count after $1+\lfloor v^{1/8}\rfloor$ steps with failure
probability $O(v^{-4})$. One couples the joint laws at this date
and then samples the earlier paths conditionally.

Fix a large level $R$ and let $H>R$ tend to infinity. Write $I_t$
for the number of ones in the first $t$ bits of one sequence
of independent fair bits. Put
$$
 B_t^*=2I_t-t,\qquad V_t^*=H-t+\theta I_t
        =H-\gamma t+(\theta/2)B_t^*,\qquad
 \tau=\min\{t\ge0\mid V_t^*\le R\}.
$$
At stage $a$ keep the fair prefix through $a\wedge\tau$ and use
a fresh uniform start at that height with its prefix count carried
forward. Couple consecutive stages conditionally on their shared
prefix by the preceding replacement. Gluing by the common stage
marginals preserves the law of each stage. The expected number of
visits of the walk to any unit interval is bounded absolutely.
Indeed after the first such visit a return $j$ steps later needs
$j-\theta I_j\le1$ for the fresh increments, exponentially
unlikely for large $j$. Summing $O(v^{-4})$ by height therefore
costs $O(R^{-3})$ for all replacements together.

The stages stabilize at the finite passage time. In the stopped
experiment the restart $Y$, given the fair path, is uniform through
$2^{V_\tau^*}$ with $R-1<V_\tau^*\le R$. Except on the stated
failure event, at every observation $n\ge\tau+C_0 R^{1/8}$ the
actual state and count from the original uniform start equal
$$
 \left(T_\lambda^{n-\tau}Y,\ I_\tau+J_{n-\tau}^{(\lambda)}(Y)\right).
                                                                  \tag{2}
$$
Indeed an earlier stage $a<\tau$ has $V_a^*\le R+\tau-a$, so
its comparison has finished by this date for an absolute $C_0$.
If the replacements stop earlier and $H,n=O(N)$, all delays
before date $n$ are $O(N^{1/8})$.

At fixed $R$,
$$
 \tau=H/\gamma+O_{\Pr}(\sqrt H),\qquad B_\tau^*=O_{\Pr}(\sqrt H).
                                                                  \tag{3}
$$
The maximal inequality for the centered fair walk through
$\lceil2H/\gamma\rceil$ bounds its maximum magnitude by
$O_{\Pr}(\sqrt H)$. This implies both estimates by drift.
If $H/\gamma=N+o(N)$, then $B_\tau^*/\sqrt N$ tends to a
standard normal $Z$. The maximal inequality over a window of
length $o(N)$ about $N$ gives $B_\tau^*-B_N^*=o_{\Pr}(\sqrt N)$.

## 4. The source and the target

For the source, $y=3^rz-1$ is a uniform progression in the
interval of height
$$
 H=b-r+\theta r=\gamma p+\theta r/2+O(1).
$$
Use Section 2 with $e=r=o(H)$ to remove the restriction, retaining
$(V,C)$ since $l>\lfloor H/2\rfloor$. Stop the replacements of
Section 3 at $a=l-h$ or passage, whichever comes first, where
$h=\lceil N^{1/4}\rceil$. All comparison delays have elapsed by
$l$. Passage before $a$ has probability tending to zero by (3).
With probability tending to one,
$$
 V_a^*-(h+k)=\frac{\theta}{2}(r-k-h)+O_{\Pr}(\sqrt N)
               \longrightarrow+\infty .
$$
Given the prefix before this early stop, the fresh start is uniform
through $2^{V_a^*}$. Add $2^h3^{j+I_a}u$ to it. This preserves the
first $h$ bits and gives exactly the edit at date $l$ by parity
lifting. The next $h+k$ parities have total variation distance
$O(2^{h+k-V_a^*})$ from fair bits on the high event, uniformly in
the translation. Thus the argument of $f$ in (1) has the standard
normal limit, taking $N$ and then $R$ large. Since $\mathbb E f(Z)=1$,
we have $S_N(u)=1+o(1)$ uniformly.

For the target, $y=z$ is uniform at height
$H=b-r=\gamma p-\theta r/2+O(1)$. With $\sigma=\theta/(2\gamma)$
we have
$$
 l-\tau=\sigma r-k+O_{\Pr}(\sqrt N).
$$
This exceeds the delay in (2) with probability tending to one.
At fixed $R$ there are finitely many possible $Y$. If $Y$ visits
one, then $V$ is eventually $1$ or $2$ and the additional centered
count is bounded in terms of $R$. If $Y$ misses, then all its odd
sites are at least three. Hence $1\le T^tY\le Y2^{-t}(10/3)^{J_t(Y)}$,
giving
$$
 D_t(Y)\ge\left(\frac{2}{\log_2(10/3)}-1\right)t-O_R(1).
$$
Given the fair path, the probability of a visiting restart is
$\rho+o_R(1)$ uniformly since its cutoff exceeds $2^{R-1}$.
This uses [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]],
which also gives $\rho>0$ by the mass at one. Letting $N$ and
then $R$ tend to infinity, we obtain for bounded continuous $g$,
$Z_N=W/\sqrt N$ and some absolute $\kappa>0$,
$$
 \mathbb E[\mathbf1_{V\in\{1,2\}}g(Z_N)]\to\rho\,\mathbb E g(Z),
 \qquad
 \Pr(V\notin\{1,2\},\,W<\kappa r)\to0.                         \tag{4}
$$
In particular the contribution outside $\{1,2\}$ to (1) is $o(1)$
uniformly since $|D_k|\le k=o(r)$.

Since $f$ is even and decreasing on $[0,\infty)$, the integrand
in (1) is at least $f(|Z_N|+k/\sqrt N)$. If $k/\sqrt N\to c<\infty$,
(4) bounds the limit inferior of both the normalized target
and the ratio from below by
$$
 \rho\,\mathbb E f(|Z|+c)
 =\frac{2\rho}{\sqrt\pi}\int_0^\infty e^{-z^2-cz-c^2/2}\,dz
 =\rho e^{-c^2/4}\operatorname{erfc}(c/2).
$$
For $c=0$ the bounded derivative of $f$ gives uniform convergence
to $\rho$ in (1). For a uniformly random $u$ with $k\ge1$, every
fixed row $(C,V)$ of the target has fair edited bits, by the odd
multiplier $3^C$ and parity lifting. Thus for fixed $\delta>0$
the probability that the added centered count exceeds
$\delta\sqrt N$ in magnitude is at most $2e^{-\delta^2N/(2k)}$.
Except for a fraction at most $2\delta^{-1}e^{-\delta^2N/(2k)}$
of all edits, the fraction of such rows is at most $\delta$ by
Markov's inequality. Replacing the argument by $Z_N$ then costs
$O(\delta)$ in the expectation. Use (4) and the uniform source
estimate and take $\delta$ small in terms of $\epsilon$ to prove (c).

## 5. Changing the block with one common choice

First we check the required fact about $T_5$. A positive orbit
starting prime to five stays prime to five and satisfies
$$
 \liminf_{t\to\infty}\frac{|D_t^{(5)}(y)|}{t}\ge\frac15 .        \tag{5}
$$
On a nonrepeating orbit, the log of the product of
$1+5/(3x)$ over odd departures is $O(\ln(t+1))$ by distinctness.
The positive terminal value then gives lower odd frequency at
least $1/\theta>3/5$. On a cycle with minimum odd site at least
$35$ use $3+5/x\le22/7$ instead, giving odd fraction at least
$1/\log_2(22/7)>3/5$ since $22^3<32\cdot7^3$.

For smaller odd sites prime to five the following lists give
all the cycles needed, closing at their first entries,
$$
 (1,4,2),\qquad (19,31,49,76,38),\qquad(23,37,58,29,46).
$$
The remaining small odd units occur in these paths ending at a
cycle or a site of a previous path,
$$
 \begin{aligned}
 &3,7,13,22,11,19\\
 &9,16,8,4\\
 &17,28,14,7\\
 &21,34,17\\
 &27,43,67,103,157,238,119,181,274,137,208,104,52,26,13\\
 &33,52 .
 \end{aligned}
$$
Each successive entry is $T_5$ of the previous one. The odd
fractions are $1/3,3/5,3/5$, giving (5). The cycle through five
is excluded by the unit condition.

For $v\in\{1,2\}$, integers $e\ge0$, $L\to\infty$ and $d$ uniform
through $2^L$ excluding multiples of five, take
$$
 y'=5v+3^e d,\qquad H=L+\theta e.
$$
Suppose $e\le\epsilon_0 H$ and $H\le\gamma k/2$. Then uniformly
in these parameters,
$$
 \Pr_d\big(|D_k^{(5)}(y')|\ge k/25\big)\to1 .                    \tag{6}
$$
To see this, allow all $d$ temporarily. Up to error $O(2^{-L})$
the start is uniform through $2^H$ in one class modulo $3^e$,
by moving the real endpoint by $5v$. Erase this restriction
at $\lfloor H/2\rfloor$ by Section 2. The event $5\nmid d$ is
equivalent to $5\nmid y'$ and is read off the shared state
since both branches preserve divisibility by five in both
directions. Under both laws this event has probability
$4/5+o(1)$, so conditioning costs a bounded factor.

Apply Section 3 to the uniform interval. On success the unit
condition at date $k$ is equivalent to $5\nmid Y$ for the
finite restart. By (3), $k-\tau\ge k/3$ with probability tending
to one and $B_\tau^*=o_{\Pr}(k)$. For fixed $R$, every one of the
finitely many unit restarts satisfies $|D_t^{(5)}(Y)|\ge t/6$
for all sufficiently large $t$ by (5). Since $1/18>1/25$, (2)
and then $R\to\infty$ prove (6). The bounds apply along any
sequence of the indicated parameters.

Suppose now $\sqrt N=o(k)$ and take $B,L,s,d,u$ as in (b).
Such intermediate scales exist by geometric interpolation.
On $V\in\{1,2\}$, except for mass tending to zero,
$e=C-s\in[0,2B]$ by (4). We have
$$
 5(V+3^Cu)\equiv 5V+3^e d\pmod{2^k}.
$$
Since $T_5(5x)=5T(x)$, parity lifting transfers the next $k$
parities exactly to $T_5$ from the positive integer on the right.
Here $e=o(L)$ and $H=L+\theta e=o(k)$, so (6) applies. Since
$W=O_{\Pr}(\sqrt N)$ on these rows, the absolute argument of $f$
in (1) diverges in probability. The other rows cost $o(1)$ by (4).
Boundedness of $f$ and the uniform denominator give
$\mathbb E_d R_N(u)\to0$. The expectation is over a single edit
for the whole ratio by linearity of the numerator and uniformity
of $S_N$. Nonnegativity gives convergence in probability and
$M_N\to0$. Conversely, any subsequence with $k/\sqrt N$ bounded
has a further subsequence with a finite limit, where Section 4
gives a positive lower bound. This proves (b).

## 6. The two visiting states separately

For the strict upper bound take $k/\sqrt N\to c\in(0,\infty)$.
We need the strengthening of (4)
$$
 \mathbb E[\mathbf1_{V=v}g(Z_N)]\to
       \tfrac{\rho}{2}\mathbb E g(Z)\qquad(v=1,2)                 \tag{7}
$$
for bounded continuous $g$. We derive it from the parity of the
passage date, keeping the restart integer fixed before sending
$R$ to infinity.

Use the target height $H=b-r$ and $n_*=\lfloor H/\gamma\rfloor$.
For integer $h$ put
$$
 z_h=\frac{h-n_*}{\sigma\sqrt{n_*}},\qquad
 u_h=(R-H+h)\bmod\theta\ \in[0,\theta).
$$
If $\tau=h$, then $V_h^*=R-u_h$ with $u_h<1$ and
$I_h=\lfloor(R-H+h)/\theta\rfloor$. Write $\varphi$ for the
standard normal density. Let $(I'_i)_{i\ge1}$ be an independent
copy of the cumulative count process $(I_i)_{i\ge1}$. Put
$$
 Q(u)=\Pr(i-\theta I'_i>u\text{ for all }i\ge1).
$$
For each fixed restart $y_0$, uniformly on bounded $z_h$ ranges
at fixed $R$,
$$
 \Pr(\tau=h,Y=y_0)=
 \frac{2\varphi(z_h)}{\sqrt{n_*}}\,
 \mathbf1_{u_h<1} Q(u_h)
 \frac{\mathbf1_{1\le y_0\le2^{R-u_h}}}
      {\lfloor2^{R-u_h}\rfloor}
       +o_R(n_*^{-1/2}).                                       \tag{8}
$$
Indeed at the forced count,
$B_h^*/\sqrt{n_*}=z_h+O_R(n_*^{-1/2})$.
Stirling's formula gives the prefactor. Reading the bits backward,
the earlier heights exceed $R$ exactly when every suffix of
length $1\le i\le h$ satisfies $i-\theta(I_h-I_{h-i})>u_h$.
Conditional on the forced total, the law of any fixed
number of final bits tends uniformly to the fair law by the
ratio of binomial probabilities. For $i\le h/2$ the conditional
probability of failure at $i$ is at most a constant times the
fair probability, by dividing the largest remaining binomial
atom by the forced atom. For $i>h/2$ the factor is $O(\sqrt h)$.
The fair failure probabilities are exponentially small in $i$
by positive drift, uniformly for $0\le u_h<1$. Thus truncating
to finitely many bits and then removing the truncation gives
(8).

The factor depending on $u_h$ is Riemann integrable on a period
since $Q$ is monotone and the cutoffs have finitely many jumps
at fixed $R$. Restricted to either parity of $h$, the phase advances
by two modulo the irrational $\theta$. Averages converge to the
same integral uniformly in the initial phase. Indeed for every
nonconstant Fourier mode this follows by summing a geometric
series, then by approximation for continuous functions and by
upper and lower interval sums for Riemann integrable functions.
Partitioning a compact $z_h$ interval into short subintervals
therefore gives equal limiting weights on the two parities
against $\varphi(z_h)g(z_h)$. The tails can be dropped by (3).

For any fixed $y_0$ reaching one, the large remaining length
$l-h$ selects site $1$ or $2$ according to the parity of $h$,
with a possible interchange depending on $l,y_0$. Its further
centered count is bounded at fixed $R$. Since $n_*/N\to1$,
the two sites consequently split the visiting part of (4)
equally, proving (7) after $R\to\infty$.

## 7. Strict loss at a fixed multiple

Let $g_H$ now denote the centered normal density of standard
deviation $H$, with $H\ge1$ fixed. Put $L=\lfloor\gamma k/4\rfloor$
and draw $d$ as in Section 5. Independently draw $s\in\mathbb Z$
with probabilities proportional to $g_H((2s-l)/\sqrt N)$.
Use $u=d5^{-1}3^{-s}\bmod2^k$, with modular powers for both signs.
For each integer $e$ put
$$
 \Delta=2/\sqrt N,\quad t_e=e\Delta,\quad
 w_{e,v,d}=N^{-1/2}D_k\big(v+(d5^{-1}3^e\bmod2^k)\big),
$$
taking least nonnegative residues. For $V=v$ the added count
divided by $\sqrt N$ is $w_{C-s,v,d}$. Given the row, $e=C-s$
has weight $(1+o(1))\Delta g_H(Z_N-t_e)$ by the normalizing
Riemann sum. Thus
$$
 \begin{aligned}
 \mathbb E_{s,d} A_N(u)
   &=\frac{\rho}{2}\sum_{v=1,2}\Delta\sum_{e\in\mathbb Z}
       \mathbb E_d I_H(t_e,w_{e,v,d})+o(1),\\
 I_H(t,w)&=\int_{\mathbb R}\varphi(z)g_H(z-t)f(z+w)\,dz .
 \end{aligned}                                                 \tag{9}
$$
Indeed the nonvisiting part vanishes by (4). For bounded $t$
the tests $g_H(z-t)f(z+w)$ with $|w|\le k/\sqrt N$ admit finite
nets in the uniform norm, so (7) applies uniformly and the mesh
length of this range stays bounded. The omitted $t$ tails cost
arbitrarily little by tightness of $Z_N$ on visitors and the
normal tails of the independent exponent, and likewise in the
integral. This needs no continuity of the counts in $e$.

Completing the square, with $D=2H^2+1$, gives
$$
 \begin{aligned}
 I_H(t,w)&=g_{\sqrt{D/2}}(t)
       \exp\left(-\frac{H^2+1}{2D}w^2-\frac{tw}{D}\right)\\
 &\le g_{\sqrt{D/2}}(t)\exp(2t^2/D^2)\exp(-w^2/8),
 \end{aligned}
$$
using $|tw|/D\le w^2/8+2t^2/D^2$. Without the last factor the
bound integrates in $t$ to $(1-2/D)^{-1/2}=1+O(H^{-2})$.

Choose a sufficiently small fixed $\delta>0$. Throughout
$\delta k\le e\le2\delta k$, the height $L+\theta e$ is at
most $\gamma k/2$ and $e\le\epsilon_0(L+\theta e)$.
The parity transfer of Section 5 and (6) give
$|w_{e,v,d}|\ge c/40$ with probability $1-o(1)$ over $d$,
uniformly there. In (9) the upper sum therefore loses, in
the limit and before multiplying by $\rho$, at least
$$
 \big(1-\exp(-c^2/12800)\big)
 \int_{2\delta c}^{4\delta c}g_{\sqrt{D/2}}(t)\,dt .
$$
This has order $1/H$ as $H\to\infty$ with $c,\delta$ fixed.
Choosing $H$ large and fixed makes the loss exceed the possible
$O(H^{-2})$ gain. Thus $\limsup\mathbb E_{s,d} A_N(u)<\rho$,
which implies $\limsup M_N<\rho$ by the uniform source estimate.

If $k/\sqrt N$ does not tend to zero, there is a subsequence on
which it tends to a positive constant or to infinity. On either
one uniform convergence of the ratios to $\rho$ fails. Together
with Section 4 this finishes (a).
