---
name: research/spine_potential/late_source_green/band_renewal
desc: "A complete actual-future band comparison would imply nondivergence; finite boundaries are paid while the signed uniform supplier remains open."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# research/spine_potential/late_source_green/band_renewal

[[research/spine_potential/late_source_green/_index|..]]

[[research/spine_potential/late_source_green/band_renewal/evidence/_index|evidence/]]: Portable exact finite certificates, reconstructed source histograms and separate floating diagnostics for the open band-renewal sketch.

[[research/spine_potential/late_source_green/band_renewal/failures|failures]]: Scoped obstructions distinguish false positive or absolute closures from the still-open actual-future and adaptive signed suppliers.

[[research/spine_potential/late_source_green/band_renewal/finite_tests|finite_tests]]: Finite source, Fourier and transport domains support exact local certificates and explicitly exploratory diagnostics, with no all-band extrapolation.

[[research/spine_potential/late_source_green/band_renewal/spectral_comparison|spectral_comparison]]: Exact Fourier and arithmetic-progression identities retain the actual phases; the complete signed defect remains unbounded here.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529,
no positive orbit tending to infinity]]. A dyadic band renewal supplies
a complete conditional argument with a single all-band, all-future
comparison left open. It is a source-paid replacement for the
[[research/spine_potential/late_source_green/source_paid_returns/_index|fixed-source even-return construction]].
It does not prove that construction's global mass bound or the original
fixed-v Green norm. All resolved claims here are author tier 0.

Use T(x)=x/2 on even positive x and (3x+1)/2 on odd positive x. Write
o_t(E) for the number of odd inputs before time t and put

```text
B_K=[2^K,2^(K+1)), beta_K=2^(-K)1_(B_K),
lambda_t(E)=3^o_t(E)/2^t,
u_t(K)=sum_(E in B_K)beta_K(E)lambda_t(E)^q,
z=3^q, kappa=(1+z)/2^(1+q), J(y)=floor(log_2 y).
```

Every original E keeps the same price beta_K(E) at every age. All
futures are un-killed, including their full eventual cycle tails.
The initial horizon is K and its actual image is Y_E=T^K(E). Define

```text
mu_K=sum_(E in B_K) z^o_K(E)/(1+z)^K delta_(Y_E),
p_K(J)=mu_K(B_J),     nu_K=sum_J p_K(J)beta_J,
(P_q eta)(y)=sum_(T(x)=y)c(x)^q eta(x),
c(x)=1/2 for even x, 3/2 for odd x.
```

These are two fixed laws on positive integers. The comparison law
nu_K is kept with its full price and actual future, at every age.

## Complete sketch and standing

1. **Proved:** [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]] shows that UM(q), the bound u_t(K)<=U for all
   K,t, implies L529. The first repetition index and whole excursion
   maximum are O_(q,U)(E^(6(1+q)/(5q))). Before a repeat, distinct odd
   positive inputs bound the carry product by C(t+1)^(1/6), and G
   distinct positive values have maximum at least G. This is exactly
   where a single positive integer is needed. For q=1/4 the exponent
   is 6. The nonuniform statement that each fixed band has a finite
   all-time bound is equivalent to L529; no uniformity follows.
2. **Proved:** [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]] gives u_t(K)=kappa^t for t<=K and the exact
   inherited-image transfer, with all source multiplicities. For
   E=2^K+a, the horizon image is 3^o+rho with 0<=rho<3^o. The
   bit-compressed transfer certifies complete finite windows without
   replacing originals by a complete-residue mean after their horizon.
3. **Proved, conditional:** [[theory/spine_potential/L11957_band_future_renewal_consumer/_index|L11957]] closes the time induction if a
   finite base is paid and the complete future comparison holds:

   ```text
   u_(K+s)(K) <= A_K kappa^K sum_J p_K(J)u_s(J),
   A_K kappa^K<=delta<1,  K>K0, s>=1.                    (FF)
   ```

   All right-hand ages s=t-K are earlier than t, including those
   in larger destination bands. The free horizon pays K>=t.
4. **Proved:** [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]] certifies Base(8)<=9/8 with every cycle tail.
   It also proves FF(9,9/8) for all future times by a pointwise
   boundary at age 103, and proves Base(9)<=9/8 by an earlier paid
   reset. [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]] certifies FF with delta=9/10 at all 84 pairs
   30<=K<=36, 1<=s<=12. Their finite scope is part of the claim.
5. **[GAP 1: open]** [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|L11958]] asks for FF at q=1/4,
   A_K=(9/10)kappa^(-K), for every K>8 and every s>=1. With the
   proved base this would yield UM(1/4)<=9/8 and L529. This is a
   quantitative sufficient condition, not a known consequence of
   the Collatz conjecture and not a claimed weaker keystone.
6. **Proved reformulation, open bound:** [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]] expresses FF as
   a real signed Fourier pairing of the two complete laws and
   supplies a same-time positive-transport boundary lemma. The
   signed pairing and finite boundary first tests survive. Their
   uniform construction is not proved.
7. **Proved alternative consumer, open supplier:** [[theory/spine_potential/L11965_delayed_band_renewal_consumer/_index|L11965]] permits
   a finite extra clock and an explicitly paid positive remainder
   of P_q^b(mu_K-A nu_K). [[theory/spine_potential/L11968_adaptive_band_cut_supplier/_index|L11968]] asks for a contracting total price
   and the entire preceding window uniformly in K. The three
   finite reset certificates in [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]] precede complete arrival at
   the 1-2 cycle. The uniform adaptive construction remains open.

The hardest remaining link is GAP 1 or the alternative adaptive
supplier, not the finite base. Its relation in strength to L529 is
unknown. The narrower divergent-original restriction has a precise
status: [[theory/spine_potential/L11967_divergent_source_cut_equivalence/_index|L11967]] proves it equivalent to L529 by vacuity. It imposes
the full comparison only at a canonical offending cut of a tree
rooted at one unchanged hypothetical divergent original. The full
destination mixture stays in that tree. This reformulation gives
no quantitative converse and is not a weaker target.

## Failure points and next construction

[[research/spine_potential/late_source_green/band_renewal/failures|The scoped failure log]]
records four repairs that are false at their stated scope. Positive
fresh-band covers at shorter clocks cannot contract ([[theory/spine_potential/L11961_shorter_clock_positive_band_cover/_index|L11961]]).
Fixed-block primitive Fourier operator contraction and complete
absolute Fourier control lose necessary phase information ([[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962]]).
Shallow same-time coalescence cannot pay the moving all-odd sources
([[theory/spine_potential/L11964_shallow_coalescence_obstruction/_index|L11964]]). The raw total clock H=11K fails at the retained source
63728127 ([[theory/spine_potential/L11966_linear_raw_reset_clock/_index|L11966]]). None refutes FF or the adaptive signed supplier.

The next construction is to transport the signed difference before
estimating it, preserving the actual source phase and the complete
destination phase. The finite tests show substantial cancellation
that absolute sums miss. The exact merger-class formula in [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]]
identifies what a positive boundary proof would have to bound;
[[theory/spine_potential/L11965_delayed_band_renewal_consumer/_index|L11965]] identifies the price of any positive remainder. A useful
advance must construct a uniform signed bound or a paid adaptive
cut together with its preceding window, without assuming eventual
descent. Enlarging the orbit census or replacing 11K by an untested
constant does not provide that construction.

## Controls, implications and evidence

Native minus has the fixed point 1 with multiplier 3/2, and the
cycle 5,7,10 with multiplier 9/8. Its finite base is not bounded.
Native five has kappa_5(q)=(2^(-q)+(5/2)^q)/2>1 for every q>0,
by the arithmetic-geometric mean inequality. Its free horizon
therefore already defeats UM. The transport identities alone are
general; these are the native arithmetic losses in the consumer.

The original 13/20 profile spikes, 27/31/63728127 prefixes,
81809 rebound and moving all-odd family retain their separate
prices and scopes. The exact finite base includes the smaller
sources and their full tails; the large retained source refutes
the fixed reset clock. No changing-source sample substitutes for
an original at later ages.

A successful supplier implies the positive-integer nondivergence
statement, the positive part of the recorded Divergent Trajectories
Conjecture discussed in the
[[research/spine_potential/late_source_green/source_paid_returns/_index|source-paid return page]].
It does not classify positive cycles. The aligned block pairs
1101110/1110110, 110/101 and 11110111000/11110110100 are excluded
conditionally through L529; arbitrary switching is not separately
settled. No external theorem supplies the missing estimate.

The [[research/spine_potential/late_source_green/band_renewal/evidence/_index|portable evidence entry point]]
reconstructs the exact certificates and distinguishes them from
[[research/spine_potential/late_source_green/band_renewal/spectral_comparison|the spectral first tests]].
The [[research/spine_potential/late_source_green/band_renewal/finite_tests|finite transport diagnostics]]
retain the boundaries, counterexample and exploratory domains. No
finite test certifies the open infinite assertions.
