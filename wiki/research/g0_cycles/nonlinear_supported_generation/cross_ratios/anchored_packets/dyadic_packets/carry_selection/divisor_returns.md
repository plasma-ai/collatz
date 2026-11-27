---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/divisor_returns
desc: "Ordinary literal and support repairs, and native coarse matches that succeed after finer divisor boundaries fail."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/divisor_returns

***

[[theory/g0_cycles/nonlinear_supported_generation/L9116_divisor_return_carry_limits/_index|The divisor-return lemma]]
uses the actual integer source to pay C_u/d before decoding. It also
gives a uniform local failure, and shows that no nonidentity common
rational affine retuning repairs the consecutive blocks(5,1),(1,5)
with an integral endpoint. These are local statements; ordinary cyclic
selection remains open.

## Ordinary source windows

From245 the full odd path to1 is245,23,35,53,5,1, paying primes5,7,23,53.
Division by5 gives the first packet49,37,7 with exponents(2,4), peak49
below245, but prime37 is unpaid. The next source block35,53,5 has
inadmissible quotient carry1. Its changed-clock pointwise repair is

    source: 35,53,5,                 clock(2,6),
    target: 7,11,17,13,5,1,          clock(5,11),
    T_v(x/5)-T_u(x)/5=-9*(x-35)/2048.

This repairs literal endpoints and lowers the local peak53 to17, while
introducing unpaid primes11,13,17. Concatenating the packets remains an
open target. Choosing divisor7 for the first source block instead gives
35,53,5 with word(1,5); all target rows are already source rows and its
peak53 is below245. Changing the next endpoint divisor from7 to5 allows
the paid continuation5->1. The resulting path joins the source tail.
On an actual cyclic source, a target sharing a source state has the same
eventual periodic orbit, so such a join cannot give a different closed
cycle of smaller maximum. Paid local rows do not force a new component.

## Why fine return cuts cannot be imposed universally

In native3x-1 use the phase25,37,55,41,61,91,17,25 and divisor5. The
fine return blocks have words(1,1) and(2,1,1,4,1), carries5 and565,
and inadmissible same-clock quotients1 and113. Pointwise matching of
the boundary images5 and11 also fails at every target block length:
the orbit of5 is only(5,7).

Remove boundary55 and match a whole source traversal. Then the target
(5,7) closes, is supported by source states25 and91, and lowers the
maximum91 to7. Its clock(2,3) differs from the source(7,11). The defect is

    T_(1,2)(x/5)-T_(1,1,2,1,1,4,1)(x)/5=117*(x-25)/10240.

The native conductors are-139 and-1, carries3475 and5. The corresponding
negative ordinary cycles give the mirrored transfer. This is the
[[theory/g0_cycles/nonlinear_supported_generation/L9106_source_characters_and_phase_obstructions/_index|retained divisor-level M17-to-M5 control]],
not a new ordinary positive target. It proves that failed fine cuts do
not prohibit joint coarsening with changed target counts.

For5x+1 the source phase(33,83,13), divisor11, gives target(3,1).
Clocks change(3,7)->(2,5), conductors3->7, and carries99->21. The
same-clock quotient carry9 fails, but the changed-clock target is literal
and supported. It is the base cycle containing1. Positive ordinary1 has
no proper source-state divisor. Native M5, negative ordinary M5/M17,
and5x+1 through17 are retained separately. These controls are not
excluded by any argument here.

All lists, exact valuations, support comparisons, finite carry pairs and
defects are rebuilt by the [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|local evidence]].
The missing theorem must jointly select actual word carries, endpoints,
nonnegative closed occupation, nontriviality, rank decrease and original
support from one ordinary cyclic source. There is no general periodicity
implication from x to its smaller source-supported divisor x/d.
