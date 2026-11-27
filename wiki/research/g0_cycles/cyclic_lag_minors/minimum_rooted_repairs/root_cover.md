---
name: research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/root_cover
desc: "Descent guards extend to infinite residue tails, while long expanding paths obstruct a fixed-horizon cover; the closed-source cover remains open."
tags: []
sources: []
created: 2026-10-27T19:44:44Z
updated: 2026-10-27T19:44:44Z
---

# research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/root_cover

***

The [[theory/g0_cycles/L2960_descent_guarded_context_polynomials/_index|guarded polynomial theorem]]
shows how a closed-minimum exclusion of ordinary roots can cross
a fixed-context height ceiling. It does not supply such guards
uniformly. The constructions here give infinite guarded subfamilies
and an exact failure of a stronger open-path shortcut. They have
author standing and explicit
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|first tests]].

## What each finite descent already proves

Suppose n=r+Delta j has an exact unit descent of odd length k,
weight B and translation S. Then 2^B>3^k, because
(3^k n+S)/2^B<n and S>0. Every larger n' congruent to n modulo
2^{B+1} follows the same exact exponent word. Its displacement is

    (3^k n'+S)/2^B-n'
      <= (3^k n+S)/2^B-n < 0.                            (1)

The first inequality is strict when n'>n. Thus a retained descent
guards an infinite tail of ordinary context roots. For
r=1471,Delta=1536=3*2^9, the corresponding parameters are

    j'=j+2^{max(0,B-8)}v,  v>=0.                         (2)

All sixteen descents retained with L2960 give such tails. The
checker also replays two larger members of each tail; the general
statement follows from the affine slope in (1), not from sampling.

## Why a fixed descent horizon cannot cover the open context

Keep one preceding exponent two and the seven future exponents
(1,1,1,1,1,2,1), then append R exponents one. The full future
dyadic congruence and m=1 modulo three have a unique positive
CRT class. It lies inside m=1471 modulo 1536. Every one of the
first seven labels exceeds the start: their coefficient slopes
3^i/2^{B_i} exceed one. Every appended one also increases a
positive label. The preceding label (4m-1)/3 exceeds m as well.

Consequently this same context admits ordinary minimum-retaining
open paths of arbitrarily long duration. Exact first tests at
R=1,8,32,128 use starts

    1471,
    173503,
    5788649694655,
    15534426846541607769631148059436551546303.

They have no descent for 8,15,39,135 odd rows, respectively.
A finite family of descent tails whose witnesses all have bounded
length therefore cannot cover the whole open context class: choose
R exceeding that bound. This is an open-path obstruction, not a
counterexample to the closed-source supplier. The construction
does not contain a closing seam or a source height that would
justify treating it as a cycle.

## The exact closed-source obligation

For one hypothetical nontrivial ordinary unit cycle, select a context
class m=r modulo Delta at its actual minimum and an independently
justified upper height H for that same m. A root-polynomial supplier
must do all of the following:

1. Choose d with H<r+d Delta, or explicitly handle equality.
2. Guard every root r+j Delta lying in the allowed positive height
   interval, for 0<=j<d, by a proved strict descent or another valid
   exclusion using the closed source. Roots outside that interval
   need no such guard. Rational reconstruction of a word alone is
   not a reason to discard an ordinary candidate.
3. Charge the context length, raw degree, coefficients, factorial
   normalization and changed forcing exactly as in L2960. A
   prescribed evaluation minor would additionally require an
   actual-row representation; fixed anchors do not provide it for
   free.

The resulting polynomial is integral at ordinary sources, nonzero
by its guards, and strictly smaller than one. That final implication
is proved. The uniform supply of the guards is unknown.

This gap is already visible when Delta>H. There is at most one
ordinary candidate r in the interval. The CRT finds it but does
not prove its descent or failure to close. The
[[theory/g0_cycles/L2958_first_contraction_localization/_index|first-contraction localization]]
identifies an ordinary source with this least lift; it does not
exclude the lift. Longer contexts cannot replace the missing guard.

Increasing degree alone also fails to replace it. Every polynomial
integer-valued on the context class and strictly smaller than one
throughout 0<m<r+d Delta must vanish at its d ordinary points.
L2960 proves this degree lower bound and attains it. Additional
closed-source information is needed to exclude those common zeros.

## The tested recursive repair and its remaining link

The live construction combines the infinite descent tails (2) with
the [[theory/g0_cycles/L2956_repeated_expanding_contexts/_index|fully charged expanding-block thresholds]].
A recursive residue cover would first remove the tails whose
ordinary roots have explicit descents. For a remaining branch with
a repeated expanding block, it would compare the repetition
threshold with the justified height of the same closed source.
The modified 306-row test in L2960 demonstrates that a proper-context
root guard can succeed beyond the earlier quadratic threshold.
The long-one paths above test the complementary need for an
unbounded, height-dependent branch analysis.

What is missing is a termination or covering theorem for arbitrary
switching branches, using both seams and their source height. No
finite-depth bound or uniform strict inequality has been proved.
An unrestricted assertion that every ordinary root descends would
be a full stopping-time assertion; it is not available as a premise
of the weaker cycle goal. The required closed-source supplier is
equivalent to the cycle exclusion under the stated conditional
sketch, not an independently established weaker keystone.

The alternative strict-target route still owes an ordinary
nontrivial unit target: the
[[theory/g0_cycles/L2961_first_contraction_split_denominators/_index|interior split]]
leaves the divisor D_2/gcd(D_2,kappa), and
[[theory/g0_cycles/L2959_context_quotient_target_bound/_index|bounded recentering of context quotients]]
does not preserve a nontrivial unit cycle. Neither exact obstruction
rules out every source-conditioned target construction.
