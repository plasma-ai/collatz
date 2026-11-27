---
name: research/spine_potential/fixed_source_phase_discrepancy/repairs
desc: "Exact failures delimit the ordered gcd, height-only moment, subcritical, and local induction repairs without excluding all fixed-source estimates."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# research/spine_potential/fixed_source_phase_discrepancy/repairs

***

These failures concern inputs to the
[[research/spine_potential/fixed_source_phase_discrepancy/_index|fixed-source argument]].
They do not refute its no-divergence target. Each leaves the actual
ordered carry recurrence as arithmetic structure not covered by the
counterexample.

## Ordered reduced payment

[[theory/models_computation/pair_trace/L7752_tight_record_reduced_payment/_index|The consecutive-tight-record repair is false]].
On $m=1087+2048k$, the record times 9 and 11 give payments
$66+124k$ and $75+139k$. Removing the gcd from the normalization
only restores the endpoint-height term
$\log(x_v-m)-\log(x_u-m)$; its cumulative bound remains unknown.
The increasing rational center magnitude does not restore monotonicity
of its reduced payment.

## A fixed-source countermeasure to the moment upgrade

The finite logarithmic estimate of
[[theory/models_computation/pair_trace/L7751_negative_carry_potential/_index|L7751]]
does not imply its critical moment using only real negativity, denominator
height, terminal coefficient tightness and fixed-source congruences.
Here is an explicit relaxed measure at the fixed source $m=27$.

Choose the infinitely many positive $o$ such that, with
$P=3^o$, $H=\lfloor\log_2P\rfloor$, and $Q=2^H$,
$1<P/Q\le3/2$. Put

$$
B=2^{H+6}-27P,\qquad z=-B/P=27-\frac{64}{P/Q},
$$

and give $z$ mass $2^{-H}$. These rational centers lie in
$(-37,-47/3]$, have reduced denominator $3^o$, and satisfy
$v_2(27-z)=H+6$. The mass and every polynomial moment of $H$ are finite:
$H$ grows linearly in $o$. So does the logarithmic potential, whereas
each atom contributes exactly 64 to the critical potential. That potential
therefore diverges. Deleting finitely many initial atoms also enforces
$B/P\le H/3$.

To justify infinitely many choices, $\log_2 3$ is irrational, and its
positive multiples meet any interval of positive length modulo one.
An elementary density proof is enough: pigeonholing many multiples gives
a nonzero rotation of arbitrarily small distance from an integer. Positive
multiples of that small forward or backward step form a mesh of
arbitrarily small spacing on the circle. Translating the construction
by any prescribed positive index yields a visit after that index.
Apply this to the interval $(0,\log_2(3/2))$.

The finite check $o\le300$ selects 176 atoms and gives critical potential
$11264=64\cdot176$. This is not a Collatz word measure. Its $o=1$
numerator is $B=47$, while the odd one-step carry is 1; all its affine
endpoints at 27 are 64. The independent affine data do not form one
orbit. Thus the counterexample defeats the relaxed scalar upgrade,
while an estimate using actual adjacent carry updates remains possible.

## Subcritical moments and sign controls

For the $3x-1$ cycle $5,7,10$, the coefficient height is $O(u)$ and
$v_2(x_u)\le1$. Its version of both series in L7751's decomposition is
finite for every $r<2$, by geometric summability. Its critical moment
is infinite because the source survives forever. Subcritical finiteness
alone therefore cannot provide a sign-blind critical passage.

The sharper
[[research/spine_potential/fixed_source_phase_discrepancy/abel_area|area and Abel bounds]]
also fail on this cycle. The first area failure is at $H=74$:

$$
3^{1825}>2^{2701}6^{74}.
$$

Put $\ell=\log(9/8)$ and $a=\log(3/2)$. Its exact infinite Abel mean is

$$
\frac{\ell\zeta^3}{1-\zeta^3}
+\frac{a(\zeta+2\zeta^2)}{1+\zeta+\zeta^2},
$$

which diverges as $\zeta\uparrow1$. The finite sum through $H=200$
at $\zeta=63/64$ already exceeds $\log6$ by more than $0.58564$.

For $5x+1$, source 7 first violates the area budget at $H=11$:

$$
5^{38}>2^{55}8^{11}=2^{88}.
$$

Its finite Abel sum through $H=22$, at $\zeta=7/8$, exceeds $\log8$
by more than $0.28684$. These are finite orbit statements; no divergent
$5x+1$ orbit is assumed. Their signs are certified by rational logarithm
enclosures in the retained evidence.

For this map the fair-reference mass itself fails to decay to zero.
Starting the fair coefficient walk at $z>1$, use $z^{-1/4}$.
Its one-step mean factor is
$(2^{1/4}+(2/5)^{1/4})/2<1$.
An exact elementary bound is
$2^{1/4}<119/100$ and $(2/5)^{1/4}<4/5$; their sum is less than two.
Stopping at the first dip gives probability of ever dipping at most
$z^{-1/4}$. After an initial odd step from one, $z=5/2$;
the fair survival probability is therefore positive. Its analogue of
$Z$ is infinite. This locates failure in the reference before any
actual-source transfer.

## Local height induction does not close the area budget

For a tight block $w$ of length $L$, terminal coefficient $\kappa$,
and endpoint $y$, the remaining coefficient area is the child's area
plus $(H-L)\log\kappa$. Since $y>m$, applying the proposed envelope
$\log(y+1)$ at the child makes the desired source budget larger, rather
than paying it. Already $w=1$ has $y+1=(3/2)(m+1)$ and
$\kappa=3/2$, losing two positive $\log(3/2)$ contributions per remaining
unit of time. An ordered cancellation beyond this local induction is needed.

[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600 supplies a separate finite-center local-order obstruction]]:
positive representatives near expanding periodic points can retain finitely
many residue or valuation keys while growing. It does not exclude an ordered,
time-dependent area estimate. No conclusion stronger than its declared
finite-center class is used here.

Formally applying the odd affine branch forever to the fixed real value 27
also defeats the area budget, with quadratic area growth and finite
normalized carry. It is not an ordinary integer orbit: its requested
parity first fails at time two, when the state is 62. This identifies
the integrality hypothesis a successful bound must use.

Moving all-odd sources $m=2^H-1$ do not refute the proposed source-dependent
budget. Their ratio of mean area to $\log(m+1)$ is
$(H-1)\log(3/2)/(2H\log2)<0.293$.
They do refute translation-uniform vanishing discrepancy bounds, because
the source changes with the horizon. No fixed-source conclusion follows.

## Related potentials and the remaining estimate

[[theory/spine_potential/L1540_strict_pole_green_classification/_index|L1540 classifies a different strict 3-adic pole potential]].
Its mass condition does not supply the dyadic bound here. Equations
(49)--(52) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|ternary inverse-renewal argument]]
likewise telescope cylinder masses to a valuation potential and retain an
exponent-gain obligation. The elementary valuation telescope is shared;
the measures, source domains and terminal contributions differ.
No transport theorem between them is assumed.

The remaining open input is the actual ordered signed phase estimate in
the Abel identity, or the unbounded integer inequality L7753. The
negative-center countermeasure, the gcd family and the two controls
explain why scalar height, local monotonicity and fair contraction do
not suffice. They leave a tested arithmetic question, not a proof of
impossibility for the entire fixed-source construction.
