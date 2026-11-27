---
name: research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors
desc: "Exact cofactor precision, nonzero-defect captures and an open rough-unit excursion rank."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T22:57:11Z
---

# research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|..]]

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/evidence/_index|evidence/]]: Integer and rational checks for exact cofactors, finite head decisions, affine lifts and boundary returns.

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|head_compiler/]]: Complete inner head decoding and fixed-tail normal forms, with original-preserving capture still open at occurrence.

***

## Target and current argument

The target is convergence of every positive integer under the literal shortcut.
The original-preserving capture consumer and complete smaller-orbit query remain
as described in the [[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|full capture sketch]].
Universal capture is equivalent to the target. The exact results here repair
two failed premises without supplying global coverage: a discrete cofactor
family cannot be replaced by its analytic limit beyond its proved precision,
and failure of an equal-potential test does not exclude every smaller endpoint
in the same smooth class.

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

## Held links and exact failures

- [[theory/models_computation/L5835_nested_cofactor_precision/_index|L5835: Exact cofactor precision and arbitrary second runs]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5836_two_run_shadow_rigidity/_index|L5836: The full two-run ray has no strictly paying cycle head]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5837_one_sixth_packet_capture/_index|L5837: A guarded one-sixth capture cylinder and its delayed stems]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5838_finite_equal_potential_siblings/_index|L5838: A finite exact decision for equal-potential smooth siblings]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5839_unequal_potential_affine_lifts/_index|L5839: Guard-preserving lifts of finite captures and a fixed-suffix cutoff]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840: Exact rough-unit boundary productions and retained excursion offsets]] is author-recorded at tier 0, with its quantified restrictions and proof.
- [[theory/models_computation/L5841_rough_unit_return_rank/_index|L5841: Open first-return descent after four finite exceptions]] is open at return existence and the strict return inequality.

## Boundary excursion proof sketch

The naive claim that every first return to the same or a smaller rough
unit strictly decreases (w,W) is false. Literal first returns include

```text
3 -> 5:       W 5 -> 6,
15 -> 45:     W 8 -> 11,
51 -> 125:    W 11 -> 14,
7 -> 17:      w=5, W 2 -> 4.
```

The respective S times are 1,6,10,2. Finishing the endpoint packets
gives boundary endpoints 6,51,159,17 with the same displayed weights.
These are ordinary convergent small orbits, not counterexamples to C.
All 22 unit-one states with W<15, including zero, were literally
completed; their largest input is 159. These tests also complete 7.

The repair tested was the following precise open assertion:

```text
For every positive boundary state outside {3,7,15,51}, the first
later actual state with rough unit w'<=w exists; if w'=w, its W'
is strictly smaller than W.                                   (R)
```

The three boundary faces at w=1 and K<=512 supply 1536 inputs. Every
first return completed; only the three displayed unit-one increases
occurred. The longest return was 2605 S steps at (L,K)=(1,498).

The cofactor extension tested all odd w<=201 coprime to 3,
L=0,1,2 and K<=32: 6630 positive inputs. A separate stress test used
w<=20001 and K<=16: 340014 positive inputs. Both tests completed all
returns and found only the four displayed exceptions. These domains
overlap; their counts must not be added as distinct evidence. The
100000-step safety cap would have reported an unresolved input, not a
basin or a failed theorem. No input reached it.

An independent formula replay checked 25047 boundary transitions and
all five equal-unit cases. The normalizer in L5840 received 398 literal
forward replays. These computations test the exact production and try
to refute (R). They do not prove (R), nor any bound on its return time.

Conditional consequence: (R), together with the four finite exceptions,
would give a well-founded descent on the natural pair (w,W), ordered
lexicographically, after each completed excursion. Initial and final
packet compressions are finite, and their counts are recorded. A move
to smaller w may increase the numerical current state; it is not then
accepted as a smaller owner. Instead the original n stays in its own
register until the conditional recursion reaches 0, producing the real
certificate S^i(n)=0 with 0<n. This describes how a cofactor rank could
replace the failed terminal-potential rank without false cancellation.
The hard word "completed" remains unproved: neither local coverage of
the boundary grammar nor the finiteness of a smaller-orbit oracle completes an
excursion through larger w.

There are two separate missing inputs in (R):

1. **Return existence, open.** A trajectory could stay at rough units
   strictly larger than its starting w for all subsequent boundary
   states. No finite test excludes this. A numerical trajectory on
   which the return search has not finished receives no terminal label.
2. **Return inequality, open outside the four counterexamples.** The
   direct equal-unit classification does not constrain a word of many
   boundary transitions that returns from larger units. The tests give
   a surviving conjecture, not an induction step. Further exceptions
   would refute (R) as written even if they themselves converge.

No assertion is made that (R) is strictly weaker than C; it has no
referee warrant and is not a K claim. It is a new explicit rank candidate
within the same arithmetic grammar. The first-return existence clause
already imports a global orbit question, so it cannot be silently
installed as an oracle or justified by the smaller-owner induction.

## Next construction and limits

Keep the original index, actual current state, complete inverse reserve,
and both finite affine counts. The held boundary map consumes every complete
ou packet while retaining the exact rough unit and binary valuation. Its local
coverage is not an outer termination argument. The direct equal-unit transitions
are classified; an excursion through larger units remains the hard case.

For two raw boundary rows separated by an arbitrary number t of packets,
the uncancelled equation of L5840 is completely classified in
[[theory/models_computation/L5842_fixed_row_first_returns/_index|L5842, which also establishes the weight clause through ten rows]].
Its finite reduction uses an explicit published logarithm bound. Return
existence and the unrestricted row count remain open. Neither a bounded
row census nor a compositional inequality proves that an excursion returns.

The [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|recursive head compiler]]
supplies a separate route through complete count decoding and an eventual
normal form for every fixed tail. Its guarded productions capture unbounded
packet families without requiring an actual same-unit return. Its remaining
link is occurrence on each unchanged original: the growing actual tail is
not controlled by a theorem that fixes that tail in advance.

The candidate first-return premise L5841 would imply convergence by
lexicographic induction on (w,W), with four finite exceptions. A smaller rough
unit can accompany a larger current integer, so that state is not accepted as
a smaller owner: the unchanged original is retained until a literal smaller
endpoint, or 0, is reached. The premise is not claimed strictly weaker than C.

The exact cofactor repair remains an alternative: a limiting 2-adic state may
replace the actual one only for a suffix consuming at most its proved h+2 bits.
The second center eta has no proved rationality or adequate integer approximation
bound here; even a shorter odd run need not close the same cofactor family.
The contracting-tail box u o^k p^d u, 0<=k<=24 and 1<=d<=24, supplies
symbolic paying continuations for all k except 21 in this box. It does not
force occurrence on the unchanged actual orbit. The complete smaller-smooth
unions capture all 32 tested packets, with nonzero first-owner defects at
r=1,3,5; their membership oracle does not force a meeting in general.

## Integrality and controls

All accepted endpoints are real nonnegative integers smaller than the unchanged
positive original. Inverse choices never replace the actual spine. The fixtures
n=93, the actual-unit crossings, and the certificate
S^117(135135)=142961=S^3(84717) with 28 odd runs remain required alternatives.
The plus-section UV identity at index 6 relates physical values 20 and 17;
the native basin minima are instead 5 and 17 for 3x-1 and 13 and 17 for 5x+1.
Thus those maps fail the literal coefficient/section identity. Generic affine
lifting, valuation bookkeeping and lexicographic induction distinguish none of
the controls by themselves. No unresolved trajectory receives a terminal label.
