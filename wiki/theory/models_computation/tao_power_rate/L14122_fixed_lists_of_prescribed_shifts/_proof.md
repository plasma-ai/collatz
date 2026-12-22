---
name: theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_proof
desc: |
  Separate two close pairs of count exponents by averaging
  on rectangles, then induct on the number of positions.
tags: []
sources: []
created: 2026-12-19T15:34:33Z
updated: 2026-12-19T15:34:33Z
---

# theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_proof

[[theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_index|..]]

***

## 1. Restart, isolated rows and the common phase

Use the hypotheses of the card, in particular (S) and (V).
We prove (1) first for four sites. At a large gap in count
one can separate a singleton by the method of L14121. The
other possibility is a split into two close pairs. Sections
2 and 3 estimate the two representative counts and replace
the correlation by averages with two copies of one pair.
Sections 4 to 6 iterate this and bound the final integral.
Section 7 gives the two inductions for longer lists.

Write $\theta=\log_2 3$, $\gamma=1-\theta/2$. Logarithms are
binary up to §8 unless specified otherwise. Let $J_n$ count
odd departures through $n$ shortcut steps. Fix centered
component indicators $f_i=1_{C_i}-\mu(C_i)$, extended by
zero at zero, and put $F^i_v(u)=f_i(\lfloor2^v u\rfloor)$.
Use the normalized integral
$$
 R_r(w,g,c)=\frac1{|I|}\int_I\prod_{i<r} F^i_{v_i}(z+c_i)\,dz,
 \qquad v_i=w+\theta g_i,\quad g_i\in\mathbb Z,\quad g_0=0 .
$$
The $I+c_i$ stay in a compact positive interval. Change the
reference row freely, keeping the heights $v_i$ unchanged.
Gaps will be measured in count units $g_i-g_j$.

### Estimates from L14121 at fixed order

Choose $l$ of smallest height, $d_i=g_i-g_l$. For a uniform
fraction $\xi$ on $[0,1)$ and independently $Y$ uniform
modulo $2^n$ use
$$
 H_i=J_n(3^{d_i}Y+\lfloor3^{d_i}\xi+2^{v_i}(c_i-c_l)\rfloor).
$$
Lift $Y$ to make all inputs positive. The first $n$ parities
use only the low $n$ bits. For even $.02w\le n\le .2w$ and
$\max_i|g_i|\le w^{.62}$,
$$
 R_r(w,g,c)=\mathbb E R_r(w+\theta H_0-n,(g_i+H_i-H_0)_i,c)
                      +O_r(w^{-.009}).                       \tag{3}
$$
In particular the real integration variable on the right
is fresh. The expected height changes by $-\gamma n$.

Here and below the estimates of L14121 §§1 to 3 extend to
any fixed $r$. We give the details of the dependence on $r$.
The comparisons (R) and (M) there concern a single row. In
particular changing a height $v$ by $\theta d$, $d$ integral,
costs $O((1+|d|)/\sqrt v)$ in integrated absolute error for
$|d|=o(v)$. The low frequency argument in §2 there uses only
the common frequency to choose the cells. On any branch
with good prefixes the conditional failure bound summed
over the rows is $rC/\sqrt P$ per cell. Choose the fixed
$P$ after $r$ and the desired power saving. The bad-prefix
bound has just a factor $r$. Thus the saving absorbs all
$(n+1)^r$ count vectors. In replacing the bounded product
by bin means one telescopes, summing over $O(w^{.02})$
rounded counts separately per row, each at cost $O(w^{-.1})$.
The rounding losses are $O_r(w^{-.01})$. This proves (3)
with the same exponents.

For deterministic blocks down to planned height
$\delta w+O_\delta(1)$ as in L14121 §3 take initial
$\max |g_i|\le w^{.61}$. On any sublist with pairwise
gaps divided by $\sqrt w$ tending to infinity, the projected
total centered counts divided by $\sqrt w$ have independent
normal limits of variance $(1-\delta)/(4\gamma)$. Indeed
the conditional characteristic function proof there uses
the same parity comparison for each of the finitely many
pairs in the projection. For a fixed test vector the sum
of the fourth-order errors in the log cosines is $O_r(1/w)$
with constant depending on the vector. The replacement in
integrated tests uses (M) on each factor separately and so
allows any fixed number of factors using one projected
count with fixed integer offsets $O_\delta(\sqrt w)$.
For all rows separated the resulting normal integral
factors pointwise. As in that proof apply (S) in the first
factor after changing the variance there to $1/(4\gamma)$
at cost $O(\delta)$, then send $\delta$ to zero. Hence
$$
 D_r(B)=\limsup_{w\to\infty}
 \sup_{\max|g_i|\le w^{.61},\ \min_{i\ne j}|g_i-g_j|\ge B\sqrt w,\ c}
        |R_r(w,g,c)|\ \longrightarrow\ 0
 \quad (B\to\infty).                                          \tag{4}
$$
This allows coincident positions.

### Isolated row

If $\max|g_i|=O(w^{.60})$ and one row has distance from
every other exponent divided by $\sqrt w$ tending to infinity,
then $R_r=o(1)$. Pass to a subsequence and group rows by
bounded normalized differences, taking limits in $[0,\infty]$
for all normalized distances. Induct downwards on the number
$m$ of groups with that singleton fixed. Allow diameter
$O(w^{.60+m/(200r)})$ so that a fixed factor loss when passing
to more groups fits the next exponent. The case $m=r$ is (4).

Use the deterministic blocks through planned height
$\delta w+O_\delta(1)$. The original groups stay separated
in probability for fixed $\delta$. The limsup contribution
from terminal diameters within any old group exceeding
$B\sqrt{\delta w}$ vanishes as $B$ grows, uniformly in fixed
small $\delta$. Otherwise choose successively large $B$,
corresponding $\delta$ and then $w$ so large that old groups
are still separated by arbitrarily many terminal square-root
units and the new diameter fits the next exponent, outside
negligible mass. Some such terminal integrals stay bounded
away from zero. A subsequence splits at least one group and
preserves the isolated row, a contradiction.

Otherwise round the signed count offsets from one representative
per group to multiples of $\lceil\epsilon\sqrt{\delta w}\rceil$.
By (M) this costs $O_r(\epsilon)+o(1)$ once. Take absolute
integrals, sum over the bounded number of rounded choices at
fixed $B,\epsilon$ and drop their selecting events. Replace
the representatives by independent normals in these tests.
For the singleton, holding all other representatives fixed,
apply the signed Cauchy–Schwarz argument of L14121 §4. The
square of the mean absolute integral is bounded by the mean
absolute integral of two independent copies of the singleton
against one another. Their count shifts are within
$L\sqrt{\delta w}$ with probability $O(L\sqrt\delta+w^{-1/2})$.
Outside this event on fixed normal boxes apply (4) with
$r=2$ and threshold $L/2$. Let $w\to\infty$, $\delta\downarrow0$,
then $L\to\infty$ and remove the boxes. Finally let $\epsilon$
decrease and $B$ grow. By taking sequences, this also gives
a uniform limsup tending to zero as the lower threshold on
the normalized isolated distance grows.

### Averaging over the common phase

We need the phase estimate in two settings. At $s\ge2$
distinct positions separated by at least $a$, add the same
$\sigma\in[-1,0]$ to all heights. The distinguished factor
at position $c_0$ will have the form
$$
       v_N(\lfloor2^{V+\sigma}(z+c_0)\rfloor),\qquad
       N=\lfloor2^V\rfloor,                                   \tag{5}
$$
where $v_N$ on the needed positive integers is the centered
function $u_N-\overline u_N$ in (V), before cutting to $[1,N]$.
Other factors are arbitrary bounded functions of
$2^\sigma(z+c_i)$ independent of $\sigma$ apart from this
argument. The integral over $\sigma$ of the absolute value
of the integral over $z$ tends to zero as $V\to\infty$.

Here are the details of the restrictions in (V). Take a
fixed integer $A$ larger than the needed scaled range.
Apply (V) at $AN$ to the same functions by reindexing.
All sequence assertions here may be checked on subsequences
with strictly increasing $N$, using zero functions at missing
indices. Embed in a cyclic group of size
$P=100(s+1)(A+1)N$. For the functions centered through $AN$
and cut to $[1,AN]$ the cyclic $U^s$ norm tends to zero.
Indeed its $2^s$ power is the displayed cube sum of (V)
divided by $P^{s+1}$ since lifting the base and singleton
vertices in the support precludes any further wrap.

Each Fourier coefficient is $o(1)$ uniformly by $U^2$.
Approximate the indicator of the first $N$ sites by a
trigonometric polynomial in the circle coordinate $n/P$
with arbitrarily small mean absolute error. For instance
use continuous approximations off small neighborhoods of
the endpoints, then uniform approximation. This shows
that the means through $N$ and $AN$ differ by $o(1)$.
For any fixed scaled interval the cut of the function
centered through $N$ still has $U^s=o(1)$ by the same
approximation, now using bounded approximants, the triangle
inequality and invariance under character multiplication
for $s\ge2$. A bounded perturbation small in mean absolute
value costs little in the cube average by telescoping.
Endpoint rounding or a converging sequence of intervals
causes the same negligible error.

As in L14121 §5, put $u=2^\sigma(z+c_0)$ and $t=2^\sigma$.
Choose the sign of the integral separately at each $t$.
The bounded Jacobian and sign go in the $t$ factor. Freeze
the $u$ interval on a finite mesh in $t$ at cost proportional
to the mesh width. The forms are $u,t,u+(c_i-c_0)t$ for
$i\ne0$. Write $F$ for the first factor cut to the frozen
interval. Cut the other functions to fixed compact ranges.
For each of the $s$ forms other than $u$ the vector in
its kernel with first coordinate one is bounded, namely
$(1,0)$ or $(1,-1/(c_i-c_0))$.

Use coordinates given by the next form and $u$. Apply
Cauchy–Schwarz in that form and all previous increments,
eliminating the factors of that form. Expand the square
in $u$ by translation along its kernel vector. The new
increment stays bounded by the support diameter of $F$.
Before the last step the effective region is bounded by
the supports of two remaining distinct forms, with bounded
Jacobian factors by separation. After each Cauchy–Schwarz
one can extend the squared integral in the form coordinate
to the full line, except at the last step where the remaining
integrand is independent of that coordinate. Finally extend
the integral of the squared modulus over the earlier increments
by nonnegativity. This bounds the original integral to the
power $2^s$ by a constant times $\|F\|_{U^s(\mathbb R)}^{2^s}$.

Split the base and increments scaled by $2^V$ into integer
parts and fractions as in L14121 §5. Replacing the frozen
cut by whole cells costs $O(2^{-V})$ in the real cube.
The vertex functions on the integers are translates of
one interval restriction by carries in $[0,s]$. Lifting
the base and singleton vertices in their translated supports
again precludes wrap. The sum is the cyclic average times
$(P/2^V)^{s+1}$ with the scaling Jacobian included. Gowers
Cauchy–Schwarz bounds that average by $o(1)$ using the cut
estimate above. This proves the assertion after removing
the mesh. With a single centered component indicator use
density to replace its empirical mean by its limiting one.

### Two factors at the same position

At each of two distinct positions we will also have two
factors, at heights $V+\sigma,V+\theta d+\sigma$, with
$0\le d=O(\sqrt V)$ integral. The same argument works with
any fixed number of distinct positions. At the distinguished
position replace the product in integrated absolute error
$o(1)$ by the function
$$
 m_V(n)=f(n)f'(3^d n),\qquad
 n=\lfloor2^{V+\sigma}(z+c_0)\rfloor ,                         \tag{6}
$$
using the two centered indicators in increasing height order.
At each fixed fractional part the shift of the second argument
is less than $3^d$. Apply the additive comparison of L14121 §1
with $\lfloor V/2\rfloor$ low bits and odd slope $3^d$ on
the integer variable. The incomplete periods cost exponentially
little. This gives error $O(\sqrt{(1+d)/V})+o(1)$.

The functions $m_V$ meet the edge hypothesis of (V).
For even $n$ the transformations agree exactly. For odd
$n=2j+1$ the two arguments $3^d Tn$ and $T(3^d n)$ differ
by $(3^d-1)/2$ and have odd slope $3^{d+1}$ in $j$. Use
the same comparison over each fixed multiple of $N$.
Therefore (5) applies after subtracting the mean through $N$,
also if we subtract that mean directly from the original
real product.

For $d\ge B\sqrt V$ the absolute mean has limsup tending
to zero as $B\to\infty$, taking $V\to\infty$ first. Indeed
integrate the real product on $[0,1]$ at $\sigma=0$ and
truncate an arbitrarily small initial interval. The same
additive comparison identifies the mean up to the truncation
and $o(1)$, and (4) applies at the coincident argument on
the remaining interval. The bound uses only $d\le V^{.61}$
and a vanishing comparison error. In particular it does
not grow with the fixed upper multiplier on $\sqrt V$.
We remove this mean before discarding the event selecting
the gap, so its cost is paid just once.

## 2. A bound on the two representative counts

Start at height $w$ with two pairs of rows. Assume all cross gaps
in count units have absolute value between $w^{.52}$ and $4w^{.55}$.
Use the restart (3) of L14121 §2 extended to the given rows. Plan
the even lengths in advance, each a fixed small fraction of the
current planned height up to rounding. A length $n$ subtracts
$\gamma n$ from this height. Take a planned cut at
$w^{.93}\le V\le w^{.95}$ and specify one representative in each
pair. Write $C_1,C_2$ for their cumulative counts minus half the
elapsed length. Put $L=\log w$ and $h=\lceil\sqrt V/L\rceil$.
For every square of side $h$,
$$
 \Pr\{(C_1,C_2)\text{ in square, retained}\}
       \le \frac{h^2}w\exp(O(L^{.96})).                         \tag{7}
$$
It suffices that on the retained histories the two representatives'
adjusted count gap $D$ satisfies $0<|D|\le w$ throughout. Allow any
further deletions, without renormalizing.

### Conditional second moments

Reveal the fraction of each restart and then the successive low
bits used by all rows. By the odd slopes in L14121 §1, each row
has a fresh fair bit given the past. As in L14121 §3 the two
representatives may use their own affine comparison. Its slope on
the unread bits is $3^D$, by odd inversion at entry and multiplication
by $3^{b_2-b_1}$ after departure bits $b_1,b_2$. Negative powers use
odd inversion. The intercept is known modulo the remaining power of
two. The other rows' revealed bits are determined by the same prefix
and fraction.

Run the kernel ignoring deletions. At the first breach of the gap
condition, or if a scheduled restart cannot be made, replace both
streams by independent fair bits for the remaining duration. Decide
before seeing the next bit. The resulting law dominates the retained
law. Multiply the two centered counts by $\sqrt2$. On every
deterministic subinterval of $n\ge w^{.5}$ dates their displacement
$Z$ satisfies, conditionally on the history at its start,
$$
 \mathbb E Z=0,\qquad
 \mathbb E ZZ^{\mathsf T}=\tfrac n2\,{\rm Id}+O(nL^{-.3}).
$$
Only the off-diagonal term at equal dates needs an estimate, since
both coordinates are martingales.

First take $m\ge w^{.4}$ dates within a single restart. Use
L14102 proof §§1 and 2 with
$$
 s=\lfloor(\log_2 m)/4\rfloor,\quad q=2^{s-1},\quad
 A=\lfloor\exp(L^{1/4})\rfloor .
$$
Look back $s$ dates for the product of the two parity signs.
Keep the original comparison in parallel within the block and
test for replacement at the earlier date. This costs $O(s)$
terms including the initial boundary, since there is only one
switch. After replacement the expected product is zero.

At the earlier date smooth the second parity sign over $A$
consecutive translates. By L14102 (6) this costs
$O(\sqrt{(1+\log A)/s})=O(L^{-3/8})$. In the Fourier sum of
L14102 (7) frequencies above $2^{s+1}/\sqrt A$ in absolute
value cost $O(A^{-1/2})$. The squared bound for the rest has
mean $O(A^{-1/2})$ over $D\bmod q$, since each odd frequency
has $q$ distinct images. Thus outside $O(q L^{.6}/\sqrt A)$
residues the conditional correlation is $O(L^{-.3})$, uniformly
in the intercept.

Before replacement each visit to an adjusted gap has conditional
mean duration $O(L)$ through its next move, truncated at replacement
or the end of the interval. Indeed $v_2(3^D-1)=O(L)$ for the
allowed gaps, and $l$ agreements require equality modulo $2^l$.
This also bounds the remaining duration of an initial visit.
Disagreement is predictable and a move has a fresh fair sign.
Pad the move signs independently to a simple symmetric walk.
At jump number $j$ any one residue modulo $q$ costs
$O(1/q+1/\sqrt{j+1})$ by binomial unimodality on the parity
lattice. Apply the duration bound upon entry and then drop the
entry requirement as in L14102 (9). The expected time on the
exceptional residues is at most
$$
 O\left(\frac{qL^{.6}}{\sqrt A}L(m/q+\sqrt m)\right)
                       =o(m L^{-.3}).
$$
This proves the estimate within a restart. Across boundaries
use iterated conditioning, charging shorter pieces trivially by
$O(Lw^{.4})=o(n L^{-.3})$ in total.

### Probability of a square

We use the argument of L14102 (10) in dimension two. The total
duration $T$ is comparable to $w$. Put
$$
 P=L^{.05},\qquad u=1+|z|^2/P,\qquad F(z)=u^{-P}.
$$
At remaining time $n$ let $z$ be the displacement from the center
of the square in the scaled coordinates, divided by $\sqrt n$.
For $n>h^2$ take $\lfloor n L^{-2}\rfloor=en$ steps. This length
exceeds $w^{.5}$ since $h^2\ge w^{.93}/L^2$. Differentiation gives
$$
 1+\frac{z\cdot\nabla F/2+\Delta F/4}{F}
    =\frac{2|z|^2-(1-1/P)|z|^4}{Pu^2}\le C/P .
$$
For the next displacement $Y$ divided by $\sqrt n$, expand
$F((z+Y)/\sqrt{1-e})$ at $z/\sqrt{1-e}$, then expand in the
dilation. Dividing the conditional expectation by $F(z)$ gives
$$
 1+e\frac{z\cdot\nabla F/2+\Delta F/4}{F}
    +O(P^2 e^2+eP L^{-.3}+P^{3/2}e^{3/2}).
$$
Indeed $\nabla\log F=-2z/u$ is $O(\sqrt P)$. The Hessian divided
by $F$ is
$-2{\rm Id}/u+4(1+1/P)zz^{\mathsf T}/u^2$, of size $O(P)$
also after one log-radius derivative. The first two log-radius
derivatives of $F$ divided by $F$ cost $O(P)$ and $O(P^2)$.
Dilation decreases $F$. These bounds give the first two errors
using $\mathbb E YY^{\mathsf T}=e{\rm Id}/2+O(eL^{-.3})$.
The relative third derivatives are $O(P^{3/2})$, and Azuma gives
$\mathbb E |Y|^3\exp(C\sqrt P|Y|)=O(e^{3/2})$. This controls the
Taylor remainder uniformly in $z$.

The errors are $o(e/P)$, so the multiplier is at most
$(1-e)^{1-C'/P}$ for large $w$. Stop with remaining time between
$(1-L^{-2})h^2$ and $h^2$. The normalized square has bounded
radius. By Azuma the conditional probability of ending in it is
at most $C\exp(-c|z|^2)\le C\exp(C''P)F(z)$, using
$\log_e(1+t)\le ct+O_c(1)$ for $t\ge0$. Telescoping gives
$$
 C\exp(C''P)(h^2/T)^{1-C'/P}
             \le (h^2/w)\exp(O(L^{.95})),
$$
which proves (7).

### Fixed ratios

For §5 the same replacement gives a simpler bound. Start at
planned height $U$ and take a fixed ratio $V/U$ in $(0,1/2]$,
with $T=(U-V)/\gamma+o(U)$. The replaced counts, centered and
divided by $\sqrt U$ without the factor $\sqrt2$, tend jointly
to independent centered normals of variance $(1-V/U)/(4\gamma)$.
Indeed take pieces of length $n=\lceil U^{3/4}\rceil$. For each
fixed $\lambda\in\mathbb R^2$ the conditional characteristic
function of the scaled displacement $Z$ above satisfies
$$
 \mathbb E\exp(\mathrm i\lambda\cdot Z/\sqrt U)
 =1-\frac{n|\lambda|^2}{4U}
   +O_\lambda((n/U)(\log U)^{-.3}+(n/U)^{3/2}).
$$
Use the second moments and Azuma for the third absolute moment.
Iteration costs $o(1)$, including a final shorter piece by its
second moment. This holds along arbitrary sequences of entering
states. Thus for fixed $\eta>0$ a retained cell of side
$\eta\sqrt V+O(1)$ costs at most $C\eta^2 V/U+o(1)$ with absolute
$C$, by the bounded limiting density. Use subsequences of the
scaled cell centers and tightness. Only this upper bound on the
retained submeasure is needed.

## 3. One reduction of two pairs

Keep the cross gaps of §2. The two positions in each pair are
separated by at least $a$. All four positions are distinct or
the two pairs are copies of the same list. Keep the labels at
their respective positions. Take even lengths nearest $1/20$
of the current planned height. Discard any row deviation of its
cumulative count from half the elapsed time exceeding $\sqrt w L$
at any date. By the maximal inequality with fair padding this
costs $O(\exp(-cL^2))$. Otherwise actual heights differ from
planned ones by $O(w^{.55})$ and cross gaps stay above
$w^{.52}/2$. Through planned height $w^{.93}$ all gaps fit the
exponent $.60$ since $.93\cdot .60>.55$. The restart errors
sum to $O(Lw^{-.008})$.

Put $B=L^{.2}$. At every block cut including the initial one,
stop a branch if either internal gap exceeds $B\sqrt V$ in
absolute value at planned height $V$. Then a row is isolated
by at least a constant times $B\sqrt V$. By §1 the cost is
uniformly $o(1)$ times the mass of these stopped branches.

### Choice of cut

For one internal signed gap $D_i$ at planned heights $V_i$ put
$a_i=\mathbb E[|D_i|\mathbf1_{S_i}]$ on the surviving histories
$S_i$ at cut $i$. Write $p_{i+1}=\Pr(S_i\setminus S_{i+1})$.
Sample the next block in full before dropping any breach in it.
The gap is a martingale, so conditional Jensen gives
$$
 a_i\le a_{i+1}+2B\sqrt{V_i}\,p_{i+1}
                  +C\sqrt{V_i}\exp(-cB^2).
$$
Indeed the entering gap has size at most $B\sqrt{V_i}$ and
the excess of the absolute increment above $B\sqrt{V_i}$ has
the indicated first-moment bound by the two marginal tails.
At the last candidate cut $m$ we have $a_m\le B\sqrt{V_m}$.
Sum backwards, dividing at each receiving cut by $\sqrt{V_i}$.
Since $\sum_{i\le j}\sqrt{V_j/V_i}\ll1$ and $\sum p_{i+1}\le1$,
$$
              \sum_{i\le m}a_i/\sqrt{V_i}
                    \ll B+m\exp(-cB^2).
$$
Thus the tail error is small in the normalized sum. Add the
two gap bounds. There are $\gg L$ candidate cuts with
$w^{.93}\le V\le w^{.95}$ and $m=O(L)$. At some such cut the
expected sum of absolute internal gaps on survivors divided
by $\sqrt V$ is $O(B/L)$. Choose the cut at the entering node
before drawing its bits.

### Alignment

On survivors choose one representative per pair independently
and uniformly. Set both heights in each pair to the height of
its representative. All changes are $\theta$ times integers.
Telescoping the bounded factors and using (M) of L14121 §1
costs $O(B/L+V^{-1/2})$ in integrated absolute error. Work
separately for each ordered choice of representatives, then
average. Write $P_u,Q_v$ for the products in the two pairs
at their new heights and $\pi$ for the surviving submeasure.
Use the inner product on $I$ with normalized Lebesgue measure.
After bounding stopped branches separately, the quantity to
bound is
$$
        \left|\int\langle P_u,Q_v\rangle\,d\pi(u,v)\right|.     \tag{8}
$$
Here we keep the signed expectation from (3) through the
chosen cut. Taking absolute values at each surviving history
would lose the next estimate.

### Positive rectangles

Bin each representative's centered count at width $h$ from (7)
over $[-\sqrt w L,\sqrt w L]$, with
$m\asymp L\sqrt w/h$ bins per side. Write $p_{ij}$ for the
cell masses. By (7), $p_{ij}\le A/m^2$ with
$A=\exp(O(L^{.96}))$. Set $k=\lfloor L^{.01}\rfloor$.
Call two bins on one side forbidden together if they coincide
or some two counts in them have distance less than $3V^{.52}$.
Each bin forbids at most $D\ll1+V^{.52}/h$ bins.

While residual mass is at least $1/L$, the density of the
positive support is at least $\rho=1/(LA)$. Draw $k$ row bins
uniformly with replacement. The expected number of common
positive columns is at least $m\rho^k$ by Jensen on the column
degrees. Choices with a forbidden pair contribute at most
$\binom k2 D$ to this expectation. Now
$$
 k^2D/m\ll k^2(1/m+V^{.52}/(L\sqrt w))
 \le w^{-.006+o(1)},\qquad
 \rho^k\ge\exp(-O(L^{.97})),
$$
since $.95\cdot .52=.494$. Thus some allowed choice has more
than $kD$ common columns. Choose $k$ separated columns greedily.
Subtract the smallest weight on this rectangle from each of
its cells. A positive cell disappears at each step. We obtain
$$
 p_{ij}=e_{ij}+\sum_{R\ni(i,j)}\lambda_R/k^2,\qquad
 e_{ij}\ge0,\quad\sum_{i,j}e_{ij}<1/L,\quad \lambda_R>0 .
$$

Let $\alpha_i$ be the first representative's conditional law
given its own bin $i$ under the original surviving submeasure,
including its initial height and sampled bit history. Define
$\beta_j$ likewise. Only positive bins are needed. On each
rectangle $R$ use the product $\alpha_R\otimes\beta_R$ of the
uniform averages over its respective bins. This puts the
correct mass $p_{ij}-e_{ij}$ in every cell after weighting by
$\lambda_R$ and summing. Within each cell the integrand of (8)
oscillates by $O((1+h)/\sqrt V)=O(1/L)$ by (M). Thus the total
cost including the omitted mass is $O(1/L)$. The lifted joint
law can change within a cell, but its marginals are dominated
by those of $\pi$. Indeed
$$
 \sum_R\lambda_R\alpha_R
      =\sum_i\left(\sum_j(p_{ij}-e_{ij})\right)\alpha_i
      \le\sum_i\left(\sum_jp_{ij}\right)\alpha_i ,
$$
and similarly for $\beta_R$.

### Two copies and their histories

On each rectangle take independent draws on the two sides,
with independent copies on each side. Then
$$
 |\langle\mathbb E P_u,\mathbb E Q_v\rangle|
 \le \tfrac12\mathbb E\langle P_u,P_{\tilde u}\rangle
     +\tfrac12\mathbb E\langle Q_v,Q_{\tilde v}\rangle .       \tag{9}
$$
The right side is half the sum of the squared norms of the
means. Drop equal-bin draws at cost at most $1/k$ in total,
without renormalizing. Now take absolute values for the new
integrals. Each child consists of two copies of a single pair,
with equal heights within each copy. Its reference height is
$w'=V+O(w^{.55})$. The two draws use the same representative
index, so its entering offset cancels. The absolute cross gap
is between $3V^{.52}$ and $2\sqrt w L$. This meets the initial
conditions for another reduction since $.93\cdot .55>.5$.

Both positions in a copy inherit that draw's entire bit stream
and height. For any nonnegative test $\phi$ of one inherited
history, the weighted child empirical average before equal-bin
deletion has expectation
$$
   \sum_R\frac{\lambda_R}{2}
       \left(\int\phi\,d\alpha_R+\int\phi\,d\beta_R\right).
$$
Indeed each side in (9) has weight $1/2$ and its two draws
have the same marginal. By the preceding measure inequality
this costs at most half the sum of the two representative
integrals on the surviving histories. Averaging uniformly over
the four choices gives each original row weight $1/4$. Deletion
can only decrease this bound. This comparison permits a tag
for the original ancestor and uses the same test regardless
of the current horizontal position.

The argument for two groups of equal size $l$ uses the same
two counts. Sum the cut bound over all internal pairs, stop
on internal diameter and use the smaller-group estimate of §7
at such a stop. In (9) each draw supplies the histories for
all $l$ positions of its copy. Averaging over the $l^2$
representative choices gives each entering row weight $1/(2l)$.

All costs per reduction apart from stopped branches are
$O((\log w)^{-.01})$ at fixed row count. The continuing and
stopped weights together are at most the entering weight.
Along every continuing path $\log w'\le .96\log w$ for large
$w$. Summing backwards above height $W$ gives total error
$O((\log W)^{-.01})$ by a geometric sum. The uniform errors
on stopped branches are charged only at first removal.

## 4. Entering the final range

Fix an integer $J$ to be chosen large, put $M=2^J$, and fix a large
$W$. Write $U=M^4 W$. Start at $N=\log_2 X$ and send $N$ to infinity
first. The next limits are $W$ to infinity with the other constants
fixed, then the separation thresholds as specified below.

Run ordinary restarts as in L14121 §5 with lengths nearest $w/20$
even, down to first height below $3U$ or first count diameter over
$w^{.53}$. Discard block errors above $w^{.51}$ in any row. The tail
and restart costs sum to $o_W(1)$ uniformly in $N$. At a first
diameter stop the largest sorted gap is at least $w^{.53}/3$ and the
diameter is at most $2w^{.53}$ for large $W$. If the largest gap is
at an end, use the isolated estimate. Otherwise take the two groups
on the two sides. While the height is at least $(4U)^{1/.92}$,
perform §3. All children have height above $3U$ if $W$ is large. Thus
every continuing node enters the range $[2U,(4U)^{1/.92}]$, either
with the four original distinct positions or with two copies of one
pair.

Using deterministic planned blocks within the restart range relative
to the entering height, take the reference to planned height
$U+O(1)$. This always works by the equal-ratio construction of L14121
§3. The actual final heights are $U+O(U^{.60})$ except for negligible
mass. Indeed the initial gaps are $O(w^{.55})$, $.55/.92<.60$, and
the cumulative errors up to the end are $O(\sqrt w\log w)$ outside
the same maximal tails. All restart conditions hold. In a duplicated
configuration the cross gaps still exceed any fixed multiple of
$\sqrt U$ with probability tending to one, since they were at least
$w^{.52}$ at entry. Observe that at the first split the process need
not be taken down to this range through a prescribed number of
reductions.

At this common scale use a large fixed $B_0$. If the count diameter
is $\le B_0\sqrt U$, discard the negligible duplicated case. For the
four distinct positions run ordinary planned blocks to target
$W+W^{.75}$ within bounded rounding. All final gaps are
$O_{B_0,J,\epsilon}(\sqrt W)$ except on probability $\le\epsilon$ by
marginal tails. These branches are ready for §6. When the diameter
exceeds $B_0\sqrt U$, take a largest sorted gap. An end gap permits
the singleton estimate in the limit $B_0\to\infty$. A middle gap
gives two pairs separated by at least $(B_0/3)\sqrt U$. In the
duplicated case these are the original two copies, up to negligible
mass by the cross gap and the same marginal bound. Thus each pair
contains two separated horizontal positions.

## 5. Last reduction at fixed ratios

The purpose of this reduction is to give the final two copies a large
but **bounded** multiple of the final square-root scale as their
difference. This permits a finite phase mesh independent of $W$.

In a middle-gap node at scale $U$, use the deterministic levels
$V_j=2^jW$, $J\le j<2J$. Target the planned reference height
$V_j+V_j^{.75}$ to within $O(1)$ at each cut in descending order, by
even lengths within the restart range. Choose one of the $J$ cuts
uniformly before the draws and finish at that cut. The same schedule
through it is used regardless of the selected index. At all cuts stop
if either internal gap exceeds $B\sqrt V$, with $V$ the planned
height and $B$ large fixed. On the event that cumulative errors stay
below $B_0\sqrt U/20$ the cross gap stays at least $B_0\sqrt U/5$.
The complementary probability is $O(e^{-cB_0^2})$. Thus stops cost
the singleton bound at a constant times $B$ when $B_0$ is
sufficiently large. As in §3, averaging the survivor alignment loss
over the $J$ specified cuts costs
$$
          O(B/J+e^{-cB^2})+o_W(1).
$$
The geometric sum argument applies to the full list of block cuts, of
length $O(J)$, including the $J$ specified cuts. This estimate needs
no uniformity of survival over the selected cut. Representatives are
again uniform within each pair.

Use the same rectangle argument for the retained law at each cut, now
with fixed parameters. Here are details to isolate which convergence
is needed.

1. Truncate the two representative centered counts at
   $C_\epsilon\sqrt U$ by their marginal tails at cost $\epsilon$.
   Use bins of width $\eta\sqrt{V_j}$ with $0<\eta<1$ fixed, rounded
   to integers. The number $m$ on either side is comparable to
   $C_\epsilon\sqrt{U/V_j}/\eta$. At fixed $J,\eta,\epsilon$ the
   retained cell masses are at most $C\eta^2 V_j/U$ up to $o_W(1)$ by
   §2 at fixed ratios. Indeed the retained cross gaps are nonzero and
   $O(U^{.60})$. They meet the replacement conditions of §2. We use
   only the one-sided bound on the retained submeasure.
2. Consequently while at least $\epsilon$ mass remains the support
   density is at least a constant $\rho_\epsilon>0$ independent of
   $J$. Choose $k=\lceil1/\epsilon\rceil$. Demand distance at least
   $4B'\sqrt{V_j}$ between any two same-side bins, with $B'>1$ fixed.
   The probability of a forbidden pair in the row draw is
   $O_{\epsilon}(k^2(B'+1)\sqrt{V_j/U})$, which is below
   $\rho_\epsilon^k/2$ for all sufficiently large $J$. Greedy column
   selection works by the same estimate. The positive rectangle
   decomposition and (9) therefore apply, with loss
   $O(\epsilon+\eta)$ for omitted mass, repeated bins and
   oscillation. They carry the true marginal histories exactly as
   before.
3. Every surviving child now has two copies of one pair, equal
   heights inside a copy, and count gap between copies in
   $[4B'\sqrt{V_j},C_{\epsilon,J}\sqrt{V_j}]$ in absolute value.
   Every height equals $V_j+V_j^{.75}+O_{B_0,J}(U^{.60})$ on retained
   paths. The latter error is $o(V_j^{.75})$ for fixed parameters.
   This is why the last reduction uses fixed ratios even though the
   earlier reductions use powers.

## 6. Terminal phase and the order of limits

All continuing nodes are now either four distinct positions near
$W+W^{.75}$, or two copies with the stated separated gap near
$V_j+V_j^{.75}$. Denote the corresponding level $W$ or $V_j$ by $D$.
Choose a uniform row as reference. Use the common independent fair
continuation of L14121 §5 until it crosses $D$. The other heights
change by the same amount and relative gaps are preserved. The
short-continuation comparison is marginal. Each actual starting
height differs from the selected reference by
$O_{\epsilon,J,B_0}(\sqrt D)$, so the same $O(D^{-.07})$ estimate
holds outside negligible count tails. At crossing the reference
height is $D+s$, $-1<s\le0$.

For clarity the fair law needed here is only an upper bound. Follow
the empirical measure on the four ancestral row histories from §3. On
each remaining branch the next fixed-length block of each row,
separately, consists of fair bits conditional on the full node. For
any finite prescribed binary string, the conditional expected fair
cylinder mass after revealing a block equals the current fair
cylinder mass. Here the cylinder mass is zero on incompatibility, one
if the string is already matched in full, and $2^{-l}$ if $l$ further
prescribed bits are needed. This holds for any predictable block
length. The representative replacement and (9) decrease its
expectation by marginal domination, since the test is nonnegative and
depends only on one row's past. The same holds at the terminal
uniform choice, and bounded stopping in the short continuation
follows by the same one-bit argument. Pad with fair bits. Thus the
resulting subprobability of infinite streams is dominated by the
ordinary fair law on every cylinder and hence on measurable sets. No
claim of fairness given survival, choice of copy or selected cut is
used.

The terminal height follows the actual cumulative bit sum of the
selected lineage, including at switches, because the chosen
representative supplies both the height and the ancestry. For each
possible $D$ ensure this is a first crossing. Through all power
reductions the margin is macroscopic compared with the retained count
deviations, even on intermediate block bit prefixes. In the first
ordinary phase the regular blocks have length $\sim w/20$ and end
well above $2U$. At the initial adjustment to $U$ discard the maximal
deviations already specified. In the last fixed-ratio schedule the
smallest planned margin is $D^{.75}+O(1)$ and the initial height
error is $O(U^{.60})$. Discard maximal count errors above $D^{.70}$,
costing $o_W(1)$ at fixed parameters. These restrictions concern the
actual row before its copies are made and are inherited by each copy.
Alternatively completed crossings before the extra continuation may
simply be discarded at this same cost. The final phase is therefore
bounded, separately for each of the finitely many $D$, by the first
fair crossing law from $N$.

Now fix $W$ and all parameters and take $N\to\infty$ first. As in
L14121 §5, the limsup of each remaining nonnegative continuous test
in $s$ is bounded by a constant times its integral. For moving
horizontal positions pass to a converging subsequence in their
compact ranges. Near-terminal count gaps range over a bounded
multiple of $\sqrt D$ with constants fixed before this limit. Round
on a mesh of size $\lceil\eta\sqrt D\rceil$ at integrated cost
$O(\eta+D^{-1/2})$ once. For the duplicate nodes round the one
difference between copies, keeping the two positions within each copy
at identical height and retaining modulus at least $2B'\sqrt D$. If
the selected row is the higher one, the lower height is
$D-\theta d+s$ for the rounded positive gap $d$, and the real phase
estimate in §1 uses this deterministic base. Subtract the small mean
for the distinguished product at each rounded gap before taking a
union over the meshes. Its cost is at most the uniform separated mean
error times the total mass, bounded by one. The centered integrated
tests are continuous at fixed parameters by integration over $z$ and
bounded convergence. Sum their absolute values over the fixed mesh,
possible assignments and possible $D$. Each Lebesgue phase integral
tends to zero by §1 as $W\to\infty$. All finite sums occur at fixed
$\epsilon,\eta,B,B',J,B_0$.

More explicitly choose $\epsilon,\eta$ small, $B,B'$ large to control
singleton and separated-mean errors, then $J$ large for the last
rectangles and $B/J$. Take $B_0$ sufficiently large at these fixed
values for the cross-gap tails and isolated stops. The limits in the
proof are $N\to\infty$ first and $W\to\infty$ second. There is no
multiplication of a qualitative singleton error by the number of
power reductions or a separated-mean error by the size of the phase
mesh.

This proves the four-row assertion.

## 7. Induction on the number of rows

We prove two assertions for every fixed $r\ge2$. Use the
normalized integral $R_r$ of the centered factors on $I$,
with heights $v_i=w+\theta g_i$, $g_0=0$ and integer $g_i$.
All $I+c_i$ stay in a fixed compact positive interval.
A separation of positions means $|c_i-c_j|\ge a$ for a fixed
$a>0$. A count gap means $|g_i-g_j|$. The component labels
are fixed and need not be distinct.

* For mutually separated positions and all initial $g_i=0$,
  $R_r=o(1)$ uniformly.
* For $r=2k$, take two copies of a list of $k$ mutually
  separated positions. In each copy allow count diameter
  $O(\sqrt w)$. Suppose the smallest gap between copies
  divided by $\sqrt w$ tends to infinity and the largest
  gap between copies is at most $w^{.55}$. Then $R_r=o(1)$.
  Corresponding positions can carry different labels.

The second assertion allows arbitrary sequences with these
bounds. At a fixed bound on the two internal diameters in
units of $\sqrt w$, it is equivalent to a uniform assertion.
The limsup of the supremum of $|R_r|$ with minimum cross gap
at least $B\sqrt w$ tends to zero as $B\to\infty$. This follows
by choosing a violating sequence if the uniform assertion fails.

At $r=2$ the second assertion is the separated pair estimate
of L14121 §3, including coincident positions. The first
assertion for $r=2,3$ follows from L14121 §5. The real
integral argument there allows real shifts. Translate the
first position to zero and handle a moving interval by
passing to a subsequence with converging endpoints. Moving
an endpoint by $\epsilon$ costs $O_I(\epsilon)$.

### A smaller group of rows

Fix $r\ge4$ and suppose the assertions hold at all smaller
orders. We first prove a stopping estimate. Suppose the
count diameter is $O(w^{.60})$ and there is a set $S$ of rows
at mutually separated positions with $0<|S|<r/2$ such that
$$
       \min_{i\in S,\ j\notin S}|g_i-g_j|/\sqrt w\to\infty .
$$
Then $R_r=o(1)$ without restrictions on the remaining position
differences. As above this gives a uniform limsup tending to
zero as the lower threshold on the normalized gap grows.

Pass to a subsequence on which each normalized gap has a
finite limit or tends to infinity. Finite limiting distance
is an equivalence relation. Call its classes groups. The set
$S$ is a union of groups. We argue by descending induction on
their number $m$, allowing diameter $O(w^{\beta_m})$ where
$$
                  \beta_m=.60+m/(200r)<.61 .
$$
For $m=r$ the separated normal comparison of §1 applies.
As in L14121 §§1 to 3 the fixed number of rows only costs
a sum of marginal errors and a fixed power for the number
of count vectors in the restart. The normal comparison on a
sublist uses pairwise estimates only within that sublist.

For $m<r$ take the deterministic blocks down to planned
height $\delta w+O_\delta(1)$ for fixed small $\delta>0$.
The cumulative centered counts in the rows are
$O_{\Pr,\delta}(\sqrt w)$. The terminal reference height is
asymptotic to $\delta w$ in probability and distinct old
groups remain separated in terminal square-root units in
probability. All restart errors tend to zero at fixed $\delta$.

The contribution in absolute value when some old group's
terminal diameter exceeds $H\sqrt{\delta w}$ tends to zero
as $H\to\infty$, uniformly in the choice of fixed small
$\delta$ after the limsup in $w$. Otherwise take $H_n\to\infty$
and corresponding $\delta_n$, then choose $w_n$ sufficiently
large for each fixed $\delta_n$. Outside probability tending
to zero all old intergroup distances exceed $n$ in terminal
square-root units, the reference height $w'_n$ is asymptotic
to $\delta_n w_n$ and the diameter fits $(w'_n)^{\beta_{m+1}}$.
The last bound uses $\beta_{m+1}>\beta_m$ and the order of
choices. There would be terminal configurations with these
bounds, a large internal diameter and $|R_r|$ bounded away
from zero. Pass to a subsequence as before. No groups combine
and at least one splits. The set $S$ still qualifies, contrary
to the induction for more groups.

On the remaining event choose one fixed representative in
each group. Round the signed terminal count offsets from it
to multiples of $\lceil\epsilon\sqrt{\delta w}\rceil$.
The integrated modulus of L14121 §1 costs $O_r(\epsilon)+o(1)$
once. Take absolute integrals, sum over the rounded tuples
and drop the events selecting them. There are
$O_r((1+H/\epsilon)^r)$ tuples independently of $\delta$.
Now use independent normal variables for the representative
centered counts divided by $\sqrt w$. The integrated test
comparison of L14121 §3 works for this projection, including
the finitely many other factors using each representative's
shift with fixed offsets. No normal comparison conditional
on the rounded tuple is needed.

Choose a whole group of size $l\le |S|$ in $S$. Hold the
other representatives fixed and write $P_Z$ for this group's
product with normal shift $\lfloor Z\sqrt w\rfloor$ in count
units. Let $Q$ be the product outside it. As in L14121 §4,
choose the sign separately at each $Z$ and apply
Cauchy–Schwarz on $I$ with normalized measure. For independent
copies $Z,Z'$ this gives
$$
  (\mathbb E_Z|\langle P_Z,Q\rangle|)^2
    \le \mathbb E_{Z,Z'}|\langle P_Z,P_{Z'}\rangle| .
$$
The factors of $P_Z$ are centered individually. We need no
mean estimate for their product.

The right side tends to zero as $w\to\infty$ and then
$\delta\downarrow0$. Indeed in either copy the diameter is
$O_{H,\epsilon}(\sqrt{\delta w})$. On a fixed normal box the
first height is asymptotic to $\delta w$ and the maximum gap
fits $(\delta w/2)^{.55}$ eventually at fixed $\delta$. The
variance of each normal is $(1-\delta)/(4\gamma)$, so by the
bounded density of the difference, the probability of any
cross gap at most $L\sqrt{\delta w}$ is
$O_r(L\sqrt\delta+w^{-1/2})$ for fixed $L>1$. On the complement
use the uniform form of the second assertion at $2l<r$ with
threshold $L/2$. Take $w\to\infty$, then $\delta\downarrow0$,
then $L\to\infty$, and remove the normal box. This works for
each of the bounded number of tuples at fixed $H,\epsilon$.
Let $\epsilon\downarrow0$ and $H\to\infty$. This proves the
stopping estimate.

### Entering a balanced split

For the first assertion start with all heights $w$ and run
the first stop of §4. At a diameter stop the largest gap in
sorted order exceeds $w^{.53}/(r-1)$, using $w$ now for the
current height. It exceeds $w^{.52}$ eventually and the
diameter is at most $2w^{.53}$. At an unequal split the
smaller side satisfies the stopping estimate. At an equal
split use the two lists of $k=r/2$ rows for the reduction
of §3 while $w\ge(4U)^{1/.92}$. When $r$ is odd no equal
split occurs.

For the second assertion use the given two copies. If the
minimum cross gap $b$ is at least $w^{.52}$, the starting
bounds of §3 already hold. Otherwise the maximum is at most
$w^{.52}+O(\sqrt w)$ by the internal diameters. Use planned
blocks down to $w^{.95}+O(1)$, rounding cumulative durations
to even integers. Discard any row deviation exceeding
$\min(b/4,\sqrt w\log w)$ at any prefix. This costs $o(1)$
by the fair marginal maximal bound since $b/\sqrt w\to\infty$.
All restarts fit the exponent allowance and their errors
sum to $o(1)$. At arrival the cross gaps are at least $b/2$
and at most $w^{.52}+O(\sqrt w\log w)$. The height is
asymptotic to $w^{.95}$. Thus both bounds of §3 hold since
$$
             .95\cdot .52<.5<.52<.95\cdot .55 .
$$
As the initial height tends to infinity at fixed $U$, this
entry is eventually above $(4U)^{1/.92}$. The internal spread is
tested already at the initial cut of §3.

### Two lists of the same size

Here $k=r/2$ counts rows in one list, independently of the
rectangle size in §§3 and 5. In those sections replace each
pair product by the product of the $k$ factors in its list.
The two lists each have mutually separated
positions. Test both internal diameters at every cut.
If one exceeds $B\sqrt V$ at planned height $V$, its largest
internal gap is at least $B\sqrt V/(k-1)$. Either side of this
gap inside that list has fewer than $r/2$ rows. It is also
separated in count from the other list by the cross gap.
Use the smaller-group estimate there. In §3 the cross gaps
remain at least $w^{.52}/2$ under the deviation bound from
entry height $w$. The full diameter fits $O(V^{.60})$ since
$.55<.93\cdot .60$.

Sum the cut estimate over all internal pairs in each list.
Choosing one uniform representative independently in each
list, the integrated loss of replacing its heights by the
representative height has the bounds of §§3 and 5 up to a
constant depending on $r$. Keep the average in (8) signed.
For each entering configuration, cut and fixed choice of
representatives use a separate table. Only the two counts
of these representatives enter (7). Apply (9) to the two
list products. Each resulting configuration consists of two
copies of one list, with equal heights within each copy.
It still has $r$ rows. Its new cross gap in §3 fits the
next reduction as before. Thus no assertion at order $r$
is invoked by this step. The errors along a branch sum as
in §3. Stopped configurations are charged only once against
their mass.

At the adjustment to $U$ a duplicated configuration starts
with equal heights within each copy and cross gap at least
$w^{.52}$. The $O(\sqrt w\log w)$ deviations are smaller
than this gap by a factor tending to zero. Consequently,
outside negligible mass the largest gap at $U$ separates
the two copies and dominates every fixed multiple of
$\sqrt U$. In particular sorting does not put repeated
positions in a single list. The full diameter fits
$O(U^{.60})$ since $.55/.92<.60$.

For distinct positions at $U$, diameter at most $B_0\sqrt U$
leads to the final range at $W$ as in §4. Otherwise split
at the largest gap. An unequal split uses the smaller-group
estimate with threshold a fixed multiple of $B_0/(r-1)$.
For either kind of balanced split the initial gap is at
least $B_0\sqrt U/(r-1)$. In §5 discard cumulative count
deviations above
$$
                        B_0\sqrt U/(10r)
$$
in any row. This costs $O_r(\exp(-c_r B_0^2))$ and leaves
cross gaps at least $4B_0\sqrt U/(5(r-1))$. Thus the same
internal stopping estimate applies for $B_0$ sufficiently
large compared with $B$ at fixed $r$.

Use the common schedule through the uniformly chosen cut
of §5. The average alignment loss is
$O_r(B/J+\exp(-c_r B^2))+o_W(1)$. The projected normal
bound there still concerns just two representatives, one
from each list, before any selection of surviving counts.
The rectangle argument and (9) leave two copies of one list
with a common gap between copies in the prescribed range
$[4B'\sqrt{V_j},C_{\epsilon,J}\sqrt{V_j}]$.

### First crossing and centering

Attach to each initial row its starting height $v_i$. If
a representative supplies a height to another row, transfer
its initial height and entire bit history with it. Then after
$t$ bits the height on each such history is exactly
$v_i+\theta J_t-t$ for its initial index $i$. At a bin draw
use the original marginal law of that history given the bin.
The table after omissions has at most the original marginal
mass in every bin. In (9) each side has weight $1/2$, and its
two independent copies each carry half the empirical mass.
Averaging the uniform choice in the old list gives coefficient
at most
$$
                 \frac12\left(\frac12+\frac12\right)\frac1k
                     =\frac1r
$$
per old row for every nonnegative test of one such history.
Deleting repeated bins only decreases the expectation.

In particular fix a possible terminal level $D$ and a
nonnegative continuous test of its first crossing phase.
For a given history average the test over fresh fair bits
after the prefix, retaining the first crossing if it has
already occurred. The empirical mean of these averages
is preserved in expectation by each predictable block
before omissions, by marginal fairness. It can only decrease
in expectation at a replacement as just shown. This also
works for the uniform terminal choice of reference and the
bounded short continuation of §6. Premature crossings cost
$o_W(1)$ as there. For this check one can use the common
deviation cutoff $W^{.70}$ across the final schedules since
$U/W$ is fixed and the smallest planned margin is at least
$W^{.75}-O(1)$. The preliminary descent for duplicated
positions stays above all these levels on retention.

Hence the unnormalized phase measure at each $D$ is bounded
by the equal mixture of the fair first-crossing laws from
the $r$ initial heights. All of them tend to infinity.
At fixed $D$ the comparison with Lebesgue measure in
L14121 §5 is uniform in the initial phase. There is no
conditioning on the selected level, gap or initial row.

For the distinct positions near $W$ use the order $r$
phase estimate of §1. At $D=V_j$ group the two vertical
factors at each of the $k$ distinct positions. Round the
one positive gap $d$ in count units as in §6, keeping
$d\ge2B'\sqrt D$. The lower base height before adding the
phase is $V=D$ if the lower copy supplied the reference,
and $V=D-\theta d$ otherwise. At one distinguished position
subtract the mean through $\lfloor2^V\rfloor$ of
$$
                          f(n)f'(3^d n)
$$
for its two centered labels in increasing height order.
Do this for the selected rounded gap **before** dropping
the selecting event. By §1 the means cost at most their
uniform separated pair bound times the total retained mass.
This mass is at most one. The cost tends to zero as $B'$ grows
after the height limits. The remaining absolute integrals
can be summed over the levels, assignments and rounded
gaps. There are only finitely many at fixed parameters,
since every position and label comes from the original
list. The order $k$ phase estimate of §1 applies to the
distinguished centered product with the other products
bounded. Moving positions are handled by a converging
subsequence as in §6.

Choose the mesh losses small, then $B,B'$ large, then $J$
large and finally $B_0$ large as in §6. At these fixed
parameters let the initial height tend to infinity first
and $W$ second. This proves both assertions by induction.

Finally take $w=\log_2 X$, $c_i=h_i/X$ for integer shifts
and $x$ uniform in $XI\cap\mathbb Z$. The shifts are exact
on each full input cell. The end cells and normalization
cost $O_I(X^{-1})$. Expanding products of indicators uses
the first assertion on each sublist of size at least two
and the marginal densities on singletons. A finite set of
components of mass at least $1-\epsilon$ loses at most
$r\epsilon+o(1)$ under either law by the marginal densities.
Letting $\epsilon$ decrease proves
$$
 d_{\rm TV}\big(\mathcal L((C(x+h_i))_{i<r}),\mu^{\otimes r}\big)
                         =o(1)
$$
uniformly for the stated compact ranges and
$|h_i-h_j|\ge aX$ for $i\ne j$.

## 8. Entropy given a residue

Use the shortcut $T(2n)=n$, $T(2n+1)=3n+2$. Write $C(x)$ for
the component under eventual meeting at possibly different dates.
Let $\mu=(p_C)_C$, where $p_C$ is the natural density of $C$.
Take $x$ uniform on $S=XI\cap\mathbb Z$ for a fixed compact
interval $I\subset(0,\infty)$ of positive length. Put $L=|S|$. Use
entropy $H$ in nats, with $0\ln0=0$. Let $h_m$ be the expected
entropy of the empirical law of $m$ independent draws from $\mu$.

We prove (2) from (1). In this section only write $L=dQ+r$,
$0\le r<Q$, and omit terms of zero weight. The mutual
information equals $H(\mu)$ minus the model in (2) up to
$o(1)$, by the entropy tail bound below.

**Entropy tails.** Let $P(x)$ be the state at the first minimum
of $2^{j/128}T^j x$ over $j\ge0$. A head satisfies $P(z)=z$.
By L13778, The law of tilted minima, (a) and (b), the head law
for uniform starts through $X$ tends in total variation to
$\pi$, whose image under $C$ is $\mu$. Subtracting initial
intervals gives the same convergence on $S$.

L13814, Strict arrivals in progressions, proof §6, gives
$P(2x)=P(x)$, the bound $O(Y/z)$ on odd starts through $Y$
with head $z$, and, by (11) there,
$$
             \sum_{z>Z,\ P(z)=z}1/z\ll Z^{-\beta}
$$
for some $\beta>0$. Sum over the initial powers of two at
$Y=X\sup I$ to get $\Pr(P(x)=z)\ll_I1/z$. Thus the entropy
contribution of heads above $Z$ is $O_I(Z^{-\beta}\ln(2Z))$,
by summing dyadic intervals and using monotonicity of
$-u\ln u$ near zero. This holds also for $\pi$. In particular
$H(\mu)<\infty$.

Keep the components containing a head at most $Z$ and give all
others a single label. The entropy lost, even when conditioning
on the residue variable, is at most the unconditional entropy
of the original label given the new one. This is bounded by
the head tail contribution above, since on the discarded event
the head determines the original label. The same bound applies
to $h_m$ uniformly in $m$. Indeed draw independent heads of law
$\pi$ and choose a uniform slot. Conditional on the list, the
slot's label has the empirical law. Its unconditional head law
is $\pi$. Finite truncation now gives $H(C(x))\to H(\mu)$ and,
by the law of large numbers, $h_m\to H(\mu)$ as $m\to\infty$.

**Class sizes.** With $s=\min S$ the least representatives
are $s+t$, $0\le t<\min(Q,L)$. For $t<r$ the class size is
$d+1$, otherwise $d$. Each class of size $m$ has weight $m/L$.
Given the size, the representative is uniform on a consecutive
interval. The conditional entropy averages the empirical
entropy of the lists of labels at $s+t+iQ$, $0\le i<m$.

The product comparison applies also on moving intervals of
at least $\epsilon L$ representatives for fixed $\epsilon>0$.
Indeed pass to convergent normalized endpoints on a subsequence.
Replacing that interval by the dilation of its limit changes
the uniform law by $o(1)$ in total variation. For a fixed
finite truncation only finitely many label tuples enter at
each fixed order.

If $Q/L\ge\rho>0$, then $m\le1+1/\rho$. For each size with
at least $\epsilon L$ representatives, apply the comparison
to all $m$ positions, whose separations are at least $\rho L$.
The two possible shorter intervals have total weight at most
$2(1+1/\rho)\epsilon$ and the entropy is bounded by
$\ln(1+1/\rho)$. Let $\epsilon$ decrease to zero and remove
the truncation. This proves the formula in this range.

If $Q/L\to0$, fix a label of the truncated law with limiting
probability $p$ and write $f$ for its indicator minus $p$.
Let $\eta$ be its fraction in the observed class. With $m(n)$
the size at $n$, $|1-m(n)Q/L|\le Q/L$. Hence
$$
 \mathbb E(\eta-p)^2
 =\frac Q{L^2}\sum_{|j|Q<L}
    \sum_{n\in S\cap(S-jQ)}f(n)f(n+jQ)+O(Q/L).
$$
Shifts $|j|Q<\epsilon L$ and overlaps of length below
$\epsilon L$ cost $O(\epsilon+Q/L)$ together. The remaining
inner sums are $o_\epsilon(L)$ uniformly by the pair comparison.
Thus each fraction tends to its limiting probability in mean
square. Continuity on the finite simplex and the tail bound
give the limit $H(\mu)$, also the model limit since $d\to\infty$.
Every sequence of moduli has a subsequence in one of these
two regimes. This proves uniformity.

**Recovery.** For each fixed $m$ take $Q=\lfloor L/m\rfloor$.
Eventually $d=m$ and $r<m$, giving limit $h_m$. Put
$s_j=\sum_C p_C^j$ and let $a_j$ be the $j$th forward
difference of $t\ln t$ at zero. Each occupancy $B_C$ is
binomial with parameters $m,p_C$, so
$\mathbb E\binom{B_C}j=\binom mj p_C^j$. Expanding
$B_C\ln B_C$ in binomial coefficients and summing gives
$$
 m(\ln m-h_m)=\sum_{j=2}^m\binom mj a_j s_j .
$$
For $j\ge2$, use
$\ln t=\int_0^\infty(e^{-v}-e^{-tv})\,dv/v$ for $t>0$.
Multiply by $t$, set the zero term to zero and difference.
The linear term cancels, giving
$$
 a_j=(-1)^j j\int_0^\infty e^{-v}(1-e^{-v})^{j-1}\frac{dv}{v}
       \ne0 .
$$
Thus all $s_j$ are determined, with $s_1=1$. These are the
moments of orders $j-1$ of the probability
$\sum_C p_C\delta_{p_C}$ on $[0,1]$. Polynomial approximation
determines this measure. Its mass at each $p>0$ divided by $p$
is the number of components of density $p$.
