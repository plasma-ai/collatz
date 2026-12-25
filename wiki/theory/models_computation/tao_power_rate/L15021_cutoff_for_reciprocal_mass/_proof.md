---
name: theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_proof
desc: |
  On each binary block the coupling locates the time of
  the odd return. Sum against the reciprocal weight, keeping
  component labels, and estimate the missing normal tails.
tags: []
sources: []
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_proof

***

For [[theory/models_computation/tao_power_rate/L15021_cutoff_for_reciprocal_mass/_index|L15021]]
write $H_j$ for the number of shortcut steps to the $j$th odd
return and $J_s$ for the number of odd departures before time $s$.
Thus $H_j\ge s$ exactly when $J_s\le j$ for odd starts. Put
$\gamma=1-\theta/2$.

## The tails

In a block $2^b\le x<2^{b+1}$ the reciprocal weight of any bad
set is at most twice its probability for a uniform start through
$2^{b+1}$. Take $b^{1/3}\le D\le b$. The count estimate in
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_proof|the coupling proof]]
gives
$$
 |J_s-s/2|\le D/16\qquad(0\le s\le5b/2)
$$
except for weight $O_A(b^{-A})+O(\exp(-cD^2/b))$. Indeed stop
the fair walk at $b/4$. By the maximal inequality for sums of fair
bits, deviations above $D/32$ cost the exponential term. Otherwise
the walk stays above the stop since $1-5\gamma/2-\theta/32>1/4$,
and the count error $O(b^{1/4})$ fits the other half of the
allowance. The logarithmic height is at least
$b-s+\theta J_s>b/3$, so the correction from the odd steps in
this range is $O(b2^{-b/3})$.

Take $32\le R\le n^{1/6}$. For $n+R\sqrt n\le b<3n$, put
$D=b-n$ and $s=2n+\lfloor D/2\rfloor$. Then $J_s>j_2$, so
$H_{j_a}\le s$ and $S^{j_a}x\ge(3/2)^n2^{D/2}>Y$. For $b\ge3n$
a retained target forces $H_{j_a}>b$ since $Y<3^n$ for large
$n$. Thus $J_b\le j_2$. The first $b$ bits on a complete block
are uniform. The two branches give this by induction since adding
$2^{b-1}$ to a start preserves the first $b-1$ bits and changes
the next. Markov's inequality on $2^{-J_b}$ bounds the weight by
$2^{j_2}(3/4)^b$, summably small.

For $w/2\le b\le n-R\sqrt n$, put $D=\min(b,n-b)$ and
$s=2b+\lfloor D/2\rfloor$. Now $J_s<n$ and $s-J_s\ge b+D/8$.
Consequently
$$
      T^s x/(3/2)^{J_s}\le 2^{1-D/8+o(1)}.
$$
Each odd departure multiplies the site plus one by $3/2$.
An even departure decreases it. Thus $S^{j_a}x+1\le(3/2)^{j_a}$
eventually. For $b<w/2$ use $(3/2)^{j_a}(x+1)\le Y$ directly.
Both endpoint masses then stay in the same component and cancel
after projection.

The exceptions on both sides cost
$O_A(n^{-A})+O(\exp(-c'R^2))$ after summing over blocks and
dividing by $w$. Below $n/2$ the exponential term is $O(e^{-cb})$,
and above it we sum a Gaussian tail on a mesh of size $1/\sqrt n$.
The high side estimate holds before projection.

## At the transition

If $(b-n)/\sqrt n\to z$ in a compact interval, take uniform
positive starts through $2^v$, $v=b+O(1)$. For $s=2j_a+O(\sqrt n)$
the fair count differs from $J_s$ by $o(\sqrt n)$ in probability.
The original and restarted starts are in the same component on
success. Conditional on all fair bits the restart is uniform
through $2^{v_\tau}$, $v_\tau>b/4-1$, before conditioning on
success. By the limiting law of L14130, its component distribution
converges in total variation to $(d_C)_C$. Thus the standardized
count tends to a standard normal jointly with an independent
component.

Subtract even starts using $J_s(2x)=J_{s-1}(x)$ and invariance.
Subtract prefixes to obtain each fixed relative subinterval of
the block. Approximate the reciprocal weight by step functions
there. The count test for $H_j$ shows that $(H_j-2j)/\sqrt{2n}$
has the same independent normal limit. The correction estimate
gives $\log_2 S^j x=\log_2 x+\theta j-H_j+o(1)$ in probability.
For $j=j_a$ the retained vector of block masses by component
therefore tends in first norm to
$$
       \tfrac12(\ln2)\Phi((c_a-z)/\sqrt2)(d_C)_C.
$$
One can keep finitely many components with arbitrarily large
total density. The sequence argument gives uniformity on compact
intervals. Subtracting the endpoint values and summing up to $t$
gives the integral for $G_a$ by exchanging integration in $z$
and in the center $u$. A partial block costs $O(1/w)$ and the
two tail estimates give uniformity over $t$.

By L15020 the uncut total tends to $\kappa=\tfrac12\ln(4/3)$.
The function $G_a$ increases strictly from zero to $\kappa$.
Thus vanishing error requires $t\to+\infty$.
The high-side estimate proves sufficiency.

## Relative error

Suppose $t\to+\infty$, $t=O(\sqrt{\ln n})$. For fixed large $K$
consider blocks with $0\le z=(b-n)/\sqrt n\le K\sqrt{\ln n}$.
Put $s=\lfloor b+\theta j_a-\log_2 Y\rfloor$. Then
$s=2j_a+(z-c_a)\sqrt n+O(1)$. For odd starts the retained event
lies between $J_{s+3}\le j_a$ and $J_s\le j_a$ except for weight
$O_A(n^{-A})$ for every $A$. Use the height bound with $D=b$,
which ensures $H_{j_a}\le5b/2$ as well.

For each prefix through $u2^b$, $1/2\le u\le2$, the two fair
binomial comparisons have standardized thresholds differing
from $(c_a-z)/\sqrt2$ by $O_K(n^{-1/4})$. The relative error
against $\Phi((c_a-z)/\sqrt2)$ tends uniformly to zero.
Indeed apply Stirling's formula within $H\sqrt{\ln n}$ standard
deviations with $H$ sufficiently large in terms of $K$. The mesh
times the normal density approximates each binomial mass with
relative error $o(1)$ by the central expansion, since
$\sqrt{n\ln n}=o(n^{3/5})$. Tails beyond this range are negligible
by exponential bounds and the retained probability is bounded
below by an inverse power. Threshold shifts cost a relative
$o(1)$ since $\Phi'(v)/\Phi(v)\ll1+|v|$.

The same comparison applies with time decreased by one. Thus
subtraction for odd starts and each fixed positive relative
interval still gives relative error $o(1)$. Step approximation
gives block mass asymptotic to
$\tfrac12(\ln2)\Phi((c_a-z)/\sqrt2)$. The omitted mass at date
$j_a$ divided by $w$ is asymptotic to $\tfrac12(\ln2) F_a(t)$,
where
$$
 F_a(t)=\int_t^\infty\Phi((c_a-z)/\sqrt2)\,dz
 \sim\frac2{\sqrt\pi}\frac{\exp(-(t-c_a)^2/4)}{(t-c_a)^2}.
$$
For the equivalent write the integral as
$\sqrt2\int_0^\infty u\Phi'(u+(t-c_a)/\sqrt2)\,du$
and scale $u$ by $\sqrt2/(t-c_a)$. The omitted tail beyond
$K\sqrt{\ln n}$ costs $o(F_a(t))$ by the high-side estimate
for sufficiently large $K$. Monotonicity bounds the partial
block and mesh errors by $O(\Phi((c_a-t)/\sqrt2)/w)=o(F_a(t))$.

Now $F_a(t)=o(F_{a+1}(t))$. Squeezing the norm between the
difference and sum of the omitted masses divided by $w$
gives the claimed asymptotic and the necessary condition for
arbitrary inverse powers. Sufficiency follows by taking
$R=\min(t/2,n^{1/6})$ in the high-side estimate.
