---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants
title: "Fixed-source invariants for the binary blocks"
desc: "The joint source-state obligation remains open after additive rankings, affine recodings and complete-run repairs meet exact obstructions."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:23:11Z
---

# Fixed-source invariants for the binary blocks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/_index|evidence/]]: Replay normal forms, digit pumps, two window certificates, affine consistency equations and source-repair witnesses.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/nonlinear_sources|nonlinear_sources]]: Boolean splitting and finite editing retain explicit source prices; no smaller infinite ordinary continuation is supplied.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/shadows_and_repetitions|shadows_and_repetitions]]: An improved two-sided real shadow and repetition exclusions leave the aperiodic fixed-source obligation open.

***

GE_bin asks whether one positive ordinary integer can have an infinite
shortcut parity word over M0=1101110 and M1=1110110. Such a path would
be a divergent bounded-depth counterexample to L528. Excluding this
language alone would not prove L528. The
[[theory/g2_divergence/L4895_binary_block_source_prices/_index|exact cylinder criterion and periodic exclusion]]
are author-recorded premises. The additional conclusions here also have
author standing only. GE_bin and the wider L528 remain open.

## One original and its exact price

Put p=243, q=128, R=115, rho=p/q, with b_0=287,b_1=251 and
c_0=91,c_1=39. At an address sigma of length k retain the same row

~~~text
q^k x_k=p^k n+B_sigma,
B_(sigma i)=p B_sigma+q^k b_i,
r_sigma=-B_sigma*p^(-k) mod q^k,   0<r_sigma<q^k.
~~~

Both extensions must be retained. Their exact digits are

~~~text
j_i=(c_i-x_k(r_sigma))*p^(-k) modq,
r_(sigma i)=r_sigma+q^k j_i,
j_0-j_1=52p^(-k) modq.
~~~

The last difference has 2-adic valuation two, so at most one lift is
zero. The terminal state is the unique integer in the open interval
(B_sigma/q^k,B_sigma/q^k+p^k) congruent to q^(-k)B_sigma modulo p^k.
Thus (r_sigma,x_k(r_sigma)) is one coupled object. An ordinary source
n, once q^K>n, requires r_sigma=n and all subsequent lifts zero.
Equivalently, GE_bin holds exactly when the minimum r_sigma at level k
tends to infinity. This equivalence is not a weaker supplier theorem.

The complete fourteen-level replay has 32766 extension edges, 268 zero
lifts, and last minimum 59718906902231428199135911 at address
10011100011110. Its evidence remains with L4895. The nine-block source
9197231643956315 follows 010011010 and ends at
x_9=2945939749828979323, congruent to 123 modulo128. It exits at the
next block. Forcing either next block costs 32q^9 or 36q^9 in that
same original n. Neither a longer census nor a freshly chosen smaller
terminal state supplies an all-depth bound.

## Exact interior coordinates

At every interior block cut x=31 mod36. With e=1 for M0 and e=0
for M1 set

~~~text
u=(x-31)/36,  v=u+1,
z=115u+106=(115x+251)/36=115v-9.
q u'=p u+106+e,        u'=ceil(rho u),
q v'=p v-9+e,          v'=floor(rho v),
q z'=p z+R e,          z'=ceil(rho z),
z=106 mod115,          z=-e mod128,
z'+e=rho(z+e).
~~~

Conversely a positive ordinary infinite z path in this coset gives
x=(36z-251)/115 and exactly the prescribed block path. Passing to
an actual interior cut gives an existential equivalence; it is not
a decrease of the earlier n. A least positive infinite z source may
be chosen for a hypothetical descent within this language, but its
replacement must have one infinite continuation.

At a constant run of length r ending in a switch, the selected endpoint
has core a=(z+e)/q^r, and consecutive runs satisfy

~~~text
q^(r_next) a_next=p^r a+delta,   delta=e_next-e in {-1,1}.
~~~

The signs alternate. The observed future run gives v2(z+e)=7r;
an observed preceding run of length s, including its earlier switch,
gives v3(z+e_previous)=5s. These are exact valuations, not independent
random digits. At the nine-block source the actual consecutive cores
435751407691717 and 6462865726873 satisfy
q^2*6462865726873=p*435751407691717+1. Core monotonicity fails.

## The argument and the remaining gaps

1. The block maps, fixed original row, divergence and periodic negative
   rational fixed source are proved. Eventually periodic addresses are
   excluded, but aperiodic addresses remain.
2. A uniformly decreasing bounded-below arithmetic ranking was tested.
   [[theory/g2_divergence/L4896_binary_digit_rank_obstruction/_index|L4896 rules out all additive base-128 digit ranks with the natural phase]],
   for every fixed legal lookahead, and two specified window repairs.
3. A smaller source obtained from future affine recoding was tested.
   [[theory/g2_divergence/L4897_binary_affine_recoding_classification/_index|L4897 classifies every finite-lookahead affine rule valid on all finite inputs]].
   None contracts to a positive source. This does not cover nonlinear
   rules or rules restricted to unknown infinite ordinary survivors.
4. A variable complete-run repair was tested with both original lifts.
   [[theory/g2_divergence/L4898_binary_run_repair_prices/_index|L4898 computes their prices and retains ordinary witnesses against both repair stages]].
   One family pays back the original; two smaller first repairs lose
   their suffix and cannot be repaired again below the original.
5. The adjacent-endpoint product and difference were tested.
   [[theory/g2_divergence/L4899_binary_run_correction_budget/_index|L4899 bounds the entire correction budget and excludes every bounded integer carry repair]].
   Positive paired gains cannot force unbounded source payments.
6. **[GAP 1, unknown]** An eventual zero tail of the original source
   digits must force an arithmetic contradiction on that same n, or
   supply a genuinely smaller positive ordinary source with one
   infinite binary continuation. No retained result supplies this.
   The [nonlinear product-source question](nonlinear_sources.md)
   escapes the affine classification, but its first test kills the
   unconditional prefix bound and its integrality premise is unproved.
7. **[GAP 2, unknown]** In the broader eventually bounded-odd-run class,
   L4895 excludes bounded half-source lag for a least divergent source.
   Source-preserving descent in the unbounded-lag remainder is still
   missing. That least broader source need not retain M0/M1.

The [shadow and repetition calculations](shadows_and_repetitions.md)
give further necessary conditions and scoped failures. They do not
exhaust all scalar, multipoint, Subspace Theorem or nonlinear methods.
The exact missing link against GE_bin is equivalent to GE_bin. Its
strictness relative to L528 is unknown and has no independent confirmation.

## Controls and additional targets

| Map | M0 multiplier, deposit, residue | M1 multiplier, deposit, residue |
| --- | --- | --- |
| 3x+1 | 243, 287, 91 | 243, 251, 39 |
| 3x-1 | 243, -287, 37 | 243, -251, 89 |
| 5x+1 | 3125, 1187, 9 | 3125, 1087, 93 |

All source moduli are 128. The signed-three word 110 has fixed
positive source 5 under (9x-5)/8, so positive deposits are essential
to the periodic sign argument. Native five has interior x=29 mod100
and its own coordinate z=(2997x+1087)/100, z=880 mod2997,
128z'=3125z+2997e. Generic run-product and recoding obstructions
do not establish convergence; the positive difference contraction
uses rho<2 and fails for native five.

There are two further ordinary-source exclusions, neither supplied
by this argument:

| Block language | Exact block maps | Required additional theorem |
| --- | --- | --- |
| {110,101} | (9x+5)/8, (9x+7)/8 | No positive ordinary infinite realization of these two cylinders. |
| {11110111000,11110110100} | (2187x+2363)/2048, (2187x+2491)/2048 | The same all-depth exclusion for this different pair. |

Their source residues are respectively {3,1} modulo8 and {2031,1647}
modulo2048. Positivity makes every block grow by more than 9/8 or
2187/2048. Periodic sources are again negative; that argument leaves
the aperiodic ordinary-source obligation in each case. The exact
source-price criterion transfers with the new multiplier, modulus
and deposits, but the specific digit-cycle and recoding constants here
do not prove either exclusion. These are additional all-depth targets,
not consequences of GE_bin or certified weaker keystones. The relation
to bounded-depth present-dominated times needs its own stated bridge;
no unexamined bridge is used as a proof premise here.

## Published implication and the nonvanishing boundary

[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas's published full-factor-complexity conjecture]]
in *On integer sequences generated by linear maps*, Glasgow Math. J.
51 (2009), 243-252, printed page 246,
[DOI 10.1017/S0017089508004655](https://doi.org/10.1017/S0017089508004655),
at p=243,q=128 implies GE_bin. The u coordinate above would give a
positive integer ceiling orbit with only digits 106,107, contradicting
full q-symbol complexity already at length one. Conversely a GE_bin
counterexample refutes that instance of the conjecture. A converse
implication from GE_bin is not established. The paper's Theorem 3
gives only a linear complexity bound, not the conjecture. No implication
to or from Mahler's particular 3/2 Z-number problem is asserted.
The existing
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|rational-base source analysis]]
records the applicable source hypotheses and their limitations.

The recoding proof's nonvanishing tool is exact rational-root separation
for a polynomial whose coefficients have absolute value at most two.
It acts on a symbolic slope identity. It does not imply nonvanishing
of an evaluated source form A n+B. The
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|refutation attached to L4292]]
uses a positive ordinary zero-line fixture even after source-factor
deflation; its proposed nonvanishing implication is refuted.
The [fixture calculation](nonlinear_sources.md) checks this route's
positive endpoint difference on that same source and explains why it
has no useful excess precision. Combining nonvanishing with adequate
height and original precision remains an additional obligation.
