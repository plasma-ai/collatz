---
name: research/g0_cycles/source_context_carries/profile_selection/coupled_tables/synthesis
desc: "A finite source-graph constraint system recovers the modulus-65 table without a target trajectory."
tags: []
sources: []
created: 2026-10-30T14:20:00Z
updated: 2026-10-30T14:20:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/coupled_tables/synthesis

The synthesis attacks GAP24-S at its constructive interface. Its design
inputs are the seven source edges of the [construction](construction.md), the entry class r=-1,
the root template specified below, a height cap, and the proposed divisor seed

    Y=((q-2)X-2c)/q

No retained target trajectory, target word, or non-root table coefficient
is supplied to the synthesis. The first test
prescribes root heights low=1, high=3, a positive sign on its exponent-one
self-loop, and caps all other heights. Those are explicit restrictions on
the test, not consequences asserted for arbitrary sources.

The modulus can itself be recovered from the source graph. In arithmetic
modulo an odd q coprime to three, its five states are

    -1, -1/2, -1/4, 1/8, 11/64.

The optional exponent pair (3,2) sends 1/8 to 97/256, so its return
requires q|65. The terminal exponent five sends 11/64 to 97/2048;
return to -1 requires q|2145=33*65. Thus the full graph admits precisely
the nontrivial moduli 5,13,65. This calculation pertains to the whole
grammar with its optional loop; it is not a restriction on arbitrary
Collatz source words. In particular, selecting65 was not justified by
arbitrary-source coverage.

For each residue/context r choose integers b_r,t_r. For an edge r--e-->s
choose an orientation epsilon in {+1,-1} and 0<=l<h<=Hmax. Set
a=14q-32. The exact synthesis conditions are

    a*r+b_r = 0 (mod q),   a+b_r-t_r = 0 (mod 2),
    a+2^e*b_s-3*b_r = q*(2^l+2^h-2),
    2^e*epsilon*t_s-3*t_r = 2^l-2^h.

On each pair of consecutive edges impose both actual orientation clock
inequalities. For orientation plus the source height is h; at the next
edge it is h_next if epsilon=+1 and l_next otherwise. For orientation
minus use l and the opposite next height. Both e+H_next-H must be at
least one. These are integer constraints with a finite power-of-two
disjunction. The root self-loop and prescribed seed force

    b_root=6q-32,   t_root=6,
    2q+a=16(q-2),   b_root-q*t_root=-32.

The [construction](construction.md) proves the consumer formula:
s=(aX+cb_r)/q, u=(s-c*sigma*t_r)/2, Y=(X+u)/2^H. The modular and
parity conditions give integral u; the row equations give the entire
carry recurrence; finite sign closure uses at most two source laps;
the literal clock inequalities and dyadic descent give positive odd
integer Y; the root identities give precisely the displayed smaller
seed. The source-class minimum argument and nonbase average guard remain
necessary. A solver satisfying these conditions is a table producer, not
a proof of their existence on arbitrary inputs.

The source-conditioned implementation evidence/produce.py recovered
exactly the coefficients in the [construction](construction.md) at q=65, Hmax=8. Its returned table was checked by direct integer arithmetic, including every
pair of adjacent edges and both orientations. The program also ran with
Python optimization and retained the same checks. All coefficients,
heights and signs needed for the unbounded construction are already in
the [construction](construction.md), independent of the executable or its output.

The same restricted query was UNSAT for q65,Hmax7, for q13 at caps8
and10, and for q5 at caps8 and10 even after separating equal-residue
contexts. The q5 residue-merged cap8 query was also UNSAT. These are
bounded solver decisions for this root height/seed template; no unbounded
impossibility or independent solver-proof certificate is claimed. Quotienting the source
to its repeated context graph made the successful finite problem small.

**Exact remaining failure point.** The source graph and seed restrictions
still have no coverage theorem for one arbitrary positive ordinary cycle.
Canonical minimum moduli equal to one, other residue graphs, and binary
words outside this grammar remain uncovered. Increasing a height cap is
not a reason for a useful table to exist. The ordinary version of GAP24-S
continues to imply L526 by strict descent and is vacuous if L526 holds;
it remains equivalent, not a strictly weaker keystone. Its named tool is
the source-conditioned integer signed-table compiler, with the variable
clock consumer available where fixed-average admission fails. No claim
of universal termination, trapping, or nonbase target selection is made.
