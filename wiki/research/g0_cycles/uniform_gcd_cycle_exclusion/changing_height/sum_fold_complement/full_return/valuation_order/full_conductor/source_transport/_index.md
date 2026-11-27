---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport
desc: "Full-source conductors, uniform repeated-row packing and the two-copy mean-cylinder gap."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:57:28Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/cyclic_tests|cyclic_tests]]: Exact unequal-denominator, H31, H37 and mixed-walk fixtures; sign and raw-source transformation failures.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|evidence/]]: Exact reset duals, analytic-tail bases, full-source reconstruction and cyclic correction controls.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/relaxations|relaxations]]: A positive-weight joint-valuation obstruction and the exact failure of the primitive-sum radius relaxation.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|repeated_rows/]]: A uniform repeated-row restriction and a two-copy mean-cylinder attack, with exact seed and shortening obstructions.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/window_covering|window_covering]]: Multiple-cut window inequalities and exact covering examples, with their common-radius obstruction.

***

The target remains the globally least primitive nontrivial positive ordinary source in $E_{\min}$, with $K=2t$, total $2a$, constant $H\ge21$, $D=2^a-3^t>0$, and guards $\gcd(D,2^H+1)>1$, $\gcd(M,2^H-1)>3$, $M=2^a+3^t$. It remains open. The held residual is $H\ge40$, $H\ne43$. No new height cutoff, keystone classification or full cycle exclusion is asserted.

## One complete source and the two branches

1. [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The complete ordinary conductor]] is $Q=q_Dq_M$, with $q_D=D/\gcd(D,B+1)$, $q_M=M/\gcd(M,B-1)$ and $v_i=K_i/Q$. Full ordinary reconstruction is exactly $Q\mid K_i$; it includes the grid. The actual difference condition gives $q_M\mid K_i$, leaving $v_i=J_i/q_D$, $J_i=K_i/q_M$. Both planes, every inverse phase and original primitive rank remain those of one source.
2. [[theory/g0_cycles/L2344_joint_reversal_unit_lattice/_index|The reduced joint conductor and integer lattice]] give $g=\gcd(2^{a-rH}+3^t,B^2-1)$ and an exact positive recurrence for $v_i$. This is a structural identity; it imposes no upper bound on the units.
3. [[theory/g0_cycles/L2345_cyclic_quotient_correction/_index|The order-sensitive cyclic correction]] preserves both actual plane denominators, unequal block denominators and the propagated odd grid. Its signed forcings need not have a common ordinary block numerator. [The exact fixtures](cyclic_tests.md) decide the broad sign and automatic-transformation inferences at their actual scope.
4. Write the normalized sum word $\beta=\gamma^k$ with $\gamma$ primitive, high-letter count $h$, length $n$ and total $b$. For $k=1$, the source has $h\ge r\ge19$. **Gap A:** exclude full $q_D$ cancellation after actual $q_M$ cancellation on this source, or construct a genuinely smaller ordinary source with all required predicates.
5. For $k\ge2$, [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] give $\log_2(5s/4)>H+2/5$ for the $s$ variable flag columns, with $0<s\le\min(h,r,kh-r)$, and hence $r,s,h>2^H$. If $k>2^{q-1}$, then $s/\gcd(s,q)>2^{q(H-1)+2/5}$. This proof uses no power-separation premise. **Gap R:** exclude the remaining actual repeated-source row maps with these unbounded counts. For $k=2$, [[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|The two-copy mean exchange]] supplies an exact necessary valuation and coupled binary/ternary cylinder at an absolute-order exchange; mixed normal cores and groups with common reversals remain open.
6. [[theory/g0_cycles/L2342_difference_conditioned_unit_ceiling/_index|SC]] would supply a strict small unit after full difference cancellation. [[theory/g0_cycles/L2341_sum_denominator_height_bound/_index|SH]] is a distinct actual-sum supplier. More generally define $\mathrm{SH}_m$ to say that every primitive rational $3x+1$ cycle above one whose actual nontrivial denominator divides $2^H+1$ has at most $m$ exponents above $H$. Then $\mathrm{SH}_{10}$ would settle Gap R and $\mathrm{SH}_{18}$ would settle Gap A. These suppliers are open; no implication in the reverse direction or strict-strength comparison is proved.
7. Gaps A and R together would exclude $E_{\min}$. Together with the separate changing-height argument, that covers globally least even-even sources only. Odd-gcd and coprime primitive sources remain separate.

For the SH implication, an ordinary sum denominator one would give a positive ordinary forcing-one sum cycle of strictly smaller primitive period, unless it is the fixed point one. The latter is impossible because all original phases, and hence their weighted average $z$, exceed one. Global least primitive rank excludes the former. This is where leastness enters the supplier argument; none of the rational reconstruction identities supplies it.

[[theory/g0_cycles/L2348_long_reversal_gap_unit_bound/_index|A long reversal gap proves a strict small unit]]: one whole primitive sum period suffices if $g\le B-1$, and two whole periods suffice without that extra condition. Thus SC holds for $h\le2,g\le B-1$. This is a limited real subcase, not the generic actual-conductor conclusion.

## Exact failure points and next tests

The [failed relaxations](relaxations.md) retain two different obstructions. A positive-weight $h=8,k=4,r=19$ flag pattern survives the joint two-adic/three-adic common-radius relaxation, but local forcing transport excludes every ordinary source realizing it. The same transport applied only as a unit-size relaxation in the primitive-sum case is passed by [[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_refutation|the guarded $H=42$ counterexample in the broad ceiling's refutation]]. That source fails the actual difference condition modulo 79, so it does not refute SC or the required source-conditioned conclusion.

The primary missing input is a bound on the signed cyclic correction **after actual $q_M$ cancellation**, strong enough to force sum noncancellation, or a word-changing operation proving common forcing, admissible numerator realization and original-rank decrease. Fixed-itinerary projective order and finite inverse histories do not provide that input.

The repeated branch has a uniform necessary count bound, and its next link is the same-source cylinder $c\rho_i=3^{N_i+N_{i-1}}v+2^{A_i+A_{i+1}}u$ at a normal two-copy exchange. The terminal mean has valuation $\alpha+A_{i+1}\ge2H+2$. The two exceptional normal prefixes are excluded; arbitrary mixed cores and common-reversal groups remain. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/_index|The complete repeated-row attack]] gives the proofs, the finite first tests of the open all-output supplier and the exact failure of residue-based ordinary shortening. It does not replace the primary actual-conductor obligation or settle the cases $k\ge3$.

The proved and refuted claims are author-recorded; the uniform seed suppliers remain open. The [transport and cyclic evidence](evidence/_index.md) and [repeated-row evidence](repeated_rows/evidence/_index.md) supply the finite certificates and named fixtures needed by the arguments. There is no independent verification or proof of the target.
