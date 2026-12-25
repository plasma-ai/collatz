---
name: theory/models_computation/tao_power_rate/L14525_critical_component_allocation
desc: |
  Reciprocal sampling in a typical large exit component gives
  a uniform logarithmic height profile. The ratio of two height
  cuts determines the error in assigning the critical excess
  to full components. Pairs still exiting at the second cut
  measure the squared densities of escaping components.
tags: []
sources: []
id: L14525
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. For integer
  B>=3 keep arrows with both ends in [1,B] and take weak
  components G except the one containing 1. Put w_G=sum_(x in G)
  1/x, u_G=w_G/ln B, eta=1-H_2(log_3 2) with entropy in bits,
  h=ln(4/3), gamma=ln 3-(4/3)ln 2 and, with K,A of L14398,
  D=3/(hK), H=2 A D^2/3. For fixed 0<e<eta/(1+eta), as
  t tends to infinity with t<=B^e, put L=ln t. The number
  of G with B w_G>=t L is asymptotic to H B/t^2, also for
  exits alone. Choose such an exit uniformly. Let m_G count
  odd sites of G through floor((2B-1)/3), j_G(x) the odd
  departures from x up to but excluding the last site inside.
  Then B w_G/(L m_G) tends to D in probability. Within G give
  x mass 1/(x w_G). The resulting law of (ln(B/x)/L,j_G(x)/L)
  converges weakly in probability to the law of
  (U,1/gamma+(1-U)/h) with U uniform on [0,1].
  Let d_z be the natural density of the full component with
  minimum z, zero if absent. For integer Y>=B or Y=infinity
  let c_Y(G) be the minimum of the component containing G in
  the cut through Y or in the full graph respectively.
  Fix 1-eta<p<1, q=1/(2-p), lambda>0. Set
  a_p(v)=2 H (1-q)^2 v^(p-2)/(2-p), T_z=[z!=1]d_z^p+a_p(lambda)d_z.
  Let S_z sum u_G^p for c_Y(G)=z and u_G>=lambda B^(-q).
  Then sum_z S_z tends to sum_z T_z.
  Draw a on [2/3,1] with density proportional to s(a)/a^2
  of L14398, independently of fair bits with partial sums I_j.
  Let F(b)=Pr((3a/2) sup_(j>=0) 3^I_j/2^j<=b), I_0=0.
  Uniformly for Y>=B including infinity, sum_z abs(S_z-T_z)
  equals 2 a_p(lambda)(1-F(Y/B))+o(1). It tends to zero
  exactly when Y/B tends to infinity.
  For fixed Lambda>lambda keep exits G at B with
  lambda<=B^q u_G<Lambda. For finite Y>=B with Y/B tending
  to b in [1,infinity], for each component J at Y put
  W_J=sum_(kept G contained in J) u_G^p and put
  C=a_p(lambda)-a_p(Lambda). Indexed by min J, zero elsewhere,
  W tends in ell^2 to (C F(b) d_z)_z. In particular
  sum_(J exiting Y) W_J^2 tends to C^2 F(b)^2 sum_E d_E^2
  over full components E without a cycle, also when omitting
  identical pairs of old exits. The absolute error formula
  and the conclusions for W use the finite-place rational
  Subspace Theorem except for p sufficiently close to one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13779, L13794, L13814, L13841, L14115, L14187, L14398]
created: 2026-12-24T03:49:14Z
updated: 2026-12-24T03:49:27Z
---

# theory/models_computation/tao_power_rate/L14525_critical_component_allocation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14525_critical_component_allocation/_proof|_proof]]: Compare the weighted sum and the count on the same inverse
tree. Control their signed difference at the scale of rare
exits, then identify the larger component on each selected
progression before summing powers.

***

**The critical cutoff adds a fixed amount to the sum of powers.
To allocate it to full components in absolute sum, the ratio
of the two height cuts must tend to infinity.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For integer
$B\ge3$ keep the arrows with both ends in $[1,B]$. Let $G$ run
over the weak components except the one containing $1$. Call
$G$ an exit if its paths leave the interval. Put
$$
 w_G=\sum_{x\in G}1/x,\qquad u_G=w_G/\ln B,\qquad
 \theta=\log_2 3,\qquad \eta=1-H_2(1/\theta),
$$
where $H_2$ is binary entropy in bits. Use natural logarithms
unless the base is indicated. Put $h=\ln(4/3)$ and
$\gamma=\ln 3-\tfrac43\ln 2$. Use the constants $K,A$ of
[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398 (1),(2)]]. Explicitly, for independent positive
gaps $g_i$ with probabilities $2^{-g}$ under $P$ and $3/4^g$
under $P_2$, write
$$
 H_j=\sum_{i=1}^j g_i,\qquad w_j=3^j 2^{-H_j},\qquad
 Y_j=\sum_{i=1}^j w_i/3,\qquad w_0=1,\quad H_0=Y_0=0 .
$$
For ternary Haar probability $\nu$ let $R$ be the $L^1(\nu)$
limit of $R_j(v)=3^j P(Y_j\equiv v\bmod 3^j)$. For $0<a\le1$ set
$$
 \begin{aligned}
 s(a)&=P_2(\inf_{j\ge0} w_j\ge a),&
 K&=E_P[1/\sup_{j\ge0} w_j]/h,\\
 A_0&=\lim_{t\to\infty} t^2\nu(R>t),&
 A&=\frac{K^2 A_0}4\int_{2/3}^1 s(a)\frac{da}{a^2},\\
 D&=\frac3{hK},& H&=\frac23 A D^2 .
 \end{aligned}
$$
These constants are positive and finite.

**Large exits.** Fix $0<e<\eta/(1+\eta)$. Along every real
$t\to\infty$ with $t\le B^e$ put $L=\ln t$. Then
$$
              \#\{G:B w_G\ge tL\}\sim H B/t^2 .                 \tag{1}
$$
The equivalent holds also for exits alone. Choose an exit
uniformly among those passing this test. Let $m_G$ count its
odd vertices through $N=\lfloor(2B-1)/3\rfloor$. For $x\in G$
let $j_G(x)$ count odd departures on the path to the last site
inside the interval, excluding the departure from that site.
For every bounded Lipschitz $f$ on $\mathbb R^2$, in probability,
$$
 \begin{aligned}
 \frac{Bw_G}{L m_G}&\longrightarrow D,\\
 \frac1{w_G}\sum_{x\in G}\frac1x
    f\left(\frac{\ln(B/x)}L,\frac{j_G(x)}L\right)
 &\longrightarrow I_f=
       \int_0^1 f\left(u,\frac1\gamma+\frac{1-u}h\right)\,du .
 \end{aligned}                                                  \tag{2}
$$
Thus the law within the chosen component converges weakly in
probability. The random choice of component gives one vote to
each qualifying exit. Only the sampling inside it uses $1/x$.

**Allocation.** For each positive integer $z$ let $d_z$ be the
natural density of the full weak component with minimum $z$,
zero when there is no such component. For integer $Y\ge B$
let $c_Y(G)$ be the minimum of the component containing $G$
at the larger cut, now including the component of one. Use
$Y=\infty$ for the full graph. Fix $1-\eta<p<1$, $q=1/(2-p)$
and $\lambda>0$. Write
$$
 S_z(B,Y,\lambda)=
   \sum_{\substack{G:\ c_Y(G)=z\\ u_G\ge\lambda B^{-q}}} u_G^p,
 \qquad a_p(\lambda)=\frac{2H(1-q)^2}{2-p}\lambda^{p-2}.
$$
Write $T_z=\mathbf1_{\{z\ne1\}}d_z^p+a_p(\lambda)d_z$.
For independent fair bits let $I_j$ be their sum through
$j$ bits with $I_0=0$. Set
$$
 \mathcal R=\sup_{j\ge0}3^{I_j}2^{-j},\qquad
 F(b)=\frac{\int_{2/3}^1 s(a)a^{-2}\Pr((3a/2)\mathcal R\le b)\,da}
              {\int_{2/3}^1 s(a)a^{-2}\,da}.
$$
Then $F$ is continuous on $[1,\infty]$, with $F(1)=0$,
$F(\infty)=1$ and $0<F(b)<1$ for $1<b<\infty$.
Uniformly over $Y\ge B$, including infinity,
$$
 \sum_{z\ge1}|S_z(B,Y,\lambda)-T_z|
        =2a_p(\lambda)(1-F(Y/B))+o(1).                         \tag{3}
$$
The error tends to zero exactly when $Y/B\to\infty$.
This uses the finite-place rational Subspace Theorem except
for $p$ sufficiently close to one. Without that input, throughout
the stated range of $p$,
$$
 S(B,\lambda)=\sum_{G:\ u_G\ge\lambda B^{-q}}u_G^p
       \longrightarrow \sum_{z>1}d_z^p+a_p(\lambda).            \tag{4}
$$

**Pairs of exits.** Fix $\Lambda>\lambda$ and take finite
$Y\ge B$ with $Y/B\to b\in[1,\infty]$. Select only the exits
$G$ at $B$ with $\lambda\le B^q u_G<\Lambda$. For every
component $J$ at $Y$, including the one containing $1$, put
$$
 W_J=\sum_{\substack{G\text{ selected}\\G\subseteq J}}u_G^p,
 \qquad C=a_p(\lambda)-a_p(\Lambda).
$$
Index this vector by $\min J$, writing $W(z)=0$ at missing
indices. Then
$$
 \sum_{z\ge1}|W(z)-C F(b)d_z|^2\longrightarrow0 .              \tag{14}
$$
In particular, with $E$ ranging over full components without
a cycle and $d_E$ their natural densities,
$$
       \sum_{J\text{ exiting at }Y} W_J^2
           \longrightarrow C^2 F(b)^2\sum_E d_E^2 .             \tag{15}
$$
The limit is unchanged if the squares count only ordered
pairs of distinct selected $G$. As in (3), these two limits
use the finite-place rational Subspace Theorem except for $p$
sufficiently close to one.

## What it says

The statistic $S_z$ at finite $Y$ uses only finite graphs.
Assign each piece to its larger component **after** taking the
power of its own normalized mass. For example, if all starts
reach one and $Y/B\to\infty$, (3) puts the whole excess at
$z=1$.

The total selected weight in (14) tends to $C$. Two independent
exits sampled with weights $u_G^p$ among the selected exits
therefore belong to the same exiting component at the second
cut with limiting probability $F(b)^2\sum_E d_E^2$. For $b>1$
this vanishes exactly when no positive orbit escapes, regardless
of the number of cycles.

For fixed $r>1$, subtracting at two mass cutoffs gives
$$
 S(B,r\lambda)-r^{p-2}S(B,\lambda)
       \longrightarrow (1-r^{p-2})\sum_{z>1}d_z^p .
$$
Every nonempty full component has positive density by L13778.
Thus a nonpositive lower limit would imply convergence to one
from every start.

## What it does not give

For finite $b$ the limiting vector in (14) has total $CF(b)<C$.
Early crossings carry the difference but contribute negligibly
to the square sum. Thus (14) fails in absolute sum. The estimates
give no upper bound forcing the left side of (15) to vanish for
$b>1$ and do not exclude an extra cycle.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187 (1),(2)]] gives the order of the tail
and the sharp cutoff for recovering the full sum over $z>1$.
Its proof gives a strict excess at the critical cutoff.
L14398 counts unweighted odd starts and identifies the
dominant branch at fixed depth. Here (1) and (2) determine
the harmonic constant and the distribution along the path.
Equations (3) and (4) evaluate the excess and assign it to
the full components.

[[theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_index|L14318]] treats Shannon entropy using the partition
of the tilted minima at the current cut.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192 (1)]] transports filtered reciprocal masses
between two cuts.
[[theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_index|L14324]] counts even insertions absorbing older
trees for selected minima. Its
[[theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_proof|proof §§3 and 4]]
compares heights and endpoints after a fixed prefix at an
insertion. Here (15) counts pairs among all selected exits
and retains the dependence on the ratio of heights.

**The search behind "new".** On 2026-12-24 the search of
the ledger, theory, research and library pages covered L14187,
L14398, stopped components, odd exit groups, harmonic exit,
cut components, critical excess, $1/(2-p)$ and $B/t^2$.
No outside literature search was made.

## Standing

Proved at tier 0. The statements and arguments come from working
notes on the harmonic mass of exit groups and their continuation
at another cut. A separate GPT-family reader checked the profile
and allocation against the earlier proofs. A second reader
checked the pair comparison and proposed the absolute error formula.
Independence from the writers of the notes and the card author
is unverified. The author of the [proof](_proof.md) derived
the signed comparison, the removal of the depth bound, the
allocation and the error formula from the estimates below.
These inputs are taken at tier 0 without repeating their proofs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a) and proof (2),(3)]]
gives the limiting ternary density, its tail and the bound
by a sum over records.
[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398]]
supplies the stopped count, the integrable product across
branches in its proof (7), and the strict arrival, period
and exceptional set estimates in §§4 to 6.
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
supplies summability and the bounds for pieces with large
minimum in its proof (8),(9).
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]] gives the limiting law of the
tilted minimum and the full densities.
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115, proof (2)]] controls peaks before that
minimum. For (3),(14),(15),
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]] compares endpoints in progressions
of ternary modulus with unrestricted endpoints.
[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]]
controls intermediate heights before that endpoint comparison.
Both use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimensions. The library checked its statement against
the page image. The comparison is ineffective.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]] counts strict arrivals directly on
progressions in the smaller range, replacing L13794 and
L13841 together with the peak estimate of L14115.

## How to verify

In the [proof](_proof.md), check the signed tail error in
the iteration of (8). Only truncated events pass to integer
periods. For omitted starts check the charge $N/x$ at every
intermediate cutoff. In (3) check the error per selected class
and keep the label $1$ when summing the excess. For (14)
transfer the endpoint after prescribing the short word,
before testing for later crossings. For (15) bound the largest
early mass at a single later exit as well as the sum of all
early masses. These arguments require no numerical search.

## Roadmap

The limits leave the contribution from fixed minima in (4)
uncontrolled.
