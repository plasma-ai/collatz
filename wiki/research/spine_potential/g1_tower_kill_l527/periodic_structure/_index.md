---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure
desc: |
  Integer periodic constructions, exact repunit clock selection, coefficient barriers, and the open arithmetic and full-decoder steps.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection|arithmetic_selection]]: Exact continued-fraction and composition tests, reduced-clock factors,
count-ratio counterexamples, and the remaining arithmetic selection gap.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/cofactor_repairs|cofactor_repairs]]: Exact failures of pure-power runs and unreduced binomial inverses,
fixed-support scope, and the binary recurrence left open.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|coupled_selection]]: Exact factor cancellation, critical recurrence lifts, coupled norm and square obstructions, and the open parity-repunit selector.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence/]]: Exact author evidence for periodic closure, inverse arithmetic, norm obstructions, and complete finite complement tests.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope|factor_scope]]: All quotient parities, sharp formal cancellation counts, and complete finite clock tests without a residue-distribution inference.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|inverse_complements]]: Exact equal-clock complement decoding, the least-inverse bottleneck,
and counterexamples to congruence-and-interval sufficiency.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm_repairs]]: Pell and varying-base norm attempts, complete fixed-kernel CRT tests,
and the open changing-field selection beyond two scoped obstructions.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/prefix_decoder|prefix_decoder]]: A complete integer decoder for a specified floor-safe prefix strip, with exact finite scope and a uniform native obstruction.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary_lifts]]: Controlled-denominator height, primary-only selection, and a distinct-factor repair with an unresolved joint valuation and size condition.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit_selection]]: Partial prime-power repunit construction, complete clock reduction, coefficient restrictions, exact controls, and the open growing-precision selection.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/return_blocks|return_blocks]]: Exact cofactor cancellation and finite interval certificates, with counterexamples to two false shortcuts.

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/two_drop|two_drop]]: Exact two-drop power congruence and its bounded-depth obstruction, with finite native and control fixtures.

***

The target is [[theory/g1_tower/L10771_unbounded_depth_unit_toll_cycles/_index|L10771]]:
for each fixed $h\ge1$, construct cycles of positive integers prime to six

$$2^{K_i}m_{i+1}=3^d m_i+1,\qquad K_i\ge h,$$

at unbounded $d$. Period and source may vary with depth. These are generalized
multiplier cycles, not necessarily groups of ordinary Collatz steps.
The target is open.

## Whole construction sketch

1. **Held: exact closure.** For a word of length $t$, prefix clocks $a_i$,
   and total $N$, put $S=\sum_i3^{d(t-1-i)}2^{a_i}$ and
   $\Delta=2^N-3^{dt}$. By
   [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]],
   $\Delta>0$ and $\Delta\mid S$ recover all positive integer banks,
   every prefix divisibility, natural-unit conditions and exact valuations.
2. **Held: complexity requirements.**
   [[theory/g1_tower/L10767_integer_cycle_bank_spread/_index|L10767]] forces,
   for $d\ge2048$, bank ratio $W=\max m_i/\min m_i$ to satisfy
   $W>3^d/(4d)^{16}$ and $\ln W>d^2/(720\ln d)$.
   [[theory/g1_tower/L10769_single_drop_unit_toll_obstruction/_index|L10769]]
   requires at least two letters above $h$ for every $d\ge2$, even when the
   floor varies with depth.
   [[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
   forces the number of above-floor letters to grow with $d$ at fixed $h$;
   in particular two drops at floor one are impossible for $d\ge213$.
   [[theory/g1_tower/L10774_fixed_prime_run_cofactors/_index|L10774]]
   excludes any single fixed finite prime set for all odd run cofactors.
3. **Held: replacement interface.** Choose a one-run seed
   $U=(h^{u-1},h+E)$ and an unrestricted partner $V$ of the same length
   $u$ and clock $N=hu+E$. Put $Q=3^d$, $A=2^h$, $B=Q-A$,
   $H=2^E$, $Y=Q^u$, $X=2^N$, $g=X-Y>0$.
   The source cofactor obeys
   $Yz\equiv1+H\pmod{2H}$ and $A^u z\equiv1\pmod B$.
   Full closure is the exact complement congruence, numerator interval
   and word decoder on the
   [[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|complement
   page]]. The partner can have unbounded drop count and new primes.
4. **Held: the selection bottleneck.**
   [[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]]
   shows that any such integer cycle at $d\ge256$ has $u>d^2$ and
   $0<z/H<1/[Q2^{(h-1/2)(u-1)}]$. Thus $z$ is the least positive
   inverse of $Y$ modulo $H$, not a freely chosen larger lift.
5. **Held: scoped norm barriers.**
   [[theory/g1_tower/L10775_square_inverse_complements/_index|L10775]]
   excludes $Yz$ square at three-map depth $d\ge256$, allowing the norm
   base and partner to change. Natively it gives $du<2^{24}$ whenever
   $Yz$ is square. For any fixed finite set of squarefree kernels $c$,
   [[theory/g1_tower/L10776_fixed_square_class_complements/_index|L10776]]
   permits only finitely many $du$ with $Yz=ca^2$ at $d\ge256$.
   Changing kernels are not covered by this fixed-field theorem.
6. **Held: partial prime-power repunit reduction.**
   [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778]] removes
   the whole-depth factor cut, gives one coefficient across the complete
   admitted clock interval, and a common partner starting bank. Its
   first-drop law is necessary, not a substitute for full decoding.
   [[theory/g1_tower/L10779_repunit_coefficient_height/_index|L10779]]
   excludes rationally split quadratics and forces exponential coefficient
   height; [[theory/g1_tower/L10780_repunit_coefficient_complexity/_index|L10780]]
   excludes fixed prime support and bounded signed binary complexity.
   These results leave changing dense coefficients open.
   [[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 permits either factor and either excess parity]],
   and [[theory/g1_tower/L10786_extended_repunit_clock_selection/_index|L10786 gives the complete coefficient reduction in that larger interface]].
   [[theory/g1_tower/L10787_controlled_denominator_lift_height/_index|L10787 excludes fixed or subexponential denominators in positive square lifts]].
   [[theory/g1_tower/L10788_distinct_repunit_product/_index|L10788 gives a distinct-factor product at the required coefficient scale]],
   but its two displayed parameter families fail primary precision.
7. **[GAP 1: arithmetic selection.]** At every fixed floor, structurally
   choose unbounded $d$ and clocks for which the least inverse passes the
   exact smallness bound, bank integrality and next binary digit. No
   construction or uniform exclusion of changing parameters is held.
8. **[GAP 2: full decoder.]** Prove that those choices decode into an
   entire floor-$h$ partner. Congruence and interval alone do not suffice.
   The sufficient subclass's relation to the unrestricted target is unknown.
9. **Held conditionally.** Successful cycles prove L10771. Multiplication
   gives $N_{\mathrm{cycle}}/t>d\log_2 3$, so $0.99$ times that average
   is unbounded. The unit-toll inclusion would refute the sufficient
   generalized-cycle supplier L3789 under this family hypothesis only.
   The same hypothesis would refute the pointwise-slack suppliers L8833
   and L8843, by
   [[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|L15005]]
   (tier 0).
   It would not refute L527 or L3797, nor construct an infinite orbit
   of one fixed source.

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection|arithmetic
selection analysis]] corrects two false shortcuts: a continued fraction's
endpoint term cannot be dropped, and distinct inverse factors can compose.
Pure repetition fails, but exact cancellation between distinct factors is
not excluded. The complete first tests and the resulting repunit repair are stated below. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm
repairs]] decide fixed Pell powers, varying square numerators and fixed
square classes at their precise scopes. Free kernels merely reparametrize
the original inverse problem.

## Failures and their exact reopening conditions

| Proposed link | Standing and missing input | What lies outside the obstruction |
| --- | --- | --- |
| Nonperiodic blocks cannot cancel a new repunit factor | False; explicit rational fixtures cancel it and part of the old cofactor | Full old-cofactor cancellation and integer decoding |
| Fixed positive equal-clock alphabets can be rescued by choosing more orders | False for the retained alphabets, by empty integer-entry intervals | Fresh alphabets or blocks with mixed-sign individual fixed points |
| Paired doubling of distinct equal-clock seeds | Excluded after two levels by L10764 | Independently selected fresh complements |
| Positive elementary two-block substitutions | Seed cofactor conserved by L10765; equal-clock seeds fail after three occurrences | A construction outside that determinant invariant |
| Balanced growing-period words | Primitive numerator and denominator coprime by L10763 | Unbalanced words |
| One adjacent unit transfer repairs balanced words | Excluded natively for $d\ge128$ by L10766 | Many coordinated changes |
| Independently selected floor-safe prefix choices | Excluded natively for $d\ge65536$ by L10768 | Superlinear discrepancy from coordinated excursions |
| A fixed number of large drops, including two | Excluded at unbounded depth at each fixed floor by L10772 | Growing drop count |
| Every run cofactor is one | Run lengths strictly increase cyclically when $Q/A>8d$ | Nontrivial cofactors |
| All run cofactors use one fixed finite prime set | Excluded at unbounded depth by L10774 | Prime support varying with depth |
| Old-cofactor divisibility plus the numerator interval guarantees a partner | False for exact integer segments at $Q=9,27$ | The full numerator decoder |
| Unreduced binomial inverse lifts | Too large for $L\ge3$; small $L$ fails the clock window at large depth | Least residues with a new small-value mechanism |
| Last partial quotient plus one characterizes inverse smallness | False at $Y/H=9/4$ | Retain the exact endpoint ratio |
| Distinct inverse products never compose | False, including an exact odd-quotient example | Correlate distinct factors with the integer clock, then check the full decoder |
| A small word-count/modulus ratio excludes integer cycles | False on repeated native and control cycles | A separately proved arithmetic correlation statement; no count heuristic is used |
| A fixed Pell unit supplies increasing depth | Its relevant odd powers have fixed binary valuation | Change the base, then face the square barrier |
| Varying norm bases with $Yz$ square | Excluded at three-map depth at least 256 by L10775 | Nonsquare numerators |
| A fixed finite set of square classes $Yz=ca^2$ | Finite total exponents at depth at least 256 by L10776 | Changing classes; fixed-field arguments give no uniform exclusion |
| Integer equal-clock return maps preserve order | False at $Q=9$, sources $455<469$ returning to $59>53$ | Only the conditional cyclic-order statement L10770 is held |
| Primitive integer cycles always have coprime period and total clock | Open; finite tests do not establish it | Integer spacing beyond L10770's spread range |
| Exact inverse products require two odd quotients | False; even-even products can have the required valuation | Use the complete parity criterion |
| Formal-count sharpness classifies repetition for a singleton alphabet | False at G=4, P=x+1 | Require at least two positive coefficients |
| Whole-depth repunit cuts and least individual factors are necessary | False at the two exact negative-three and five controls | Split at the full prime valuation and allow lifts |
| A subexponential repunit coefficient supplies unbounded depth | Excluded by L10779 in this subclass | Exponentially large changing coefficients |
| Fixed prime support or bounded signed binary complexity of that coefficient | Finite by L10780 | Growing support and signed complexity |
| An admitted arithmetic endpoint suffices for the full decoder | Unproved; the decoder is not monotone in the clock | Test every admitted terminal length on the common-start orbit |

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/two_drop|two-drop
bounded congruence]] remains an exact reduction with useful control fixtures,
but cannot supply the target. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/return_blocks|return-block
analysis]] and
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/prefix_decoder|prefix
decoder]] retain their exact failure scopes.

## The live repunit selection

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope|all-parity inverse algebra]]
permits both odd-odd and even-even quotient cancellation. Its complete finite
combined-clock test does not find an arithmetic admission, and does not
refute changing factors. The formal count in
[[theory/g1_tower/L10777_positive_alphabet_factor_count/_index|L10777]]
classifies a polynomial cancellation mechanism; it supplies no probability
law for the remaining integer divisor.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit construction]]
uses the full prime valuation k=v3(2^e+s1), with s1=(-1)^(e+1), rather than
requiring k to be a multiple of d. For M=3^(du-k), the required coefficient
is the least residue of s(2^e+(-1)^e)/2^(2e+1) modulo M. The exact recurrence
8a_(e+2)=2a_(e+1)+a_e exposes a growing-precision selection problem.

The missing input is a rule producing these actual residues inside the
size endpoint and bank class as d grows at each fixed floor. Fixed-precision
periods and an unconstrained primary-only lift do not establish such a rule.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|distinct-factor repair]]
has an exact product identity at the correct coefficient scale, and its
first two concrete families have proved primary-precision obstructions.
The remaining test is simultaneous valuation and size selection with
changing coupled factors, followed by the bit, bank and whole partner.
Intermediate divisors of the old coprime square above the denominator
threshold are a separate unproved option. No constructive selection or
uniform exclusion is held. The control cycles recovered by the partial cut
show that its relaxed restrictions matter; the all-h native target stays open.

## Standing, integrality and controls

The claims L10762--L10770 and L10772--L10788 are author-recorded tier zero.
L10771 is open. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence
page]] gives exact finite domains, retained inputs and reproducible commands;
these checks do not provide independent verification.

A cycle's single positive integer source supplies every bank and the positive
integer run cofactors. Rational positivity, even with all banks above one,
does not supply that integer lattice. Separate family members may have
different sources and imply no compatible infinite orbit.

The closure and run identities also hold for negative three and natural five
on their positive natural-unit domains. Negative three requires the one-unit
correction in the run-size bound and excludes zero transformed banks in the
small fixed points. Numerical large-depth conclusions for three consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's published
logarithm measure]]. No measure for $\log_2 5$ is imported.
The fixed-support theorem consumes the published finite-rank unit-equation
finiteness premise and verifies its nondegeneracy hypotheses separately.
Control cycles are permitted; generalized-cycle construction need not fail
on those maps.

No external open problem beyond the stated generalized multiplier-cycle
problem is known here to follow from the precise selection gap. No
independence from Collatz or equivalence to the target is asserted.
