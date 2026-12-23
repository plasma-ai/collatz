---
name: theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_proof
desc: |
  Restart both clocks at one integer. One centered walk gives
  both time fluctuations. Two shifts of the phase averages
  remove all nontrivial characters. Binomial peaks control
  individual sites even outside the cycles.
tags: []
sources: []
created: 2026-12-23T02:40:59Z
updated: 2026-12-23T02:40:59Z
---

# theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_index|L14392]].
The proof uses the tilted minimum law of L13778 and the
conditional residue estimate of L13897. We first prove (2)
and the uniform atom bound, then recover (1), (3) and (4).

## 1. Cycles and invariant sets

A shortcut from $x$ of parity $e$ costs $1+re$ ticks of $F_r$.
Thus if $J_i(x)$ counts odd departures in $i$ shortcuts,
$$
                    F_r^{i+rJ_i(x)}x=T^i x .                  \tag{5}
$$
To form the ordinary cycle insert $3x+1$ after each odd
shortcut cycle site $x$. These insertions are distinct. None
is on that shortcut cycle since $T(3x+1)=T(x)$ and $T$ is
injective there. This gives the least periods $d_{c,r}$.
Every ordinary cycle has an odd site, and starting there and
skipping the inserted evens recovers a shortcut cycle. Every
odd ordinary site appears among the shortcut observations.
Consequently the corresponding basins coincide.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
there is one probability $\pi$ on the positive integers such
that every $B$ with $x\in B\iff Tx\in B$ has natural density
$\pi(B)$. Its support consists of odd $z$ prime to three with
$P(z)=z$, where $P(x)$ is the state at the first minimum of
$2^{i/128}T^i x$ over $i\ge0$. Every nonempty such $B$ has
positive density. Indeed follow any member through its first
odd departure to a state $w$ prime to three. All subsequent
states remain prime to three. The state $z=P(w)$ is odd,
since the next step from an even state reduces the tilted
value. Restarting the minimization there gives $P(z)=z$.
Thus $z\in B$ and $\pi(z)>0$. This applies to every basin,
to any union of basins and to the set of escaping starts.

## 2. One replacement for both observations

At real height $v\ge0$ sample uniformly from the integers
$1$ through $\lfloor2^v\rfloor$. Consider the actual vector
of endpoints from such a sample after $h_r$ ticks on each
selected clock. Suppose
$$
               m=\min(v,\min_{r\in J}h_r),\qquad
               d=\lfloor m/4\rfloor
$$
with $m$ large. We can instead choose a fair bit $e$, draw
one fresh integer at height $v-1+\lambda e$ and run the
respective maps for $h_r-1-re$ ticks from that integer.
For every fixed $B>0$ the error in the sum of absolute mass
differences is $O_B(m^{-B})$, uniformly in these data.

Indeed making the parity fair costs $O(2^{-v})$. Conditional
on even parity the shortcut image is uniform at $v-1$.
On odd parity the images are $2,5,8,\ldots$ through
$(3x_{\max}+1)/2$, where $x_{\max}$ is the largest odd
input. This is the class two modulo three at height
$v-1+\lambda$ up to at most one site, costing $O(2^{-v})$.

To remove that class, partition the interval at height
$v-1+\lambda$ into blocks of $D=2^{2d}$ consecutive integers
and a remainder. The remainder costs $O(D2^{-v})$ in either
law. Each whole block contains $D/3+O(1)$ members of the class,
so after normalization on the whole blocks their weights
differ from uniform block weights by a relative $O(1/D)$.
On each block apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with progression step one, shift zero, modulus three, exponent
$B$ and time $d=\tfrac12\log_2 D$. Its size restriction
$3\le D^\delta$ holds for large $m$. For input $z$ in the
block the law of
$$
                          (T^d z,J_d(z))
$$
changes by $O_B(d^{-B})$ on removing the condition. These
errors are averaged with the block weights. Since $2d\le v/2$,
the rounding and weight errors also fit the stated bound.

After the parent step and these $d$ shortcuts the times used
are $1+re+d+rJ_d(z)\le2+2d\le m$. By (5) both remaining
outputs are functions of the one displayed pair. This includes
the case when the final ordinary tick ends at an inserted even
site. Applying this function cannot increase the error.

## 3. Stopping the replacements

Use independent fair bits with sum $K_i$ in the first $i$
places, $K_0=0$. Write
$$
 V_i=L-i+\lambda K_i,\qquad S_{r,i}=i+rK_i,\qquad
 h_{r,i}=t_r-S_{r,i}.
$$
For a large integer $R\le L^{1/4}$ stop at the first $\rho$
with $V_\rho\le R$ or some $h_{r,\rho}\le R$. Call it a
width stop if $V_\rho\le R$, including a tie, and a time
stop otherwise. Each residual time is at least $R-1$ since
the previous times exceeded $R$ and each tick cost is at
most two. At the stop draw one integer $z$ at height
$V_\rho$ and return $(F_r^{h_{r,\rho}}z)_{r\in J}$.

For every $A>0$ this law differs from the law of $Y$ by
$O_A(R^{-A})$ in sum of absolute mass differences. Fix $B=A+2$
and take $R\ge R_0(B)\ge4$ so that at every active prefix
$m>R$ gives $3\le D^\delta$ in Section 2 and $2d\le m-2$.
This leaves at least $2d$ ticks even after an ordinary odd step.
For smaller positive $R$ the distance is at most two, which
can be absorbed in the constant.

Run the replacement through $i\wedge\rho$ bits, then run the
actual continuations from a fresh sample at the resulting
height. Stage zero gives the original law. Consecutive stages
differ, conditionally on an active prefix, by the bound of
Section 2. The stages stabilize by the smallest deadline.
For $i<\rho$ bound the local error using
$$
 \min(V_i,\min_r h_{r,i})^{-B}
              \le V_i^{-B}+\sum_{r\in J}h_{r,i}^{-B}.
$$
Each remaining time visits a half-open unit interval at most
once. The expected visits of the width to any such interval
are bounded absolutely. Indeed after its first visit, a return
$j$ steps later requires a sum of fresh increments at least
$-1$. Each increment $D'$ has values $-1$ and $\lambda-1$
with mean $-\gamma<0$. Choose a fixed small $a>0$ with
$\eta=\mathbb E\exp(aD')<1$. The return probability is at
most $e^a\eta^j$ by the exponential moment bound.
Thus summing the expected errors by unit intervals gives
$O_B(\sum_{l\ge R}l^{-B})$, as required for $B>A+1$.
This compares endpoint laws. No identity of fair prefixes
with the actual initial parities is assumed.

## 4. One fluctuation for all deadlines

For now keep $R$ fixed and send $N$ to infinity. Ignore
the deadlines in defining $\tau=\min\{i:V_i\le R\}$. Put
$B_i=2K_i-i$. Then
$$
 V_i=L-\gamma i+\frac{\lambda}{2}B_i,\qquad
 S_{r,i}=\frac{m_r}{\gamma}(L-V_i)
                  +\frac{\lambda+r}{2\gamma}B_i .             \tag{6}
$$
Since $R-1<V_\tau\le R$ and $\tau\ge L-R$, the strong
law for $B_i/i$ gives $\tau/(L/\gamma)\to1$ almost surely
on one infinite bit sequence. We have
$$
                   B_\tau/\sqrt{L/\gamma}\ \Longrightarrow Z.
$$
Indeed use the central limit theorem at $n=\lfloor L/\gamma\rfloor$.
For fixed $\delta>0$ and small $\epsilon>0$ the probability that
$|B_i-B_n|>\delta\sqrt L$ anywhere within $\epsilon L$ steps
of $n$ is at most $2\epsilon/\delta^2$. Apply the maximal
inequality to each of the forward and reversed walks from $n$.
For each, the final second moment is at most $\epsilon L$ and
dominates $\delta^2L$ times the crossing probability by
conditioning on the first crossing. The probability that
$\tau$ lies outside this range tends to zero. Let $\epsilon$
decrease to zero.

For every finite $s_r$, (6) gives
$$
 \frac{h_{r,\tau}}{b_r\sqrt L}
     =s_r-\frac{B_\tau}{\sqrt{L/\gamma}}+O_R(L^{-1/2}).
$$
At $+\infty$, $h_{r,\tau}/L$ tends in probability to
$10-m_r/\gamma>0$, since $3^5<2^8$ gives $\lambda<8/5$.
If every $h_{r,\tau}>R$ the stop is a width stop by monotonicity
of the times. Conversely a width stop implies all
$h_{r,\tau}\ge R-1$. Both bounding events have probability
tending to $\Phi(u)$ by continuity, including when two finite
thresholds coincide. The same limit holds if we require
all residual times on the width stop to exceed any fixed
constant. This last constant may depend on $R$.

## 5. Phase offsets in a fixed basin

Fix $c$ and roots $\xi^{\ell_c}=\zeta^{\ell_c+k_c}=1$.
On $c$ put $g(x)=\xi^{A_0(x)}\zeta^{A_1(x)}$ and elsewhere
put $g=0$. The index minus date can be read at any time
after entrance. Thus for $e=x\bmod 2$,
$$
 g(Tx)=\xi\zeta^{1+e}g(x),\qquad
 g(x)=(\xi\zeta)^{-d}\zeta^{-J_d(x)}g(T^d x).
$$
Let $G(v)$ denote the mean of $g$ at height $v$. Here there
is no deadline. Apply L13897 (1) directly on the integers from
one through $D=\lfloor 2^{v-1+\lambda}\rfloor$ with step one,
modulus three and $d=\lceil\log_2 D\rceil$. The displayed
identity makes $g$ a bounded function of the retained pair.
Thus removing the class on the odd image costs $O(v^{-1})$
uniformly in real $v$ tending to infinity, using exponent one.
With the rounding error of Section 2, splitting by parity gives
$$
       2\xi\zeta G(v)=G(v-1)+\zeta^{-1}G(v-1+\lambda)+o(1)
                                                               \tag{7}
$$
as real $v\to\infty$. For fixed $n$, iterate (7) to get
$$
 G(v)=(\xi\zeta)^{-n}\sum_{j\in\mathbb Z}
      w_j\zeta^{-j}G(v-n+j\lambda)+o_n(1),\qquad
 w_j=2^{-n}\binom nj
$$
with zero weights off $0\le j\le n$. All arguments still tend
to infinity for this fixed number of iterations. Reindexing
at $v+\lambda$ and using unimodality gives
$$
 \limsup_{v\to\infty}|G(v+\lambda)-\zeta G(v)|
       \le\sum_j|w_{j-1}-w_j|=2\max_j w_j .
$$
The binomial peak is $O(n^{-1/2})$ by Stirling's formula.
Let $n\to\infty$ and substitute the resulting shift law
in (7) at $v+1$. This gives both relations
$$
 G(v+\lambda)=\zeta G(v)+o(1),\qquad
 G(v+1)=(\xi\zeta)^{-1}G(v)+o(1).
$$

Let $M$ be a common multiple of the two periods. Every fixed
shift in $M\mathbb Z+M\lambda\mathbb Z$ preserves $G$ up to
$o(1)$ by iteration, using translation for negative shifts.
The group is dense since $\lambda$ is irrational by unique
factorization. For each fixed real $a$, comparison of the
two nested sampling intervals gives
$$
             |G(v+a)-G(v)|\le 2(1-2^{-|a|})+o(1).
$$
Indeed the difference is bounded by twice the omitted fraction
of the larger interval. Approximate any desired shift within
$\epsilon$ by a fixed group element. Take the limsup in $v$
and then $\epsilon\downarrow0$. Thus the shifts by $\lambda$
and by one both preserve $G$ up to $o(1)$. The displayed
relations force $G(v)\to0$ unless $\zeta=1$ and $\xi\zeta=1$.
In particular a nontrivial pair with $\xi\zeta=1$ is detected
by the $\lambda$ shift even when the periods share factors.

For the trivial pair $G(v)\to p_c$ by Section 1. Fourier
inversion on the product of the two finite cyclic groups now
gives mass $p_c/D_c+o(1)$ for membership in $c$ with any
prescribed offsets on $J$, summing out an unused coordinate.
For fixed $c$ the error tends to zero uniformly over the
finitely many choices and all $R-1<v\le R$ as $R\to\infty$.

## 6. Bounds for single atoms

In the stopped model use any large integer $R\le L^{1/4}$.
The implied constants below can depend on the fixed choices
of clocks and thresholds. They are uniform in the output.

**Time stops.** Choose a triggering $r$ and write $i=\rho$,
$k=K_i$, $v=V_i>R$, $h=h_{r,i}\in\{R-1,R\}$. For each choice
of $r,h,k$,
$$
        i=t_r-h-rk,\qquad v=L-t_r+h+(\lambda+r)k.
$$
A feasible $i$ lies between $(t_r-h)/2$ and $t_r-h$, hence
is of order $L$. The mass of the stopping prefixes for this
choice is at most $\Pr(K_i=k)=O(L^{-1/2})$ by the binomial
peak. Each map has at most one predecessor of each parity
per tick. The chance that the fresh sample gives a prescribed
output on clock $r$ is therefore at most
$2^h/\lfloor 2^v\rfloor\le2^{h+1-v}$. For fixed $r,h$ this
bound sums over feasible $k$ to at most
$2/(1-2^{-(\lambda+r)})$, since $h\le R<v$ and successive
widths are spaced by at least $\lambda+r$. Summing also over
$r,h$ proves a bound $O(L^{-1/2})$ for the time stop
contribution to any vector, including cycle vectors.

**Width stops.** Suppose $y_r$ is nonperiodic for $F_r$.
For each possible restart integer $z\le2^R$ there is at most
one $h\ge0$ with $F_r^h z=y_r$, since a second visit would
make $y_r$ periodic. This fixes $a=S_{r,\rho}=t_r-h$. Now
$$
              R-1<L-a+(\lambda+r)K_\rho\le R .
$$
Since $\lambda+r>1$ there is at most one possible count
$k=K_\rho$, hence one date $i=a-rk\ge L-R$. Again the mass
of all such prefixes is at most the unstopped binomial peak
$O(L^{-1/2})$. Given a prefix, the probability of drawing that
particular $z$ is $O(2^{-R})$. Summing over at most $2^R$
choices gives $O(L^{-1/2})$ for this vector on width stops.

For the claimed nonperiodic bound take $R=\lfloor L^{1/4}\rfloor$
and $A=2$ in Section 3. The error is then $O(L^{-1/2})$ as
well. Periodicity is tested separately for each map. An inserted
ordinary cycle site is nonperiodic for $T$ since it enters
the shortcut cycle in one step from outside.

## 7. Returning to the original sample

For (2) fix a cyclic basin $c$ and a vector of its cycle sites.
Send $N$ to infinity at fixed $R$ before letting $R$ grow.
On a width stop the restart integer is at
most $2^R$. Among these finitely many integers in $c$ there
is a finite bound on both entry times, taken as zero if
there are none. By Section 4 the probability of a width stop
with some remaining time below this bound tends to zero as
$N\to\infty$. For all other width stops, the requested
vector is exactly the condition that the restart integer
lies in $c$ with the requested indices minus the respective
remaining times as offsets. This translation depends only
on the stopping prefix.

Section 5 therefore bounds the error from replacing the
conditional probability at each such prefix by $p_c/D_c$
by a number $\epsilon_c(R)\to0$. The time stop contribution
vanishes by Section 6. Since the width stop probability tends
to $\Phi(u)$, Section 3 gives
$$
 \limsup_{N\to\infty}
 \left|\Pr(Y=y)-\Phi(u)p_c/D_c\right|
             \le \epsilon_c(R)+O(R^{-2}).
$$
Let $R\to\infty$ to obtain (2). This order of limits requires
no estimate of the entry bound in terms of $R$.

For (1) take both clocks with finite $s_0,s_1$. On the actual
sample, membership in $c$ with prescribed offsets $a_r$ and
$H_r\le t_r$ for both clocks is equivalent to the two cycle
observations with indices $a_r+t_r$ modulo $d_{c,r}$. These
observations vary in a fixed finite set, so (2) applies.
Divide by the probability of membership in $c$, tending to
$p_c>0$. For each offset pair the joint distribution function
of the two standardized times with that pair thus tends to
$\Phi(\min(s_0,s_1))/D_c$. This is the continuous distribution
function in the time coordinates of the claimed law, with
the indicated mass on that pair. Summing over the finite
phase set gives (1).

For (3) write $p_N(y)=\Pr(Y=y)$. The total contribution from
vectors with a nonperiodic coordinate is at most
$$
 \left(\sup_{y\text{ with a nonperiodic coordinate}}p_N(y)
 \right)^{\beta-1}\sum_y p_N(y)=O(L^{-(\beta-1)/2}).
$$
For each remaining vector with positive mass all its coordinates
belong to the same basin by Section 1. For a finite collection
of basins sum (2) raised to power $\beta$ over the $D_c$ vectors
per basin. For the omitted basins use $p_N(y)^\beta\le p_N(y)$.
Their total mass is at most the probability of starting in
their union, tending to its $\pi$ mass. By countable additivity
this can be made arbitrarily small. The same tail bounds the
omitted series since $p_c^\beta D_c^{1-\beta}\le p_c$. This
proves (3).

## 8. Testing two independent starts

Independence gives the sum of squared vector masses for
agreement on all selected clocks. For both centers (3) yields
$$
              \frac14\sum_c\frac{p_c^2}{\ell_c(\ell_c+k_c)}
              \le\frac1{24}\sum_c p_c^2\le\frac1{24}.
$$
Each positive cycle has an odd site and the shortcut has
no positive fixed point, so $\ell_c\ge2$ and $k_c\ge1$.
The identical argument with just one denominator gives
the ceilings $1/8$ and $1/12$. Equality in any requires
$\sum_c p_c^2=1$. Since $\sum_c p_c\le1$, a single basin
must then have mass one. The basin of one has positive
density and every nonempty invariant complement has positive
density by Section 1. Thus every start reaches one. Conversely
this gives $\ell_c=2$, $k_c=1$ on the sole basin, so all three
bounds are attained.

In the marginal formula
$K_r(s)=\Phi(s)^2\sum_c p_c^2/(\ell_c+rk_c)$ the late value
is four times the central one. Taking the difference gives
(4). Multiplying the ratios of successive shortcut states
around a lap gives
$$
           2^{\ell_c}=\prod_{x\text{ odd on the lap}}(3+1/x)
                     \le4^{k_c}.
$$
Equality requires every odd site to be one. Thus the summand
in (4) vanishes on the familiar cycle and is strictly positive
on every other cycle by positivity of its basin density.
