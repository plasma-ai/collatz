---
name: theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof
desc: |
  Lift two signed prefixes, remove one progression for each
  pair of partners and use the separated scales lemma at zero
  translation. Distinct parents characterize first meetings at
  8. The variation of the right height gives the delay law.
tags: []
sources: []
created: 2026-12-22T23:09:25Z
updated: 2026-12-22T23:12:50Z
---

# theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_index|L14216]]
and write $\log=\log_2$. We assume the finite-place rational
Subspace Theorem at $\infty,2,3$ in the progression and separation
estimates below. Only two right inputs at a time will be compared.

## The two prefixes

Extend the shortcut rule to signed integers for this calculation.
Let $J_j(a)$ count odd departures in the first $j$ steps from $a$.
For integral $v$ and $0\le j\le h$,
$$
 T^j(a+2^hv)=T^ja+2^{h-j}3^{J_j(a)}v.                         \tag{1}
$$
Indeed, before step $h$ the displacement is even, so each step
divides it by two and each odd departure also multiplies it by
three. Direct iteration gives
$$
 (T^{15}(-241),J_{15}(-241))=(-5,6),\qquad
 (T^{39}(-1445),J_{39}(-1445))=(-1,18).
$$
The lap $-5,-7,-10,-5$ has two odd departures. The site $-1$
is fixed. The [[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/evidence/_index|integer checks]]
include these four calculations.

Put $D=B-22-2m\ge2$. Then $x_m\equiv11\bmod18$ and
$y_m=2^{h_m+1}3^{D+1}z-1445$. After the first 15 steps on
the left there are $8+m$ laps. After the first 39 on the
right there are $1+3m$ further steps. Thus (1) gives
$$
 \begin{aligned}
 T^{h_m}x_m&=3^{D+22+2m}z-5=A,\\
 T^{h_m+1}y_m&=3^{D+1+19+3m}z-1=Y_m.
 \end{aligned}
$$
Increasing $m$ by one adds three steps and subtracts two
from $D$, so for $m<L$,
$$
 T^{18}x_{m+1}=T^{15}x_m=2^{h_m-15}3^{D+6}z-5 .
$$
The two signed trajectories are bounded. All displacements
through the prescribed endpoints are at least $z\ge Z$.
Consequently these positive prefixes avoid every fixed finite
set for all sufficiently large $L$, uniformly over $z,m$.
In particular $f(x_m)=f(A)$ and $f(y_m)=f(Y_m)$.

## The ordinary mean and the progression

Take a finite set $F$ containing all defects of $f$. Use the
completed label of
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_proof|L14137, proof §1]].
It gives the first site in $F$, including time zero, or on a
miss the component of the start as a separate type of label.
Two starts are in one component if their paths intersect at
possibly different dates. Until a first hit the value of $f$
is unchanged. Two paths missing $F$ that meet have equal
values. Thus $f$ is a bounded function of this countable label.
Its ordinary mean $\rho$ exists by the limiting mark law of
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]].
In particular the means of indicators of label sets are their
masses in `tracks_label_densities` of
`paper/parts/p02_two_starts/several_tracks.tex`.

Use $Q=3^B$ on the left and $Q=3^{B+m-2}$ on the right.
Set $X=QZ$ and $R=\log X$. The integer $n=Qz$ is uniform on
the multiples of $Q$ in $[X,2X)$. The left input at its cut is
$n-5$. For $m,m+d$ in the block with $d\ge0$, the right inputs
at their cuts are $n-1$ and $3^dn-1$, taking the right modulus
for $m$. We can replace $n$ in either experiment by a uniform
integer on the entire interval, at cost $o(1)$ in total variation
for the marks and the first dates of visiting 8, including misses.

Indeed choose
$$
 \frac{3\theta}{3\theta+\epsilon}<\beta<1,\qquad 0<\xi<1-\beta.
$$
Then $Q\le X^\beta$ eventually since $\log Q\le(3L+22)\theta$
and $\log Z=\lfloor\epsilon L\rfloor$. The modulus is a power
of three. The forms are positive on the interval and the largest
logarithm of a slope is at most $\theta W=o(R)$. Apply
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
at $p=\lceil(\log Q)/\gamma+R\rceil$. It keeps the site at $p$
and the first date and site in $[1,X^\xi]$, or an absence symbol.
For large $L$ this interval contains $F$ and 8. Read the mark at
entry or, if there is no entry, at the site at $p$. Continue from
the first entry to recover the first visit to 8, adding the entry
date. Absence of entry precludes a visit. These operations on
the records cannot increase the comparison error. All bounds
are uniform in the allowed indices. In particular
$\mathbb E_z f(A)\to\rho$ by subtracting ordinary prefix sums
at the ends of $[X-5,2X-5)$.

## The right average

Let $g=f-\rho$. Fix $0<\delta<1$ and take $\delta W\le d\le W$.
By the preceding comparison the centered product for this pair
has expectation
$$
 \mathbb E_z\,g(Y_m)g(Y_{m+d})
      =\mathbb E_n\,g(n-1)g(3^dn-1)+o(1),                     \tag{2}
$$
where $n$ is unrestricted in $[X,2X)$. Introduce a common
independent real $u$ uniform on $[0,1)$. For $i=0,d$ replace
$3^i n-1$ by $\lfloor3^i(n+u)\rfloor$. At fixed $u$ the
translation is $r=1+\lfloor3^iu\rfloor$, between 1 and $3^i$.

To control the replacement put $s=\lfloor R/2\rfloor$.
For equal slopes the event of agreement in site and odd count
at step $s$ depends only on the initial residue modulo $2^s$.
Indeed shifting both starts by $2^s v$ preserves both counts and,
when they agree, shifts their endpoints identically by (1).
On every complete period of $n$, the odd slope $3^i$ gives each
residue once. Apply the upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with count offset zero, intercept $r$ and duration $s$.
Including the incomplete period, the failure probability is
$$
 O\left(\frac{1+\sqrt{\ln(2+r/2)}}{\sqrt s}+\frac{2^s}{X}\right)
 =O\left(\sqrt{\frac{1+W}{R}}+2^{-R/2}\right)=o(1).
$$
Both starts are at least $X-1$, so through step $s$ all sites
are at least $(X-1)2^{-s}>\max(F\cup\{0\})$ eventually.
Agreement gives equal marks. Boundedness and integration in
$u$ therefore change (2) by $o(1)$.

Now $t=(n+u)/X$ is uniform by length on $[1,2)$. The estimate
we use is `lem_separated_scales` for `shifts_and_residues_real`
in `paper/parts/p02_two_starts/shifts_and_residues.tex`.
For fixed centered indicators $g_1,g_2$ of completed label sets,
take $I_0=[1,2]$ and translation zero. The lemma gives
$$
 \lim_{H\to\infty}\limsup_{w\to\infty}
 \sup_{H\sqrt w\le d\le 2w^{3/5}}
 \left|\mathbb E_t\,g_1(\lfloor2^w t\rfloor)
                   g_2(\lfloor2^w3^d t\rfloor)\right|=0,        \tag{3}
$$
with integral $d$. This also holds with both functions equal to
$g$. Approximate the bounded values of $f$ uniformly to within
$\eta>0$ by a finite linear combination of label indicators.
Centering increases the uniform error to at most $2\eta$.
Use (3) on the finitely many products and then let $\eta$ decrease
to zero.

Here $w=R=(3\theta+\epsilon)L+O(W+1)$, so
$\delta W/\sqrt R\to\infty$ and $W\le2R^{3/5}$ eventually.
Thus (3) applies uniformly to the rounded products in (2).
In the square of the average on any fixed relative subinterval
of positive length, the number of indices is comparable with
$W$. Ordered pairs with gap below $\delta W$, including equal
indices, contribute $O_{f,I}(\delta+1/W)$ after normalization.
The rest contribute $o(1)$ at each fixed $\delta$. Let $\delta$
decrease to zero. This proves the asserted mean square limit.

## Parents of 8

Write $V_a$ for the indicator of visiting $a$. Its only possible
defect is $a$. Its mean is the visitor density $\lambda_a$.
For $a=5,85$ it is positive by
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with ternary exponent zero. Both targets are odd and prime to
three, and odd returns are visits on the shortcut path. Since
$85$ leads through $128,64,32,16$ to 8,
$\lambda_{16}\ge\lambda_{85}>0$.

The only predecessors of 8 are 5 and 16. Neither occurs on the
tail $8,4,2,1,2,\ldots$, and 8 never recurs. Starts greater
than 8 first meet there exactly when they visit opposite parents.
A common site earlier on either path would have to precede 8
on both, and would give the same parent. The same parent itself
gives an earlier common site. Therefore for all large $L$
$$
 1_{E_m}=V_5(A)V_{16}(y_m)+V_{16}(A)V_5(y_m).
$$
The common left factors are bounded by one. Apply the mean
square limit to both right indicators on the full block and
then the left mean limit to obtain the stated fraction and its
expectation. The same argument works on every fixed relative
subinterval. Either conditioning event $V_a(A)=1$, $a=5,16$,
has probability tending to $\lambda_a>0$, so convergence in
probability persists under either conditioning.

## The two dates

For the unrestricted integer $n$ on $[X,2X)$ and $b=1,5$,
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
with target $\{8\}$ gives
$$
 \lim_{K\to\infty}\limsup_{X\to\infty}
 \Pr\left(\tau(n-b)<\infty,\
          |\tau(n-b)-R/\gamma|>K\sqrt R\right)=0 .
$$
Indeed subtract the two prefix counts through $2X-b-1$ and
$X-b-1$ and divide by $X$. The log sizes in the two Gaussian
bounds are $R+O(1)$ and both tails on hits tend to zero with
$K$. The single-form progression comparisons transfer this
estimate to $A$ and each $Y_m$, with $R=R_A$ and $R=R_m$
respectively. These heights are comparable to $L$ uniformly.
Add $h_m$ and $h_m+1$, since the initial segments avoid 8.
For a uniform index independent of $z$, restriction to $E_m$
retains tight errors on the $\sqrt L$ scale since its probability
tends to $2\lambda_5\lambda_{16}>0$. For the limits after
division by $L$, use $m/L\to1$ uniformly in the block and
$R_A/L\to2\theta+\epsilon$.

Finally condition on $V_a(A)=1$, and let $a'$ be the other
parent. The meeting fraction tends in probability to
$\lambda_{a'}>0$ on the block and on each fixed relative
subinterval. Dividing the count on each subinterval by the
total meeting count shows that $(L-m)/W$ among meetings has
empirical law tending weakly in probability to uniform on
$[0,1]$. It suffices to use intervals of a fixed finite grid
and then refine the grid.

After centering and division by $W$, the difference of dates is
$-\theta(L-m)/(\gamma W)$ up to the two time errors divided by
$W$. For every fixed tolerance the expected fraction of the
whole block meeting with an error above that tolerance tends
to zero, by the uniform-index bound and $\sqrt L=o(W)$.
This also holds under the stated conditioning. Markov's
inequality and the positive limiting meeting fraction give a
vanishing fraction in probability among meetings. Testing
bounded continuous functions, using uniform continuity near
the compact limiting interval, proves the claimed delay law.
