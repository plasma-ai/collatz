---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/dimension_rate
title: The joint height rate and its dimension cost
desc: |
  Exact same-vector closing inequality, the logarithmic-window cost including its height factor, and signed/quinary limits.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# The joint height rate and its dimension cost

***

This records the present mathematical interface. It imports no Subspace
Theorem, Bugeaud-Laurent, ESS, or fixed-run arithmetic estimate.

## The rate is joint and source-sensitive

Fix one ordinary positive source z, n earlier zero rows, support S, and
L=T+S+n. For a genuine nonzero original row F let B be its ORIGINAL
coefficient price, g its FULL content, and

    C_L=E_L/a_L,
    Gamma=B*(a_L+E_L)/norm1(F),
    extra=v2(F(z)/g)-L.

All four quantities B,g,Gamma,extra refer to the SAME coefficient vector.
The exact ternary-positive identity is

    log2 Q = log2((z+C_L)/(1+C_L))
             +extra+log2 g+log2 Gamma-log2 B-log2 z_L.   (D1)

Since C_L>=0 and z>=2, the prefactor lies between 1 and z. Consequently
the necessary and sufficient asymptotic rate for this particular closing
mechanism is

    extra+log2 g+log2 Gamma-log2 B-log2 z_L -> +infinity (D2)

along a selected sequence on the hypothetical same DIV+H2 source. It is not
enough for any one of these terms, or a census over different sources, to
have a favorable rate. A dimension-only bound on the number of exceptional
subspaces is not (D2) without an actual reduction that pays occurrence,
integral lifting, exceptional membership and the chosen primitive height.

## What the existing dimension-dependent construction would suffice to pay

[[theory/g2_divergence/L4341_logarithmic_source_period_windows/_index|The logarithmic source-period occurrence theorem supplies the following bounds]].
Its construction uses n zero
rows, N_n=2^(n-1), H=bit_length(y) at y=z_T, and gives

    S <= D_n*(H+n+3*N_n), D_n=2^(N_n+1),                (D3)
    B <= n!*3^(n*S)
         +2*n*n!*(3/2)^(n-1)*3^((n+1)*S)*(y+1).        (D4)

This is a proved but weak upper bound, not a lower bound for all possible
suppliers. A convenient larger logarithmic upper bound is

    log2 B <= (n+1)*S*log2 3 + log2(n!) + log2(1+2*n*(3/2)^(n-1)*(y+1)) =: U(n,S,y). (D5)

Therefore one sufficient estimate FOR THIS PAID CONSTRUCTION is

    extra+log2 g+log2 Gamma >= U(n,S,y)+log2 z_L+omega(1).
                                                               (D6)

If only the worst allowed support from (D3) is available, the full leading
coefficient of H in U, including the explicit height factor, is

    1+(n+1)*2^(2^(n-1)+1)*log2 3.

For n=1,2,3,4,5 this is one plus respectively
8,24,128,2560,786432 times log2 3. For each fixed n the additive
D_n*(n+3N_n) support term and the factorial contribute O_n(1) to U;
the separate endpoint cost log2(z_L) still has to be paid. Growing the
constraint count also grows the SUPPORT: the ambient coefficient-space
dimension is S+1, and its generic constrained rank is S+1-n. None of
these may be renamed as a fixed dimension when invoking an estimate.

The double exponential above is a price of this occurrence/lifting bound,
NOT a proved necessary growth law for a future theorem. The exact required
rate remains (D2) at the actual selected price. The first-return
calculations improve that price for n=1 but do not yet give a growing-n
replacement for (D3)-(D4).

## The improved n=1 interface and its limit

On an actual shallow single-C return, the complete target (3a_T k,E) has

    B_min comparable to y+abs(k)+abs(E-mu(y)*k)

with constants depending only on the pd depth bound, and exact content
gcd(3a_T k,E). On a long-C return, the complete image has a three-variable
canonical price whose exact target minimum is within a factor C_V of the
full minimum. It is optimized by at most nine breakpoints of one integer
parameter. These improve an integral-lifting input to (D2); neither selects
the necessary joint primitive direction. They are proved in
[[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_index|L4345's short-return price theorem]]
and [[theory/g2_divergence/L4346_long_c_paid_first_shift_image/_index|L4346's long-C paid reduction]].

Naively reusing their three-coordinate compression at n>=2 is false.
Priced C-run boundary circuits have zero first-shift image but nonzero
higher image. A candidate repair is to retain the delayed boundary columns and
their exact circuit prices when compressing an interior run. The failure
of the three-coordinate compression is explicit; a general growing-delay
reduction with quantitative price remains to be proved. No
uniform growing-n quality rate is asserted from that observation.

## Held/published estimates and the control question

A Subspace/S-unit supplier, an applicable theorem's dimension and exceptional
set, and a fixed prime support are presently UNFORMULATED. The specified
forms are the n state constraints sum v_t*z_(T+t+j)=0 and the final two
original-prefix coordinates; the states and full numerical content have
no fixed prime support supplied by this sketch. Complete-run count is not
bounded by n: actual sources 8^m-4 begin with (EEC)^m, with growing run
count even at fixed mask size. No theorem for a fixed prime support is assumed from these forms.

No held or published bound has been established here to attain (D2) or
(D6). This is a statement about the present argument, not an assertion that
the literature contains no such bound. A fixed-run estimate with constants
uncontrolled as the run count grows is insufficient for the dimension
substitution in (D3); a fixed-dimension qualitative finiteness statement
does not give the required uniform rate either. The missing source task
is to identify an applicable theorem with its dependence on ambient
dimension, exceptional sets, support/rank and height, and then verify an
actual implication to the paid same-vector inequality. No source estimate
is being assumed while that work is pending.

The finite index and paid-lifting algebra has signed and quinary versions.
It therefore cannot by itself supply the ternary-positive contradiction.
Both maps have known integer cycles with bounded depths: in shifted
coordinates the signed cycle is 4,6,9,4 (multiplier three, C deposit -1),
and the quinary cycle is 4,10,25,13,7,4 in the lattice z=1 mod 3.
Their repeated maximum-depth positions give cofinal pd times for the same
depth score. Neither satisfies DIV, so these cycles do not refute a
genuinely DIV-conditioned theorem. They do refute an unconditional claimed
unbounded Q supply from bounded-depth occurrence and paid index data alone.

The signed comparison must ALSO retain the prefactor: replace a_L+E_L by
a_L+abs(E_L), so it is (z+C_L)/(1+abs(C_L)). On the signed positive cycle
this tends to zero, since C_L tends to -z. Thus merely copying (D2) while
discarding that signed prefactor would not imply a contradiction, even if
its displayed gain diverged. The signed z=0 fixed point separately has
vanishing forms and is never admitted as a nonzero consumer.

For the quinary positive map C_L>=0 and the prefactor comparison survives,
but the shifted source lattice, the multiplier-five growth, the logarithmic
price exponents and the CC-E evaluation factor three must all remain.
No ordinary quinary DIV+H2 example or its nonexistence is asserted here.
An arithmetic estimate distinguishing the needed ternary DIV+H2
suppliers from these controls remains an open input.
