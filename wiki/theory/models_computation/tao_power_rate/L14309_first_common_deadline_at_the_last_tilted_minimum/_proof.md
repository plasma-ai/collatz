---
name: theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum/_proof
desc: |
  Carry absolute dates to a fixed residual height fraction,
  then average the labels over independent normal shifts.
  The latest orbit fixes the site that the others must visit.
  A second tilt bounds each atom before the minimum.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
created: 2026-12-23T00:47:04Z
updated: 2026-12-23T00:52:40Z
---

# theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum/_proof

***

Use the notation of [L14309](_index.md). By
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
the law of $\Lambda(n)$ tends in total variation to a probability
$\pi$ supported on odd $z$ prime to three with $H(z)=0$.
On these heads $\pi(z)\asymp 1/z$. In particular
$\sum_{z:\pi(z)>0}1/z<\infty$. Component membership is invariant,
so $p_C=\pi(C)$. Taking the singleton target $\{y\}$ gives $d(y)$.

## 1. Keeping the first dates

Fix a finite set $F$ and let $h_F,L_F$ be the first date and
site in $F$, using infinity and a miss symbol on failure.
Write $\nu_F$ for the limiting site law from L14130. Put
$a_i=5^i$. For $A_i\subseteq F$ let $f_i$ indicate $L_F\in A_i$,
setting it to zero on nonpositive integers. We first show for
bounded Lipschitz tests $\psi_i$ of absolute value at most one
that
$$
 \mathbb E\prod_i f_i(x_i)\psi_i\left(
             \frac{h_F(x_i)-N/\gamma}{b_N}\right)
 \longrightarrow
 \prod_i\left(\nu_F(A_i)\int_{\mathbb R}\psi_i\,d\Phi\right).        \tag{4}
$$
A factor on a miss is zero. We give the changes to the
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof|proof of L14138]].
We use the count comparison, sparse transfer and Brownian limits
there, in `polynomial_samples.tex`, `erased_digits.tex` and
`several_tracks.tex` under `paper/parts/p02_two_starts/`.
Assume the finite-place rational Subspace Theorem for the
sparse transfer. The time tests in (4) vary with $X$.

**Absolute dates.** First take $n$ in $[\eta X,X)$ at fixed
$0<\eta<1$. There is one stage for $Q_i(n)=a_i n$ and no
powers of two or three to remove. Every group is a singleton,
since $a_i/a_j$ is outside $2^{\mathbb Z}3^{\mathbb Z}$ for
$i\ne j$. At even date $v$ use the integer
$$
             P_i(v,j)=\lfloor 3^{v/2+j}2^{-v}a_i n\rfloor
$$
as the anchor. At a site $y$ placed at date $v$ use the
factor in (4) with site $y$ and date
$v+h_F(y)$. For consecutive anchors $y,y'$ at $v,v+l$,
the successful comparison gives
$$
                        T^{l+q}y=T^q y'.                         \tag{5}
$$
The two segments avoid $F$ before reaching this site. Thus the
two placed factors agree, even on misses. The comparison delay
$q$ can overlap later segments since equality of the records is
transitive. The adjusted count in
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
cancels the dependence on the unread quotient at equal further
times. It adds nothing to either date.

Here are the relevant bounds from the proofs of
`lem_first_interval` and `lem_one_interval_delay`. At entrance
take $\gamma l=\xi N+O(1)$ and $q$ near $N/8$, with $l+q\le N/2$.
The low $l+q$ bits of $a_i n$ are asymptotically fair by
counting residues since $a_i$ is odd. The failure probability
for (5) with $y'=P_i(l,0)$ is
$O((1+\sqrt l)/\sqrt q)+o(1)$. The log heights are at least
$N-O_\eta(1)$ and $(1-\xi)N-O_\eta(1)$.

Later take a deterministic incoming exponent $j=O(\sqrt N)$.
On the covered count range, rounding the output with error at
most $s$ costs $O((1+s)/\sqrt q)+o(1)$ in probability of
failure of (5). Holding the exponent fixed across an omitted
interval costs the same bound with $s=\sqrt l$. The comparison
of the composed and single counts before rounding costs $o(1)$
at each fixed subdivision. With height margin $\omega$ and
$l+q\le c_0N$ in the single-polynomial allowance, $c_0\le\omega/4$,
the two log heights are bounded below by $\omega N-O(\sqrt N)$
and $(\omega-\gamma c_0)N-O(\sqrt N)$. These and the entrance
bounds exceed the lengths of the respective segments by diverging
margins. Since $Tx\ge x/2$, this proves avoidance. Sum failure
probabilities over the finitely many deterministic preceding
grid values before selecting a history.

**Transfer.** Put $m_N=\sqrt N/(2\sqrt\gamma)$ and end at even
$\tau$ with $\gamma\tau=(1-\delta)N+O(1)$. Use the grids of
`lem_sample_to_brownian`, steps 1 to 6. At tolerance $\alpha$
first choose the entrance with $\sqrt\xi<\alpha$ and small error.
At sufficiently small fixed $\delta$ choose terminating intervals
and delays within the margin $\delta$, and successive scaled
meshes of sum below $\alpha\sqrt\delta$. At each rounding
$s$ is bounded by the mesh times $m_N$ plus one. The previous
grid size is already fixed, so choose the mesh for the required
error in (5), then truncate its range for the binomial and
normal tails. Choose the last omitted length $\epsilon N+O(1)$
small enough for the hold errors and $\gamma\epsilon<\alpha^2\delta$.

At a retained history let $w_i$ be the terminal positions,
$j_i=\lfloor m_Nw_i\rfloor$ and
$v_i=N-\gamma\tau+\theta j_i+\log_2 a_i$. With spatial bins of
mesh $X^{-\delta-\gamma\epsilon/4}$, the floor of $2^{v_i}u$
is constant on each bin except for bins of total mass $o(1)$.
Indeed the number of boundaries is $O(X^{\delta+o(1)})$.
Thus the entire product of placed factors is an admissible
bounded bin weight. By `prop_transfer_composed_maps` take a
common refinement for all history tests with summed error
below $\alpha$ in upper limit. The weights may vary with $X$.
Weak convergence is used only for the finitely many history
probabilities. We now have the rounded Brownian histories with
one independent $U$ uniform in $[\eta,1)$ for all terminal
sites $y_i=\lfloor 2^{v_i}U\rfloor$.

**Remaining time.** At fixed grids $v_i=\delta N+O(\sqrt N)$,
$b_{v_i}/b_N\to\sqrt\delta$ and
$$
             \frac{\tau+v_i/\gamma-N/\gamma}{b_N}=w_i+o(1).
$$
Each integer under the law of $y_i$ has mass at most
$2^{-v_i}/(1-\eta)$. Using the finite-set clause of
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
at cutoff $2^{v_i}$, the upper limiting probability on this
marginal of a finite hit with
$|h_F(y_i)-v_i/\gamma|>\delta^{1/4}b_N$ is at most
$$
       \frac{2}{1-\eta}\bigl(1-\Phi(\delta^{-1/4}/2)\bigr).
$$
Apply this before imposing any other hit. Average with the
history probabilities, of sum at most one. Replacing the time
test by $\psi_i(w_i)$ costs a vanishing error in the successive
limits $X\to\infty$, $\delta\downarrow0$.

**Removing grids.** Couple each singleton with the same normal
increments without the roundings. Extending grids beyond their
cutoffs costs only the charged exits. The change of terminal
position is at most $\alpha\sqrt\delta$, and the change in
exponent at most $1+m_N\alpha\sqrt\delta$. On compact position
ranges the integrated label error for a shift $e$ is
$O_{\eta,k,F}((1+|e|)/\sqrt{\delta N})$ by
`polynomial_samples_modulus`. The Lipschitz errors are
$O_\psi(\alpha\sqrt\delta)$. Use normal tails to enlarge the
compact ranges. The remaining positions are independent normals
of variance $1-\delta-\xi-\gamma\epsilon$. Replacing this by
$1-\delta$ costs $O_k(\xi+\gamma\epsilon)$ in total variation
for the full bounded test. All tolerance errors can now be
made arbitrarily small.

**Averaging on the common real argument.** Conditional on $U$,
the normal integrals factor. Put $w=N-\gamma\tau$ and write
$\varphi_v$ for the centered normal density of variance $v$.
Each integral is
$$
 \int_{\mathbb R}g_{i,\delta}(z)
    f_i\left(\left\lfloor 2^w3^{\lfloor z\sqrt N\rfloor}
                              a_i U\right\rfloor\right)\,dz,
 \qquad
 g_{i,\delta}(z)=\psi_i(2\sqrt\gamma z)
                    \varphi_{(1-\delta)/(4\gamma)}(z).
$$
Replace $g_{i,\delta}$ by $g_{i,0}$ at vanishing $L^1$ cost
as $\delta\downarrow0$. The proposition `tracks_normal_averages`
applies to fixed Gaussian densities at $w/N\to\delta$,
then $\delta\downarrow0$. It extends to each fixed integrable
signed density by $L^1$ approximation. Convolve with a narrow
Gaussian, truncate the mixing variable and approximate by a
finite sum of translates. The integral operator has norm at
most one from $L^1$ to $L^2$ of $U$ by boundedness. Since
$a_i U$ has bounded density on a fixed interval, the integral
thus tends in $L^2$ to $\nu_F(A_i)\int\psi_i\,d\Phi$ in the
indicated limits. Telescope the product and apply Cauchy-Schwarz
to integrate over the common $U$. Let $\eta\downarrow0$ last.
This proves (4).

## 2. The centered records

Fix $r\ge0$. For $B\ge1$ take
$$
          F=\{x:T^jx\le B\text{ for some }0\le j\le r\}
$$
and adjoin all requested finite targets. This set is finite
since each site has at most two parents. When $\Lambda(x)\le B$
and $H(x)\ge r$, its first entrance $u=L_F(x)$ is at date
$h_F(x)\le H(x)-r$. Restricting the first minimum to this tail
gives
$$
       H(x)=h_F(x)+H(u),\qquad Y_{-r}(x)=T^{H(u)-r}u .
$$
All the requested labels, including components on misses, are
read by continuing from $u$. The shift $H(u)$ is bounded at
fixed $B,r,F$. Define arbitrary outputs in the exceptional cases
when these formulas cannot be used.

On the $i$th trajectory an exceptional count is bounded by
the count for all inputs through $a_i X$. Thus L14130 and
L14131 make its probability negligible as $X\to\infty$ then
$B\to\infty$. For the records alone, the finite approximations
by functions of the first sites give a limiting one-start law
in total variation, by the Cauchy criterion. Equation (4)
on the finitely many hit labels makes the limiting records
independent copies and separates their law from the independent
standard normals. For each fixed truncation the missing hits
cost at most the exceptional probability. This proves the
joint convergence by finite approximation. In particular
$\rho_{-r}$ exists, and $\rho_t$ for $t\ge0$ is the image of
$\pi$ by $T^t$.

## 3. Bounding an atom before the minimum

Take $r\ge1$, $H(y)=r$, $z=T^ry$. For $3\nmid y$ apply
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
at modulus one, for example with starting fraction $1/2$ and
normalized time interval $(-1,1)$. At least $bX/y$ starts for
large $X/y$ reach $y$ with every earlier tilted value strictly
above its value at arrival. Continuing for $r$ steps gives the
earliest global minimum, so these starts have $Y_{-r}=y$.

For the upper bound count all starts $x\le X$ with $Y_{-r}=y$.
Write $i=H(x)-r$, $x_j=T^jx$. Then
$$
                x_j>z2^{(r+i-j)/16}\quad(0\le j\le i).
$$
If the prefix before $i$ has no odd departure put $u=y,d=0$.
Here $x=2^i y$, giving $O(X/u)$ possibilities. Otherwise choose
the first minimizer $u=x_{i-d}$ of $2^{j/128}x_j$ among the
odd departures before $i$. Every earlier site has strictly
larger value at this tilt. Indeed an even site strictly lowers
the tilted value on the way to the next odd site.

At fixed odd $u$ the number of these starts is $O(X/u)$ by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
with no prescribed digits. For odd starts this follows uniformly
for large $X/u$. At bounded $X/u\ge1$ the strict inequality
bounds the length by $128\log_2(X/u)$, so the inverse tree
suffices. Removing the initial halvings replaces $X$ by $X/2^j$
and summing the resulting bounds is geometric.

In both cases $u>z2^{(r+d)/16}$ and $T^du=y$. Fix $d$, the
odd count $a$ on these steps and a shell $U\le u<2U$ with
$U=z2^{(r+d)/16+L}$ for an integer $L\ge0$. At each odd
departure $T^j u$ through these steps the smaller tilt gives
$T^ju\ge u2^{-j/128}$. Hence
$$
 0\le\ln\frac{2^d y}{3^a u}
   =\sum_{\substack{0\le j<d\\T^j u\ {\rm odd}}}
                  \ln\left(1+\frac1{3T^ju}\right)
   \ll 2^{d/128}/U .
$$
For fixed $y,d,a,L$ the possible integers $u$ lie in an
interval of this logarithmic length. Their reciprocal sum is
bounded by that length plus $1/U$. After dividing the counts
by $\lfloor X\rfloor$, sum over $L\ge0$ and $0\le a\le d$.
The result is at most a constant times
$$
        \frac{2^{-r/16}}{z}\sum_{d\ge0}(d+1)2^{d/128-d/16}.
$$
This proves (3), including the finite upper bound.

## 4. The latest minimum and the two tails

Fix $i,t$. Except when $H_i+t<0$, a common visit by $H_i+t$
on orbit $i$ with unrestricted dates on all other orbits
is equivalent to all the other orbits visiting $Y_t(x_i)$.
Indeed one can follow the common future up to that site.
Truncate $Y_t$ to finitely many possible sites and include
the corresponding singleton targets in the other records.
Section 2 gives the first sum in (1) with $C(x_i)=C$,
independently of the limiting normal vector. On success all
components agree.

For fixed $y$, the offset of its first visit from $H(x)$ is
tight on hits. An earlier visit precedes $H(x)$ by at most
$16\log_2 y$ by the strict minimum test. A later first visit
takes the first visit time from $\Lambda(x)$, bounded on hits
after restricting to finitely many heads. These bounds concern
the mass of finite hits with large offsets and need no division
by their probability.

Let $I$ be the first index attaining $\max_i H_i$. The gap
between the two largest clocks tends to infinity in probability
by the independent continuous normal limits and $b_N\to\infty$.
On $I=i$ the other visits on the finite truncation thus occur
by $H_i+t$ up to vanishing error. The event that a given index
wins has a boundary of Gaussian measure zero. Summing over the
winning indices gives (1) jointly with the normals, since the
same sum over $y$ occurs for every index. This does not assert
joint independence of the normals from the offset together with
the entire array of records.

For $t\ge0$ the sum equals
$\sum_{z\in C}\pi(z)d(T^tz)^{k-1}$. The visitor sets of $T^tz$
increase with $t$. Their densities tend to $p_C$ because each
finite list of heads in $C$ eventually leads to $T^tz$, and
starts with those heads have their combined limiting mass.
Also $M<\infty$ exactly when all components agree, since
pairwise intersections of finitely many orbits yield a common
tail. Thus the component limit in Section 2 gives the atom at
infinity, independently of the normal limit.

For $t=-r<0$, a site $y$ of positive $\rho_{-r}$ mass has
$H(y)=r$ and $\pi(\Lambda(y))>0$. A visit to $y$ at or before
the visiting orbit's minimum forces its own $Y_{-r}=y$. A later
visit comes from a head whose forward orbit contains $y$. Hence
$$
        d(y)\le\rho_{-r}(y)+
                 \sum_{w:\ y\in{\rm orb}(w)}\pi(w).
$$
Use $d(y)^{k-1}\le d(y)$ and sum against $\rho_{-r}(y)$.
The square sum is at most $B2^{-r/16}$ by (3). On a fixed
forward orbit there are at most two distinct sites $y$ for
each $z$ with $H(y)=r,\ \Lambda(y)=z$. Indeed the first visit
from $y$ to $z$ must be exactly $r$ steps later, since any
earlier visit would give a smaller tilted value. This fixes at
most one position in the nonrepeating part before the first
visit to $z$, and at most one on the cycle by invertibility
there. By (3) the second term therefore costs at most
$2B2^{-r/16}\sum_{z:\pi(z)>0}1/z$. This proves the asserted
tail estimate. The finite integer atoms, obtained by successive
differences, and the atoms at infinity now exhaust mass one.
Finite truncation gives the stated total variation convergence.

## 5. Separate deadlines

Restrict to a finite list of heads of arbitrarily large mass.
For each tuple in one component choose a common descendant.
The finitely many choices give a uniform bound $K$ on the time
from any of these heads to its chosen site. Hence equal
components and all $H_i\le u_N(s_i)-K$ suffice on this list.
Conversely a common visit at some $j_i<H_i-r$ requires every
other path to visit $Y_{-r}(x_i)$. Before restricting the
winning index, Section 4 bounds the upper limiting probability
of any such event by $O(k2^{-r/16})$. Off these events all
$H_i\le u_N(s_i)+r$ are necessary.

At fixed $K,r$ both shifts divided by $b_N$ vanish. Apply
Section 2 to the equal-component event and the clock thresholds.
Uniformity follows by truncating to finitely many components
and using a finite mesh of normal quantiles, including the two
tails, to bracket the rectangles. Remove the head truncation
and let $r$ grow after the sampling limit. This proves (2).
