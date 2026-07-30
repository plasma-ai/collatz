# Second-cycle adversarial verification report

## Frozen-artifact header

- **Vehicle:** `main.collatz.verify_second_cycle_b`
- **Vehicle branch:** `main.collatz.verify_second_cycle_b`
- **Frozen branch:** `main.collatz`
- **Pinned commit:** `91c1fca6f2386723ecd7151886b2c49aaa4deac2`
- **Read mechanism:** committed bytes extracted by `git archive`; no claim
  artifact was read from a working tree.
- **Frozen rooted surfaces:** `math/lemmas.md`;
  `math/g0_cycles/L576_uniform_area2_exclusion/_index.md`,
  `math/g0_cycles/L576_uniform_area2_exclusion/_proof.md`, and its
  `evidence/` and `leads/` trees;
  `math/g1_tower/L594_exit_regime_r1_r2/_index.md`,
  `math/g1_tower/L594_exit_regime_r1_r2/_proof.md`, and its `evidence/`
  tree; `math/g1_tower/L596_coset_minimum_duality_lemma/_index.md` and
  its `evidence/` tree.

The replacement override controls the numbering below: Lot 1 is L576, Lot 2
is L594, and Lot 3 is L596. The predecessor vehicle's lots 1–3 are not part
of this report.

## Lot 1 — L576 repaired Lemma-SZ bridge

### (a) Restatement

This lot is not the pre-repair decimal-margin lemma and not an adjudication of
every clause of L576. It is the repaired, author-recorded candidate bridge in
`_proof.md:241-401`.

Let \(j\ge4\), let \(p_i/q_i\) be the convergents of
\(\log_2 3\), put \(D_i=2^{p_i}-3^{q_i}\), and take two distinct cyclic
seams \(1\le s_1<s_2\le q_j\) with independently chosen signs
\(d_1,d_2\in\{-1,+1\}\). Put \(g=s_2-s_1\) and
\(V_r=E_{s_r}-[d_r=-1]\), with the stated wrap convention. “Fires” means
that the named staircase normalization has three nonnegative-exponent
monomials, each satisfying
\[
  4N_k2^{e_k}3^{f_k}\le |D_j|,
\]
and has its assigned W2, W3, or W4 residue witness; hence its normalized
sum is strictly between \(0\) and \(|D_j|\).

For the \(D_{j-1}\)-collapse, used when \(a_j\ge2\), the bridge asserts all
four conditional implications
\[
\begin{array}{ll}
\mathrm{T2}:&3^{s_1-q_{j-1}}\ge49q_{j+1},\\
\mathrm{X2}:&3^{g-q_{j-1}}\ge49q_{j+1},\\
\mathrm{H2a}:&V_1\le p_{j-1}-2\ \text{and}\
3^{q_j-q_{j-1}-g}\ge49q_{j+1},\\
\mathrm{H2b}:&V_1\ge p_{j-1}-1\ \text{and}\
3^{q_j-s_2}\ge49q_{j+1}.
\end{array}
\]
For the \(D_{j-2}\)-collapse, used when \(a_j=1\), it asserts
\[
\begin{array}{ll}
\mathrm{H2''}:&3^{q_{j-1}-s_2}\ge49q_{j+1},\\
\mathrm{T2''\!-\beta}:&s_2\ge q_{j-1}\ \text{and}\
3^{q_{j-1}-g}\ge49q_{j+1},\\
\mathrm{X2''}:&3^{g-q_{j-2}}\ge49q_{j+1},\\
\mathrm{T2''\!-\alpha}:&s_2\le q_{j-1}-1\ \text{and}\
3^{s_1}\ge16q_{j+1}.
\end{array}
\]
Negative exponents never satisfy a predicate, and the predicates are exact
integer comparisons, with no decimal boundary convention. The accompanying
surface says these implications follow term by term from L372's (S), (V),
and \(\theta\) bounds via the displayed (K1)–(K4), (R), and (B)
inequalities. It further says the case tree is exhaustively machine-validated
at \(j=6,7,8\), with no uncovered configuration and no predicted case that
fails its size/witness test. The dossier is explicitly only a **candidate
proof awaiting adversarial audit**. Its whole-theorem boundary is \(j\ge4\);
at \(j=3\) only the letter-valid conclusion is claimed, with four formal
letter-invalid hits. The magnitude-two single-defect shell is outside L576.

### (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not applicable.** The bridge is
   universal in its explicitly enumerated seam/sign inventory and does not
   invoke an almost-everywhere statement.
2. **Induction presupposing termination: not applicable.** No orbit
   termination induction occurs.
3. **Probabilistic or averaging heuristic as proof: not applicable.** All
   displayed comparisons are deterministic integer inequalities.
4. **Circular use of a Collatz-equivalent statement: not found.** The bridge
   consumes only L372's local conductor/height facts and, outside the SZ
   implication itself, L328 for the level tail.
5. **Exceptional sets dropped from density arguments: not applicable.** No
   density argument occurs.
6. **2-adic conjugacy misuse: not found.** The proof uses congruence modulo
   the odd conductor and exact word identities, not a shift-to-integers
   transport.
7. **Finite verification sold as an infinite proof: not found in the
   \(j\ge6\) tail, but finite coverage is incomplete at the lower edge.**
   The infinite tail has a symbolic Cond2/Cond2'' and L328 derivation.
   Separately, the stated \(j\ge4\) domain leaves the \(j=5\)
   per-predicate implications outside that derivation and outside the frozen
   predicted-case gate; this is the dispositive defect detailed below.
8. **Relaxed/averaged system substituted for the orbit: not applicable.**
   The exact divisibility predicate and exact seam moves are used.

Named patterns:

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system classification appears.
2. **Infinite-family uniformity from finitely many instances: not found for
   \(j\ge6\).** The constants are \(j\)-independent once
   \(q_{j-1}\ge41\), and the master conditions are proved symbolically through
   the L328 tail. The defect is instead the two omitted finite levels in the
   lemma's own quantifier.
3. **Consequence sentences audited separately: survived within this lot.**
   The implication from a fired certificate to \(D_j\nmid\rho\) follows from
   \(0<|C'|<|D_j|\). The cycle corollary and the rest of Theorem A2 are
   outside the narrowed repaired-bridge lot.
4. **Sequence quantifiers carry inventory bounds: not applicable as that
   pattern is defined.** The seam inventory is finite and explicit for each
   \(j\).
5. **Reproducibility notes are claims: partially survived, with the same
   scope defect.** The frozen command `python3 main.py` printed
   `ALL GREEN: True`; its \(j=6,7,8\) predicted-case counts reproduced.
   It does not test the individual printed implications at \(j=5\).
6. **Verdict words spelled in full: satisfied here.**
7. **Certified-bracket functions fail loudly: not applicable.** No capped
   bracket routine is used.
8. **Harness leg with no failing input: survived.** The independent leg
   fails on any \(j\ge4\) divisibility hit, any valid \(j=3\) hit, any
   perturbation/rebuild mismatch, any firing SZ predicate whose named
   normalization fails, or any false exact constant/interlock.

The neighboring evidence-tests-its-own-clauses discipline bites directly:
the pinned evidence does not gate every clause of the printed \(j\ge4\)
Lemma-SZ surface.

**Dispositive finding.** Lemma SZ says “For \(j\ge4\)” at
`_proof.md:276-299`, but its only uniform bound on the nonleading monomials
starts “For \(j\ge6\) (so \(q'\ge41\))” at `_proof.md:263-270`.
The advertised machine validation is expressly exhaustive only at
\(j=6,7,8\) (`_proof.md:278-283`). In the frozen driver, the predicted-case
comparison is entered only when `cond_int` is true
(`evidence/util/uniform_check.py:371-380`); its own printed run says that
condition is false at \(j=5\). The finite scan proves the final
nondivisibility conclusion, not each stronger assertion that a particular
named normalization “fires.” Thus the pinned derivation has no proof or
clause-level evidence for its \(j=5\) conditional implications.

This is narrow and repairable. Either state Lemma SZ for \(j\ge6\), which is
the only range Theorem A2 consumes from it, or add an exhaustive \(j=5\)
per-predicate implication leg. The independent leg below supplies the latter
fact—3,698 predicates fire and all 3,698 pass—so no mathematical
counterexample to the repaired constants was found.

### (c) Weakest steps re-derived

1. **The missing finite edge.** At \(j=4\), none of the eight antecedents
   fires. At \(j=5\), an independent enumeration found 3,698 firing
   antecedents: 924 T2, 924 X2, 882 H2a, and 968 H2b. Direct normalization
   from the printed monomial definitions gave the fourfold size bound and a
   W2/W3/W4 witness in every case. This establishes that the omitted finite
   clause is true, but it is a new verifier derivation rather than a derivation
   present in the frozen dossier.
2. **All eight size implications for \(j\ge6\).** From
   \(|D_{j-1}|<(4/5)3^{q_{j-1}}/q_j\) and
   \(V_2-V_1\le g\log_2 3+16/5\), each nonleading
   \(D_{j-1}\)-term has logarithmic excess at most
   \[
     \log_3\!\frac4{5q_{j-1}}+\frac{197}{60}\log_3 2<0,
   \]
   where \(q_{j-1}\ge41\) and
   \(4^{60}2^{197}<205^{60}\). The same calculation with
   \(|D_{j-2}|<(4/5)3^{q_{j-2}}/q_{j-1}\) handles the
   \(D_{j-2}\)-rows. The leading excesses reduce respectively to (K1),
   (K2), (K3), or (K4); all their printed integer witnesses are true.
   Combining with the lower (S) bound gives (B), hence each monomial is at
   most \(|D_j|/4\).
3. **Cover interlocks.** If neither T2 nor X2 fires in the
   \(a_j\ge2\) branch, then
   \(s_2<2q_{j-1}+2(Q+C)\). Cond2 gives H2a when
   \(V_1\le p_{j-1}-2\) and H2b otherwise; the tight comparison is
   \(49^3<3^{11}\). In the \(a_j=1\) branch, failure of H2'' and the
   appropriate T2'' case forces X2'' using
   \(49^2\,16<3^{12}\). These strict-to-nonstrict transitions are sound
   because all antecedents are exact integer power comparisons.

### (d) Strongest attack

The preserved leg is
`harness/lot1_sz_bridge/check.py`. Its structurally disjoint carrier is the
direct divisibility scan: unlike the frozen author's
\(D'/D''\)-collapse/case-tree route, it rotates each seam pair away from a
cut and applies the exact one-summand perturbation formula directly to
\(\rho\). Its CF data come from rational atanh-series enclosures for
\(\log 3/\log2\), not the frozen mediant extractor. A separate implementation
then attacks the repaired predicates themselves.

Exact rerun command:

```text
/usr/bin/python3 .fractal/main.collatz.verify_second_cycle_b/harness/lot1_sz_bridge/check.py
```

Printed output (load-bearing lines):

```text
CERTIFIED_CF=[1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
DIRECT j=3 q=5 configurations=40 hits=4 letter_valid_hits=0 rebuild_checks=4 rebuild_mismatches=0 ok=True
DIRECT j=4 q=12 configurations=264 hits=0 letter_valid_hits=0 rebuild_checks=4 rebuild_mismatches=0 ok=True
DIRECT j=5 q=41 configurations=3280 hits=0 letter_valid_hits=0 rebuild_checks=4 rebuild_mismatches=0 ok=True
DIRECT j=6 q=53 configurations=5512 hits=0 letter_valid_hits=0 rebuild_checks=4 rebuild_mismatches=0 ok=True
DIRECT j=7 q=306 configurations=186660 hits=0 letter_valid_hits=0 rebuild_checks=18 rebuild_mismatches=0 ok=True
DIRECT j=8 q=665 configurations=883120 hits=0 letter_valid_hits=0 rebuild_checks=93 rebuild_mismatches=0 ok=True
DIRECT_TOTAL_CONFIGURATIONS=1078876
SZ exhaustive j=6 q=53 configurations=5512 uncovered=0 predicted_case_failures=0 ... ok=True
SZ exhaustive j=7 q=306 configurations=186660 uncovered=0 predicted_case_failures=0 ... ok=True
SZ exhaustive j=8 q=665 configurations=883120 uncovered=0 predicted_case_failures=0 ... ok=True
SZ implications j=4 q=12 fired_predicates=0 failures=0 by_case={} ok=True
SZ implications j=5 q=41 fired_predicates=3698 failures=0 by_case={'T2': 924, 'X2': 924, 'H2b': 968, 'H2a': 882} ok=True
SZ sampled-boundaries j=12 q=111202 configurations=760 uncovered=0 predicted_case_failures=0 ... ok=True
SZ sampled-boundaries j=13 q=190537 configurations=760 uncovered=0 predicted_case_failures=0 ... ok=True
LOT1_RESULT=PASS
```

The direct leg would fail on a concrete seam/sign tuple with residue zero in
the claimed range; the rebuilt-word guard would fail on any tuple where the
O(1) residue disagreed with raw \(\rho\); the bridge leg would fail on a
tuple satisfying a printed antecedent whose named normalization exceeded
\(|D_j|/4\) or lacked W2/W3/W4. None was found. The attack nevertheless
refutes the frozen proof surface because the finite \(j=5\) derivation just
exhibited is absent there.

As a non-carrier reproducibility check, running `python3 main.py` in the
frozen `evidence/` directory printed `ALL GREEN: True`.

### (e) Dependency check

The sanctioned live-ledger read was
`git show main.collatz:math/lemmas.md`. L576 is the open subject and has no
tier. Its two declared, load-bearing premises are L372 ((S), (V),
\(\theta\), Wronskian/collapse facts) and L328 (the EIM level tail). Both
live rows are `proved`, tier 1, with no stale standing mark. No L393 clause
is cited or consumed. The dependency condition therefore passes; it does not
repair the internal \(j=5\) proof-coverage defect.

### Independence

- Fresh `git status --short --branch` output was
  `## main.collatz.verify_second_cycle_b` followed only by the node's own
  untracked `.fractal/main.collatz.verify_second_cycle_b/` directory.
  `MERGE_HEAD` printed `ABSENT`, and
  `git log --oneline --merges main.collatz..HEAD` printed no rows.
- `git merge-base HEAD main.collatz` printed
  `9aa42d28895e4c5b6217a0f5689aece0578e8624`, identical to the
  first-PREPARE baseline.
- `git cat-file -t 91c1fca6f2386723ecd7151886b2c49aaa4deac2`
  printed `commit`.
- The exact path-scoped `git archive` command printed only the three docket
  trees and `math/lemmas.md`; the extraction has no `evidence/verify/`
  member. All mathematics above came from those committed bytes.
- `fractal radio subs` printed only its header. Two auto-wired rows were
  removed before any message consumption. The inbox listing printed
  `0 unread (0 total)` and no UUIDs.
- This pass is independent of first-cycle vehicle **verify_area2_shell**:
  it used its own harness, its own deterministic enumeration order and
  seeds, and no first-cycle code. No path in that vehicle or any adopted
  `evidence/verify/` record was read or executed.

### Verdict

**refuted-as-stated.** The exact 49/16 predicates survived all numerical and
symbolic attacks, but the pinned \(j\ge4\) Lemma-SZ proof surface has an
unproved \(j=5\) clause. The repair is to restrict the lemma to \(j\ge6\) or
adopt an exhaustive per-predicate \(j=5\) leg; the theorem's existing direct
finite scan already avoids consuming SZ below \(j=6\).

## Lot 2 — L594 near-critical exit regime

### (a) Restatement

Use the shortcut map \(T\) and the anchor convention of L577. At a consecutive
anchor hop, write the source and target as
\(x=2^d m-1\) and \(x'=2^{d'}m'-1\), with \(m,m'\) odd, and put
\(g=v_2(3^d m-1)\ge1\). L379's THEOREM U is
\[
  m'2^{d'+g}=3^d m+(2^g-1).
\]
The near-critical regime consists of the hops with \(g=1\) and \(m'\le m\).

R-1 asserts universally that every gap-1 anchor hop has
\(\gcd(m,m')=1\), since the cofactor law
\(\gcd(m,m')\mid2^g-1\) then has right side \(1\). Its consequence sentence
is read by its following colon: adding this divisor condition, or a
consequence of that condition alone, as an extra per-window or per-stretch
hypothesis excludes no gap-1 witness and therefore does not repair the
already-refuted local cost law. Beside this proof claim, the statement asserts
an exact computational census: zero cofactor violations on 1,888,645 anchor
hops; in a separate 152,980-hop wild subcorpus, exactly 16,632 hops have
nontrivial gcd, every one has \(g\ge2\), and the deliberately wrong
\(\gcd(m,m')\mid2^g+1\) control fires 16,632 times.

R-2 first describes the door's two witness families: each witness hop has
\(g=1\), landing depth \(d'=\lceil d\log_2 3\rceil\), and
\[
  m'<m<4m'.
\]
Its orbit-wide assertion is stronger than this witness description. On every
divergent positive \(T\)-orbit, a tail consisting entirely of \(g=1\),
non-increasing-bank hops is impossible; equivalently, such an orbit exits
that regime infinitely often. This conclusion expressly consumes L579(iv),
the exclusion of a divergent anchor tail with bounded gap and bounded
mantissa. It asserts no positive density of exits and allows arbitrarily long
finite near-critical stretches.

### (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not found internally.** R-1 is
   algebraic on every gap-1 hop. R-2 is universal only through the explicitly
   cited L579(iv), whose inadequate tier is a dependency failure rather than
   an almost-all argument.
2. **Induction presupposing termination: not applicable.** Neither proof
   uses induction over a terminating orbit.
3. **Probabilistic or averaging heuristic as proof: not found.** The census
   is labeled computational evidence and is not used to derive R-1 or R-2.
4. **Circular use of a Collatz-equivalent statement: not found.** L579(iv)
   is a bounded-tail exclusion, not the desired global convergence claim.
   It is nevertheless an unverified load-bearing premise at tier 0.
5. **Exceptional sets dropped from density arguments: not applicable.** The
   page explicitly disclaims exit density.
6. **2-adic conjugacy misuse: not applicable.** Only integer valuations and
   the exact hop identity occur.
7. **Finite verification sold as an infinite proof: not found for R-1, but
   one finite census clause is unevidenced.** The universal coprimality is a
   one-line divisibility proof. The 152,980/16,632 clause is presented only
   as finite evidence, but the committed artifact supplies no generator for
   that finite corpus.
8. **Relaxed/averaged dynamics substituted for the orbit: not found.** The
   R-2 composition is stated on the actual consecutive-anchor stream.

Named patterns:

1. **Model-class transport instead of entailment: not applicable.**
2. **Infinite-family uniformity from finitely many instances: not found.**
   The bracket is algebraic for every witness satisfying its exact landing
   condition; the divergent-tail conclusion invokes L579(iv), not a finite
   sample. The tier-0 status of that invocation remains fatal.
3. **Consequence sentences audited separately: conditionally survived under
   the colon-defined reading.** A condition that is identically true at
   \(g=1\) cannot, merely by being adjoined, eliminate a gap-1 witness. A
   broader reading of “no cofactor-conditioned local law” would be
   undefined and unjustified; the statement's repair shape should retain the
   narrow adjoining-condition clause. The infinite-exit consequence follows
   from L579(iv) if that premise is granted.
4. **Sequence quantifiers carry inventory bounds: survived.** If the regime
   held from anchor \(N\) onward, then \(G=1\) and \(M=m_N\) are explicit
   tail-wide bounds. “Infinitely often” is the negation of an eventual
   all-in-regime tail; no density or rate is inferred.
5. **Reproducibility notes are claims: failed.** The frozen full-corpus
   command reproduced its 1,888,645-hop count, but the page explicitly says
   the generator for the claimed 152,980-hop wild subcorpus is not committed.
   Thus its 16,632 count cannot be rerun from the frozen bytes.
6. **Verdict words spelled in full: satisfied here.**
7. **Certified-bracket functions fail loudly: not applicable.** No
   cap-produced numerical enclosure is used in either proof.
8. **Harness leg with no failing input: survived.** Leg A fails on a printed
   source \((d,m)\) if direct shortcut iteration disagrees with the anchor
   formula, THEOREM U fails, the cofactor fails, or a gap-1 gcd is nontrivial.
   Leg B fails at a printed \(d\) if the exact modular lift misses the gap,
   landing depth, or either strict bracket. Leg C names precisely a
   non-increasing positive-integer tail or a hypothesis mismatch that would
   break the conditional composition.

The neighboring evidence-tests-its-own-clauses discipline fails at the same
wild-subcorpus sentence: it is part of the boxed statement, while no frozen
evidence leg can turn red if its two exact counts are false.

**Dispositive findings.**

1. R-2's proof ends by consuming L579(iv) at `_proof.md:63-72`. At
   verdict-filing time L579 is `proved`, tier 0, with no same-batch
   verification. The verify contract says a tier-0 load-bearing citation
   fails the audit outright. The argument is a valid conditional
   composition, but the frozen card labels the result proved.
2. The exact wild-subcorpus census in `_index.md:28-32` is not reproducible
   from the frozen artifact. The page acknowledges at `_index.md:100-104`,
   `evidence/_index.md:51-53`, and `evidence/main.py:22-24` that its corpus
   generation is absent. The count was not numerically contradicted; it is
   an unauditable whole-statement clause.

Repair requires both moving R-2 to an explicit conditional statement until
L579(iv) survives an independent pass (or proving the needed bounded-tail
exclusion here), and either committing the exact wild-subcorpus generator
with pinned counts or removing that census sentence from the claim.

### (c) Weakest steps re-derived

1. **Cofactor law.** Put \(s=\gcd(m,m')\), \(m=sa\), and \(m'=sb\).
   THEOREM U gives
   \[
     s\bigl(b2^{d'+g}-a3^d\bigr)=2^g-1,
   \]
   hence \(s\mid2^g-1\). At \(g=1\), \(s\mid1\), so \(s=1\).
   This derivation is universal and does not use the census or L428.
2. **Witness bracket.** With
   \(d'=\lceil d\log_2 3\rceil\), one has
   \(2^{d'-1}<3^d<2^{d'}\). At \(g=1\),
   \(m'=(3^dm+1)/2^{d'+1}<m\). Conversely,
   \[
     m=\frac{m'2^{d'+1}-1}{3^d}
       <\frac{m'2^{d'+1}}{2^{d'-1}}=4m'.
   \]
   Both inequalities are strict; equality of a power of \(3\) and a power
   of \(2\) is impossible for \(d\ge1\).
3. **Tail composition.** If only finitely many regime exits occurred, there
   would be an \(N\) with \(g_n=1\) and \(m_{n+1}\le m_n\) for all
   \(n\ge N\). Positivity gives \(m_n\le m_N\), so this is exactly a
   bounded-\((g,m)\) anchor tail with \(G=1\), \(M=m_N\). L579(iv), if
   assumed, excludes it on a divergent orbit. Negating eventual membership
   gives infinitely many exits, but no density bound.

### (d) Strongest attack

The preserved independent leg is
`harness/lot2_exit_regime/check.py`. The frozen author's route parses a
large corpus of complete seed orbits and classifies their extracted anchors.
This verifier instead exhausts the rectangular source-anchor coordinates
\(1\le d\le24\), odd \(1\le m\le8191\), rebuilds each hop by literally
performing its odd and even shortcut steps, and only then compares the hop
identity and gcd law. A second, disjoint modular-lift construction produces
one exact near-critical landing at every depth \(2\le d\le128\). It uses its
own deterministic inputs, no inherited seed list, and no artifact or
first-cycle code.

Exact rerun command:

```text
/usr/bin/python3 .fractal/main.collatz.verify_second_cycle_b/harness/lot2_exit_regime/check.py
```

Printed output:

```text
LEG_A_DOMAIN d=1..24 odd_m=1..8191 hops=98304
LEG_A_G_HIST g1=49152 g2=24576 g3=12288 g4=6144 g5=3072 g6=1536 g7=768 g8=384 g9=192 g10=96 g11=48 g12=24 g13=10 g14=5 g15=3 g16=2 g17=4
LEG_A_COUNTS gap1=49152 gcd_gt_1=13846 gcd_gt_1_at_gap1=0 wrong_plus_fires=13846
LEG_A_RESULT PASS theorem_u_failures=0 cofactor_failures=0 gap1_coprime_failures=0
LEG_B_DOMAIN d=2..128 constructed_hops=127 max_source_m_bits=202
LEG_B_RESULT PASS failures=0
LEG_C_DERIVATION eventual(g=1 and m_next<=m) => G=1 and M=m_N => bounded-(g,m) anchor tail
LEG_C_RESULT PASS arithmetic implication; L579(iv) remains external
LOT2_RESULT PASS
```

The printed `LEG_A_FAILURE_INPUT`, `LEG_B_FAILURE_INPUT`, and
`LEG_C_FAILURE_INPUT` lines in the preserved output name the respective
falsifiers in full. No arithmetic counterexample was found.

As a non-carrier check, the exact frozen command `python3 main.py` printed
both probe exits as 0 and `RESULT GREEN`; it reproduced 1,888,645 full-corpus
hops, zero identity/scope failures, and 202,674 firings of its full-corpus
wrong-divisor mutation. It neither constructs nor checks the statement's
152,980-hop wild subcorpus.

### (e) Dependency check

The sanctioned live-ledger read was
`git show main.collatz:math/lemmas.md`. L379 is `proved`, tier 1, with no
stale mark, so THEOREM U is admissible. L577 is `proved`, tier 0, but this
lot uses only its independently checked anchor definitions; it is
definitional rather than a proof premise. L428 is open and cited only as the
home of terminology: the cofactor law is re-derived above directly from
L379. In contrast, L579 is `proved`, tier 0, and clause (iv) is the
load-bearing last implication in R-2. It is outside this batch and has no
qualifying grade. Therefore dependency item (e) fails outright.

### Independence

- Fresh `git status --short --branch` output was
  `## main.collatz.verify_second_cycle_b` followed only by the node's own
  untracked `.fractal/main.collatz.verify_second_cycle_b/` directory.
  `MERGE_HEAD` printed `ABSENT`, and
  `git log --oneline --merges main.collatz..HEAD` printed no rows.
- `git merge-base HEAD main.collatz` printed
  `9aa42d28895e4c5b6217a0f5689aece0578e8624`, identical to the
  first-PREPARE baseline.
- `git cat-file -t 91c1fca6f2386723ecd7151886b2c49aaa4deac2`
  printed `commit`.
- The exact path-scoped `git archive` command printed only the three docket
  trees and `math/lemmas.md`; the extraction has no `evidence/verify/`
  member. All mathematics above came from those committed bytes.
- `fractal radio subs` printed only its header. Two auto-wired rows were
  removed before any message consumption. The inbox listing printed
  `0 unread (0 total)` and no UUIDs.
- This pass is independent of first-cycle vehicle **verify_mint_wave_b**:
  it used its own harness, its own deterministic input grid and modular
  constructions, and no first-cycle code or seeds. No path in that vehicle
  or any adopted `evidence/verify/` record was read or executed.

### Verdict

**refuted-as-stated.** The R-1 algebra and the conditional R-2 composition
survived the independent attacks. The frozen whole statement nevertheless
fails the verify contract twice: R-2 consumes tier-0 L579(iv), and its exact
wild-subcorpus census has no committed reproduction path.

## Lot 3 — L596 coset-minimum duality

### (a) Restatement

This is a formal-identity and shared-realizer claim, not a transport theorem.
For a gap-1 shortcut-\(T\) anchor hop, L379 gives
\[
  m'2^{d'+1}=3^d m+1.
\]
L561(e), on its own canonical domain \(n\ge2\),
\(0\le k<P_n=2\cdot3^{n-2}\), \(e=3k+1\), gives
\[
  2^eM_n(k)=1+3^nt.
\]
The frozen statement calls these the same integer identity under
\((e,n,M,t)=(d'+1,d,m',m)\). It does not assert a bijection of their
domains: its fence explicitly says the raw converse fails on disjoint
quantifier domains.

At gap 1, the source mantissa is a positive representative of
\(-3^{-d}\pmod {2^{d'+1}}\), while the target mantissa is a positive
representative of \(2^{-(d'+1)}\pmod {3^d}\). The statement says that if
\(m'<3^d\), then \(m'\) is the least positive target representative; it
then calls this a “one-way floor,” says “its iff-form” is false, and says
equality cases are carried verbatim. It also claims “two-sign completeness”
on actual anchor streams: the plus congruence
\(m\equiv+3^{-d}\pmod {2^g}\) is “exactly” the gap event, and the minus
congruence \(m\equiv-3^{-d}\pmod {2^{d'+1}}\) is “exactly” the gap-1
target-depth demand.

The shared exhibit
\[
  2^{13}\cdot59=3^6\cdot663+1
\]
is asserted simultaneously to have \(M_6(4)=59\), to have
\(R2(6,1,12)=663\) as its least positive source representative, and to be
the actual hop \((d,m,g,d',m')=(6,663,1,12,59)\). The first value is the
unique minimum over the stated proper prefix \(0\le j\le4\). At larger
scale the page asserts
\[
  2^{28}\cdot1768513=3^{16}\cdot11028287+1,\qquad
  M_{16}(9)=1768513.
\]

Finally, no arithmetic or extremal result is transported between conductor
families. L557(c) walls the power-of-three ladder from the S-unit conductor
family; the three named faces—powers of two with address base \(3\), powers
of three with address base \(8\), and L568's S-unit rungs with address base
\(2\)—remain separate. L579's “two surviving cells” are an identification
target for the two signs, not a theorem premise.

### (b) Checklist verdicts

Canonical modes:

1. **“Almost all” upgraded to “all”: not applicable.** No
   almost-everywhere premise appears.
2. **Induction presupposing termination: not applicable.**
3. **Probabilistic or averaging heuristic as proof: not applicable.** All
   asserted identities are exact integer statements.
4. **Circular use of a Collatz-equivalent statement: not found.** The orbit
   content is a one-hop identity.
5. **Exceptional sets dropped from density arguments: not applicable.**
6. **2-adic conjugacy misuse: no shift transport occurs, but an exact
   valuation is misstated as one congruence.** This is not a conjugacy
   error; it is the missing next-modulus condition detailed below.
7. **Finite verification sold as an infinite proof: failed at the evidence
   surface.** The author program samples a finite anchor stream for the
   universal “two-sign completeness” sentence. The underlying statement is
   elementary enough to prove symbolically, but its exact version is not
   the version printed in the boxed claim.
8. **Relaxed/averaged dynamics substituted for the orbit: not applicable.**

Named patterns:

1. **Model-class transport instead of entailment: survived because of the
   explicit fence.** The two equations have the same polynomial form, but
   their domains are not identified. The independent reverse enumeration
   found many L561 instances that are not anchor hops; this is consistent
   with, and demonstrates the necessity of, the no-converse fence.
2. **Infinite-family uniformity from finitely many instances: failed as an
   evidence claim, not as a constant bound.** The finite stream cannot by
   itself establish universal exact-event characterizations. The corrected
   characterizations are proved directly below.
3. **Consequence sentences audited separately: failed twice.** A bare
   congruence means valuation at least the displayed level, not equality.
   Also, for the only least-representative implication actually printed,
   the converse is tautologically true, contrary to “its iff-form false.”
   The second numerical exhibit has the asserted M-value, but it is not the
   minimum on \(0\le j\le9\):
   \(M_{16}(6)=1497515<1768513=M_{16}(9)\). Thus the metadata phrase
   “shared extremal realizers” cannot mean that both displayed canonical
   prefixes are minimized; only the first such minimum is stated
   unambiguously.
4. **Sequence quantifiers carry inventory bounds: not applicable.** The
   universal inventory is individual consecutive anchor hops, with no
   asymptotic bound.
5. **Reproducibility notes are claims: the command reproduced but its
   advertised coverage is incomplete.** `python3 main.py` printed all six
   PASS lines. Its plus-side code checks both the congruence at \(2^g\) and
   failure at \(2^{g+1}\), although the boxed statement omits the latter.
   It checks no printed false-iff/equality-cases clause.
6. **Verdict words spelled in full: satisfied here.**
7. **Certified-bracket functions fail loudly: not applicable.**
8. **Harness leg with no failing input: survived.** Leg A fails on either
   displayed tuple or the M6 prefix. Leg B fails on a source \((d,m)\)
   violating an exact identity or floor; its two displayed triples are the
   counterinputs to the frozen bare-exact wording. Leg C fails on a
   canonical \((n,k)\) violating L561(e), or on an odd-\(M\), \(k\ge1\)
   instance that does not realize the renamed hop.

The neighboring evidence-tests-its-own-clauses discipline also fails: there
is no evidence leg for the printed “iff-form false” or unspecified equality
cases, and the exact plus-side evidence tests a stronger formula than the
one stated.

**Dispositive findings.**

1. The “one-way floor” parenthetical at `_index.md:19-23` is internally
   wrong under its only self-contained reading. Let
   \(r=\operatorname{rep}_{3^d}(2^{-(d'+1)})\). Since \(m'\) is a positive
   representative, uniquely
   \[
     m'=r+q3^d\qquad(q\in\mathbb Z_{\ge0}).
   \]
   Therefore
   \[
     m'=r\quad\Longleftrightarrow\quad m'<3^d.
   \]
   The displayed implication is not merely one-way: its converse is true.
   No alternative “iff-form” or equality-case list appears anywhere in the
   frozen claim tree. If the phrase refers to another lead, that proposition
   must be stated explicitly; as frozen, “its iff-form false” is refuted.
2. The exact-event sentence at `_index.md:23-27` omits the
   noncongruence at the next power of two. For a requested level \(h\),
   \[
     m\equiv3^{-d}\pmod {2^h}
     \quad\Longleftrightarrow\quad g\ge h,
   \]
   not \(g=h\). The anchor \(d=1,m=3\) satisfies the displayed plus
   congruence at \(h=1\), but
   \(v_2(3\cdot3-1)=v_2(8)=3\). Similarly, the minus congruence for
   requested depth \(r\) means gap 1 and target depth at least \(r\):
   \(d=1,m=5\) satisfies the printed minus congruence for \(r=1\), but its
   target depth is \(3\). The corrected exact formulas require failure
   modulo \(2^{h+1}\) and \(2^{r+2}\), respectively. If the frozen
   sentence is weakened to a property at the already-defined actual
   \(g,d'\), it is true but no longer establishes the claimed
   “completeness.”

Repair: replace the floor parenthetical by the exact
\(m'=r+q3^d\) statement and its genuine equality iff; print both
next-modulus exclusions in the two-sign characterization; state a segment
if the large exhibit is intended to be extremal.

### (c) Weakest steps re-derived

1. **Shared realizers.** Direct computation gives
   \(2^{13}59=3^6 663+1\) and
   \(2^{28}1768513=3^{16}11028287+1\).
   From
   \(M_n(k)=\operatorname{rep}_{3^n}(2^{-1}8^{-k})\), the first prefix is
   \[
     (M_6(0),\ldots,M_6(4))=(365,319,131,472,59),
   \]
   so \(59\) is its unique minimum. Independent shortcut iteration gives
   the exact first hop \((6,663,1,12,59)\), and direct reduction modulo
   \(2^{13}\) gives \(R2(6,1,12)=663\). The scale identity and
   \(M_{16}(9)=1768513\) also hold.
2. **Slot renaming and its domain fence.** Substitution
   \(e=d'+1,n=d,M=m',t=m\) makes the two displayed equations literally
   identical. It does not identify domains: L561 requires \(n\ge2\),
   \(e=3k+1\), and canonical least representatives, while a general gap-1
   hop need satisfy none of those extra restrictions. Conversely an L561
   quotient \(M_n(k)\) can be even, and \(k=0\) gives \(e=1\), hence
   target depth zero. The no-raw-converse fence is therefore correct and
   load-bearing.
3. **Exact two-sign formulas and floors.** For every \(h\ge1\),
   \[
   \begin{aligned}
     g=h\quad\Longleftrightarrow\quad&
       m\equiv3^{-d}\pmod {2^h}
       \ \text{and}\ 
       m\not\equiv3^{-d}\pmod {2^{h+1}},\\
     (g=1,\ d'=r)\quad\Longleftrightarrow\quad&
       m\equiv-3^{-d}\pmod {2^{r+1}}
       \ \text{and}\
       m\not\equiv-3^{-d}\pmod {2^{r+2}}.
   \end{aligned}
   \]
   The first is the definition of \(v_2(3^dm-1)\). In the second, the
   congruence modulo \(4\) forces \(g=1\), and
   \(d'+1=v_2(3^dm+1)\). The representative decomposition above proves
   the genuine target-floor iff; the identical argument modulo
   \(2^{d'+1}\) proves the source-floor iff.

### (d) Strongest attack

The preserved carrier is
`harness/lot3_coset_duality/check.py`. The frozen author walks odd orbit
seeds below 2000 for 400 steps. This verifier instead exhausts 65,536
source-anchor coordinate pairs, constructs every target directly and checks
exact valuations. In the reverse direction it exhausts complete canonical
L561 periods for every \(2\le n\le8\). This independently chosen,
seed-free input geometry and reverse enumeration share neither the
artifact's orbit parser nor its seed list; no first-cycle code was read.

Exact rerun command:

```text
/usr/bin/python3 .fractal/main.collatz.verify_second_cycle_b/harness/lot3_coset_duality/check.py
```

Printed output:

```text
LEG_A_EXAMPLES failures=0
LEG_A_M6_SEGMENT [365, 319, 131, 472, 59] minimum=59
LEG_A_M16_PREFIX [21523361, 40356301, 21187058, 34933423, 9747518, 11980120, 1497515, 27091390, 14148104, 1768513] minimum=1497515 minimum_indices=[6] M16_9=1768513
LEG_A_RESULT PASS
LEG_B_DOMAIN d=1..16 odd_m=1..8191 hops=65536 gap1_hops=32768 d1_gap1_hops=2048 canonical_L561_overlaps=32
LEG_B_CORRECTED_EXACTNESS identity_failures=0 plus_exact_failures=0 minus_exact_failures=0 target_floor_iff_failures=0 source_floor_iff_failures=0
LEG_B_BARE_PLUS_COUNTEREXAMPLE {'d': 1, 'm': 3, 'claimed_level_h': 1, 'actual_gap': 3}
LEG_B_BARE_MINUS_COUNTEREXAMPLE {'d': 1, 'm': 5, 'claimed_target_depth_r': 1, 'actual_target_depth': 3}
LEG_B_RESULT PASS corrected_formulas_hold_and_bare_exactness_counterexamples_found
LEG_C_DOMAIN n=2..8 full_canonical_periods instances=2186 identities=2186 actual_gap1_hop_overlaps=1089 k0_target_depth_zero=7 even_M_nonoverlaps=1090
LEG_C_RESULT PASS failures=0
LOT3_ATTACK_RESULT PASS
```

Each leg's full `*_FAILURE_INPUT` line is preserved next to this output in
`tmp/execute/lot3_harness.out`. As a non-carrier reproducibility check,
the frozen `python3 main.py` printed six PASS lines and
`work: two_sign hops=187088 gap1_hops=180452`.

### (e) Dependency check

The sanctioned live-ledger read was
`git show main.collatz:math/lemmas.md`. L379, L561, and L557 are all
`proved`, tier 1, with no stale mark; these are the load-bearing hop
identity, canonical coset identity, and conductor fence. L579 is
`proved`, tier 0, but the frozen statement cites its two cells only as the
identification target, not as a premise. L568 is `proved`, tier 0. Under
the narrow reading, it only names the S-unit face, whose separation from
the power-of-three family is already L557(c), so item (e) passes. Under
the broader reading that the three-face sentence imports L568's substantive
reduction, item (e) fails outright. This dual reading does not affect the
two internal refutations above. The subject row L596 itself now reads
`proved`, tier 1—the recorded first-cycle grade—not a premise or a grade
asserted by this pass.

### Independence

- Fresh `git status --short --branch` output was
  `## main.collatz.verify_second_cycle_b` followed only by the node's own
  untracked `.fractal/main.collatz.verify_second_cycle_b/` directory.
  `MERGE_HEAD` printed `ABSENT`, and
  `git log --oneline --merges main.collatz..HEAD` printed no rows.
- `git merge-base HEAD main.collatz` printed
  `9aa42d28895e4c5b6217a0f5689aece0578e8624`, identical to the
  first-PREPARE baseline.
- `git cat-file -t 91c1fca6f2386723ecd7151886b2c49aaa4deac2`
  printed `commit`.
- The exact path-scoped `git archive` command printed only the three docket
  trees and `math/lemmas.md`; the extraction has no `evidence/verify/`
  member. All mathematics above came from those committed bytes.
- `fractal radio subs` printed only its header. Two auto-wired rows were
  removed before any message consumption. The inbox listing printed
  `0 unread (0 total)` and no UUIDs.
- This pass is independent of first-cycle vehicle **verify_mint_wave_b**:
  it used its own harness, its own source-coordinate and canonical-window
  inputs, and no first-cycle code or seeds. No path in that vehicle or any
  adopted `evidence/verify/` record was read or executed.

### Verdict

**refuted-as-stated.** The integer identities, both shared numerical
exhibits, the M6 minimum, the formal slot renaming, and the no-converse fence
survived. The frozen whole statement falls because its printed
least-representative converse is said to be false although it is true, and
because its “exact” two-sign events omit the next-modulus exclusions that
distinguish equality of a valuation from a lower bound.
