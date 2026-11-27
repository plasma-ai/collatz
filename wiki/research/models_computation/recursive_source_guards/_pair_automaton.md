---
name: research/models_computation/recursive_source_guards/_pair_automaton
desc: "Exact forward paired states, the restricted stopping-phase obstruction, and why conditional equivalence does not prohibit constructive mergers."
tags: []
sources: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T07:00:00Z
---

# research/models_computation/recursive_source_guards/_pair_automaton

***

The [scaled-pair successor](_burst_switch.md) has an exact forward
description in [[theory/models_computation/source_elimination/L5492_scaled_pair_automaton/_index|L5492's two-coordinate recurrence]].
The state S=3^a P+b retains both actual clocks. During a companion
even run the offset b follows the plus-three map itself. The carry
c=2b+3^a changes at a companion odd letter to b or3b+1 according
to the parity of b. In particular carry43 is the state (4,-19),
whose even-run offset enters -7,-10,-5. This is a complete rule for
the next guard, not a proof of global finite-state closure.

## What the phase obstruction excludes

For the initial pair S=3P+2, coefficient matching forces any finite
word identity on an arithmetic cylinder to use equal clocks from
this interface. Opposite stopping-time parity excludes that identity
at an actual integer. It does not exclude unequal-time literal
meetings or isolated equal-time ones. At q=5 the pair14,4 meets at
equal time eleven in state (1,-4), not (0,0). The retained carry-43
original meets its companion at clocks344/322 despite its opposite
scaled-pair phases; ordinary rank payment already occurred at58.

The same distinction applies to centered ratio companions. If a
reduced ratio w/u has a prime factor other than two or three, word
slopes prevent an affine merger identity on an infinite progression.
Equality at one integer remains possible. For example n=159 and
m=31 satisfy m+1=(n+1)/5, rho(m)=32<rho(n)=160, and
T^7(n)=T^38(m)=911. The first source rank decrease is19.
No fixed finite list of these singletons is a global cover.

## Conditional equivalence is not a method obstruction

Under termination of all ranks below R>2, these properties of an
original n of rank R are equivalent: termination, some forward
rank decrease, a literal merger with a lower-rank companion, and
domination of odd source checkpoints by eligible odd companions at
unbounded companion clocks. The last implication uses the
[finite-companion consumer](_switching_guards.md); the other
implications follow directly from the actual orbit and its final cycle.

This states the logical strength of complete coverage. It does not
show that constructing mergers cannot establish that coverage.
Certificates can be available before any forward decrease, as the
retained merger families demonstrate. A sampled failure of pointwise
domination likewise does not refute intermittent domination with
unbounded clocks.

## Centered ratio test and the next supplier

For n+5=8^H K, an odd divisor w of K and positive odd u<w,
both prime to three, put m+5=(u/w)(n+5). If rho(n)=n+1, then
positivity of m gives rho(m)<=m+1<R. Both orbits follow (OOE)^H,
and lag d blocks gives domination precisely when u*9^d>=w*8^d,
on the interval where both packet clocks exist.

This domination need not extend beyond the packet. The exact input
H=10,K=35,u=5,w=7 has n=37580963835 and m=26843545595.
Its lag-three comparison holds through the packet. At source clock37,
the odd value231680479139 exceeds the entire companion orbit, whose
maximum is174339220040. The source first pays at39. Changing only
this companion's clock cannot repair that checkpoint.

The [terminal-switch construction](_terminal_switch.md) attacks the
stronger question of what happens when a companion actually reaches
one while the original is unpaid. It supplies an exact rank-decreasing
replacement on a compressed positive-source family and a short
literal terminal on a subguard. The other guards and the global
fixed-original supplier remain open.
