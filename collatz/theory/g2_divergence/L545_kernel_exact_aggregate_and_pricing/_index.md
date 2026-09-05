---
name: theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing
desc: |
  L545 (kernel exact aggregate and pricing): source registry row
  L404 records THEOREM K-MOM at every 3-adic scale, the counting law
  N_tau(Y) <= 2Y^(log_3 2), and a five-direction quantitative
  closure of aggregate detours; the residual is pointwise
  coset-segment minima, not another aggregate estimate. Map: charter
  family M_{3,c}, c=+1/-1, in Syracuse block form.
tags: []
sources: []
id: L545
statement: |
  Work in the q=3 charter family M_{3,c}, c=+1 the Collatz side and
  c=-1 its 3n-1 twin, in Syracuse block form.  The 3-adic kernel,
  its n-point statistics, Weyl sums, N_tau(Y), and the pointwise
  strata below are vocabulary of source registry row L404 and are
  not defined in this corpus; the clauses using them are quoted at
  that row's recorded standing.
  (a) THEOREM K-MOM, EXACT AGGREGATE.  The kernel has n-point
  two-sided pseudorandomness at every 3-adic scale, with exact Weyl
  supremum 2^{m-1}.
  (b) COUNTING-FINAL LAW.  N_tau(Y)<=2Y^{log_3 2}; the exponent is
  the repeller dimension and the law strictly sharpens the mirror
  calculus's LD bounds recorded under source registry id L339.
  Numerically, 0.6309<log_3 2<0.631.
  (c) PRICING.  The pointwise gap is measured from five directions:
  Fourier supremum decay is only polynomial, the moment barrier
  persists, tail truth 2^{-T} is set against the proved 0.631
  exponent, and the extremes are one-shot aperiodic, with the
  completion route included in the closure ledger.  The Fourier,
  moment, and completion detours are quantitatively closed: this
  aggregate calculus cannot reach pointwise minima.  The fundable
  residual is the coset-segment family named by L568.
  (d) POINTWISE FENCE.  Nothing in (a)--(c) bounds a pointwise or
  windowed minimum.  The source's pointwise strata floors (registry
  id L403) were refuted as worded and are not adopted here.
  [map: charter family M_{3,c} at q=3, c=+1/-1, Syracuse block form;
  all kernel-specific symbols retain source registry L404's
  conventions]
status: proved
tier: 0
depends_on: []
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/evidence/_index|evidence/]]: Exact integer-power certificates for L545's own numerical display
0.6309 < log_3 2 < 0.631. The quoted kernel, Weyl, counting, and
quantitative-closure objects are not machine-checked.

***

**Significance.** This relocates the exact-aggregate and pricing row quoted by
the kernel-program source page under
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]], by witness
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]], and by
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]].  Its conclusion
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

**Clause-level reconciliation.** L568 already quotes registry row L404's
aggregate as one component of its reduction, and L567 quotes both the
two-sided pseudorandomness and counting law as pricing.  This card files the
row itself rather than presenting those consumer clauses as new consequences.
The bound that remains absent is still precisely L568's `(MISSING)` clause:
no pointwise/windowed coset minimum is lower-bounded here.

**Sign-site.** The ambient family keeps the \(c=+1/-1\) twin split visible,
as required by L273's transport discipline.  L273 proves that uncoupled
order/value reads transport between signs; pointwise minima require the
coupled, index-carrying coset datum where the \(+1\) can enter.  Accordingly,
the exact aggregate is priced as insufficient rather than silently treated
as a sign-sensitive pointwise statement.  The source term “two-sided” in
K-MOM is retained as registry terminology and is not reinterpreted here as a
new theorem about the \(c=\pm1\) transport.

**Standing and provenance.** Recorded by its author; tier 0.  The proposition
quotes source registry row L404 from the kernel-program door, L567, and L568;
its reported independent verification is not present here, so the claim's
warrant lives OUTSIDE the tree.  The filing relocates the statement, never
the warrant.  Only the decimal bracket for the exponent is recomputed in
this tree, and that arithmetic check cannot promote or enlarge the quoted
kernel theorems.

**How to verify.** First check quotation fidelity against item (2) of the
[[research/wall/wallk/anchored_census_transport_l273/doors/kernel_k_program/_index|kernel K program source page]]:
K-MOM, the exact Weyl supremum, counting law, five-direction pointwise gap,
quantitative closures, and L403 fence must all be present without invented
definitions.  Then run `evidence/main.py` for the two exact power comparisons.
A machine leg cannot add content to a quotation, so it deliberately does not
claim to test the registry-only kernel, Weyl, counting, or completion objects.

**What this claim does not assert.** It does not define or reconstruct the
source kernel, prove the counting law, adopt registry id L403, or establish
any pointwise/windowed minimum.  It also does not claim the source-side
verification as a tier of this tree.  The only fundable residual named here
is L568's still-open coset-segment minimum family.

## Roadmap

- [x] K-MOM, counting, pricing, closure, and pointwise-fence clauses are
  present at explicit source-registry standing.
- [x] The only own-voice numerical display has executable exact-integer
  evidence.
- [ ] Independent fresh-context adversarial verification remains open; tier 0
  is the only standing warranted by this tree.

**Next:**

1. Reconstruct source registry L404's definitions and proof artifacts in-tree
   before any consumer treats K-MOM or the counting law as load-bearing.
2. Spend new effort only on the pointwise coset-segment family; aggregate
   Fourier/moment/completion repetitions remain fenced by the quoted pricing.
