---
name: research/g0_cycles/dyadic_hole_lifting/reset_height
desc: "The complete reset budget does not control rational height; ordinary run divisibility excludes one family, while switching retains a full integer quotient system."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:14:54Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height

[[research/g0_cycles/dyadic_hole_lifting/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|bounded_runs/]]: Uniformly bounded runs do not repair rational height control; grouped ordinary words are excluded, but guarded switching defeats the count-only core.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/_index|evidence/]]: Complete finite two-run remainder, exact rational height families, full switching cores and ordinary quotient-path controls.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|literal_block_descent]]: Literal block descent handles arbitrary isolated-one binary switching; mixed returns admit a conditional seven-normalizer repair, with its exact residual.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_count_transfer|paired_count_transfer]]: Count-changing literal phases, complementary slope classes and the unresolved ordinary cyclic selector.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|paired_exponent_normalizer]]: A general literal fold, its normalizer residual, an unbounded carry obstruction and a surviving coupled subset selector.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|paired_integer_selection]]: Integer height intervals for coupled rotations, a repaired binary failure, and admission of paired sources to changing-height reconstruction.

[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states|paired_phase_states]]: An ordinary paired-source descent with changing affine phase, its complete fixed-phase limit, and the remaining source-coverage gap.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|complete
descent-state graph]] covers every ordinary positive cycle. Its consumer
requires a complete context count p_H(L)<N at a length with
3^floor(L/2)>3*2^H. A minimum bound does not supply this height
comparison. All deductions here have author standing, tier zero.

## Whole-cycle reset budget and the failed height inference

At a descent state set v=3(x+1)/2, v-1=2^q*l and
l+1=2^s*t0. The next descent coordinate is

    v'=3^s(v+2^q-1)/2^(q+s).

Multiplication around a closed source gives the exact identity

    sum_resets log((v+2^q-1)/v)
        =A log2-K log3=Lambda.

Every summand is positive. Since l is an actual post-division odd
state, the relative reset increment is

    (2^q-1)/v=(1-2^(-q))/(l+2^(-q))<1/l.

For an ordinary source with minimum m this is below 1/m; the
usual product identity also gives Lambda<K/(3m). Thus a large
minimum makes each reset small. The attempted implication was
that small total reset, bounded clocks and exact closure constrain
the maximum strongly enough for the complete-context consumer.

[[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|L2923 defeats
that implication on the rational relaxation]]. For P=(1,2), E=(2),
the closed word P^r E^t has

    m=6(1-(3/4)^t)/(1-(9/8)^r(3/4)^t)-5.

Its clocks have q=1 and s in {1,2}. The terminal quotients t0
can all exceed one, the full reset logarithm can be arbitrarily
small, and the minimum can remain in a fixed interval above any
prescribed floor, while M/m>(9/8)^(K/3). Complete rational
closure therefore does not repair the height estimate. The
missing ordinary divisions are essential, even with no large
clock or large local reset.

## Ordinary divisibility repairs the entire two-run family

Write Delta=8^r4^t-9^r3^t>0. The fixed point obeys

    Delta*(x+5)=6*8^r*(4^t-3^t).

An ordinary integer source forces Delta|(4^t-3^t).
[[theory/g0_cycles/L2922_two_run_cycle_exclusion/_index|L2922 proves
Delta>4^t-3^t for all such r,t]], so this entire family is excluded.
The analytic tail uses the exact L2921 logarithm sector; a complete
8191-pair remainder covers smaller r. This is a repair using ordinary
integrality, rather than a successful rational height estimate.

E=(2) here is not the return D=(1,2,2) of the other dyadic charts.
The theorem does not cover arbitrary P/E interleavings or reduce
arbitrary source words to this family.

## Full switching and ordinary run quotients

Every cyclic word on {1,2} with isolated ones, containing both a
one and consecutive twos, has the unique cyclic decomposition

    P^(r_0) E^(t_0) ... P^(r_(n-1)) E^(t_(n-1)),
    r_i,t_i>=1.

At the cut before P^(r_i), put y_i=(x_i+5)/6. For an ordinary
source the preceding exponent is two, so x_i=1 modulo three;
oddness makes y_i an integer. The exact P-run gives
8^(r_i)|y_i. Therefore

    z_i=y_i/8^(r_i)

is a positive ordinary integer. The full cyclic rows are

    4^(t_i)8^(r_(i+1)) z_(i+1)
      =3^(2r_i+t_i)z_i+(4^(t_i)-3^(t_i)).         (Q)

Conversely, a positive integer solution to all cyclic rows (Q)
reconstructs the original ordinary cycle. Set
x_i=6*8^(r_i)z_i-5. The P-run divisions are integral. Its
terminal y equals 9^(r_i)z_i. Since the next y is integral,

    4^(t_i)(y_(i+1)-1)=3^(t_i)(9^(r_i)z_i-1)

forces every intermediate E division integral too. The resulting
x values are positive odd integers, so the displayed exponents
are exact. Thus (Q) is a genuine integer formulation of this
subclass, not an independent set of local residue conditions.

It also gives a height-free necessary estimate. Writing

    z_(i+1)=a_i*z_i+b_i,
    b_i=(1-(3/4)^(t_i))/8^(r_(i+1)),

the cyclic product of a_i equals exp(-Lambda). Hence

    Lambda=sum_i -log(1-b_i/z_(i+1))
      <sum_i 1/(8^(r_i)-1).                      (5)

This uses z_i>=1, a genuine ordinary consequence. Together with
the positive sector bound it requires a sufficiently short P-run;
it does not exclude a word containing short runs. No global
maximum bound or count of all complete contexts follows from (5).

## The switching tests and their exact scope

For two runs P^r E^t P^u E^v, write C_j=4^j-3^j. The
full conductor and core are

    Delta=8^(r+u)4^(t+v)-9^(r+u)3^(t+v),
    F=8^u4^t C_v+9^u3^v C_t,
    y_0=8^r F/Delta.                              (6)

At (r,t,u,v)=(1,2,6,1),

    Delta=5077565, F=15354565,
    C_t=7, C_v=1, gcd(Delta,F)=5.

The primitive positive rational source has minimum
90867139/1015513>33. Thus cancellation primes need not divide
any individual run core; also F>Delta. Per-run factor support
and an unqualified full-core size bound both fail. This witness
does not have ordinary z_i and does not refute integer (Q).

Adding only the real condition z_i>=1 still does not restore the
factor-support claim. The retained
[run list](evidence/assets/run_quotients.json) defines a primitive
source with K=800, A=1268, all t_i=1, r_i in {2,3}, minimum
between 9251 and 9252, and every z_i>=1. All individual cores
are one, yet gcd(Delta,rho)=5. Its full reduced denominator is
greater than one. The [evidence](evidence/_index.md) reconstructs
the literal cycle, every quotient and its primitivity from the
run list; no discovery search is required.

A different proposed repair was to regard the smaller positive
integer z values as a literal target. It fails already on an
ordinary open path:

    75643 -> 113465 -> 85099 -> 127649 -> 95737 -> 71803.

This has exponents (1,2,1,2,2) and the run-quotient row

    4*8^2*187=3^5*197+1.

The displayed path uses r=2,t=1 and a following normalization
with r_next=2. Its quotients are 197 and 187, but the literal
odd successor of 197 is 37. Equation (Q) has a different
multiplier and forcing; positive integral quotients alone do not
construct a smaller literal cycle. The path is not closed, so it
does not refute a supplier using an entire ordinary source.

## Post-mortem and the remaining whole-target link

The reset-budget route fails before its height estimate. Its
ordinary divisor repair closes the entire one-switch family, but
arbitrary switching introduces a weighted cyclic core whose
cancellations cannot be read run by run. Real lower bounds on
the quotients do not recover the missing integer structure, and
the quotients are not a smaller literal cycle.

The [[theory/g0_cycles/L2926_isolated_one_block_descent/_index|literal
block substitution]] constructs a nontrivial ordinary target of smaller
primitive block count for every isolated-one binary source. It handles
arbitrary switching by a common affine map in Z[1/6] and full closed
target integrality, without identifying the run quotients with literal
states. Its target can leave this source class, so direct exclusion of
every integer solution of (Q) remains open. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|mixed-return extension]]
retains a conditional odd-normalizer repair and an unresolved cyclic carry.
Exponents above two and general consecutive ones are still uncovered. The unrestricted
complete-context/height supplier remains equivalent to L526
when coupled to the exact graph representation: it contradicts
every countercycle, while L526 makes its domain empty. Its
acting tool is the complete reset-labelled context and the
ordinary quotient arithmetic, not the rational reset estimate.
No strictly weaker keystone classification is asserted.

The next meaningful test must use the actual integer quotients
or full closed-source residues to control switching; repeating
the real clock estimate or enlarging a rational census cannot
address that gap. The successful two-run repair and the scoped
counterexamples supply exact inputs for that attempt, not a
proof of the full target.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|bounded-run
repair]] tests a stronger relaxation of (Q). It still permits an
infinite rational height family with every P-run length two or three
and every extra E-run length one. Ordinary divisibility excludes all
grouped powers of those two blocks, but a primitive switched source
with every real quotient at least three defeats the count-only core.
The actual coupled integer system remains the missing input.
