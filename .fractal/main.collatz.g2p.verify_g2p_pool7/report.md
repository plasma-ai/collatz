# Verification report: frozen G2P pool 7

**Vehicle:** `verify_g2p_pool7` (isolated verify steward)  
**Verifier branch:** `main.collatz.g2p.verify_g2p_pool7`  
**Frozen source branch:** `main.collatz.g2p`  
**Pinned commit:** `9b36b5b9bea603d9a4b19902368e6f029dd66905`

Frozen bytes read by `git archive`:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence/` (`_index.md`, `main.py`, `extension_main.py`, `t7_main.py`)
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index.md` and its `evidence/main.py`
- `math/g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/_index.md` and its `evidence/main.py`
- `math/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index.md`
- `math/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_proof.md`
- `math/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/` (`_index.md`, `main.py`)

The plan named the last page as lot 1's sibling "section 5" bridge, but that
page has no such numbered section. The frozen criterion's own Dependencies
block instead consumes sections 1--2 and 5 of
`shift_coordinate_constant2_kill`; that is the page actually containing the
shift coordinate, reverse construction, and corrected bridge. I audited the
semantic dependency from the same pin and retained the plan-named page as a
literal-seed reading. For dependency classification only, I also read the
frozen `parity_transfer_law/_index.md`, which the actual bridge page expressly
consumes. No working-tree copy of a subject page was used.

The live-ledger checks below used the parent branch's committed bytes, never a
merge: `git show main.collatz.g2p:math/lemmas.md`.

## Lot 1 (goc_T1_coset_clause_and_bridge) — restatement

For a supercritical depth word
\(\pi=(d_0,\ldots,d_{L-1})\in\{1,2\}^L\), put
\(\Delta=\sum d_i\), \(S=L+\Delta\), \(F=3^\Delta-2^S>0\), let
\(C_\pi\) be the displayed affine numerator, and set
\(G=\gcd(C_\pi,F)\), \(M_\pi=F/G\). If a reachable plus-lane state
\(u=-A/3^M\), with \(A=3^{d_{\rm prev}}b+1\) and \(b\) odd, starts a
\(\pi\)-sustaining tail, then the shifted stream

\[
x=\frac{u-C_\pi/(F3^M)}2=-\frac{AF+C_\pi}{2F3^M}
\]

has reduced odd denominator \(M_\pi3^r\), where
\(r=M-\min(M,v_3((AF+C_\pi)/2))\). Its reduced positive numerator modulo
\(M_\pi\) belongs to the one coset
\((C_\pi/(2G))\langle3\rangle\).

The corrected bridge says that the same subtraction uses the reduced
traveling point \(C_\pi/(F3^M)\), not a universal full conductor: after
division by 2, sustaining is equivalent to every base-\(2^S\) digit lying
in the mixed-radix set \(Q_\pi\). The bridge stands on the shift-coordinate
renewal and reverse construction of the actual sibling page. Its frozen rung
is candidate proof, explicitly capped by tier-0 ground.

## Lot 1 (goc_T1_coset_clause_and_bridge) — checklist

Canonical modes:

1. **Almost all upgraded to all:** no such move in the integer derivation;
   the quantifier is pointwise in \(\pi,M,A\).
2. **Induction presupposes termination:** no termination induction is used.
   The bridge is a finite block identity followed by compatible 2-adic digit
   recursion.
3. **Probabilistic/averaging heuristic as proof:** absent.
4. **Circular Collatz-equivalent input:** absent from the T1 algebra. The
   reachability form is an explicit hypothesis, not a conclusion smuggled in.
5. **Exceptional sets dropped:** no arithmetic exception was found. The
   degenerate \(M_\pi=1\) row is separated on the criterion page; modulo 1 the
   coset clause carries no sharpening.
6. **2-adic conjugacy misuse:** not found. The reverse construction links each
   allowed digit to legal hop remainders; the argument does not infer integer
   realizability from a bare shift conjugacy.
7. **Finite verification overreach:** the gates are presented as checks of a
   symbolic proof, not as the source of its universal quantifier.
8. **Relaxed/averaged system substituted:** absent.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** attacked by deriving the
    formulas symbolically; the finite harness is corroboration only.
11. **Consequence sentences:** the claims that the base residue is a unit, the
    coset is orbit-invariant, and the full-conductor correction is necessary
    were attacked separately and survived.
12. **Sequence inventory bounds:** \(\pi\), its block indices, the prefix
    exponent \(M\), and the allowed remainder inventory are explicit.
13. **Reproducibility notes:** all three relevant committed gates reran from
    pinned bytes. The plan's sibling-page identification is wrong, and is
    disclosed in the header rather than silently normalized.
14. **Verdict-word discipline:** conforming; the sole lot disposition appears
    in the verdict section.
15. **Certified-bracket functions:** not applicable; every decision is exact.
16. **Decoration/no failing input:** the verifier leg fails under the explicit
    twin-coset mutation, and the old full-conductor statement fails on the
    \(G=7\) witness.

The neighbouring deduplication rule is inapplicable. The evidence-tests-its-own-
clauses discipline was tested by the two mutations just named.

## Lot 1 (goc_T1_coset_clause_and_bridge) — weakest steps

1. Let \(N=(AF+C_\pi)/2\). Both \(A\) and \(C_\pi\) are even and \(F\)
   is odd. Since 2 is invertible modulo \(F\),
   \(\gcd(N,F)=\gcd(C_\pi,F)=G\). Also \(3\nmid F\), so
   \(\gcd(N,F3^M)=G3^v\), where \(v=\min(M,v_3(N))\). Cancellation gives
   exactly \(q=M_\pi3^{M-v}\). Dividing
   \(N/G\equiv C_\pi/(2G)\pmod {M_\pi}\) by the unit \(3^v\) gives the
   asserted coset. Prime-wise removal of the common minimum exponent proves
   \(\gcd(C_\pi/G,F/G)=1\), so the coset base is a unit.
2. For legal even reverse remainders \(r_i\), direct composition of the
   one-hop reverse law gives
   \[
   u_0=2^S u_L+C_\pi3^{-(M+\Delta)}+
        R,\qquad R=\sum_i2^{s_i}r_i.
   \]
   The traveling points \(u_0^*=C_\pi/(F3^M)\) and
   \(u_L^*=C_\pi/(F3^{M+\Delta})\) satisfy the same affine equation because
   \(F+2^S=3^\Delta\). Hence
   \((u_0-u_0^*)/2=2^S(u_L-u_L^*)/2+R/2\), and \(R/2\in Q_\pi\).
   Disjoint bit blocks make the remainder tuple unique, proving both
   directions of the digit bridge.
3. The correction is essential, not cosmetic. At
   \(\pi=(1,1,2,2,2,2,2,2)\), the exact values are
   \(C_\pi=49350364\), \(F=588665\), and \(G=7\). Thus \(C_\pi/2\)
   is not a unit modulo the full conductor, while
   \(C_\pi/(2G)\) is a unit modulo \(F/G=84095\).

## Lot 1 (goc_T1_coset_clause_and_bridge) — strongest attack

The independent leg generated the subgroup \(\langle3\rangle\) by repeated
multiplication, cancelled denominators prime-by-prime on 10,108 reachable-form
states over 14 small supercritical patterns, and rebuilt 378 bridge blocks
backward. No counterexample occurred. Replacing the plus coset by the twin coset
failed exactly at \((1,2,2,2,2)\), \(M_\pi=3299\); replacing the reduced
conductor by the old full conductor failed at the \(G=7\) witness. Thus the
quantifier and correction attacks confirm that both restrictions are genuinely
load-bearing.

The successful audit attack is instead structural: the actual bridge page
expressly says it consumes the `parity_transfer_law` lead, whose frozen rung is
tier 0 and which is outside this batch. Its recurrence is mathematically
plausible and the local algebra above can be rederived, but the frozen proof's
load-bearing citation does not acquire a live-ledger warrant from this lot.
The candidate label honestly advertises that cap; it does not make the strict
dependency leg pass.

Harness and printed records:
`harness/lot1/independent_coset_bridge.py`,
`harness/lot1/independent_run.log`,
`harness/lot1/mutation_sign_flip.log`, and the three author-gate logs in that
directory. Exact commands are in `harness/lot1/README.md`.

## Lot 1 (goc_T1_coset_clause_and_bridge) — dependency check

At filing, `git show main.collatz.g2p:math/lemmas.md` was read from parent
commit `612956f914b9df5efccc34c33508f15a4df57634`. The criterion and sibling
objects are ladder entries, not live claim-ledger rows. L568 is a vocabulary/
successor link, not a premise; L527/L528 are target shells; none is consumed as
a theorem here. The classical order formula is independently elementary and
was checked for \(v=1,\ldots,9\).

Two readings were required by the seed defect. On the literal plan reading,
`periodic_conductor_order_import` supplies no section 5 bridge at all, so the
named dependency cannot close. On the frozen criterion's own reading, the
actual shift page and its sections 1--2 and 5 were audited in this lot, but that
page in turn consumes the out-of-batch tier-0 `parity_transfer_law` lead. It has
no tier-at-least-1, non-stale ledger row. Under contract (e), the load-bearing
dependency therefore fails on both readings; the result is not eligible for a
survival filing even though its conditional algebra survived.

## Lot 1 (goc_T1_coset_clause_and_bridge) — verdict

**refuted-as-stated** — no counterexample to the conditional algebra was found,
but the frozen proof does not pass the mandatory dependency clause: its actual
bridge rides an out-of-batch tier-0 premise, while the plan's literal named page
does not contain that bridge.

## Lot 2 (goc_period32_boundary) — restatement

On the gap-one depth-\(\{1,2\}\) grammar, no canonical all-odd tail is
eventually periodic with a supercritical primitive depth pattern of least
period at most 32. Nonprimitive patterns reduce to their primitive roots. Each
cyclic class is assigned to one of three exhaustive branches: an all-\(r\)
phase-cover kill (T7); otherwise T4 supplies a finite prefix range and T3 kills
individual \(r\)'s by a strict cardinality/order comparison; every remaining
pair is decided on a safe CRT coset superset by one representative of each
\(\langle(\Delta,S)\rangle\)-orbit. The page reports zero survivors and zero
unresolved pairs in its period table. Its separate twin statement closes the
sign-flipped lane through 26 and explicitly leaves periods 30 and 32 open.

## Lot 2 (goc_period32_boundary) — checklist

Canonical modes:

1. **Almost all upgraded to all:** the procedure is class-by-class, not a
   density argument. No such upgrade was found in the formal case split.
2. **Induction presupposes termination:** the abstract exact walk is finite
   because multiplication by \(2^S\) has finite order; however the heavy-run
   assertions need an executable cap check. That check is absent from the
   committed period-16--32 surface.
3. **Probabilistic/averaging heuristic as proof:** the density heuristic is
   labeled a self-check and is not used as a decision.
4. **Circular Collatz-equivalent input:** absent.
5. **Exceptional sets dropped:** primitive roots, rotations, cancellation
   conductors, all \(r<r_0\), and the safe CRT superset are explicitly covered.
6. **2-adic conjugacy misuse:** the integer reachability bridge is delegated to
   lot 1 rather than silently inferred from the shift.
7. **Finite verification overreach:** period 33 and the aperiodic bulk are
   expressly excluded. The theorem itself is finite, so exact computation can
   prove it only if the reported finite computation is reproducible.
8. **Relaxed/averaged system substituted:** emptiness on the safe CRT superset
   is stronger than reachable-set emptiness, so this relaxation is sound.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** no claim beyond period 32;
    the T4 tail is proved symbolically per pattern.
11. **Consequence sentences:** primitive-root reduction, HNF index, lane
    symmetry, and the period-33 exclusion were attacked separately. The twin
    30/32 gap is stated honestly.
12. **Sequence inventory bounds:** the pattern, cyclic-class, \(r\), CRT, and
    orbit inventories are explicit and finite.
13. **Reproducibility notes:** **failed.** The committed gates reproduce the
    period-15 row and limited lower-period overlaps, not the exact-decision
    totals on which periods 16--32 depend.
14. **Verdict-word discipline:** conforming; the sole lot disposition appears
    below.
15. **Certified-bracket functions:** not applicable to the exact integer
    routines; the stated walk cap nevertheless needs fail-loud coverage in the
    missing heavy harness.
16. **Decoration/no failing input:** both independent legs have named failing
    mutations. The committed bounded gates also carry teeth, but teeth do not
    replace missing period coverage.

The neighbouring deduplication rule is inapplicable. Under the evidence-tests-
its-own-clauses rule, the period-16--32 exact-decision clauses are unwatched in
the committed artifact; that is the decisive failure.

## Lot 2 (goc_period32_boundary) — weakest steps

1. Every eventually periodic word has a primitive least-period root. Repeating
   a root multiplies \(\Delta\) and \(S\) by the same factor, so
   \(3^\Delta>2^S\) is invariant. A primitive word has exactly \(L\) distinct
   rotations. Recursive subtraction of repeated roots independently reproduces
   every pattern/class count in the table through 32.
2. The branch procedure is logically exhaustive. If T7 fires for every
   stabilized \(r\), stop. Otherwise the strict T4 inequality eventually holds
   because increasing \(r\) multiplies its two sides by \(3^\Delta\) and
   \(3^S\), with \(\Delta<S\). Thus only \(r<r_0\) remain; each either meets
   the T3 inequality or enters exact decision. There is no fourth case.
3. For \(A=\operatorname{ord}_{M}(3)\), \(E=\varphi(3^r)\), the exact branch
   quotients \(\mathbb Z/A\times\mathbb Z/E\) by translation
   \((\Delta,S)\). Eliminating the second coordinate first gives the independent
   transversal
   \[
   0\le b<\gcd(E,S),\qquad
   0\le a<\gcd\!\left(A,\frac{E}{\gcd(E,S)}\Delta\right).
   \]
   Literal orbit partitions on 8,100 artificial product groups verify one and
   only one such point per orbit. Its size agrees with the page's HNF index.

## Lot 2 (goc_period32_boundary) — strongest attack

The disjoint harness first computed every table pattern/class count for
\(15\le L\le32\) without scanning masks. It then brute-forced all
\(2^{15}\) masks, used the reverse-coordinate transversal above, and advanced
by modular multiplication by \(B^{-1}\). It independently reproduced the full
period-15 row

\[
1935/129/116/756/506/250/4176
\]

with zero survivors and zero unresolved pairs. Thus the three-way partition,
HNF index, and pinned period-15 implementation survived a genuinely different
algorithm.

The attack succeeds against the claimed period-32 product as an evidentiary
proof. The frozen page says the heavy sweeps are outside the bounded gates. The
actual reruns confirm that limitation: `main.py` covers through length 8 with
fused omissions; `extension_main.py` decides bounded L=6 and L=11 overlaps;
`t7_main.py` gives T7 at 15--16 and the full boundary only at 15. No committed
driver, certificate, digest, or independently checkable transcript executes
the reported exact pairs and orbit walks for periods 16--32 (nor the complete
periods 9--14 heavy totals). The 975,915 exact pairs and 233,539,848 candidate
orbits at period 30 are therefore a load-bearing assertion, not a reproducible
finite proof in the frozen artifact. The page's honest disclosure prevents a
misleading coverage reading; it does not supply the missing proof object.

Harness and printed records:
`harness/lot2/independent_period15_boundary.py`,
`harness/lot2/independent_run.log`,
`harness/lot2/mutation_bad_count.log`, and the three author-gate logs in that
directory. Exact commands are in `harness/lot2/README.md`.

## Lot 2 (goc_period32_boundary) — dependency check

The same live parent-ledger read and parent commit as lot 1 were used. L568 is
context/vocabulary and the theorem does not consume its conditional reduction.
The classical order formula is external elementary input. Within this batch,
lot 2 consumes lot 1's bridge and its own T7 lemma. Contract (e) requires cited
batch results to pass first. Lot 1 fails above, and lot 3 (the dedicated T7/P1
audit) is still pending. Hence (e) independently fails at filing time. Even a
later successful T7 audit cannot repair the missing committed period-16--32
computation without a new verification pass.

## Lot 2 (goc_period32_boundary) — verdict

**refuted-as-stated** — the combinatorial procedure and full period-15 row
survived disjoint reproduction, but the period-32 theorem depends on heavy
finite computations absent from the committed evidence surface, and its
batch-internal dependency chain does not pass at this filing.

## Lot 3 (goc_T7_phase_cover_P1) — restatement

Write (f_i=s_{i+1}-1), let (q) be odd,
(o=\operatorname{ord}_q(2)), and (g=\gcd(S,o)).  The phase-cover
lemma says that if the (L) forced-zero positions cover every class modulo
(g), then no nonzero residue modulo (q) can have a base-(2^S) digit
stream in (Q_\pi).  For (q=M_\pi3^r), it is enough to check
(0\le r\le1+v_3(S)).  Its structural ceiling says (g>L) forces
(g=S), or (g=S/2) when (S>2L), and hence makes phase cover impossible;
a cyclic run of at least (g) depth-two blocks is sufficient when
(3\nmid g).  The frozen table gives the resulting class counts through
period 32 and says periods 27, 28, 29, and 31 leave no exact-decision pairs.

For prime (S>3), absence from (M_\pi) of both a prime factor
(p\equiv1\pmod S) and an (S^2) factor forces (g=1), so the cover is
vacuous.  Lemma P1 supplies the obstruction behind this: if
(m=\ell^e\mid S), (ell\nmid\Delta), (p\equiv1\pmod m), and
(p\mid3^\Delta-2^S), then (3^{(p-1)/m}\equiv1\pmod p).  Equivalently,
such unramified (p) splits completely in
(\mathbb Q(\zeta_m,3^{1/m})), whose degree is (m\varphi(m)); for prime
(S) the completely split rational primes therefore have density
(1/(S(S-1))).  The later expectation about factors of the exponential
sequence is expressly heuristic, not part of the proof.

## Lot 3 (goc_T7_phase_cover_P1) — checklist

Canonical modes:

1. **Almost all upgraded to all:** absent.  T7 is pointwise in every nonzero
   residue, and Chebotarev is used only to price a class of rational primes.
2. **Induction presupposes termination:** absent.  The binary expansion is a
   direct geometric series; the finite-(r) reduction is stabilization of an
   explicit gcd.
3. **Probabilistic/averaging heuristic as proof:** the only expected-factor
   calculation is labeled heuristic and is not used for T7-prime or P1.
4. **Circular Collatz-equivalent input:** absent.  T7 uses only (Q_\pi)'s
   forced bits; P1 is finite-field algebra.
5. **Exceptional sets dropped:** no.  The zero residue is excluded explicitly,
   (r=0) is checked separately, and ramified primes are outside the splitting
   density exactly as Chebotarev requires.
6. **2-adic conjugacy misuse:** absent.  The repeated (o)-bit block is an
   exact expansion of the rational (-n/q), not an integer-realizability
   inference.
7. **Finite verification overreach:** absent from the universal proofs.  The
   period census is fenced at 32 and the P1 sample is presented as validation.
8. **Relaxed/averaged system substituted:** absent; killing every nonzero
   residue is a sound strengthening of killing the reachable subset.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** attacked symbolically.
    Stabilization follows from the exact order formula, not the census.
11. **Consequence sentences:** the ceiling, cyclic-run criterion, prime-(S)
    corollary, splitting degree, density denominator, and four no-exact rows
    were each attacked separately.  No false consequence was found.
12. **Sequence inventory bounds:** (i<L), all (r\ge0), and the period
    census ranges are explicit; the page does not export the finite census to
    unbounded periods.
13. **Reproducibility notes:** the pinned author gate reran; independent FKM
    generation reproduced every T7 table column through 32, and a no-walk leg
    reproduced the four zero-exact rows.
14. **Verdict-word discipline:** conforming; the disposition occurs only in
    the verdict section below.
15. **Certified-bracket functions:** not applicable.  Factorizations,
    multiplicative orders, root counts, and inequalities are exact and fused
    computations fail loudly.
16. **Decoration/no failing input:** each independent leg has an executed
    mutation: 116 changed to 117, zero exact pairs changed to one, and the P1
    residue changed from one to two; each exits 1 at the named assertion.

Merged-orbit deduplication is inapplicable.  The evidence-tests-its-own-clauses
discipline is met by the three independent mutations and the pinned gate's own
teeth.

## Lot 3 (goc_T7_phase_cover_P1) — weakest steps

1. Put (a=n(2^o-1)/q).  Then (0<a<2^o) and in (\mathbb Z_2)

   \[
   -n/q=a/(1-2^o)=\sum_{j\ge0}a2^{jo}.
   \]

   The summands occupy disjoint (o)-bit blocks.  Thus the forced positions
   are exactly \(\bigcup_i(f_i+\langle S\rangle)\) modulo (o).  Since
   (\langle S\rangle=g\mathbb Z/o\mathbb Z), phase cover forces every bit
   of (a) to zero, contradicting (a>0).
2. For (r\ge1),
   (o_r=\operatorname{lcm}(\operatorname{ord}_{M_\pi}(2),2\cdot3^{r-1})).
   Only its 3-part changes with (r), and
   (v_3(\gcd(S,o_r))) saturates at (r=1+v_3(S)); all other prime parts are
   fixed.  Also (g\mid S\le3L).  If (g>L), writing (S=kg) gives
   (k=1), or (k=2) and (S>2L); (k\ge3) would give (g\le S/3\le L).
3. In a generator (gamma) of (\mathbb F_p^*), write
   (2=\gamma^a), (3=\gamma^b).  The conductor divisibility gives
   (b\Delta\equiv aS\pmod{p-1}), hence (m\mid b), proving P1.  For the
   density, (x^m-3) is irreducible over (K=\mathbb Q(\zeta_m)): for
   (ell\ne3), a prime of (K) above 3 has valuation one, while for
   (ell=3) a cube root of 3 in the abelian field (K) would put the
   non-Galois field (\mathbb Q(\sqrt[3]{3})) inside an abelian extension;
   Capelli's (4\mid m) exceptional form is likewise excluded by the
   valuation at 3.  Therefore the splitting field has degree
   (m\varphi(m)), and complete splitting has Chebotarev density its
   reciprocal.

## Lot 3 (goc_T7_phase_cover_P1) — strongest attack

The main counterexample search deliberately shared neither the author's class
generation nor its deposit evaluation.  It generated aperiodic necklaces
directly by FKM recursion, evaluated (C_\pi) by a closed suffix sum, split
composites with Brent rho, and certified large probable primes by the
complete-factor Lucas criterion.  It reproduced every pattern, class, and T7
class count for (15\le L\le32), including 92,671/70,081 through 26.  A second
leg with no exact-walk implementation checked all 1,914; 59,587; 1,523,320;
and 456,064 finite-(r) pairs at periods 27, 28, 29, and 31 and independently
found zero pairs needing exact decision.

The P1 attack checked the three frozen instances from raw modular arithmetic,
then sieved all primes through 20,000 for (ell=5,7,11,19) and exhaustively
counted roots of (x^\ell-3) in each finite field.  Prime by prime, complete
factorization agreed with the power-residue criterion.  The exact split counts
were 115, 51, 17, and 7 among 2,260 unramified primes, consistent with (but not
used to prove) the stated all-prime density.  The fresh exponent was 11.

The strongest logical attack was the possible missing degree factor in the
Kummer sentence.  The irreducibility derivation above restores the full
(m\varphi(m)), including the ramified-base case (ell=3); no degree collapse
was found.  All attacks therefore failed.  Runnable artifacts and printed
records are under `harness/lot3/`; exact commands are in its `README.md`.

## Lot 3 (goc_T7_phase_cover_P1) — dependency check

At filing, the parent ledger was read from commit
`612956f914b9df5efccc34c33508f15a4df57634`.  The T7 implication and its
all-(r) reduction consume no claim: (Q_\pi)'s forced-bit description is a
definition on the frozen page.  The ceiling is elementary divisor arithmetic.
T7-prime consumes T7 within this lot plus the elementary divisor bound on
multiplicative orders.  P1 and the Kummer splitting calculation are classical
finite-field/cyclotomic arguments re-derived above.  Thus there is no external
tier-0 or stale load-bearing ledger row.

Dual reading of the earlier batch wounds: lot 1's bridge and lot 2's full
period-32 product both failed their own filings, so neither may support this
lot.  They are not needed for the standalone T7/P1 statements.  The four
"no exact decision" rows use only the displayed T2--T4 inequality as an
accounting classification; the independent no-walk leg re-evaluated every
inequality and count.  Reading the phrase instead as a claim that the entire
plus-lane boundary theorem is closed would consume the failed bridge/product
and does **not** pass (e); that stronger theorem remains lot 2 and is not
promoted by this verdict.  On the lot-of-record reading—T7, its stated
structural consequences and numeric columns, T7-prime, and P1—(e) passes.

## Lot 3 (goc_T7_phase_cover_P1) — verdict

**refutation-failed** — the phase-cover proof, stabilized-(r) reduction,
structural ceiling, prime-(S) corollary, Kummer splitting derivation, every
T7 table column through 32, and the four zero-exact rows survived independent
exact rederivation.  This verdict does not revive the failed period-32 boundary
product or its bridge.

## Lot 4 (L647) — restatement

For a plus-lane block word ((d_j,g_j)), the claim defines the standard
affine data (D_j,N_j,c_j), the one prefix cylinder modulo (2^{N_j}),
its least positive seed (n_{\min}(j)), and

\[
\Phi_j=
 \frac{\operatorname{rep}_{3^{D_j}}(c_j2^{-N_j})}{2^{\rho_j}},
 \qquad 2^{\rho_j}=\frac{3^{D_j}}{2^{N_j}}.
\]

A1 identifies this coordinate exactly as
(\Phi_j=n_{\min}(j)+c_j/3^{D_j}), with strictly positive increments in
the second term.  Nested cylinders make (n_{\min}) nondecreasing.  Hence a
uniform bound on (\Phi_j) along infinitely many prefixes stabilizes the
integer ladder to one positive seed lying in every cylinder.  If the word is a
corner word—NT, convergent ledger, and (H2_V)—the realized seed is divergent.
Conversely, the finite-bank package and B1 identify the conductor
representative with the actual anchor on any divergent orbit in the kill set
and give (\Phi_j<(n+1)P_\infty) eventually.  Thus, for each fixed (V),
emptiness of the plus-lane set
({\mathrm{Div},\mathrm{NT},H2_V,\sum2^{-\rho_j}<\infty}) is equivalent
to the absence of a corner word whose (\Phi_j) is bounded on a subsequence.
Moreover (\Phi_j) is strictly increasing on every word, so there is no
infinitely-often/eventually slack.  The claim is expressly plus-lane only.

## Lot 4 (L647) — checklist

Canonical modes:

1. **Almost all upgraded to all:** absent.  Both directions quantify over the
   exact corner-word and realized-orbit classes.
2. **Induction presupposes termination:** absent.  Stabilization is an order
   argument on nested finite-prefix cylinders, not orbit termination.
3. **Probabilistic/averaging heuristic as proof:** absent.
4. **Circular Collatz-equivalent input:** absent.  The claim is a conditional
   equivalence of a face kill with a word law, not an assertion that either is
   true.
5. **Exceptional sets dropped:** the first finitely many B1 prefixes are
   discarded explicitly; a tail bound is all the subsequence conclusion needs.
6. **2-adic conjugacy misuse:** attacked.  Membership in every nested cylinder
   yields one ordinary positive integer, not merely a 2-adic point, because the
   integer minima eventually stabilize.
7. **Finite verification overreach:** the gate says explicitly that it does not
   prove the infinite statement.  The proof, not the samples, carries the
   universal quantifiers.
8. **Relaxed/averaged system substituted:** absent; direct shortcut orbits and
   exact parity cylinders are used.

Named patterns:

9. **Model-class transport instead of entailment:** not applicable.
10. **Infinite-family uniformity from finite cases:** attacked by a symbolic
    no-wrap and nesting derivation; the finite gate is corroboration only.
11. **Consequence sentences:** A1, strict monotonicity, NT-to-divergence, the
    B1 bound, the fixed-(V) rendering, and the twin exclusion were attacked
    separately.  None exceeded its hypotheses.
12. **Sequence inventory bounds:** the block, prefix, fixed (V), corner-word,
    and divergent-orbit inventories are all stated.  The claim does not assert
    repulsion or boundedness on a larger word class.
13. **Reproducibility notes:** the five-leg pinned gate reran from its SHA-pinned
    bytes.  The independent parity-prefix route checked 526,287 words and all
    reported counts are in a printed log.
14. **Verdict-word discipline:** conforming; the disposition occurs only in
    the verdict section.
15. **Certified-bracket functions:** not applicable; all representatives and
    inequalities are exact.
16. **Decoration/no failing input:** changing the first deposit by one makes the
    independent leg fail at the direct-carry comparison.  The author gate also
    executes two central mutations.

Merged-orbit deduplication is inapplicable.  Every finite gate clause has a
named failing mutation; the infinite stabilization step is proved rather than
claimed from the sample.

## Lot 4 (L647) — weakest steps

1. **A1/no wrap.**  For a prefix of (N) parity letters with (D) odd
   letters, write (M=2^N,q=3^D) and
   (Mx=qn+c).  The cylinder minimum (m\in[1,M]) is nonzero modulo (M);
   in fact (m<M) because the plus carry (c) is odd.  The translated seed
   (m-M<0) follows the same first (N) parity letters: before time (k<N)
   its value differs by (3^{D_k}2^{N-k}), an even integer.  Its endpoint is
   (x-q).  The plus shortcut map preserves strict negativity, so (x-q<0),
   while the positive seed gives (x>0).  Thus (0<x<q), and (x), not a
   wrapped translate, is the least positive representative of (cM^{-1})
   modulo (q).  Multiplying by (M/q) gives A1.  The deposit recursion also
   gives

   \[
   \Gamma_{j+1}-\Gamma_j
   =2^{-\rho_j}\bigl(1-(2/3)^{d_{j+1}}\bigr)>0.
   \]
2. **Nesting/stabilization.**  Every ((j+1))-prefix cylinder is contained in
   the (j)-prefix cylinder, so its least positive member cannot decrease.
   If (\Phi_j\le B) cofinally along a subsequence, A1 gives
   (n_{\min}(j)<B) there.  A nondecreasing integer sequence bounded on an
   unbounded set of indices is globally bounded and eventually constant.  Its
   stable value belongs to every late cylinder and, by nesting, every early
   one; hence it realizes the entire word.  Adding the strictly increasing
   (\Gamma_j) proves strict (\Phi_j) monotonicity.
3. **The two directions.**  On the stabilized realizer (m), the exact anchor
   factorization
   (x_{r_j}+1=(m+1)2^{\rho_j}P_j), with (P_j\ge1), makes NT force
   unbounded anchors and hence divergence.  Conversely, for an orbit in the
   kill set, (P_j\le P_\infty<\infty) and eventually
   ((n+1)P_j<2^{N_j}).  B1 then gives (0<x_{r_j}<3^{D_j}), so A1's
   representative is the actual anchor and
   (\Phi_j=(n+1)P_j-2^{-\rho_j}<(n+1)P_\infty).

## Lot 4 (L647) — strongest attack

The A1 attack avoided the author's block-product enumeration.  It exhaustively
enumerated every binary parity prefix starting odd and ending even through 20
letters, decoded the runs into blocks, solved both modular equations by a
handwritten extended-Euclid routine, and ran the actual shortcut map on the
cylinder seeds.  A fixed-seed family added 2,000 words of up to 40 blocks with
(1\le d,g\le12).  Across 526,287 words, 2,662,854 block prefixes, and
10,501,048 parity letters, it found no wrap, equality, decrease, nesting
failure, MASTER failure, or disagreement between the representative and
storage definitions of (\Phi).  Three translates in every terminal cylinder
were simulated directly.  The one-unit deposit mutation failed immediately.

The hardest noncomputational attack was the limit step: a nested sequence of
single residue classes can converge only 2-adically in general.  Here the
additional bounded-minimum hypothesis changes the conclusion: it forces the
least positive integer representatives themselves to stabilize, so their
common integer lies in every cylinder.  The suspected subsequence artifact is
therefore absent.  The B1 converse reduces to the displayed strict threshold
and exact factorization; no limiting interchange occurs.

The pinned gate independently printed all five advertised legs.  Its finite E2
ledger is only a calibration and cannot prove convergence, but the page does
not use it that way.  Exact commands and the structurally disjointness record
are in `harness/lot4/README.md`.

## Lot 4 (L647) — dependency check

At filing, `git show main.collatz.g2p:math/lemmas.md` at parent commit
`612956f914b9df5efccc34c33508f15a4df57634` records L10, L115, L325,
L379, L577, and L683 all `proved`, tier 1, with no stale mark.  MASTER and the
one-class parity cylinder use L10/L115.  L683 plus L325 supplies finite
(P_\infty) and the convergent reciprocal/anchor ledger on every divergent
orbit; L379/L577 supply the exact plus-lane anchor coordinates and factorization.
A1 and B1 are local algebraic mechanisms of this claim and were re-derived
above, not external tier-0 premises.

Dual reading: the frozen L647 prose calls L577(C)(D) "tier 0", but the ledger
at the pin and the live parent ledger both give the whole L577 row tier 1.  The
sentinel rule makes the ledger authoritative, so this is a conservative prose
understatement, not a missing premise.  The in-flight downstream anchor-rate
composition consumes L647 but does not serve as a premise for it; it therefore
does not enter (e).  Under both freeze and live-ledger readings, every consumed
claim passes (e).

## Lot 4 (L647) — verdict

**refutation-failed** — A1's wrap condition, the nesting/stabilization limit,
strict (\Phi) monotonicity, both implications, the plus-lane scope, the
five-leg gate, and every load-bearing dependency survived the attacks.

## Lot 5 (L582_record) — restatement

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — checklist

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — weakest steps

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — strongest attack

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — dependency check

PENDING — attacked in a later iteration.

## Lot 5 (L582_record) — verdict

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — restatement

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — checklist

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — weakest steps

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — strongest attack

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — dependency check

PENDING — attacked in a later iteration.

## Lot 6 (L643_L646) — verdict

PENDING — attacked in a later iteration.

## Independence

- **Seed integrity at PREPARE 105.2:** the placeholder grep over this node's
  step files printed no matches; the commissioned seed has no unfilled slot.
- **Committed-clean/no-merge at PREPARE:** `git status` printed a clean tree;
  there was no `MERGE_HEAD`; `git log --merges main.collatz.g2p..HEAD` printed
  nothing. All later writes are confined to this verifier's seed.
- **Invariant merge-base:** first and current checks give
  `9b36b5b9bea603d9a4b19902368e6f029dd66905` against `main.collatz.g2p`.
  The parent has advanced, but no upstream commit was merged here.
- **Pin resolution:** `git cat-file -e
  9b36b5b9bea603d9a4b19902368e6f029dd66905` succeeded.
- **Archive read:** `git archive
  9b36b5b9bea603d9a4b19902368e6f029dd66905 | tar -tf -` streamed the
  committed tree successfully; every subject was extracted with `git archive`,
  never copied from a working tree.
- **Subscriptions:** two auto-wired parent subscriptions were found before any
  message consumption and removed at PREPARE; `fractal radio subs --json` then
  printed `[]` and remained empty.
- **Inbox UUID log:** PREPARE and EXECUTE metadata listings showed zero total
  messages, so there are no UUIDs to record. No inbox body was opened.

## Harness index

All decision arithmetic is exact. The Python legs use stdlib integers and
`Fraction`; floats are never used in a verdict comparison.

- `harness/check_report_contract.py` and its printed record
  `harness/report_contract_check.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/check_report_contract.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/report_contract_check.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/report_contract_check.log
  ```

- `harness/lot1/README.md`, `harness/lot1/independent_coset_bridge.py`, and
  `harness/lot1/independent_run.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_coset_bridge.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_run.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_run.log
  ```

- `harness/lot1/mutation_sign_flip.log` (expected-failure tooth):

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/independent_coset_bridge.py --inject-sign-flip > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot1/mutation_sign_flip.log 2>&1; test "$?" -eq 1'
  ```

- `harness/lot2/README.md`, `harness/lot2/independent_period15_boundary.py`,
  and `harness/lot2/independent_run.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_run.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_run.log
  ```

- `harness/lot2/mutation_bad_count.log` (expected-failure tooth):

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/independent_period15_boundary.py --expect-l15-patterns 1934 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot2/mutation_bad_count.log 2>&1; test "$?" -eq 1'
  ```

- Lot 3's disjoint cover census is documented in `harness/lot3/README.md`.
  Its source and two printed records are
  `harness/lot3/independent_t7_cover.py`,
  `harness/lot3/independent_t7_cover.log`, and
  `harness/lot3/independent_t7_cover_L32.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 32 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover_L32.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover_L32.log
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 26 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.log
  ```

- Lot 3's independent no-exact-row source and printed record are
  `harness/lot3/independent_no_exact_rows.py` and
  `harness/lot3/independent_no_exact_rows.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.py --periods 27,28,29,31 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.log
  ```

- Lot 3's finite-field splitting source and printed record are
  `harness/lot3/independent_p1_splitting.py` and
  `harness/lot3/independent_p1_splitting.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.py --prime-bound 20000 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.log
  ```

- Lot 3's three expected-failure teeth are
  `harness/lot3/mutation_bad_count.log`,
  `harness/lot3/mutation_no_exact.log`, and
  `harness/lot3/mutation_p1_residue.log`:

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_t7_cover.py --max-period 15 --mutate-count > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_bad_count.log 2>&1; test "$?" -eq 1'
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_no_exact_rows.py --periods 27 --mutate-zero > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_no_exact.log 2>&1; test "$?" -eq 1'
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/independent_p1_splitting.py --prime-bound 100 --mutate-p1 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/mutation_p1_residue.log 2>&1; test "$?" -eq 1'
  ```

- Lot 3's pinned author driver, hash record, and printed gate are
  `harness/lot3/pinned/t7_main.py`, `harness/lot3/pinned/SHA256.txt`, and
  `harness/lot3/author_t7_gate.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/pinned/t7_main.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/author_t7_gate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot3/author_t7_gate.log
  ```

- Lot 4's disjoint parity-prefix attack is documented in
  `harness/lot4/README.md`. Its source and printed record are
  `harness/lot4/independent_anchor_coordinate.py` and
  `harness/lot4/independent_anchor_coordinate.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.py --max-exhaustive-bits 20 --random-words 2000 --max-random-blocks 40 > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.log
  ```

- Lot 4's expected-failure tooth is `harness/lot4/mutation_deposit.log`:

  ```sh
  /bin/sh -c '/usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/independent_anchor_coordinate.py --max-exhaustive-bits 2 --random-words 0 --max-random-blocks 1 --mutate-deposit > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/mutation_deposit.log 2>&1; test "$?" -eq 1'
  ```

- Lot 4's pinned author driver, hash record, and printed gate are
  `harness/lot4/pinned/main.py`, `harness/lot4/pinned/SHA256.txt`, and
  `harness/lot4/author_gate.log`:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/pinned/main.py > .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/author_gate.log && cat .fractal/main.collatz.g2p.verify_g2p_pool7/harness/lot4/author_gate.log
  ```

- `harness/rerun_pinned_author_gates.py` regenerates
  `harness/lot1/author_shift_gate.log`,
  `harness/lot1/author_order_import_gate.log`,
  `harness/lot2/author_main_gate.log`,
  `harness/lot2/author_extension_gate.log`, and
  `harness/lot2/author_t7_gate.log`. It invokes `git archive` at the pin,
  hashes each extracted driver, caps each subprocess, records all printed
  output and exit status, and fails if any gate fails:

  ```sh
  /usr/bin/python3 .fractal/main.collatz.g2p.verify_g2p_pool7/harness/rerun_pinned_author_gates.py
  ```
