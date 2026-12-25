---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/extraction_proof_map
title: Proof map for original-conductor extraction
desc: |
  Four candidate proofs connect actual integer branch matching to
  an original prime-power deficit: bounded combinations, a fixed-point
  anchor, integer phase potentials and canonical integer returns.
  Their consumers are held, their deciding attempts and failures
  are explicit, and no uniform
  extractor on the remaining integral domain is supplied.
tags: []
sources: []
created: 2026-10-21T02:02:40Z
updated: 2026-12-24T11:34:59Z
---

# Proof map for original-conductor extraction

**Target and deciding criteria.** For every primitive positive exponent
word in the remaining domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]], obtain an omitted prime power of the original conductor,
a strict upper bound on its original gcd, or a proved sufficient
word structure that excludes integrality. The target is the full
extraction link, not the evaluation of a finite certificate collection.
Each candidate below is rejected only at its stated intermediate
claim, by an exact counterexample or an incompatible unbounded family.
A rational control cannot refute a hypothesis requiring original
integrality. All new results are author-recorded work by Plasma AI;
the unrestricted link remains open.

## Common input and consumer

The domain has positive exponents, \(K<A<2K\),
\(\Delta=2^A-3^K>0\), \(g=\gcd(\Delta,\rho)\), and
\(q=\Delta/g\). On an integral survivor \(q=1\).
Only the qualified exclusions actually listed in the combined sketch
are subtracted. This leaves the tier 0 results L576 and L587 unused.

| Link | Standing | Exact use |
| --- | --- | --- |
| L2 cycle equation | Tier 1 | Supplies the original cycle numerator and conductor convention; actual positive exponent branches keep their endpoint equations. |
| Whole-conductor torsion quotient | Author-recorded, no claim ID assigned here | The quotient by \(h\) is \(\mathbb Z/\Delta\); the word element maps to \(\rho\), and quotienting further by it gives \(\mathbb Z/g\). |
| Rotation and normalized-combination transfer | Author-recorded, proved on the permutation and bounded-digit pages | \(N\equiv\mu\rho\pmod\Delta\), \(g\mid N\), and \(\gcd(\Delta,N)=g\gcd(q,\mu)\). |
| Exact local deficit | Author-recorded, same proof | If \(t=v_p(N)<e=v_p(\Delta)\), then \(v_p(\rho)=t-v_p(\mu)\), and \(p^{t-v_p(\mu)+1}\) is omitted. Every other component stays in the displayed gcd identity. |
| L328 width comparison | Tier 1 derivation, retaining the published-source proof and computation qualification | \(2^A/\Delta<1024K^{14}\); it supplies a lower bound on the conductor, never an upper bound on the word numerator. |
| Existing structured exclusions | L368, L372 and L717 are tier 0; other named family arguments retain author standing | They may consume actual membership in their stated classes. No unproved membership is inferred from primitivity, rank or positive growth. |

The [exact torsion carrier](../../order_carrier_omission_path/torsion_carrier/_index.md)
and the [permutation transfer](permutation_carries.md) state the first
algebraic interfaces in full. No current claim ID is repurposed.

The conditional Bugeaud--Laurent conductor valuation budget remains
available, with its source proof unverified. It can bound
\(v_p(\Delta)\) but supplies no deficient digit of \(\rho\).
The printed two-logarithm dependence is not the old product of
two exponent logarithms. Neither it nor a whole-conductor order
floor is a missing numerator supplier in the map below.

## Candidate A: bounded combinations before unrestricted closure

1. **Held.** Form binary or ternary sums of actual rotated numerators.
   If there are \(M_b\) distinct values and \(W=\sum_i\rho_i\),
   then \(g(M_b-1)\le(b-1)W\). A strict comparison
   \((M_b-1)\Delta>(b-1)W\) produces a nonzero bounded-coefficient
   difference smaller than \(\Delta\), hence a local deficit by
   the common consumer. The [bounded-digit proof](bounded_digit_carries.md)
   gives exact same-cell selections, orders and nonunit corrections.
2. **Attempted and refuted on the proposed relaxed domain.** Prove all
   these sums distinct from positive primitivity. The word
   \((1,1,1,3,1,3)\) has an exact binary collision. The qualified
   exponential whole-gcd bound for the dissociated subfamily survives,
   with its stated threshold 512 and its explicit small-range obligation.
3. **Attempted and refuted on the proposed relaxed domain.** Replace
   distinctness by any fixed exponential value count. The held primitive
   saturation family has \(\log M_b=O(\sqrt K)\), despite exact
   positive branch matching. Its states are below 18, so a joint
   span-and-count estimate is not refuted. These are different tests
   of the same additive support mechanism.
4. **Held identity; attempted implication fails in direction.** A bounded
   zero collision has a fractional dual carry with denominator
   \(r=\Delta/\gcd(\Delta,\sum_i c_i u_i)\). Its denominator
   divides the retained \(g\). All integer collisions recover \(g\)
   itself; a bounded collection recovers only \(h\mid g\), leaving
   \(g/h\). No inequality covering that cofactor follows.
5. **Open extraction.** Obtain the strict span comparison, a deficient
   numerator valuation, or an actual sufficient word structure using
   exact \(q=1\). No such estimate was proved. The strict comparison
   is a sufficient target, not asserted to be an easier reformulation.

The mathematical rejection tests in steps 2--4 concern the stated
justifications, not every bounded selector. Larger digit alphabets also
introduce an integer zero carry already at base four. Unrestricted
smooth subtraction is not a repair: for exponent-difference gcd 1 or 2
its endpoint is the original gcd. The exact rational controls establish
these failures without being counted as integral survivors.

## Candidate B: use the trivial fixed point as an arithmetic anchor

1. **Held.** Put \(A_i=\rho_i-\Delta\). The actual branches give
   \(2^{e_i}A_{i+1}=3A_i+(4-2^{e_i})\Delta\). Their prime-to-six
   parts \(N_i\) have \(\gcd(\Delta,N_i)=g\) exactly; the
   quotient multiplier is a unit.
2. **Attempted and refuted on positive words.** Prove some \(N_i<\Delta\)
   using that signed recurrence. Both retained \((17,27)\) words
   fail this test on every rotation. The positive six-letter collision
   word fails it too, and the attained twin reaches equality. The
   [anchor calculation](bounded_digit_carries.md) retains every candidate.
3. **Exact integral specialization, without a new bound.** On \(q=1\),
   write \(\rho_i=\Delta n_i\). Then
   \(N_i=\Delta\operatorname{sf}_6(n_i-1)\), with
   \(n_i>1\). The recurrence alone supplies no decrease of this
   positive integer factor. A successful contradiction would need an
   additional inequality on actual cycle members, not cancellation of
   the original conductor or deletion of the carry signs.

The deciding failure is the proposed word-only size bound. No result
here proves that every possible integral-domain anchor argument fails.

## Candidate C: an inequality on exact unit-forcing integer rows

This candidate changes the object before normalization: retain positive
odd integers \(n\) with \(2^{e(n)}U(n)=3n+1\), rather than
relaxing them to positive rational rows.

1. **Held elementary consumer.** A nontrivial cycle has \(A<2K\).
   A potential satisfying \(V(U(n))-V(n)\le e(n)-2\) on all
   relevant rows would sum to the opposite inequality, excluding the
   original integral word. A cutoff version owes its finite remainder.
2. **Attempted; uniform supplier refuted above every cutoff.** For
   \(V(n)=a\log n+o(\log n)\), two exact integer paths with
   exponent strings \(1^r\) and \(2^r\) force every possible
   drift target \(\theta\) in \(V(U)-V\le e-\theta\) to
   satisfy \(\theta\le\log_2 3\). Bounded residue corrections
   are included in the obstruction.
3. **Attempted repair; refuted above every cutoff.** Add both neighboring
   2-adic valuations and let every coefficient depend on a fixed future
   itinerary window. Realizable binary-window transitions force a common
   logarithmic coefficient. Exact one-step valuation jumps give the
   wrong signs for improving either long-run drift.
4. **Attempted further repair; refuted above every cutoff.** Add the two
   neighboring 3-adic valuations as well. Exact CRT constructions retain
   the window and all dyadic costs while a triadic valuation grows.
   Transport and reset identities force nonnegative coefficients on the
   useful long-run terms. Eliminating the common logarithmic coefficient
   again gives \(\theta\le\log_2 3\).
5. **Scope remaining.** The [integer-potential proof](integer_phase_potentials.md)
   covers five finite-window coefficients and a sublogarithmic remainder.
   It does not cover arbitrary unbounded arithmetic potentials or
   estimates available only after actual cycle closure. No specific
   replacement of that kind is proved or supplied here.

These are open integer paths, not counterexamples to the cycle target.
Their purpose is to refute the universal pointwise supplier that the
candidate proof required. Increasing a cutoff, a residue modulus or a
fixed window length cannot repair that supplier. The unbounded path
proof is the deciding test; finite replays only check its formulas.

## Candidate D: canonical integer returns and modular closure

1. **Held.** Let \(M=2^{A+1}\) and choose the least positive
   odd integer \(r\) that realizes the complete exponent word,
   including an odd last endpoint \(n_K\). Its integer defect
   \(B=(r-n_K)/2\) satisfies
   \(MB=\Delta r-\rho\), so \(\gcd(\Delta,B)=g\)
   exactly. The multiplier is a unit. The
   [integer-return proof](integer_return_lifts.md) tests distinct
   original selections in one cell, the omitted 59, a selected 25
   in an original \(5^3\), and the attained twin.
2. **Proved size link; unresolved zero.** Qualified L328 gives
   \(\rho/(\Delta M)<512K^{14}/2^K<1\) for \(K\ge512\).
   The exact maximum-numerator envelope closes all 54038 smaller
   positive cells. Thus \(|B|<\Delta\) on the full positive
   corridor. But \(B=0\) if and only if \(\Delta\mid\rho\).
   Proving its nonvanishing without another estimate is the original
   target. This construction does not make that link easier.
3. **Attempted sign supplier; refuted.** Positive total conductor
   does not force \(B>0\): an exact 17-step integer path from
   165 to 167 has \((K,A)=(17,27)\) and \(B=-1\).
   Absolute value repairs the certificate's sign, not its zero case.
4. **Attempted first-dip repair; known gap remains.** Restricting
   the descent supplier to the first shortcut coefficient dip asks
   for the least-class margin in the coefficient-stopping conjecture.
   L22 is tier 1 only through shortcut level 30. The comparison
   with Lagarias's original Section 2.3 preserves its claims-checked,
   proof-unverified standing. The width estimate makes every
   nonleast lift descend and leaves exactly the least member; no
   uniform estimate for it is supplied. The 165-to-167 control is
   not a first-dip counterexample.
5. **Attempted modular repair; exact feasibility criterion proved.**
   The lifts \(r+Mt\) have \(B(t)=B+\Delta t\). Therefore
   \(B(t)\equiv0\pmod m\) is feasible exactly when
   \(\gcd(m,\Delta)\mid g\). All truncated conductor-prime
   valuations are invariant under lifting. A fixed modulus admits
   arbitrarily large nonclosing integer paths with primitive positive
   words and \(g=1\). A word-dependent modulus can reject a word
   only by containing an already deficient original component.
   This rules out lifting or modular matching itself as the missing
   supplier, not additional arithmetic that could select that component.

The retained result closes the stated size estimate and characterizes
its modular projection exactly. It removes no case of the remaining
integral domain and does not prove the required nonzero certificate.
Neither larger lift parameters nor a growing fixed-modulus census
changes the missing implication.

## Route choice and the exact remaining obligation

The retained constructions include the bounded original-gcd certificate
operation in candidate A and the exact integer-return operation in D.
Candidate A's uniform justifications by distinctness,
exponential support or unrestricted collision closure fail at their
stated scopes. Candidate B supplies no size improvement. Candidate C
does use exact integer forcing, but its complete proposed family of
pointwise potentials cannot reach the required drift. Candidate D has
a proved size bound, but its zero case is exactly the target and its
modular lifts supply no new deficient valuation. Its first-dip repair
stops at the existing uniform least-class margin. These results settle
the deciding attempts above, not the unrestricted target.

A continuation must provide a genuinely additional estimate on
matched integer cycles: for example, a joint bound on span and
collision fibers that implies candidate A's strict comparison,
or an explicit extraction of one of the already sufficient actual-word
structures. Such a statement must consume \(q=1\) before it is
discarded and account for every complementary conductor component.
There is no proved inverse theorem or quantitative supplier to insert
at that point. Directly asserting a nonzero canonical return would
rename the problem; its class-minimum and modular repairs do not prove
it. No further concrete replacement follows from the tested mechanisms,
and this map does not claim that every possible method is exhausted.

L526 therefore remains open. L2 and L328 retain their stated tiers;
L368, L372 and L717 retain their tiers. This map does not use L576 or L587.
The [evidence entry point](evidence/_index.md) checks the exact retained
controls and explicitly bounded domains. No source proof, independent
verification or all-word theorem follows from those finite checks.
