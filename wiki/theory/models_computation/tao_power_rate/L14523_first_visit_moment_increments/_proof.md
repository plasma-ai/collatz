---
name: theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_proof
desc: |
  Subtract one lap and group the changing signed sources by
  their meeting dates. The increments telescope on each escaping
  component. A moving input cutoff contributes a second term
  from sites near a single logarithmic height.
tags: []
sources: []
created: 2026-12-24T03:49:15Z
updated: 2026-12-24T04:21:52Z
---

# theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|L14523]].
We use the signed expansion in the proof of L14365 with the
estimates of L13783 and L13784. L13782 supplies positivity.
All reciprocal weights below include the factor $1/c$.

## 1. Signed sources and the first-visit subtraction

Write $g(x)=v_2(3x+1)$, $G_j(x)=\sum_{a<j}g(S^a x)$ starting
at $a=0$, and $\theta=\log_2 3$. On pairs of an odd site and a
nonnegative total let $\mathcal P$ move $(x,v)$ to $(Sx,v+g(x))$.
Let $Q$ do the same after multiplying by $3x/(3x+1)$.
Let $C$ add an independent gap of mass $2^{-a}$ at $a\ge1$ to
the total only. Denote a sum of $k$ such gaps by $H_k$, with
$H_0=0$. Put
$$
 U_0(y,v)=\frac{[v=0]}{cy},\qquad U_i=Q^iU_0,\qquad B_0=U_0,
$$
$$
 B_i(y,v)=[y>3^{i-1}]\,\bigl(U_i-CU_{i-1}\bigr)(y,v)\quad(i\ge1),
 \qquad \sigma_i=\mathcal P B_i-B_{i+1}-[i=0]CU_0 .
$$
Use (7) in the
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_proof|proof of L14365]]
with this common normalization and nonnegative indices,
$$
 \mathcal P^nU_0=\sum_{i=0}^n C^{n-i}B_i
             +\sum_{i+j+k=n-1} C^k \mathcal P^j\sigma_i .        \tag{5}
$$
Indeed $C$ commutes with $\mathcal P$. Substituting $\sigma_i$ cancels
all intermediate terms. Write $s=(i,z,v)$ for a source and
$a_s=\sigma_i(z,v)$. The array on the left counts all visits.

Here are the bounds from §§1 to 3 of the
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|proof of L13783]]
and (4) in the
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|proof of L13784]].
For $b\ge0$ integral let $I_b=[2^b,2^{b+1})$ and put
$M_{iv}=\sup_b\sum_{y\in I_b}|B_i(y,v)|$. Then
$$
 \sum_v M_{iv}\ll(1+i)^{-3},\qquad
 \sum_s (1+i+v+\log_2 z)^5|a_s|<\infty .                         \tag{6}
$$
For the order of the supremum in (6), before truncation the
numerator $cy(U_i-CU_{i-1})(y,v)$ is periodic modulo $3^i$.
Its absolute mean summed over $v$ is $O((1+i)^{-3})$ by
L13783 proof (1). Each active shell has $2^{b+1}>3^{i-1}$.
Covering it by periods on odd integers costs an absolute factor
after division by $cy$. The term $i=0$ is immediate.

For each invariant set of odd sites $E$, L13783 §3 gives
$\sum_{s:z\in E}a_s=d_E$, its relative natural density among
odds. Removing initial powers of two gives the same density
among all positive integers by summing with weights $2^{-r-1}$
over initial valuations $r$. Absolute summability in (6) allows
summing over arbitrary unions of components. In particular all
component densities sum to one. Each component contains an
odd successor prime to three. Use
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at this successor with zero prescribed digits to get $d_E>0$.

Set $\beta_i(y)=\sum_v B_i(y,v)$ and
$K_n(y)=\sum_{0\le i\le n}\beta_i(y)$, zero at negative depths.
For a periodic site $y$
write $r_y$ for its least period under $S$. Omit every term
involving $r_y$ at nonperiodic sites. Let $A_n^\infty$ denote
the first-visit row without the start cutoff. Then
$$
 \begin{aligned}
 A_n^\infty(y)&=W_n(y)+D_n(y),\\
 W_n(y)&=K_n(y)-K_{n-r_y}(y),\\
 D_n(y)&=\sum_s a_s[i+\tau_y(z)<n].
 \end{aligned}                                                    \tag{7}
$$
Indeed after summing totals in (5), each source contributes
once for every visit from $z$ at dates $0\le j<n-i$. At periodic
$y$ subtract the all-visit row at $n-r_y$. This removes precisely
the starts with a previous visit. In the source sum the last
$r_y$ dates of a prefix containing $y$ contain it exactly once,
taking the whole prefix if shorter. Elsewhere all visits are first.
This is the first-visit identity of the inverse mass chapter.
All sums at a fixed site converge absolutely by (6).

## 2. Bounds on sites and paths

Put $J(y)=\sum_{i,v}|B_i(y,v)|$ and $B=\sum_s|a_s|$. We have
$$
 \sum_{y\in I_b}J(y)\ll1,\qquad
 J(y)\ll y^{-1+\log_3 2},\qquad
 \|D_n\|_1\le nB,\quad \|D_n\|_\infty\le B .                     \tag{8}
$$
The first bound uses (6). For the second,
$\sum_v U_i(y,v)\le 2^i/(cy)$ by induction. Indeed the inverse
gap $a$ requires $2^a y\equiv1\bmod3$, allowing at most one
parity, and $3\sum_a 2^{-a}$ over that parity is at most two.
Use the same estimate on $CU_{i-1}$ and sum through
$i=\lceil\log_3 y\rceil$. The last two bounds follow from (7).
In particular $A_n^\infty$ is uniformly bounded since
$|W_n|\le J$.

For the full set of periodic odd sites, or the distinct sites
of any one odd path before its first repeat, we have uniformly
$$
                       \sum_{y\text{ in the set}}J(y)\ll1 .       \tag{9}
$$
To check this, the number of these sites in $I_b$ is
$O(2^{(1-\eta)b})$ for some absolute $\eta>0$. Use the shortcut
$T$ which halves evens and sends odd $x$ to $(3x+1)/2$.
For periodic sites $T^b$ is injective on the union of shortcut
cycles. For a finite distinct odd path include the intervening
even sites. A repeated even site would repeat the next odd site,
so $T^b$ is injective after dropping the final $b$ shortcut
positions. Drop also positions on the ordinary cycle. Among
$I_b$ at most $O(2^b e^{-\alpha b})$ starts have more than
$11b/20$ odd departures through $b$ steps for some $\alpha>0$.
This is the binomial tail since the parities are a bijection on
residues modulo $2^b$. Each extra parity bit chooses one lift
because changing a start by $2^j$ changes the image after $j$
steps by an odd integer of the form $3^r$.
For the other sites the distinct images are bounded by
$2^{b+1}((10/3)^{11/20}/2)^b$ since each odd departure above
one multiplies by at most $5/3$. The base is less than one.
If a finite segment includes one, it is its last odd site.
This proves the count, also on infinite paths by exhaustion.
For $i\le\eta b/2$ sum the bound $O(2^i/y)$ on $\sum_v|B_i|$
over the counted sites. For larger $i$ sum (6). The cost per
shell is $O(2^{-\eta b/2}+(1+b)^{-2})$, proving (9).

In particular the correction
$$
        X_j(x)=2^{G_j(x)}3^{-j}S^j x
              =x\prod_{a<j}(1+1/(3S^a x))
$$
lies in $[x,C_0x]$ up to a first visit, with $C_0$ absolute.
Indeed the departures are distinct and $J(y)\ge1/(cy)$.
Even allowing repeats we have
$$
                 G_j(x)+\log_2 S^j x\le 2j+\log_2 x               \tag{10}
$$
by $3u+1\le4u$.

## 3. Changing sites and common cutoffs

Write $\Delta D_n=D_{n+1}-D_n$, and likewise for other rows.
A source $s$ contributes $a_s$ to $\Delta D_n$ at just one
site $S^{n-i}z$ if $n\ge i$ and that visit is first, and
contributes zero otherwise. Thus $\|\Delta D_n\|_1\le B$.
Every eventually periodic source ceases to contribute.

We give the argument with either the output range $y\le4^n$
or all sites, and with any uniformly bounded row $Z_n$ with
$|Z_n(y)|\le J(y)$. Extend $f$ to the real line with the same
Lipschitz bound. Uniformly at bounded Lipschitz constant,
$$
 \sum_y \big(f(Z_n(y)+D_{n+1}(y))-f(Z_n(y)+D_n(y))\big)
                  =\sum_E f(d_E)+o(1),                           \tag{11}
$$
where the sum on the right runs over escaping components only.
Here $f(0)=0$. Only a fixed bounded interval of arguments is needed.

In each such component choose $z_E$. For $S^r z=S^t z_E$
give $s=(i,z,v)$ the integer $\ell=i+r-t$, independent of the
meeting because the path has no repetitions. Group the masses
as $h_{E,\ell}=\sum a_s$ at each such offset, and put
$H_{E,\ell}=\sum_{k<\ell}h_{E,k}$. At $y_n=S^{n-\ell}z_E$,
each fixed $z$ in this component first visits $y_n$ at
$n-\ell+r-t$ for all large $n$, with $r,t$ for that $z$.
Thus the two arguments of $f$ at $y_n$ tend respectively to
$H_{E,\ell+1}$ and $H_{E,\ell}$ by (6) and (8). Indeed
$y_n\to\infty$ and $y_n\le4^n$ eventually since $Sy\le2y$.

Keep finitely many sources omitting absolute mass at most
$\epsilon$. For all large $n$ their changes occur at the
distinct sites indexed by the retained escaping pairs $(E,\ell)$.
Evaluate both whole rows there. Elsewhere the sum of absolute
increments is at most $\epsilon\operatorname{Lip}(f)$.
The omitted limiting increments cost at most the same by
$|h_{E,\ell}|\le\sum_{s\text{ in group}}|a_s|$.
On each component the limiting differences telescope from
$f(0)$ to $f(d_E)$, proving (11).

Use $Z_n=W_n$ and the common output box. We may replace $W_n$
in the first argument by $W_{n+1}$ with summable errors, since
$$
 \sum_n\sum_{y\le4^n}|\Delta W_n(y)|<\infty.                      \tag{12}
$$
Indeed $\beta_{n+1}$ costs $O((1+n)^{-2})$ by (6) and the
shifted terms $\beta_{n+1-r_y}$ cost at most (9) in total.
To impose $x\le2^{8n}$ at depths $j=n,n+1$, observe that
$1/x\le 4^j 2^{-G_j(x)}/y$ by (10). For omitted starts take the
geometric mean with $2^{-8n}$. Each ordered gap list determines
at most one start at given $y$. Summing over all lists and then
$y\le4^n$ costs
$$
 O\left(2^{-4n}2^j(\sqrt2-1)^{-j}\sum_{y\le4^n}y^{-1/2}\right),
$$
summable since $2/(8(\sqrt2-1))<1$. This proves the common
cutoff assertion (3).

## 4. The natural cutoff

We need two tail bounds from (5). Put $d=\theta-1=1-q$ as on
the card. Fix $C_1>0$. Consider all visits with $x>2^{n-C_1}$
at any one depth $k\le n$. At $y=S^k x$ their total $u=G_k(x)$
satisfies
$$
             u+\log_2 y>\theta k+n-C_1\ge2k+dn-C_1 .             \tag{13}
$$
Indeed $X_k(x)\ge x$. Use the test (13) on the left of (5)
at depth $k$ and absolute values on its right.

The entire signed-source part passing (13) costs $O(n^{-4})$.
For $v+\log_2 z>dn/3$ use (6), allowing at most $n$ choices of
$j$ for each $s$. Otherwise by (10) we require
$H_{k-1-i-j}-2(k-1-i-j)>dn/2$ for large $n$.
For all $0\le l\le n$ the probability of $H_l-2l>dn/2$
is exponentially small in $n$, by exponential Markov with
a fixed small positive parameter since the centered gap has
log moment generating function $O(t^2)$ near $t=0$.

The first sum of (5) costs at most $J(y)$ at any site. On
$y\le2^{\eta_1 n}$ it costs exponentially little in total for
some fixed $\eta_1>0$. In fact
$$
 |B_i(y,v)|\le\frac{2\cdot3^i}{cy}\Pr(H_i=v).
$$
This follows by dropping the inverse integrality test on each
gap list in $U_i$ and $CU_{i-1}$. Convolving in (5) replaces
$H_i$ by $H_k$. Summing $3^i/y$ through $\lceil\log_3 y\rceil$
costs $O(1)$. For $\eta_1<d/3$ we again require the displayed
large deviation of $H_k$ at each site. Choose $\eta_1$ small
enough to absorb $2^{\eta_1 n}$ sites.

Consequently the mass of these large starts visiting a site
through $2^{\eta_1 n}$ at any date through $n$ is $O(n^{-3})$.
At date $n$ the mass ending on periodic sites is $o(1)$ by
(9) on the remaining sites, even for all visits.

On nonperiodic sites all visits are first. Replace $x\le2^n$
there by $X_n(x)\le2^n$. The removed starts satisfy
$x>2^n/C_0$ by §2. Outside the preceding small-site exception
their correction factor is at most $\exp(n2^{-\eta_1 n}/3)$.
Thus the change costs $o(1)$ in absolute sum, by summing
reciprocals on this narrow interval ending at $2^n$.
In (5) the new test is $u+\log_2 y\le 2n+dn$.
Removing it in the signed-source part costs $O(n^{-4})$ by
the argument for (13). On periodic sites we can simply use
$A_n^\infty$ by the periodic bound above.

Let $\Phi_k(t)=\Pr(H_k-2k\le t)$. We have proved
$$
 \begin{aligned}
 A_n&=D_n+Z_n+e_n,\qquad \|e_n\|_1=o(1),\\
 Z_n(y)&=\sum_{i=0}^n\sum_v B_i(y,v)
          \Phi_{n-i}(dn+2i-v-\log_2 y)
             \quad(y\text{ nonperiodic}),\\
 Z_n(y)&=W_n(y)\quad(y\text{ periodic}).
 \end{aligned}                                                    \tag{14}
$$
In particular $|Z_n|\le J$ and $\|Z_n\|_1=O(n+1)$ by (8), (14)
and the total input weight. Here $Z_n$ and $D_n$ may be signed.

## 5. Location and mass of the background change

The changes $\Delta Z_n$ have bounded $\ell^1$ norm. Apart
from a term tending to zero in $\ell^1$ they are sums
over $i,v$ of terms with $\ell^1$ norm $O(M_{iv})$.
Each fixed term costs $O_{i,v}(1/y)$ per site, and for every
fixed $\epsilon>0$ its absolute sum outside
$$
                    |\log_2 y-dn|\le\epsilon n                   \tag{15}
$$
tends to zero.

Indeed on periodic sites use (9) and pointwise convergence of
$W_n$. The new index $i=n+1$ costs $O((1+n)^{-2})$ by (6),
since its total test permits only $O(n+1)$ octaves. For a
common index $i\le n$ couple $H_{n+1-i}$ to $H_{n-i}$ by
adding one independent gap $g$. For each realization the two
indicators in the difference of distribution functions differ
only for $\log_2 y$ between
$$
    a=dn+2i-v-(H_{n-i}-2(n-i))\qquad\text{and}\qquad a+d+2-g .
$$
The interval meets at most $3+|d+2-g|$ octaves, an integrable
bound, so its expected cost is $O(M_{iv})$. For fixed $i,v$
the interval lies in (15) with probability tending to one by
the variance $2(n-i)$ of $H_{n-i}$. Truncating $g$ and then
letting its bound grow gives the asserted concentration.
The per-site estimate follows from §4.

To find the signed mass, let $m_k(y)$ count all visits at
depth $k$ without cutoff with the normalized weights. For
periodic $y$ let $y^-$ be its predecessor on the cycle.
A first repeat at date $n+1$ at $y$ is equivalent to first
entry to the cycle at $y$ at $k=n+1-r_y$. When $k\ge0$ its
uncut mass is
$$
                       m_k(y)-m_{k-1}(y^-),                       \tag{16}
$$
taking negative rows as zero. At $k<0$ the mass is zero.
By (5) the contribution of the first sum to (16) is
$K_k(y)-K_{k-1}(y^-)$. It converges in absolute sum over
periodic $y$ by (9), and its limit sums to zero by permutation.
In the second sum the two visit lists cancel except for the
first entry, including entry at time zero. Each $s$ contributes
$a_s$ at its cycle entry site exactly when its entry date
from $z$ is less than $k-i$. Thus each eventually periodic
source contributes eventually at a single site, and every
escaping source contributes zero. By (6) the uncut first-repeat
vector converges in $\ell^1$, with limiting total
$1-\sum_E d_E$. The cutoff $x\le2^n$ preserves this limit
by the periodic bound of §4 at depth $n+1$.

A first visit at a date is equivalent to no repeat through that
date. So the total change of $A_n$ is the fresh mass from
$2^n<x\le2^{n+1}$ minus the first-repeat mass just computed.
The shell has total weight tending to $\ln(2)/(2c)=1/q$.
Its nonfresh starts end on cycles and cost $o(1)$ by §4.
By (11) with $f(t)=t$ we conclude from (14) that
$$
                       \sum_y\Delta Z_n(y)\to d/q .              \tag{17}
$$

## 6. Moving powers

Use $f_p(t)=\operatorname{sgn}(t)|t|^p$ on the real line.
On the bounded range in (14) and (11) these functions are
uniformly Lipschitz for $1\le p\le P$. Their derivatives are
$p|t|^{p-1}$, interpreted as one for $p=1$. Drop $e_n,e_{n+1}$
at cost $o(1)$ and first change $D_n$ to $D_{n+1}$, keeping
$Z_n$. Equation (11) gives $\sum_E d_E^p+o(1)$ uniformly.
The remaining change equals
$$
 \sum_y\Delta Z_n(y)\int_0^1 f_p'(b_t(y))\,dt,\qquad
 b_t=D_{n+1}+(1-t)Z_n+tZ_{n+1}.
$$
We show that replacing the derivative by $2^{-dn(p-1)}$
costs $o(1)$ uniformly. Fix $0<\epsilon<d/4$. By §5 and (6)
we may restrict to (15) with error $o(1)$. There
$\|b_t\|_1=O(n+1)$ uniformly, so for each $t$ at most
$O(n2^{(d-2\epsilon)n})$ sites have
$|b_t(y)|>2^{-(d-2\epsilon)n}$. Each fixed term of §5
costs $O_{i,v}(2^{-(d-\epsilon)n})$ per site there. Thus
the cost of this region tends to zero by (6), uniformly in
$t$, by retaining finitely many terms first.

On the region $|b_t(y)|<2^{-(d+2\epsilon)n}$ integrate in
$t$ first. The integral of $|\Delta Z_n(y)|$ on this part
of the segment is at most $2\cdot2^{-(d+2\epsilon)n}$ since
$b_t(y)$ has constant slope $\Delta Z_n(y)$. There are at
most $2^{(d+\epsilon)n}$ sites in (15), so the cost again
tends to zero. This estimate uses the whole change at a site.

On the remaining region write $|b_t(y)|=2^{-an}$ with
$|a-d|\le2\epsilon$. Uniformly over $u=p-1\ge0$,
$$
 |(1+u)2^{-anu}-2^{-dnu}|\ll_d n^{-1}+\epsilon
$$
by the mean value theorem and boundedness of $w2^{-dw/2}$
on $w\ge0$. Use $\|\Delta Z_n\|_1=O(1)$ and let $\epsilon$
decrease to zero. This proves the replacement. Equation (17)
now proves (1).

To obtain (2), telescope (1) through $n-1$ with the same $p$
at every depth, then divide by $n$. The errors tend to zero
in Cesàro mean uniformly in $p$. The decreasing function
$2^{-dn(p-1)t}$ on $[0,1]$ has Riemann sum error at most
$1/n$. A change of variable gives the integral in (2).
For $p=1+u_n\to1$ use dominated convergence on $\sum_E d_E^p$.
The corrections in (1) and (2) both vanish if $nu_n\to\infty$.
On every subsequence with $nu_n$ bounded they stay bounded
away from zero. This proves the sharp condition.

## 7. The finite square and variation

Pushing $A_n$ forward keeps precisely the old starts with no
repeat through $n$. Those lost at the next step are the first
repeats at $n+1$. Thus $A_{n+1}=V-L+F$ in the notation of
(4). Expanding the square and separating the diagonal in
$\sum_y V_y^2$ proves (4). All three displayed sums there
are nonnegative since $V\ge L$.

For $j=n,n+1$ all sites of $A_j$ lie through $4^n$ for large
$n$, by $Sx+1\le(3/2)(x+1)$. In this box let $R_j$ be the
part of $A_j^\infty$ from starts $x>2^{j-1}$. By §4 the part
at $y\le2^{\eta_1 j}$ costs $O(j^{-4})$ in $\ell^1$.
Above this range $R_j$ is bounded by $J$ plus a nonnegative
row of $\ell^1$ norm $O(j^{-4})$, by the source estimate for
(13). Hence by (8),
$$
 \sum_{y\le4^n} A_j^\infty(y) R_j(y)
       \ll j^{-4}+(n+1)2^{-(1-\log_3 2)\eta_1 j}.                \tag{18}
$$
Indeed $A_j^\infty$ has bounded maximum and $\ell^1$ norm
$O(n+1)$ on this box by (7) and (8). For $j=n+1$ the third
sum in (4) is at most twice the left side of (18).
For fixed $p\ge2$ the cost in $p$th powers of replacing each
$A_j$ by the uncut row in the box is also bounded by a constant
times (18) by the mean value theorem.

By (16) the capped vector $L$ converges in $\ell^1$.
At any fixed site $A_{n+1}$ converges by (7) and §4, and $F$
tends to zero. Hence $V-L=A_{n+1}-F$ is bounded uniformly
and converges pointwise. This proves convergence of the second
sum in (4) by writing its summands as $L_y(2(V_y-L_y)+L_y)$
and truncating the limiting vector of $L$ to a finite set.
The first sum then converges by (1) and (4). Since all
$d_E$ are positive, the equivalence on the card follows.

It remains to prove summable variation for fixed $p\ge2$.
By (18) and (12) it suffices to prove this for the left side
of (11) with $Z_n=W_n$, $y\le4^n$ and $f=f_p$. Summable
absolute errors have summable variation. For source $s$ put
$y_n=S^{n-i}z$ when $n\ge i$. Its active dates, those with
$n\ge i$, $y_n\le4^n$ and this visit first, form an interval
since $Sy\le2y$ and no visits are first after repetition.
The sum in (11) equals the sum over active sources of
$$
          a_s\int_0^1 f_p'\big(
             W_n(y_n)+(1-t)D_n(y_n)+tD_{n+1}(y_n)\big)\,dt .
$$
At a tie, the common integral multiplies the total change.
Absolute convergence follows from (6).

Along this interval $W_n(y_n)$ has variation at most
$2\sum_n J(y_n)$ over active dates, uniformly bounded by (9).
For each source $(i',z',v')$ and $h=0,1$ the indicator
$[i'+\tau_{y_n}(z')<n+h]$ is nondecreasing along the interval
since the next target is $Sy_n$. Thus both $D$ sequences
in the integral have variation at most $B$.
The derivative of $f_p$ is bounded and Lipschitz on the
bounded range in use. Including the two possible boundary
jumps, the variation for each source is $O_p(|a_s|)$.
Summing by (6) completes the proof.
