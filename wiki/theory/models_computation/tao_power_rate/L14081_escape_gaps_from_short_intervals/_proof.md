---
name: theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_proof
desc: |
  Identify the phase law, subtract interval profiles and read off the gap lengths.
tags: []
sources: []
created: 2026-12-17T21:31:32Z
updated: 2026-12-17T21:31:32Z
---

# theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_proof

[[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14081_escape_gaps_from_short_intervals/_index|notation of the statement]].
Write $\phi$ for the standard normal density and use ordinary
length on the circle of length $a$.

## The mark at the starting integer

By [[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
each $K_C$ is null and $\sum_C u_C<\infty$. The bound in
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
on every prefix gives $0<u_C\le\ln(29/20)<\ln(3/2)$.
Here and below $C$ runs over escaping components.
Each has $d_C>0$ by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at precision zero applied to an odd unit.

The reciprocal sum over sites above $Y$ on a single escaping
ray is $O(Y^{-c})$ for an absolute $c>0$. Indeed in
$[2^k,2^{k+1})$ the sites with more than $0.6k$ odd steps
in the next $k$ save a power by parity coding and the binomial
tail. Each remaining site maps in $k$ steps to at most
$3\cdot3^{0.6k}$ by the affine formula, and these images are
distinct on the ray. Sum the resulting geometric bound.

For uniform starts through a growing cutoff, conditional on $C$,
$s(x)$ tends in law to some $\nu_C$. To see this, stop at the
first site of the tilted set of
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
with $[1,Y]$ adjoined. That site determines the component and
approximates the mark by its own mark to $O(Y^{-c})$. Its law
converges in total variation for each fixed $Y$. Testing against
Lipschitz functions and increasing $Y$ gives the assertion on a
compact interval. Subtract the initial intervals at fixed
multiples of $X$ to get limiting independence of the mark and
$x/X$ on the sampled intervals. Weighting by $X/x$ preserves
this independence.

The support of $\nu_C$ is exactly $K_C$. The first odd part
tends to infinity in probability since each fixed one occurs
$O(\log X)$ times. Removing the corresponding summand leaves
the mark of an odd unit. Conversely each odd unit $y$ in $C$
has infinitely many odd unit parents $(2^j y-1)/3$, using
$2^j y\equiv4\bmod 9$. Only finitely many such parents can
be visited by the paths from $[1,Y]$, since $y$ cannot repeat.
Visitors to another parent have positive lower density by
L13782. All odd departures before reaching $y$ along this
route exceed $Y$. Indeed any visit to $[1,Y]$ before the
parent would put the parent on one of the excluded paths.
Between the parent and $y$ there are only halvings.
Thus the mark differs from $s(y)$ by $O(Y^{-c})$. Applying
weak convergence to closed neighborhoods and then taking $Y$
large proves the support claim. Both zero and $u_C$ belong
to it, using the tail along any ray for zero.

## Counts at a fixed threshold

For a limiting log density $f$ of $\ln(x/X)$ on $[0,a)$
extend it periodically. For harmonic intervals use
$\mathbf1_{[0,L)}/L$. For the uniform part of the mixture use
$e^r\mathbf1_{[0,L)}(r)/(e^L-1)$ with $L=a-\delta$.
Put
$$
 B_v(p)=\sqrt{2[\ln(\phi(0)p/v)]_+}\quad(p>0),\qquad B_v(0)=0.
$$
We claim
$$
 H(v)=\frac1a\sum_C\int_0^a B_v(F_C(w))\,dw,\qquad
 F_C(w)=a d_C\int f(w-s)\,d\nu_C(s).                           \tag{4}
$$

Here are the details of the change of sample in the
[[theory/models_computation/tao_power_rate/L14079_two_ranks_of_the_endpoint_histogram/_proof|proof of L14079]].
For uniform $x$ in $(Xe^r,Xe^t]$ subtract the first-site
laws through the two endpoints in its (4) before counting.
The new kernel is
$$
 \frac{e^t K(h,w-t/\ln2)-e^r K(h,w-r/\ln2)}{e^t-e^r}.
$$
At fixed endpoints the rounding error is $O((1+R)/X)$
in the norm of its (1). For the harmonic law integrate the
initial laws $P_r$ through $Xe^r$ by partial summation,
getting $(P_L-P_0+\int_0^L P_r\,dr)/L$ to this same accuracy.
Indeed the coefficients before rounding use the endpoint
counts divided by $Xe^r$, with total rounding error $O_L(1/X)$
in absolute mass. The error estimate in L14079 (4) is uniform
in $r/\ln2\in[0,\theta]$. Mixtures combine linearly.
The resulting kernels are continuous and bounded by a fixed
multiple of the limiting first-site weights. For any fixed positive tolerance, the upper bound on scaled
mass before first entrance outside finitely many sites follows
from L14079 (2) by domination by the harmonic law on $(X,3X]$.

For a representative $x_C$ write $\lambda(x)=p-q$ if
$T^p x=T^q x_C$. By nonrepetition this is well defined.
At first site $h$ and date $m$, $\lambda(x)=m+\lambda(h)$.
Thus the component profile in L14079 (6) is the limiting
density of $\lambda(x)-b\bmod\theta$ on $C$, relative to
uniform phase, without dividing by $d_C$. Indeed sum the
first-site formula against any continuous phase test, using
irrational rotation under the Gaussian weights and then
exhausting the first sites. With $Q(x)=xe^{s(x)}$ we have
$Q(Tx)=3^{x\bmod2}Q(x)/2$. Therefore
$$
 (\lambda(x)-b)\ln2+\ln Q(x_C)
 \equiv \ln(x/X)+s(x)\pmod a .
$$
Independence gives exactly $F_C$ in (4) after this rotation
and rescaling, up to null sets. L14079 (6) now gives (4)
since the Gaussian length on the negative half-line is $B_v$.
In detail one first retains finitely many first sites. Periodic
paths from them cost finitely many sites. Omitted mass $\epsilon$
affects at most $(\epsilon+o(1))R/\eta$ sites above a scaled
error $\eta$. Exhaust the list before letting $\eta$ decrease
to zero. Only finitely many components occur near any positive
threshold since $\|F_C\|_\infty\ll_f d_C$, and each equality
set has area zero by fixing phase first.

## Two subtractions

At the calibrated threshold for $J_L$, replace $F_C$ in (4)
by $d_C\nu_C((w-L,w])$ and use threshold $v$. Compare this
with $d_C\mathbf1_{[0,L)}(w)$, whose integral after applying
$B_v$ is $L B_v(d_C)$. These comparisons sum to $L H_a(v)$.
The profiles agree outside $[0,u_C]\cup[L,L+u_C]$ up to
endpoints. There is no wrap since $L+u_C<a$.

The first profile is positive on $K_C+[0,L]$ up to null
sets. Indeed the open moving interval must meet the support,
apart from the null boundary translates. Each gap leaves
$(\ell-L)_+$ uncovered in $[0,u_C+L]$. Since $K_C$ is null,
the length covered is $L+\sum_{\ell\ {\rm in}\ C}\min(\ell,L)$.
For bounded nonnegative $p$, $B_v(p)/D(v)$ stays bounded
as $v\downarrow0$ and tends to $\mathbf1_{p>0}$. After
subtraction the integrated difference is dominated by a
constant times $u_C$. This proves (1) by summation.

By the [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof|gap argument of L13827]]
with the signs reversed, the right end of each gap equals
$s(x)$ for one unit in that component. Its length is at most
$\ln(1+1/(3x))\le\ln(16/15)<A$ since $x\ge5$.
Thus $F(A)=F(B)=\sum_\ell\ell$ and extrapolating
the line through these two widths in (1) gives (2).
In fact components with $u_C\le L$ cancel in (2) at every
$v$. At any width $t\in[L,B]$ the central plateau contributes
$(t-u_C)B_v(d_C)$ and the two edge integrals are independent
of $t$ by translation.

## Integer recovery

Only finitely many lengths exceed any fixed positive bound,
so the one-sided derivatives follow term by term. For rational
$q=e^L$ list the positive units $x$ with $3x(q-1)\le1$.
At stage $n$ keep only those with distinct odd sites through
odd return $n$ and with $R_n(x)\ge q$ for the rational minimum
in [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (1)]].
Stop when the given count remains. Every eventually periodic
candidate eventually fails distinctness. For an escaping unit
$\ln R_n(x)$ decreases to its gap length or zero by that proof.
Genuine candidates survive including ties, and every false
candidate eventually fails. This proves termination. Every
escaping component has a gap by nullity and $u_C>0$. Run the
searches for successively smaller cutoffs in parallel with
testing the input for a repeat or a meeting with a recovered
unit. Exactly one of these outcomes occurs.

## The paired values

For the uniform part with $L=a-\delta$ write $U_C$ for
the amplitude in (4). Its positive set has length
$\min(a,L+u_C)$ because the two extreme translates overlap
before projection and the support lies between them.
Off $K_C\cup(K_C+L)$ modulo $a$, a closed null set,
$U_C(w)$ is locally a constant times $e^w$ in a lifted
coordinate. The indicator and the branch of the exponential
for each translate are locally fixed there. Hence every
positive level has measure zero, by the countably many
complementary intervals.

For the mixture the amplitude is $(d_C+U_C)/2$.
The increment of $B_v(p)$ from lowering $v$ to $ve^{-\epsilon}$,
divided by $\sqrt{2\epsilon}$, lies in $[0,1]$ and tends
to the indicator of $\phi(0)p=v$. At $v=v_d$ only finitely
many components can contribute locally. The only level of
positive measure occurs where $d_C=d$ and $U_C=0$.
Its length is $(\delta-u_C)_+$. This proves (3).
At $\delta=2/5$ every $u_C$ lies strictly below $\delta$.
Thus the positive values in (3) identify all densities.
For each such density the right slope minus the left slope
at $u$ gives the multiplicity of $(d,u)$.
