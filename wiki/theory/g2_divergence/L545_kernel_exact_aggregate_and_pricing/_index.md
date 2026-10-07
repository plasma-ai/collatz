---
name: theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing
desc: |
  L545 (kernel exact aggregate and pricing): THEOREM K-MOM at every
  3-adic scale, the counting law N_tau(Y) <= 2Y^(log_3 2), and a
  five-direction quantitative closure of aggregate detours, quoted
  and open here (the tree holds no proof); the residual is a lower
  bound on windowed coset minima, not another aggregate estimate.
  Map: charter family M_{3,c}, c=+1/-1, in Syracuse block form.
tags: []
sources: []
id: L545
statement: |
  Work in the q=3 charter family M_{3,c}, c=+1 the Collatz side and
  c=-1 its 3n-1 twin, in Syracuse block form.  The 3-adic kernel,
  its n-point statistics, Weyl sums, N_tau(Y), and the pointwise
  strata below are vocabulary of the recorded kernel aggregate and
  are not defined in this corpus; the clauses using them are quoted
  at author-recorded standing.
  (a) THEOREM K-MOM, EXACT AGGREGATE.  The kernel has n-point
  two-sided pseudorandomness at every 3-adic scale, with exact Weyl
  supremum 2^{m-1}.
  (b) COUNTING-FINAL LAW.  N_tau(Y)<=2Y^{log_3 2}; the exponent is
  the repeller dimension and the law strictly sharpens the mirror
  calculus's LD slack tails, filed as clauses (d) and (g) of
  [[theory/wall/wallk/L563_mirror_calculus_package/_index|L563]].
  Numerically, 0.6309<log_3 2<0.631.
  (c) PRICING.  The pointwise gap is measured from five directions,
  of which the recorded aggregate names four: Fourier supremum decay
  is only polynomial, the moment barrier persists, tail truth 2^{-T}
  is set against the proved 0.631 exponent, and the extremes are
  one-shot aperiodic.  The Fourier,
  moment, and completion detours are quantitatively closed: this
  aggregate calculus cannot reach pointwise minima.  The fundable
  residual is a lower bound on the windowed coset minima of L568's
  conditional reduction.
  (d) POINTWISE FENCE.  Nothing in (a)--(c) bounds a pointwise or
  windowed minimum.  The pointwise strata floors were refuted as
  worded and are not adopted here (their repaired wording, at
  narrowed scope, is
  [[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]]).
  [map: charter family M_{3,c} at q=3, c=+1/-1, Syracuse block form;
  all kernel-specific symbols retain the recorded kernel aggregate's
  conventions]
status: open
depends_on: []
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:11:43Z
---

# theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/evidence/_index|evidence/]]: Exact integer-power certificates for L545's own numerical display
0.6309 < log_3 2 < 0.631. The quoted kernel, Weyl, counting, and
quantitative-closure objects are not machine-checked.

***

**Significance.** This files the exact aggregate and pricing recorded in item
(2) of the kernel-program door under
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]].
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] and
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]], both refuted
as stated and re-scoped, name L545 only as a bare id in their defect records,
as read context and not consumption.  Its conclusion
is negative but sharp: exact pseudorandomness and the Archimedean counting law
do not buy the pointwise minima needed at the center gate, so repeating
Fourier, moment, or completion aggregate calculus is not a funded route.

**Exact arithmetic carried in-tree.** The exponent display is certified
without logarithmic floating point:
\[
 0.6309<\log_3 2
 \quad\Longleftrightarrow\quad 3^{6309}<2^{10000},
\]
\[
 \log_3 2<0.631
 \quad\Longleftrightarrow\quad 2^{1000}<3^{631}.
\]
The evidence leg evaluates both integer inequalities.  It does not evaluate
\(N_\tau\), whose definition and data are external to this corpus.

**Clause-level reconciliation.** The superseded statements of L567 and L568
consumed the kernel aggregate; their re-scoped statements do not, and their
defect records name L545 only as a bare id.  This card files the aggregate
itself rather than presenting consumer clauses as new consequences.  The bound
that remains absent is L568's missing object: no pointwise/windowed coset
minimum is lower-bounded here.

**Sign-site.** The ambient family keeps the \(c=+1/-1\) twin split visible,
as required by L273's transport discipline.  L273 proves that uncoupled
order/value reads transport between signs; pointwise minima require the
coupled, index-carrying coset datum where the \(+1\) can enter.  Accordingly,
the exact aggregate is priced as insufficient rather than silently treated
as a sign-sensitive pointwise statement.  The term “two-sided” in K-MOM is
retained as quoted terminology and is not reinterpreted here as a new theorem
about the \(c=\pm1\) transport.

**Standing and provenance.** Open: on 2026-10-07 the row was set to open,
because the tree holds its statement and no proof of it; the only verified
fragment is the decimal bracket \(0.6309<\log_3 2<0.631\) in clause (b),
certified exactly by the integer powers in `evidence/main.py`.  The proposition
is quoted from item (2) of the kernel-program door, which records the kernel
aggregate at author-recorded standing; no proof or independent verification of
it is present here.  The card records the statement, not a proof.  Only the
decimal bracket for the exponent is recomputed in this tree, and that
arithmetic check cannot promote or enlarge the quoted kernel theorems.
The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification.  Corrected 2026-10-07: the prose no longer presents
L567 and L568 as quoting the aggregate, since their re-scoped statements do
not; the statement's coset-segment family "named by L568" is not named on the
re-scoped L568.  On 2026-10-07 the statement's clause (c) residual was corrected
from "the coset-segment family named by L568" to a lower bound on the windowed
coset minima of L568's conditional reduction, the object L568's statement and
its "What this claim does NOT assert" leave missing.  On 2026-10-07 the
statement's clause (b) locator was corrected from "clause (d) of L563" to
clauses (d) and (g) of L563, the LD and LD-X slack tails that item (2) of the
kernel-program door cites as L563(d)/(g).  On 2026-10-07 the statement's clause
(c) was corrected from five directions listed as four "with the completion
route included in the closure ledger" to five directions "of which the
recorded aggregate names four": item (2) of the kernel-program door lists four
directions and names completion only among the quantitatively closed detours,
which the clause's next sentence keeps, so the correction drops the implied
identification of completion as the fifth direction.

**How to verify.** First check quotation fidelity against item (2) of the
[[research/wall/wallk/anchored_census_transport_l273/doors/kernel_k_program/_index|kernel K program door]]:
K-MOM, the exact Weyl supremum, counting law, five-direction pointwise gap,
quantitative closures, and pointwise-strata fence must all be present without
invented definitions.  Then run `evidence/main.py` for the two exact power
comparisons.  A machine leg cannot add content to a quotation, so it
deliberately does not claim to test the quotation-only kernel, Weyl, counting,
or completion objects.

**What this claim does not assert.** It does not define or reconstruct the
quoted kernel, prove the counting law, adopt the pointwise strata floors as
originally worded, or establish any pointwise/windowed minimum.  It also
claims no proof: the row is open.  The only fundable residual
named here is the lower bound on windowed coset minima that L568's
conditional reduction leaves missing.

## Roadmap

- [x] K-MOM, counting, pricing, closure, and pointwise-fence clauses are
  present at explicit author-recorded standing.
- [x] The only own-voice numerical display has executable exact-integer
  evidence.
- [ ] A proof of clauses (a)--(d) in this tree remains open; until one is
  filed the row is open.

**Next:**

1. Reconstruct the kernel aggregate's definitions and proofs in this
   repository before any consumer treats K-MOM or the counting law as
   load-bearing.
2. Spend new effort only on a lower bound for the windowed coset minima
   that L568's conditional reduction leaves missing; aggregate
   Fourier/moment/completion repetitions remain fenced by the quoted pricing.
