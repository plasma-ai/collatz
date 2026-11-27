---
name: theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_proof
desc: "The mod-three mask preserves all required unit-source weak inequalities and exposes a fixed-value family."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T16:30:00Z
---

# theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_proof

***

Write V_b(n)=u N_(b(n)) c for the natural automaton. Product with the
three-state residue reader, initialized at residue 1 and updating r to
2r+b modulo 3, realizes

    W(n) = V_b(n) [3 does not divide n]

as another finite ordinary nonnegative-integer weighted automaton. For every
n>=2 prime to 3,

    W(Tn) <= V_b(Tn) <= V_b(n) = W(n).

The first inequality uses nonnegativity. Thus W vanishes on multiples of 3
and satisfies, in particular, every guarded weak-step hypothesis at unit
sources n not congruent to 7 modulo 8 required by L1202 and L1205.
No weakness at a source divisible by 3 is inferred for W.

Apply the L1202 growth classification to W. Then use L1205's base U/W
proof, Sections 7--10, rather than its selected-copy X/Y variants. The
specific conclusion consumed is stronger than a merely sublinear upper
bound: there is a reachable configuration c_0 with all positive-degree
nonnegative detour coefficients zero. At every starting word of that
configuration, W is the same exact constant V_0(c_0). Its base positive
integer family realizes that configuration at arbitrarily long starting
binary numerals prime to 3. On those numerals W(n)=V_b(n), so V_b cannot
be uniformly proper.

This is conditional on the named corpus growth, detour, and arithmetic
arguments. It does not import a theorem from the unrefereed manuscript that
motivated them, nor independently audit those arguments.

The distinction between W and V_b is essential:
[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/_index|the masked-growth warning in L1310]]
prevents inferring polynomial growth of the unmasked automaton from a
masked weak inequality. Only the masked automaton is classified here, and
only its unit-source fixed-value family is transferred back to V_b.
