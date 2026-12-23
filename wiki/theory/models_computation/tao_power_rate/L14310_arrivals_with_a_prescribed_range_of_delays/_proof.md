---
name: theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays/_proof
desc: |
  A cycle permits one residue of delays. An escape permits
  one integer. For a single choice of window, extend the
  comparison for marks to time characters by retaining the
  phase at restarts and cancelling it in paired tests.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
created: 2026-12-23T00:49:55Z
updated: 2026-12-23T00:52:40Z
---

# theory/models_computation/tao_power_rate/L14310_arrivals_with_a_prescribed_range_of_delays/_proof

***

We prove [L14310](_index.md). We use the fixed-mark theorem
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
for component labels, and adapt its proof for time characters.
Both uses assume the finite-place rational Subspace Theorem at
$\infty,2,3$. The paper references below are to the files in
`paper/parts/p02_two_starts/`.

## 1. Feasible delays

In each component $C$ choose $y_C$ on the cycle if there is one,
otherwise any site in $C$. For $x\in C$ choose nonnegative $u,v$
with $T^u x=T^v y_C$. Define
$$
 h_C(x)=u-v\quad\text{in}\quad
 G_C=\begin{cases}
       \mathbb Z/\ell_C\mathbb Z & \text{if cyclic},\\
       \mathbb Z & \text{otherwise}.
     \end{cases}
$$
Advancing two witnesses to the same date on the path of $x$
gives equal sites on the path of $y_C$. Its dates agree in
$G_C$, so $h_C$ is well defined. We have $h_C(Tx)=h_C(x)-1$,
by first extending the witness if $u=0$.

With no deadline a delay $d$ is feasible precisely when the
two starts belong to one component $C$ and
$$
                      h_C(5n)-h_C(n)=d \quad\text{in }G_C.       \tag{2}
$$
Necessity follows at any common site. For sufficiency extend
the witnesses to the same date on the path from $y_C$. In a
cyclic component one may add whole laps to either arrival.
With a deadline, advance any witnessing pair equally until the
later arrival is at $H$. This gives exactly the comparison in
the statement.

By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
the $p_C$ form a probability law. The bounded invariant label
$1/\min C(x)$ distinguishes the components. L14138 at slopes
$1,5$ gives the product law of these labels in total variation,
since $5\notin2^{\mathbb Z}3^{\mathbb Z}$. We may therefore
truncate all component sums to finite lists, with arbitrarily
small error in upper limit.

Fix a finite list of cyclic components and take
$$
             1/\gamma<c<5-\limsup_{X\to\infty}|a_X|/N .
$$
By the finite-target assertion of
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]],
except on probability $o(1)$, each orbit belonging to one of
these components has visited its representative by $cN$.
For $5n$ count exceptions among all starts through $5X$ at a
slightly smaller constant above $1/\gamma$. The loss of a
factor at most $5+o(1)$ is harmless. For all $d$ in the allowed
range, $H-|d|\ge cN$ eventually. Both tested sites are on the
cycle, so (2) suffices for the finite comparison as well.

For the average over $0\le a<L$, a pair in an escaping component
admits at most one delay, affecting at most $r$ choices of $a$.
For cyclic pairs the fraction of windows containing the required
residue differs from $\min(1,r/\ell_C)$ by at most $r/L$.
Count full periods of starting positions and the final partial
period. Since $L=o(N)$, the preceding deadline argument applies
uniformly with any $1/\gamma<c<5$. Truncation and the product
law prove the averaged formula.

## 2. A vanishing mean for one character

For an individual window fix a component $C$. Use $m=\ell_C$
if cyclic and any fixed integer $m\ge2$ otherwise. Fix a
nontrivial $m$th root of unity $\zeta$ and set
$$
 f(x)=\begin{cases}
       \zeta^{h_C(x)} & x\in C,\\
       0 & \text{otherwise}.
      \end{cases}
$$
This defines $f$ also on nonpositive integers. For the same
parity formulas on all integers,
$$
                 f(x)=\zeta f(Tx),\qquad |f|\le1 .             \tag{3}
$$
We will prove $\mathbb E\,\overline{f(n)}f(5n)\to0$.

For $1\le x\le Y$, compare $x$ with $3x+e$ for $e=0,1,2$.
Take $s=\lfloor(\log_2 Y)/2\rfloor$. On each complete block of
$2^s$ integers the sites at time $s$ agree except on a fraction
$O(s^{-1/2})$ by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
By (3) both values acquire the factor $\zeta^s$. The incomplete
block has relative size $O(2^s/Y)$. Thus the mean absolute
difference tends to zero.

Write $D(Y)=Y^{-1}\sum_{1\le x\le Y}f(x)$. Splitting by residues
modulo three gives $D(3Y)=D(Y)+o(1)$. Splitting by parity and
using $f(2x+1)=\zeta f(3x+2)$ gives $D(2Y)=\zeta D(Y)+o(1)$.
Choose positive integers $p,q$ with $p\equiv1\bmod m$ and
$|p-\theta q|$ arbitrarily small, by irrational rotation.
At fixed $p,q$ compare the two iterated means. Boundedness
gives
$$
       |1-\zeta|\limsup_{Y\to\infty}|D(Y)|
                       \le 2(1-2^{-|p-\theta q|}).
$$
Hence $D(Y)\to0$. By subtracting two partial sums, each fixed
interval average of $F_b(u)=f(\lfloor2^bu\rfloor)$ on $[0,1)$
tends to zero as $b\to\infty$.

## 3. Averaging a phase over normal shifts

We need the following version of `tracks_normal_averages` in
`several_tracks.tex`. For any fixed normal density $\psi$ of
mean $\mu$ and variance $v>0$, and $w/N\to\delta$ for each
fixed $\delta>0$,
$$
 \lim_{\delta\downarrow0}\limsup_{N\to\infty}
 \left\|\int_{\mathbb R}\psi(z)
          F_{w+\theta\lfloor z\sqrt N\rfloor}\,dz\right\|_2=0.    \tag{4}
$$
The norm is on $[0,1)$ with Lebesgue measure. Rescaling adds
a constant to $w$, so the conclusion holds on every fixed
bounded interval of positive arguments. We describe all changes
to the row argument since (3) is outside the fixed-mark theorem.

**One step and two copies.** Write $L_f(\mathcal J)$ for the
mean over the integers of a nonnegative interval of length
$2^b$. Use `tracks_restart` in `pair_law.tex` with delay
$s=\lfloor b/4\rfloor$. It compares the actual sites after
$s+1$ steps on the original interval with those after $s$ on
a fresh child interval. Apply (3) with the two respective
lengths. For any $P>0$ this gives
$$
 L_f(\mathcal J)=\frac{\zeta}{2}
       \bigl(L_f(\mathcal J/2)+L_f(3\mathcal J/2)\bigr)
                  +O_P(b^{-P}).
$$
For $f(x)\overline{f(y)}$ or $|f(x)-f(y)|^2$ the factor is one.
The paired restart of `tracks_restart_labels` therefore holds
unchanged under its size restriction on the count gap $d$ and
intercept $I$, namely $d+\log_2(2+|I|)\le b^{0.65}$.
The same proof uses $s$ since the child sizes are $O(b^{0.65})$
and hence at most $s^{7/10}$ eventually. The residue comparison
uses equal delays. Complex tests follow by real and imaginary
parts. There are no positive exceptions to (3).

Equal-time meetings give agreement of the initial values even
for the signed translates in `tracks_interval_absorption`,
by (3) and the low-bit comparison `pair_low_digits` of
`pair_law.tex`. Thus both estimates of `tracks_row_shifts`
hold. With $\mathcal P_j$ denoting averaging on dyadic cells
of length $2^{-j}$, the estimates used below are
$$
 \begin{aligned}
 \|F_{b+\theta e}-F_b\|_1
       &\ll\min(1,(1+|e|)/\sqrt B)
         &&(\min(b,b+\theta e)\ge B\ge2,\ e\in\mathbb Z),\\
 \|F_{j+l}-\mathcal P_j F_{j+l}\|_2^2
       &\ll\sqrt{(1+l)/j}
         &&(j\ge4,\ l\ge1).
 \end{aligned}                                                  \tag{5}
$$
For the first, fixing the fractional part at the lesser height
leaves a shift of size below $3^{|e|}$ on the larger floor.
For the second, two independent samples in a common uniform
$j$-cell have floors differing by at most $2^l+1$. Each
ordered pair has probability at most $2^{1-j-2l}$. Sum the
equal-time bound for each difference using $\lfloor j/4\rfloor$
bits as in the row proof. The same bound holds for their mean
absolute difference.

**Variance of short prefixes.** Use complex variance
$\operatorname{Var}Y=\mathbb E|Y-\mathbb EY|^2$ and put
$V_b(j)=\operatorname{Var}(\mathcal P_jF_b)$. We check the
first case of `tracks_two_sample_coupling`. Its initial
$\operatorname{Var}(F_b)-V_b(j)$ is half the mean squared
difference for two conditionally independent samples in a
common $j$-cell. Before joining the two samples, expand
$$
 |u-v|^2=|u|^2+|v|^2-2\operatorname{Re}(u\overline v).
$$
The square terms acquire factor one at each restart. The product
of the two means acquires $\zeta^t\bar\zeta^t=1$ at the common
deterministic joining time $t$. Equivalently advance one step
on each copy together and stop on the first failure of the
length bounds. The generated fair counts and the errors are
unchanged. Replacing the second real point by the first uses
the common-cell estimate in (5) averaged over cells.

Subsequent paired restarts preserve the squared difference,
including at the first small count gap. The small-gap estimate
and the fresh intercept on survival use interval absorption.
The walk comparison is independent of $f$, and replacing the
terminal counts uses the first estimate of (5). Consequently
the coupling formula there holds with absolute squares.
Explicitly for $b^{0.99}\le j\le b/2$, take even $n'$ with
$R=b-\gamma n'\sim b^{0.98}$ and $t$ the nearest even integer
to $(b-j-b^{0.65})/\gamma$. For independent fair counts
$\beta_1,\beta_2$ and $Z_i=\beta_i(n')-n'/2$, the difference
$\operatorname{Var}(F_b)-V_b(j)$ equals
$$
 \frac12\mathbb E\left[
 \|F_{R+\theta Z_1}-F_{R+\theta Z_2}\|_2^2
 \mathbf{1}_{\{\beta_1(v)\ne\beta_2(v)\ \forall v=t,\ldots,n'\}}
                  \right]+O(b^{-0.005}).
$$
For $j\le b/4$ use the same $n'$ at $j,2j$. Since $t\asymp b$
and $n'-t=O(j)$ at both ranks, `tracks_short_hit` bounds the
cost of deleting either indicator by $O(\sqrt{j/b})$. Subtract
to obtain
$$
                V_b(2j)-V_b(j)\ll\sqrt{j/b}+j^{-0.005}.          \tag{6}
$$

For $j<b^{0.99}$ sufficiently large, restart each $2j$-cell
until the height first falls at time $D$ to
$W\le q=j^{1/0.99}$. The fair height increments are $-1,\theta-1$,
so $q-1<W\le q$. The expected visit estimate in
`tracks_short_prefixes` bounds the total error by
$O(\sum_{a\ge0}(q-2j+a)^{-3})=O(j^{-2})$. The common law of
$(D,W)$ for all cells gives
$$
          \mathcal P_{2j}F_b=\mathbb E[\zeta^D\mathcal P_{2j}F_W]
                                  +O(j^{-2}).
$$
One can cap the time first and then use bounded convergence.
Apply $\mathrm{id}-\mathcal P_j$ inside the expectation.
Only now use Jensen's inequality and $|\zeta^D|=1$ to bound
the squared norm by $\mathbb E[V_W(2j)-V_W(j)]+O(j^{-2})$.
The preceding case applies since $W^{0.99}\le j\le W/4$.
As $\sqrt{j/W}\ll j^{-1/198}$, (6) follows in this range too.
Summing over doublings from a large fixed rank, whose variance
vanishes by Section 2, gives
$\limsup_{b\to\infty}V_b(\lfloor ub\rfloor)\ll\sqrt u$ for
$0<u<1/4$. The sum of the negative powers of the ranks tends
to zero as the initial rank grows.

**Normal averages.** Take even $l=4vN+O(1)$, $h=\lfloor\mu\sqrt N\rfloor$,
$w'=w+\theta h+\gamma l$ and $j=\lfloor w+\theta h-N^{0.65}\rfloor$.
In `tracks_normal_averages` the $l$ restarts are deterministic
in number. Consequently
$$
 \mathcal P_jF_{w'}=\zeta^l\,
      \mathbb E\mathcal P_j F_{w+\theta(h+\beta_1(l)-l/2)}+o(1)
$$
in $L^2$ at fixed $\delta$. As in that proof, the terminal
height exceeds $j$ by between $N^{0.65}/2$ and $2N^{0.65}$
outside a negligible binomial tail. Use (5) to drop the
projection on the right. The integer displacement differs in
total variation by $o(1)$ from $\lfloor z\sqrt N\rfloor$
under $\psi$, by the central binomial estimate with both tails
truncated. Thus the integral in (4) differs in $L^2$ from
$\zeta^{-l}\mathcal P_j F_{w'}$ by $o(1)$. Now
$j/w'\to\delta/(\delta+4\gamma v)$. Use (6) as summed above
and the vanishing mean from Section 2 to prove (4).

## 4. The two original arguments

Apply the comparison of `lem_sample_to_brownian` in
`polynomial_samples.tex` at $Q(n)=n,5n$ on $[\eta X,X)$ for
fixed $0<\eta<1$. Use no auxiliary observations. The two
groups are singletons, with no factors of two or three to
remove. At date $t$ use $\zeta^t f(y)$ at the integer anchor
$y=\lfloor 3^{t/2+j}2^{-t}Q(n)\rfloor$, conjugating the
entire expression on the first orbit. In the proofs of
`lem_first_interval` and `lem_one_interval_delay` a successful
comparison with $y'$ placed at $t+l$ gives
$$
             T^{l+s}y=T^s y',\qquad
             \zeta^t f(y)=\zeta^{t+l}f(y').
$$
The second equality follows from (3). The delay $s$ cancels,
and the odd-count adjustment changes no date. These equalities
compose even when the comparison intervals overlap.

Thus the same failure bounds apply, summed over deterministic
preceding grid values as in step 4 of the sampling proof.
For each fixed history the terminal tests are bounded bin
weights except on the bins where a floor can change, of total
mass $o(1)$ by step 3. Apply `prop_transfer_composed_maps`
to the finite histories before taking their Brownian limits.
No weak convergence of a varying test is needed. The terminal
date $\tau$ is common, so the two outside phases cancel.
The grid removal of step 7 uses (5) for integer shifts,
with both terminal heights at least $\delta N/2$ on compact
ranges of the scaled counts. This verifies the comparison
for our product.

In detail, take $\gamma\tau=(1-\delta)N+O(1)$ with $\tau$ even,
$w=N-\gamma\tau$, and $U$ uniform on $[\eta,1)$. With
independent $Z_0,Z_1$ of law $\mathcal N(0,(1-\delta)/(4\gamma))$,
also independent of $U$, the comparison replaces the mean by
$$
 \mathbb E\left[
  \overline{F_{w+\theta\lfloor Z_0\sqrt N\rfloor}(U)}
            F_{w+\theta\lfloor Z_1\sqrt N\rfloor}(5U)\right]
$$
with error tending to zero in upper limit as $X\to\infty$
then $\delta\downarrow0$. Replacing the two variances by
$1/(4\gamma)$ costs $o(1)$ in total variation as $\delta$ decreases.
Average first over the independent shifts conditional on $U$.
By (4) both averages tend to zero in $L^2$ of $U$. The changes
of argument have bounded densities on fixed intervals.
Cauchy-Schwarz and then $\eta\downarrow0$ give
$\mathbb E\,\overline{f(n)}f(5n)\to0$ on the full sample.

## 5. Counting residues

For the trivial character the expectation is the probability
that both starts lie in $C$, tending to $p_C^2$. The nontrivial
correlations just proved are the other Fourier coefficients of
the unnormalized residue law in (2). Fourier inversion gives
limiting mass $p_C^2/m$ per residue, uniformly over the finitely
many residues at this fixed $m$.

For cyclic $C$, $r$ consecutive choices cover $\min(r,\ell_C)$
residues. For an escaping component the upper limiting mass
is at most $rp_C^2/m$ for every fixed $m\ge r+1$. Let $m$
increase after the sampling limit. Both arguments allow an
arbitrary moving integer $a_X$ without a deadline. Impose the
deadline under the strict margin by Section 1 on each finite
list of cycles. It can only decrease the escaping contribution.
Exhausting the component list proves (1).

Each term $\min(1,r/\ell_C)$ has increments $1/\ell_C$ through
$r=\ell_C$ and zero thereafter. This proves the second difference
identity by summability. There is no positive fixed point, so
$A_1\le\sum_Cp_C^2/2\le1/2$. Equality forces one component of
mass one. By [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
every component has positive density. Thus only the component
of $1,2$ exists, and every start reaches one. Conversely full
convergence gives this single component of period two, attaining
equality.
