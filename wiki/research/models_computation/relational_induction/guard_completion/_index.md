---
name: research/models_computation/relational_induction/guard_completion
desc: "Original-priced even departures, exact conditioned coverage, and the open mixed-state guard completion and trace."
created: 2026-10-28T04:55:00Z
updated: 2026-10-29T05:12:28Z
---

# research/models_computation/relational_induction/guard_completion

[[research/models_computation/relational_induction/_index|..]]

[[research/models_computation/relational_induction/guard_completion/evidence/_index|evidence/]]: Exact runnable checks for guard completion, native merger macros, finite prefix exclusion, and controls.

***

The target is convergence of every positive integer under shortcut 3x+1.
Write A(m) for co-orbiting of m and 3m-1, with n=2m-1. Under A(t) for
0<t<m, every positive integer below n converges. A native co-orbit head
0<h<n thus closes the induction call. Unequal clocks and transitive
composition are sound, but require complete guard coverage and a decreasing
trace. Universal semantic smaller-head supply is C-equivalent.

## Current argument

1. **Held:** the paired-refill certificate carries an original smaller head
   through arbitrary native compound blocks. Its positive integer valuation
   terminates each individual maximal run.
2. **Held:** [[theory/models_computation/relational_induction/L8256_conditioned_refill_density/_index|constant conditional merger density]]
   is compatible with unbounded merger altitude. The full source congruence
   matters; the inverse endpoint's unconditional integrality cost cannot be
   substituted for it.
3. **Held:** [[theory/models_computation/relational_induction/L8258_even_departure_run_mergers/_index|two unbounded even-departure rules]]
   close additional guards while retaining the original smaller head. The
   complement reduces to the actual mixed pair (u,9u+2). Its first native
   substitution to A(k) has a complete cylinder with k>n, so cannot pay the
   original induction price. [[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|An unbounded direct merger closes one eighth of that complete cylinder]]
   uniformly in the earlier refill parameters, without calling A(k).
4. **[GAP 1]:** supply an original-priced closure or valid residual transition
   on every such mixed-state guard and on the other departure cylinders.
   The complementary odd-run rule changes the orientation to source 9u+2
   and original head u. Contracting runs then produce source 3^(j+2)v+2
   and head v, where u=4^j v. The open exit rule must keep that exponent,
   orientation, full native carry and original price together. A local
   smaller parameter cannot replace the original source.
   [[theory/models_computation/relational_induction/L8262_first_mixed_terminal_price/_index|The first contraction family's terminal head 2 already pays the original price]],
   and its retained ternary guard excludes head 1. This boundary does not
   automatically persist after further unpriced returns.
5. **Held restricted negative decision:** [[theory/models_computation/relational_induction/L8257_three_even_block_exclusion/_index|the three-block exclusion]]
   leaves four or more blocks in the full-guard prefix box of L8252. Deeper
   ternary guards and meetings after the odd-run endpoint remain available.
   **[GAP 2]:** an exact quotient or certified lower-bound potential for all
   remaining interleavings is still missing.
6. **[GAP 3]:** cover the shorter refill language and all subsequent run types
   with a global decreasing positive integer trace. The
   [[theory/models_computation/relational_induction/L8260_departure_return_rank_obstruction/_index|specified two-valuation rank failure]]
   does not exclude richer relation-dependent ranks. The
   [[theory/models_computation/relational_induction/L8259_departure_helper_equivalence/_index|universal P helper]]
   is itself C-equivalent and is not a proved premise or a weaker keystone.

## A trace from the known-convergent original head

Under strong induction below the original n, the unchanged h<n converges.
For each actual head endpoint q define tau(q) as its remaining steps to
{1,2}. This is finite even when q>n, because q lies on h's actual orbit.
An unclosed macro that advances that orbit by a positive number of steps,
and whose endpoint stays outside {1,2}, strictly decreases tau. No bound
on tau, or conjectural convergence for an unrelated larger input, is used.

Consequently a complete guarded relation grammar would be sound if every
nonclosing macro advances the original head and every reachable state
whose head belongs to {1,2} has a proved closing rule. Tau supplies its
global natural-number trace. Source-only transitions would additionally
need a proved fairness or termination condition. This trace uses a finite
integer convergence certificate supplied by induction, rather than only
valuations that stay finite at a profinite limit.

The native first-contraction boundary is supplied by L8262. The full
boundary invariant and grammar are open. They cannot be omitted:
the actual pair n=27,h=5 has head 2 at clock 3, while the source is
31>27. Thus merely running a smaller head to its cycle does not force
source price payment for arbitrary pairs.

[[research/models_computation/relational_induction/head_certificate/_index|Backward terminal conditioning retains the original-head certificate and tests its arithmetic constraints]].
At terminal odd-run length two, a preceding S-run return satisfies
S+1=v3(2j+9). This supplies a concrete constraint on an otherwise
rechargeable expansion. Its extension to larger terminal runs and
arbitrary histories with the original full guards is open. That page
also makes the two bounded-odd infinite block languages explicit
unresolved coverage targets; finite native samples do not exclude them.

## Mixed exits and a failed cycle supplier

Write R_a(v) for source 3^a v+2 and original head v. The complete
even exit v=2 modulo 4 gives, after source EE and head EO,

    source=J^(a-1)(x), head=x,
    x=(3v+2)/4, J(x)=3x-1.

At a=2 this is an A(x) pair in the opposite orientation. The induction
price is still the original one. For a general affine pair (3^a v+D,v),
the next native synchronized step changes the carry according to the
actual parity of v and D; discarding that carry is not a closing rule.

For an odd head v=2^b z-1, the source shadows an actual 3x-1 orbit on
the signed carry d_0=3^a-2 for exactly b steps. This follows by transporting
3^a*2^b*z-d_0 through the native letters, and assumes no convergence of
the auxiliary map. At a=2 the carry cycle 7,10,5 gives the unbounded
source word (OEO)^q and its two partial phases. At a=3 the carry cycle
starting at 25 has eleven letters OOOEOOOEEEO. There is no proved finite
cycle bank for all a supplied here.

[[theory/models_computation/relational_induction/L8263_mixed_cycle_supplier_price/_index|The all-phase cycle supplier is unpaid throughout the first a=2 odd run]].
Its least possible head is (16v+1)/3, at least the previous unpaid k.
This rules out that entire incoming cycle language at those endpoints,
not arbitrary interleavings or later relational compositions. A useful
repair must retain the full head certificate and carry provenance, prove
the terminal boundary for the enlarged grammar, or provide suppliers
outside this cycle class.

[[theory/models_computation/relational_induction/L8267_unbounded_escape_clause/_index|A priced clause after the unbounded OEO escape]]
provides such a supplier outside the cycle language. Its exact exit word
and original-price inequality hold on inhabited guards for unbounded
r,t. The complementary
[[research/models_computation/relational_induction/original_price_clauses/_index|original-price construction]]
retains a fixed incoming core, bounded-language failures and a full-native
Mersenne price gap. These extend the successful guard cover; complete
coverage and the original-head global trace remain open.

## Where the probabilistic shortcut fails

[[theory/models_computation/relational_induction/L8255_inverse_first_crossing_code/_index|The quadratic first-crossing estimate]]
concerns a formal inverse-word code, not all actual original-priced heads.
For source word F with (K,C_F,L) and head G with (k,C_G,d), a merger means

    3^k 2^L h = 2^d(3^K n+C_F)-2^L C_G.

After the native source binary guard, the ternary cost is determined by
constants if k<=K, and after necessary constant divisibility uses only
k-K further digits if k>K. Existing ternary conditions can reduce it again.
This invalidates an independent 3^(-k) conditional cost. Moreover, a bounded
first moment does not imply positive probability of no head: the count
identically one is a counterexample. No Poisson or independent hazard law
is a premise. An aggregate asymptotic horizon-tail conjecture remains open;
conditional counterexamples do not refute an unconditioned statement.

The finite horizon computation over terminating integers is only a finite
measurement. It proves neither a common asymptotic exponent nor that every
relational proof must first return physically to a prescribed height band.
The original-price unbounded mergers directly disprove that uniform demand.

## Finite calibrations and their exact limits

The helper search checks every binary cylinder through depth 20, using the
forced clock offsets, full carries, native guards, and whole-progression
smaller calls. Without upper descent its covered mass is 158037/1048576;
with the separate helper's upper descent it is 58705/65536. Neither count
asserts persistent noncoverage at greater depth. The unbounded rules are
proved from their formulas, not inferred from those counts.

The r=15,s=87 source with the full ternary guard and U=11 modulo 16 has
631 bits. The complete pre-descent one-block selector excludes only O^a E^e
through clock 1159. The retained bounded two-run check examines 4640064
candidates at all 1161 pre-descent endpoints with O^a E^e O^b E^f,
1<=e<=64,0<=f<=64,1<=b<=v3(2^f z+1), and maximal admissible a
up to floor(log2 n). It finds no paying head. This does not determine the
unrestricted first merger clock or exclude larger even exponents.

The literal seed F=OEEOEEEEOEO,G=EOEEOEOOOEE, m=1754 modulo 2048
joins 3m-1 and m at (243m+1810)/2048. Its upper prefix OEE already
reaches (9m-2)/8<2m-1. Thus this seed adds no residual case in this
separate size induction. Under 3x-1, the natural pair (3m-2,m) requires
incompatible residues 295 and 294 modulo 2048 for those same words.
No assertion about unexamined extensions of this seed is consumed.

## Integrality and standing

Every source, head and induction call is one ordinary positive integer.
Finite valuation terminates its own run; CRT supplies separate finite
witnesses, never a single infinite itinerary. Both original controls remain
open at m=3 via disjoint cycles, and the helper controls fail explicitly.
All results are author-recorded. Universal arithmetic coverage, the global
trace, and the conjecture remain open.
