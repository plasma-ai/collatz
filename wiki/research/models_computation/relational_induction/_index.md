---
name: research/models_computation/relational_induction
desc: "A guarded co-orbit induction with unequal clocks: exact donor clauses, arithmetic obstructions, and the open original-price trace condition."
created: 2026-10-27T17:33:05Z
updated: 2026-10-29T08:03:37Z
---

# research/models_computation/relational_induction

[[research/models_computation/_index|..]]

[[research/models_computation/relational_induction/crossing_grammar|crossing_grammar]]: A finite integer-anchor normal form for bounded extra odd work at a recharge exit, with exact ternary guards and incomplete coverage tests.

[[research/models_computation/relational_induction/evidence/_index|evidence/]]: Exact executable witnesses, bounded crossing screens and a complete finite endpoint-minimum calculation for L8230–L8236.

[[research/models_computation/relational_induction/failures|failures]]: Exact failure points for bounded catalogues, center valuations, original-price resets, arbitrary driver carries, and mixed real-adic shortcuts.

[[research/models_computation/relational_induction/guard_completion/_index|guard_completion/]]: Original-priced even departures, exact conditioned coverage, and the open mixed-state guard completion and trace.

[[research/models_computation/relational_induction/head_certificate/_index|head_certificate/]]: A conditional trace from the original smaller head, backward terminal certificates, and the unresolved original-price boundary.

[[research/models_computation/relational_induction/original_price_clauses/_index|original_price_clauses/]]: Original-paid native escape and copy clauses, with complete source guards and an open universal cover and global trace.

[[research/models_computation/relational_induction/paired_refill/_index|paired_refill/]]: Original-priced paired refill runs, a complete seven-head bank, and the open guard coverage problem beyond its fixed-envelope obstruction.

[[research/models_computation/relational_induction/prefix_grafts/_index|prefix_grafts/]]: Full-carry early grafts, a corrected original-price residual, and the open selector beyond a complete bounded-prefix reduction.

[[research/models_computation/relational_induction/refill_calculus/_index|refill_calculus/]]: Original-price refill clauses, exact anchor decoders, and the surviving positive-anchor and interleaved-crossing gap.

[[research/models_computation/relational_induction/top_bit_trace/_index|top_bit_trace/]]: A complete finite native-run checker with an original top-bit head; its terminal budget remains open after exact recharge and scheduling tests.

***

The target is convergence of every positive integer under the shortcut map
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. The proposed mechanism
allows unequal clocks, parameterized word relations, transitivity, and
strictly smaller integer induction calls. Its soundness is elementary;
complete arithmetic coverage and a decreasing trace condition remain open.

The [[research/models_computation/relational_induction/top_bit_trace/_index|original top-bit construction]]
uses the genuine smaller head h=n-2^floor(log2 n). Its complete native
run transitions and finite certificate budget isolate the open B2 terminal
bound. The shared-prefix reduction is proved, while a certified
post-prefix family refutes two fixed-center scalar ranks without refuting
that bound. This gives a separate full-target sketch with the original
source carry and head certificate retained throughout.

This is a separate induction on ordinary size. The comparison h<2m-1
must not replace the fixed original canonical rank in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|the interacting-source-word argument]].
The equal-clock and paired-return obstructions there are useful calibrations,
not a refutation of the broader calculus here.

## Soundness and the whole sketch

Let A(m) mean that the actual trajectories of m and 3m-1 meet, possibly
at different clocks. A(1) holds on the cycle 1,2. Fix m>1, suppose A(s)
for all positive s<m, and put n=2m-1. Every positive N<n converges by strong
induction on N: an even N halves, while an odd N=2s-1>1 reaches
3s-1, which co-orbits with the smaller s by A(s). In particular m
converges. Therefore a merger of n with any positive h<n proves A(m).

If h is odd, the allowable parameter is t=(h+1)/2<m; if h is even,
first halve h until its odd part or the base cycle. All parameters are
ordinary positive integers. Co-orbiting is transitive because two
intersections with one deterministic forward trajectory can be advanced to
a common later point.

Thus universal A implies the target, and the target implies universal A.
Existence of a smaller co-orbit head for every positive n>1 is likewise
equivalent to convergence. These are soundness reductions, not weaker
unproved premises.

The current sketch has these links:

1. **Held:** native forward and inverse word rules preserve actual
   co-orbiting, and positive strictly smaller calls are legitimate.
2. **Held at author standing:** [[theory/models_computation/relational_induction/L8231_guarded_run_merger/_index|the unbounded run merger]]
   and [[theory/models_computation/relational_induction/L8236_mixed_word_donor_substitutions/_index|two explicit mixed-word donor substitutions]]
   close their complete displayed guards. The
   [[theory/models_computation/relational_induction/L8237_three_uniform_refill_mergers/_index|three uniform refill clauses]]
   also close a long refill and two families of composed short refills,
   including every finite zero-direction realization on their guards.
3. **[GAP 1]:** describe the whole remaining native language by finite
   or recursively parameterized clauses. A finite set of literal fixed
   word pairs is excluded by [[theory/models_computation/relational_induction/L8230_bounded_word_cover_obstruction/_index|the bounded-word obstruction]].
   It does not exclude the proposed unbounded clauses.
4. **[GAP 2]:** supply original-price descent across arbitrary crossings
   of the ternary boundary and later physical refills. The exact family
   below isolates this missing input. Its first donor pays only for
   r<=14; the mixed clauses close further proper subguards. The
   [[research/models_computation/relational_induction/refill_calculus/_index|full anchor-and-carry calculus]]
   retains exact decoders, a short-refill odd-budget obstruction, and an
   all-clock nonpositive-anchor exclusion at a compound residual. The
   [[research/models_computation/relational_induction/paired_refill/_index|paired refill construction]]
   carries original smaller heads through arbitrary compound runs and
   supplies a complete seven-head phase bank. Its exits still need complete
   coverage: a native integer family separates the source from all seven
   companions by an unbounded factor, but its r=13 sources already have
   an earlier smaller joining head. The
   [[research/models_computation/relational_induction/prefix_grafts/_index|full-carry prefix construction]]
   treats the corrected r>=15 residual. It supplies a paying half-family
   and a complete bounded-prefix reduction for full-guard heads at an
   odd-run exit. The [[research/models_computation/relational_induction/guard_completion/_index|guard-completion construction]] adds two unbounded even-departure rules and excludes full-guard prefixes with at most three even blocks. More interleaved prefixes, adaptive ternary guards,
   later meetings, and the global trace remain unresolved.
5. **[GAP 3]:** prove complete positive coverage and the cyclic trace
   condition. Every infinite proof branch must force legitimate decreasing
   positive calls; merely closing a graph or reducing a density is not
   sufficient. Universal semantic smaller-head coverage is equivalent to
   the target; a finite recursively parameterized presentation remains an
   additional construction. No strictly weaker keystone standing is asserted.

A parameterized lemma can encode unbounded meeting clocks. Semantic
co-orbit equivalence does not turn a finite recursive proof into a finite
catalogue of fixed word pairs.

## Exact arithmetic in one progression

For an original progression n=2^k 3^e a+B, a>=0, a native forward
word of length j and odd count b has coefficient
2^(k-j)3^(b+e). After c odd inverses and d doublings the coefficient is

    2^(k-j+c+d)3^(b+e-c).

Remaining integer-affine on that progression requires c<=b+e.
A coefficient at most the original 2^k3^e then gives

    d <= j-b+floor(log2(3^e))-e,
    c+d <= j+floor(log2(3^e)).

These follow by maximizing c in the coefficient inequality; they do not
bound incoming work after arbitrary new ternary refinements. Strict
coefficient descent still requires pricing the constant and any finite
small exceptions.

For calibration, m=32a+8 and n=64a+15 give
T^6(n)=81a+20=T(54a+13), with
54a+13=2(27a+7)-1<n. The upper word OOOEE begins at 3m-1,
so its clock omits n's initial odd step.

The two length-22 expanding paired returns of L5294 start at odd m.
They already close in this induction because n=2m-1=1 mod4 has
physical descent OE. More generally, if m=2^(k+2)u-1, u odd,
3^k u=3 mod4 and x=2^k u-1>0, the upper 3m-1 follows
EE O^k EE and x follows O^k EO to (3^(k+1)u-1)/4.
This is a valid smaller source, but it does not address the even-m
family below. The source-quarter example 32895 versus 8223 meets at
182 with clocks 44 and 61, although 32895 physically descends earlier.
These are convention checks, not universal coverage data.

## A native even-parameter hard family

Write V=OOOOEOOOEEE. Its affine map is
F17(x)=(2187x+2363)/2048; F5(x)=(9x+5)/8 has word OOE.
For r>=1 and positive odd w satisfying 2^(11r+3)w=47 mod9, set

    M=2^(11r)w,    n=(8M-47)/3,    K=7r+1,
    z=3^K w-17.

Then n is an odd multiple of 3, n=3 mod4, and the A-parameter
(n+1)/2 is even. The native word OOE V^r reaches z and every
nonempty prefix exceeds n. The first case r=1,w=5 is
27291->30703->32788 at the macro endpoints.

At the fixed endpoint,
[[theory/models_computation/relational_induction/L8233_recharge_exit_inverse_bound/_index|the phase-and-carry bound excludes all smaller incoming heads]]
using at most K odd letters, regardless of their even work.
The [[theory/models_computation/relational_induction/L8232_signed_seventeen_phase_bound/_index|signed 17-basin potential]] also reduces every bounded
extra-odd budget to a finite collection of integer anchors; the exact
construction is in [[research/models_computation/relational_induction/crossing_grammar|the crossing grammar]].
It does supply additional paying clauses, but no complete selector.

The next physical state z/2 has the odd predecessor

    q=(z-1)/3=3^(K-1)w-6.

The exact original-price comparison is

    q<n iff [2^(11r+3)-3^(7r+1)]w>29.

The bracket exceeds 29 for r=1,...,14; it is negative from r=15
onward. Its decrease in sign follows from the increasing ratio
(2187/2048)^r; the finite positive range is exact integer arithmetic.
Thus the clause pays every guarded w through 14 repetitions and none
thereafter. Since q is a positive multiple of 3, its only ancestors are
q,2q,4q,... . The inverse tree of z/2 is exactly the union of those
doublings and the inverse tree of z. One later even step therefore adds
no paying head when r>=15.

This does not justify fixing the endpoint. [[theory/models_computation/relational_induction/L8235_fixed_exit_minimum/_index|The exact minimum at 32788]]
proves that n=27291 has no smaller ancestor at its exit at any clock,
while 10929 pays at the next physical state 16394.

Nor does a run counter prove termination:
[[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_index|a native EO continuation refills the same center arbitrarily]]
while every displayed physical prefix still exceeds the unchanged n.
A state-dependent carry invariant is not excluded.

## Controls, sources, and exact remaining input

The corresponding induction relations (m,3m-2) for 3x-1 and
(m,5m-2) for 5x+1 fail at m=3. The driver and upper trajectories
belong to disjoint actual native cycles. The evidence retains these
controls; none of the claimed positive clauses certifies them.

CRT constructs each finite witness as one ordinary positive integer.
It cannot select new parameters along an alleged infinite orbit.
Real and adic limits, residue density and a finite top bit do not
supply the missing trace condition.

[[../library/terras_1976_stopping_time_problem/_index|Terras's stopping-time coding]]
is background for the distinction between a finite native word and
universal stopping.
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|The mixed-base rewriting construction]]
motivates distinguishing dynamic steps from value-preserving rules and
a finite presentation from its termination proof. Neither source is
used as an unproved premise of the new claims.

The named broken link is **original-price trace descent across ternary
crossings and post-exit refills**. The full crossing normal form now
transports later native suffixes with their exact carries. At the compound
residual B^q EOE, B=EO V^5, all nonpositive head anchors are excluded
for r>=76 at every incoming clock and crossing depth. Complete two-odd-run
tests also leave actual integers uncovered. A positive-anchor bound or a
recursive guarded trace across more interleaved words remains unknown;
the tested bounded crossing band returns only inherited clauses. These
restrictions do not prohibit arbitrary positive anchors or later meetings.
An unbounded guard-coverage theorem or well-founded trace for the joint
system is still required, including positive sources outside this family.

The [[research/models_computation/relational_induction/failures|failure analysis]]
records the exact false shortcuts and the inputs that could reopen them.
The [[research/models_computation/relational_induction/evidence/_index|executable evidence]]
reconstructs the witnesses, finite tables and controls with no scratch
dependency. All filed results are at author standing; the target is open.
