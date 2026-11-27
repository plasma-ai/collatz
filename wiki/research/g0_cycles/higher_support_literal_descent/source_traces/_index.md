---
name: research/g0_cycles/higher_support_literal_descent/source_traces
desc: "Corrected block traces and source-centered native lattice projection close rational returns while ordinary decoder nonemptiness and rank remain open."
tags: []
sources: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T02:41:47Z
---

# research/g0_cycles/higher_support_literal_descent/source_traces

[[research/g0_cycles/higher_support_literal_descent/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_traces/evidence/_index|evidence/]]: Exact replay of corrected source traces, native conductor projections, literal returns and original-rank controls.

***

The [[research/g0_cycles/higher_support_literal_descent/_index|least-source sketch]]
requires a changed nontrivial positive ordinary target with rank below
the original source's (primitive odd period, maximum). The construction
here derives candidate numerators from actual source phases before
decoding a target word. It has complete rational examples, including
removal of 186793 on the retained fifteen-phase source. The ordinary
decoder-and-rank supplier remains unknown. All results are author-recorded;
the whole selector retains whole-L526 strength, with no weaker keystone
classification or independent acceptance.

Write m for the odd multiplier, b for the odd native forcing, and q for
the actual source's reduced denominator. For a positive exponent word w
of counts (K,A) and prefixes S_j, put

    N_w=sum_j m^(K-1-j)*2^S_j, D_w=2^A-m^K.

The native cycle root is b*N_w/D_w. Every phase has an odd numerator
and the same odd reduced denominator, coprime to m. The intended domain
is m=3,b=1,q=1; rational, negative and offset controls are kept separate.

## Arc mismatches and the exact arithmetic scope

For actual source arcs (i_s,j_s) with counts (K_s,A_s), define the
cyclic junction mismatch delta_s=x_(j_s)-x_(i_(s+1)). Their affine maps
are g_s(y)=x_(j_s)+(m^K_s/2^A_s)*(y-x_(i_s)). Composition gives the
concatenated word v a fixed point

    y*=x_(i_1)+M/D_v,
    M=sum_s m^(sum_(t>s) K_t)*2^(sum_(t<=s) A_t)*delta_s.

Indeed each mismatch is multiplied by the subsequent slopes; dividing
the total displacement by 1-m^K_v/2^A_v gives this formula. At an
integer source, M is integral and D_v divides M exactly when y* is
integral. At denominator q, D_v divides q*M exactly when the target
denominator divides q. This second condition is containment, not
ordinarity. On an integer source M is congruent to b*N_v modulo D_v.
Changing a decomposition of a prescribed word cannot change admission;
choosing the word from source data is still a separate open operation.

If a shorter word had M=0, it would return an original phase, contrary
to primitive literal determinism. For positive D_v, integer admission
therefore needs |M|>=D_v. That necessary bound does not supply admission.

At p^e dividing D_v the affine lap has translation
b*N_v*2^(-A_v) modulo p^e. Its vanishing is equivalent to
v_p(b)+v_p(N_v)>=e. A prime dividing b does not automatically remove
all its powers: m=3,b=5,v=1232 gives D_v=175,N_v=133 and translation
15 modulo25; its native root is19/5. For the offset-59 source 121|213,
the block residues are (4,1) modulo5 and sum to zero, while the full
numerator is coprime to59. Clearing one block factor does not clear the
full determinant without the forcing.

Higher factors need not introduce fresh primes. If r divides d, then
2^(ra)-m^(rk) divides 2^(da)-m^(dk), with all its prime powers. At
(k,a)=(3,5), 295 divides517135. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/conductor_scope|conductor scope analysis]]
also retains shared cyclotomic primes and the polynomial example
19/25=4*(19/5)^2-57. A degree-s polynomial gives denominator dividing
q^s, not necessarily q. Neither prescribed-pair reach nor these scoped
failures establishes a barrier to every ordinary source-conditioned rule.

## Corrected block traces

Suppose a primitive source has d actual consecutive blocks of the same
counts (k,a), and write P=m^k,R=2^a. Their boundary rows are
R*X_(s+1)=P*X_s+b*C_s. For a proper divisor r of d, put n=d/r and
average indices i+tr to obtain Y_i and B_i. Integer corrections give

    Z_i=Y_i+b*e_i,
    C'_i=B_i+R*e_(i+1)-P*e_i.

[[theory/g0_cycles/L2554_corrected_block_trace/_index|The corrected trace theorem]]
proves a complete target if each C'_i decodes as a positive word
numerator at (k,a). Its conductor divides gcd(n*q,abs(R^r-P^r)).
When the multiplicity n is coprime to the target determinant, conductor
containment follows. An ordinary source then gives a genuinely smaller
primitive target. For positive unit 3x+1 and a/k<2 it is nontrivial.
Neither averaging nor the macro equations alone supplies the decoder.

The source-first finite rule computes C'_i, then follows exactly k
normalized odd steps from C'_i/(R-P), requiring return, exponent sum a
and numerator C'_i. Target words are outputs of this rule.

For 122212212122, four (3,5) blocks have numerators (23,29,29,23).
The raw mean B=26 is even and fails decoding. The scalar correction
e=1 gives C'=31 and the closed word131, with phases(31,49,19)/5.
The source conductor8765 and primitive period12 fall to5 and3.
This source is rational, so its failure to clear a source factor is
not an ordinary-source counterexample.

For w=1411|1114|2113|1132 the numerators are(205,65,103,89) and
the conductor is4097977. The r=2 trace has B=(154,77) and
Y=(2030,2359)/893. Opposite parities exclude a common integer
correction. Correlated e=(1,0) gives C'=(73,205), word1123|1411,
and actual phases

    (2923,4831,7693,5993,2359,3985,803,1651)/893.

This is a complete sixteen-to-eight return with893 dividing4097977.

The multiplicity bound is necessary. For m=5,w=115|124|232 the
block numerators are(39,43,77), q=16003, n=3 and R-P=3. Averaging
gives word214 with root53/3. Scaling b to16003 gives ordinary source
boundaries(284327,282539,281293), but target848159/3 is nonintegral.
Integer corrections cannot remove the fractional part. Likewise,
1114|1123|1132|2122 has mean numerator173/2, so every integer
correction remains fractional. These failures motivate changing the
projection rather than relaxing conductor admission.

## The unit-forcing spread restriction

[[theory/g0_cycles/L2555_ordinary_block_spread/_index|The block-spread lemma]]
uses an order inversion of the actual boundary permutation to prove

    abs(b)*q*(max C-min C)>=2*(R+P).

For an ordinary source q=1. The six possible (3,5) numerators have
spread30<118=2*(32+27), excluding every primitive ordinary unit source
made from two or more such blocks. In contrast the offset-59 six-cycle
has C=(29,31), boundaries(355,353) and59*2=118. Equality is allowed.
This is an integer-order and unit-forcing distinction, not just a test
of prime translations. Arbitrary totals need not admit these balanced cuts.

A repaired trace survives a first test outside the excluded spread range:

    w=111124|114112|411211|321121,
    (k,a)=(6,10), C=(697,1729,4259,3227),
    X=(76687339,59972099,56034089,72749329)/7900085.

Its spread3562 exceeds3506=2*(1024+729). The source is primitive of
period24. The boundary mean42/5 has raw numerator2478, which fails
decoding. The correction e=-1 gives2183, word221221 and primitive
period-three cycle(37,29,23)/5. Ordinary large-spread coverage remains
open; this example is rational.

## Source centers projected onto the native lattice

The retained word(1^12,2,3,7) has no balanced consecutive partition at
a proper common divisor. A source center avoids this partition requirement.
For target counts (k,a) set

    D=2^a-m^k, Q=gcd(q,abs(D)), L=abs(b)*Q,
    h=L/gcd(L,abs(D)), y=s/Q, C=D*s/(b*Q),

where s is an odd multiple of h chosen near Q*H for a source-derived
center H. [[theory/g0_cycles/L2556_native_conductor_projection/_index|Native lattice projection]]
makes C an odd integer and, conditional on exact decoding, makes the
complete target conductor divide q. On an ordinary unit source Q=h=1,
so y is already an odd integer. Its return is still unproved.

The finite rule takes the two bounding odd multiples at Q*(H+e),
e in {-1,0,1}. It tests arithmetic and harmonic centers separately.
At full counts, H uses all phases. At counts(K/d,A/d) it uses the
d phases in each shift-by-K/d class. A harmonic center of positive
phases is their weighted arithmetic average with weights proportional
to reciprocals. It need not retain the conductor before projection.
Every decoded return is checked against the original primitive rank.

The fractional-mean example above has H=173/94 at counts(4,7).
The lattice chooses85/47, numerator85, decoding to1213. The m=5
nonunit-multiplicity example has H=53/3 and Q=1; candidate17 closes
on(17,43,27), conductor1 and primitive period3 rather than9. For
b=16003 it similarly closes on(272051,688129,432081), all ordinary.

For w=(1^12,2,3,7), q=2428309=13*186793 and target counts(5,8),
the arithmetic centers yield no return in this finite rule. Actual
phases at zero-based indices1,6,11 are

    (22897259,189887723,1457971559)/2428309.

Their harmonic center is

    H=576284250098895903436333/23148581114810972906735,
    323/13 < H < 325/13.

Here Q=13,h=1; the lower candidate323/13 has numerator323 and
word11141, closing on(323,491,743,1121,211)/13. Its primitive period
is five versus the original fifteen, and186793 is removed completely.
This three-phase coefficient and rounding law supplies both cancellation
and literal closure on the required rational test, not an ordinary theorem.

## Controls, rank failure and the remaining implication

The native ordinary 5x+1 cycle(13,33,83) has arithmetic mean43,
which returns on(43,27,17), reducing maximum83 to43 at period3.
The harmonic rule also yields that lower cycle. Native five17,
minus5, minus17 and their negative3x+1 conjugates have no lower
output within this rule. The six- and eleven-phase offset-59 sources
also have none. Coprime controls are tested at full counts rather than
excluded because a reduced fold is unavailable.

The balanced offset-59 trace has a stronger scalar obstruction: B=30,
so every integer correction has C'=30+5e, while no (3,5) word
numerator is0 modulo5. Denominator bookkeeping does not force decoding.
This control does not satisfy the ordinary unit-forcing hypothesis.

For w=1114112311322122, q=11862565, one full-count harmonic
projection translated by one decodes to2221111221226111. Both
periods are16 but the maximum rises from110509913/q to177193541/q.
The rank guard rejects it. Closeness of one seed to a mean does not
bound its whole cycle. This does not refute the
[[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_index|ordinary E<12 criterion]],
whose positive-window hypotheses are different.

The eight-phase calibration11311213 has no return among twelve
full-count candidates, although its
[[research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps|positive-window repair]]
succeeds. Thus this projection is not a universal rational replacement
for windows. Repeated five13 and repeated fixed-point inputs are
explicit primitive-rank controls, not sources of artificial descent.

The whole sketch now has the following exact standing. Least-source
selection is held. Trace transport, full native admission and the
spread exclusion are proved conditional or scoped steps. The open
input is a changed decoded positive ordinary target with smaller
original rank, supplied from every least hypothetical ordinary source.
Balanced large-spread decoding and unbalanced or coprime coverage
remain unresolved. The projection has a tested own-frame continuation:
use the ordinary grid and source-order restriction to control decoding
and, at full counts, couple the resulting return to positive windows
with E<12. The latter bound is not implied by seed proximity. The
[[theory/g0_cycles/L2553_positive_lap_rounding/_index|positive-lap theorem]]
supplies representations of admitted targets under its matrix inequality,
not their existence. Arbitrary
[[theory/g0_cycles/L2546_nearest_crt_seed_bound/_index|bounded arithmetic seeds]]
still lack later trapping, nontrivial-return and returned-period bounds.

The [[research/g0_cycles/higher_support_literal_descent/source_traces/evidence/_index|exact replay]]
retains all source words, returned witnesses, finite failures and native
controls. No failed finite repair or prescribed-pair characterization
proves that every credible ordinary selector has failed.

The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement continuation]] tests actual return-word refinement, proves a finite root bound, and isolates the ordinary nontriviality and positive-window coupling gaps.
