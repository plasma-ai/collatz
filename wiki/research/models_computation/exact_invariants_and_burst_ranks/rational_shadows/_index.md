---
name: research/models_computation/exact_invariants_and_burst_ranks/rational_shadows
title: "Primitive rational shadows and literal source budgets"
desc: "A complete conditional convergence sketch, exact primitive costs, arbitrary unpaid literal packets, and the unresolved fixed-source budget."
tags: []
sources: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:28:19Z
---

# Primitive rational shadows and literal source budgets

[[research/models_computation/exact_invariants_and_burst_ranks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/accounting|accounting]]: Exact score cocycles, infinite scalar envelopes, reseeding debits, and unchanged anchored cofactors.

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/controls|controls]]: Full negative and multiplier-five cycles test the exact scope of shadow credit and least-source monotonicity.

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/_index|evidence/]]: Integer and rational checks of local accounting, literal packet constructions, finite plateau inputs, and a compressed height counterexample.

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/height_rebates|height_rebates]]: The precise scopes of logarithmic-height failures and the unsupplied digit bound met by an arbitrary-constant repair.

[[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/literal_words|literal_words]]: A full real return interval, a fixed-positive-source counterfamily to a word-free relaxation, and exact least-source plateaus.

***

The target is that every positive integer reaches 1 under the shortcut
map T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. All results here
are author-recorded. The finite shadow identities are valid, but the
cumulative budget in this sketch is unsupplied.

## Whole-conjecture sketch

Let P be the family of negative rational shadows obtained from -1 by
finite literal inverse shortcut words. Write a member as -B/D in lowest
terms. Its construction uses

    E: (D,B) -> (D,2B),
    O: (D,B) -> (3D,D+2B)/g,
       g=gcd(3D,D+2B) in {1,3}.

Consequently D is a power of three, B>=D, and gcd(D,B)=1. The word is
part of the state. An arbitrary pair having these numerical properties
is not automatically a member of P with a specified witnessing word.

For a positive integer n and a shadow p=(D,B), define

    d=v2(Dn+B),
    s=d-log2(D+B),
    psi=d-log2(1+B/D),
    U=2^psi=2^d D/(D+B).

If d>=1, n and the shadow have the same parity. Carry the shadow through
the same next step, reducing it to lowest terms. [[theory/models_computation/L5116_primitive_shadow_accounting/_index|L5116 proves the exact local identities establishing]] that
psi decreases by at least one on an odd step and is nonincreasing on an
even step. Every finite actual prefix can be shadowed: pull -1 backward
through it. At its endpoint the positive integer differs from -1, so the
initial binary depth is at least the prefix length; if the endpoint is
odd there is at least one extra digit.

Choose a strategy that carries shadows through matched steps and may
replace one by another at selected times. Stop at the first visit to 1.
The strategy and its first shadow must be fixed for each n0, not chosen
afresh when a horizon grows. At a replacement put

    delta=psi(n,new)-psi(n,old),
    A_t=sum of max(delta,0) through time t.

There are finitely many replacements in each finite time interval. The
global theorem sought is

    A_t+max(0,-psi_t) <= C(n0)<infinity             [GAP 1]

at every prefix before absorption, for a specified strategy at each
positive integer n0. No bound in log n0, common rate, density assumption,
or stopping time hidden inside the definition of C(n0) is allowed.

Let k_t be the number of odd steps through time t. Telescoping the exact
local identities, including signed replacements, gives

    k_t <= psi_0+A_t-psi_t
        <= psi_0+A_t+max(0,-psi_t).

Thus GAP 1 bounds k_t. An infinite positive integer orbit cannot have
only finitely many odd steps: after its last one, a positive integer
would have to be divisible by arbitrarily high powers of two. Therefore
GAP 1 implies finite absorption at 1. This proves the consumer end to end.

Conversely, if C holds, each n0 has a finite path to 1, a finite shadow
strategy, and a finite maximum of these quantities. Hence the existence
of such per-start strategies and budgets is C-equivalent, not strictly
weaker than C. The tool under attack is exact arithmetic of primitive
forms and literal word changes at a fixed source, not the telescoping
identity. The exact failure point is the absence of a bound on the sum
of the positive replacement debits and the final negative score. The [accounting analysis](accounting.md), [literal-word tests](literal_words.md),
and [controls](controls.md) give exact failures of proposed suppliers.

The retained sourced-reset consumer is compatible with this one. For
n+1=2^k3^s v, the faithful burst quotient is

    pi(n)=(k+s,v), Q(j,v)=pi(oddpart(3^j v-1)), o=(1,1).

Each fiber is {2^i3^(j-i)v-1:1<=i<=j}, and all its representatives have
the same complete-burst successor. Removing the finite kept blocks gives
the partial deterministic reset transport RG. For a(j,v)=2^-j v^-2,
M_m=sum (RG)^m a tends to zero exactly when every integer terminates:
a nonterminating original atom survives every reset, and the converse
uses dominated convergence over the summable original atoms. A supplied
GAP 1 would therefore also supply that previously open consumer. Neither
the local Green bound L5114 nor a change of equivalent consumer proves it.

## Suppliers and exact remaining scope

[[theory/models_computation/L5116_primitive_shadow_accounting/_index|L5116 exposes the primitive denominator cost]]:
pulling a nonintegral shadow through a common positive prefix creates
no primitive cancellation and leaves its evaluated odd cofactor unchanged.
The [local and anchored accounting](accounting.md) explains why this
does not pay for changing shadows.

[[theory/models_computation/L5117_literal_unpaid_packets/_index|L5117 rules out every uniform packet length]]
in the expanding return language w_h=OOE O^h E, h>=3. Any finite tail
can be installed below any fixed finite prefix after a sufficiently
large additional return, while its least starting integer remains
unchanged throughout that tail. The source varies between different
members of the counterfamily; this gives no infinite positive orbit.

[[theory/models_computation/L5118_subunit_logarithmic_rebate_failure/_index|L5118 excludes every subunit logarithmic correction]]
to the height charge H<=log2 N, for odd-step count H before first
descent. [[theory/models_computation/L5119_unit_logarithmic_rebate_counterexample/_index|L5119 refutes the zero-constant coefficient-one test]].
The [height-rebate analysis](height_rebates.md) identifies a precise
unsupplied binary-digit estimate for the version with an arbitrary
constant, without claiming that version false.

For a fixed positive source n, once a literal cylinder modulus exceeds
n its least representative is n. Thus monotonicity of least sources
does not supply a finite variable-packet bound. In the restricted
return language, proving eventual exit for every such n would exclude
its infinite return orbits; it would not settle every positive orbit.
The unrestricted switching-budget statement above is equivalent to
the whole target. A theorem on changing literal words, retaining the
same original source and all positive debits, remains missing.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|positive core transport sketch]]
offers a distinct source-dependent construction. Its all-depth energy
estimate is also unsupplied; none of the packet or shadow calculations
establishes that estimate. The finite identities, rather than an
additional verification tier, are the warrant for the present sketch.
