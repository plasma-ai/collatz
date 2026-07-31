# Pooled fresh-context verification report

## Header — vehicle, freeze, and rooted paths

- Verify vehicle: `main.collatz.g0.verify_pool9` (bounded-service verify
  steward, charged to refute).
- Branch: `main.collatz.g0.verify_pool9`.
- Frozen commit: `fcd08fb40b8834aa267eda51b37269f495dc6fba` on
  `main.collatz.g0`.
- Frozen verifier charter read:
  `wiki/nodes/verify.md`.
- Lot-1 claim page read:
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/degree_two_carry_forms.md`.
- Lot-1 code tree read, file by file:
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/`
  (`_index.md`, `main.py`, `adaptive.py`, `granularity.py`,
  `crosscheck.py`, `corner_sign_certificate.py`, `quadratic_wall.py`, and
  `independent_division_check.py`).
- Lot-2 claim page read:
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/relative_phase_wall.md`.
- Lot-2 code tree read, file by file:
  `math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/relative_phase_wall/`
  (`_index.md`, `main.py`, `run_all.py`, `phase_wall.py`,
  `independent_wall_check.py`, `converge_independent.py`,
  `phase_wall_extension.py`, `resolve_independent.py`, and
  `rerun_exemplar_75.py`).
- Lot-2 comparison and executable dependency inputs read:
  `math/spine_potential/L526_no_nontrivial_t_cycles/leads/linear_form_kernel/_index.md`
  and
  `math/spine_potential/L526_no_nontrivial_t_cycles/routes/conductor_discrepancy_orbit/evidence/orbit_probe/`.
- Frozen claim ledger read: `math/lemmas.md`.

Every listed artifact was extracted from the pin with `git archive`; no lot
byte was read from a working tree.

## Independence

The first PLAN subscription self-check printed exactly:

```text
$ fractal radio subs
sub_id,node,target,channel,created_at
```

Thus the subscription table was empty. Nothing was unsubscribed because there
was no row, and no subscription was added. PREPARE and PLAN found zero inbox
arrivals. EXECUTE's sealed-inbox metadata check printed:

```text
0 unread (0 total; --all shows everything)
[]
```

There are therefore no arrival UUIDs to list and no message body was opened.

The four isolation facts, read from command output, are:

1. **Own branch / no merge.** PREPARE's post-seed-commit
   `git status --porcelain` was empty. `MERGE_HEAD` was absent, and
   `git log --format=%H --merges main.collatz.g0..HEAD` printed no hashes.
   An EXECUTE recheck occurred after PLAN had written its own authorized node
   surfaces and printed only those two expected paths:

   ```text
    M .fractal/main.collatz.g0.verify_pool9/memory/state.md
   ?? .fractal/main.collatz.g0.verify_pool9/plans/2026-07-31T14:55:54.954Z-108.1-lot1_degree_two_carry_forms.md
   NO_MERGE_HEAD
   ```

   Neither is an upstream or mathematical artifact.
2. **Invariant merge-base.** `git merge-base HEAD main.collatz.g0` printed
   `1e851280c914a128a068a7a82fccfd129f5d9e4b`, equal to the first recorded
   value.
3. **Resolving pin.** `git cat-file -e
   fcd08fb40b8834aa267eda51b37269f495dc6fba^{commit}` printed
   `PIN_RESOLVES`.
4. **Archive read.** A whole-pin archive probe printed `ARCHIVE_OK`; the
   path-limited extraction printed the pin, the frozen destination, and
   `status=archive-extracted`. The full harness repeats that extraction before
   every author or verifier leg.

Lot 2 repeated the same four checks before judgment. PREPARE again found the
tree committed-clean, no `MERGE_HEAD`, no merge hash, the literal merge-base
`1e851280c914a128a068a7a82fccfd129f5d9e4b`, a resolving pin, a successful
archive extraction, and an empty subscription table. EXECUTE's recheck, after
the authorized plan and harness edits existed, printed only node-local changed
paths, followed by:

```text
NO_MERGE_HEAD
1e851280c914a128a068a7a82fccfd129f5d9e4b
PIN_RESOLVES
ARCHIVE_PROBE_READ
```

`fractal radio subs` remained header-only. The sealed inbox remained at zero
arrivals, so there is still no UUID or message body to record.

## Lot 1 — (a) Claim restated in the verifier's own words

Fix a cycle cell and an odd modulus (N=|2^A-3^K|>1). On a partition fiber,
the concatenation law expresses the whole carry as a unit-coefficient linear
form (L(X)=\sum u_iX_i). The page asserts a complete classification of
carry-form congruences of (S)-degree at most two:

1. A quadratic polynomial that vanishes on every formal point of the closure
   hyperplane (L=0) is exactly (L) times a linear polynomial.
2. On a fiber with fixed cuts **and fixed per-block one-counts**, any
   nonzero normal-form remainder is detected on a three-point product grid.
   Thus a non-universal instrument can only exploit whether the residue forced
   for one pivot coordinate is realized by the pivot carry set. Under the
   stated corner no-wrap hypothesis this is a sparse, small-residue question
   for a linear form.
3. Theorem D states, without restricting (N) to a field, that the
   homogeneous-quadratic solution space vanishing on
   (\operatorname{proj}Z) has scalar dimension
   (\binom m2-\operatorname{rank}(\text{conditions from }Z)), and uses its
   empty-(Z) specialization to explain why searched witnesses are vacuous.
4. The fixed-letter Hamming-slice kernel is generated by the fixed-count and
   Boolean relations when (2\le K\le A-2); locally separable adaptive cuts
   preserve the trichotomy, while one-one-per-block decompositions freeze the
   carry variables.
5. At word-measurable conditioning, arbitrary predicates containing all
   closing words can be encoded exactly, so the conditioning predicate—not
   quadratic algebra—carries the exclusion. Finally, for every fiber and cut
   rule, polynomial division says validity on closing tuples is equivalent to
   the normal-form remainder vanishing on their projection.

The asserted decision is a conjunction. A false unqualified theorem on its
stated composite-modulus domain refutes the page as stated even if the other
classification pieces survive.

## Lot 1 — (b) Audit checklist verdicts

### Canonical and named failure modes

| checklist mode | verdict |
|---|---|
| “almost all” upgraded to “all” | **Not found.** Theorem E's universal quantifier is supported by a direct two-case argument using the explicit hypothesis that (P) contains every closing word. |
| induction presupposing termination | **Not applicable.** No induction on Collatz trajectories occurs. |
| probabilistic/averaging heuristic as proof | **Not applicable.** The formal claims are algebraic and finite-set statements. |
| circular use of a Collatz-equivalent statement | **Not found.** L526 is invoked in Theorem D only to explain why an empty closing set would make witness-search vacuous; it is not used to prove L526 or any unconditional exclusion. |
| exceptional sets dropped from density | **Not applicable.** No density conclusion is used. |
| 2-adic conjugacy misuse | **Not applicable.** No shift-to-integers transport is made. |
| finite verification presented as a universal proof | **No such use found in the core proofs.** The finite engines are checks, while the universal-wall, separability, E, and F arguments are symbolic. Theorem D nevertheless has an uncovered composite-modulus domain, which is the refutation below. |
| relaxed/averaged system substituted for an orbit | **Not applicable.** |
| model-class transport instead of entailment | **Not applicable.** No extension of an axiom system is classified. |
| finite instances promoted to an infinite-family uniform bound | **Not found.** The algebraic claims use only stated unit hypotheses. Corner no-wrap is separately certified; its term “balanced” remains prose rather than a newly quantified formal family. |
| consequence sentences as independent claim surfaces | **Attacked.** Predicate-completeness does imply exact realization of every complement under full word conditioning. The “no mechanism” language is valid only at that declared granularity. The empty-(Z) vacuity consequence survives even though Theorem D's general scalar-dimension clause does not. |
| sequence quantifier missing an inventory bound | **Not applicable.** |
| reproducibility note | **Partly refuted, not hidden.** The seven default commands reproduce exactly (13+7+15+14+5+56+11=121) checks with zero failures. The three named wall mutations print `status=control-detected`. But §10's blanket description “exact integer/Fraction arithmetic” is inaccurate: `main.py` uses 80-digit `Decimal.ln`. The exact `Fraction` certificate independently proves the same corner window, so this wording error is not needed for the mathematical refutation. |
| verdict words abbreviated ambiguously | **Not applicable to the pinned author page; satisfied here.** This report uses `refuted-as-stated` in full. |
| capped bracket routine fails silently | **Passed.** The exact-rational corner certificate returns `UNDECIDED` under its deliberately insufficient (T=5) input and only certifies at adequate precision. |
| harness leg has no failing input | **Passed.** The verifier leg has three printed failing inputs: coefficient (1), the unfiltered projection, and the (K=4) boundary mutation. |

The neighbouring home-page disciplines were also checked where they bite. No
orbit statistics occur. Evidence does not test its own Theorem-D clause on
composite (N): `main.py` explicitly continues past every nonprime modulus;
the verifier leg supplies the missing red input.

### Commissioned high-risk surfaces

| surface | verdict |
|---|---|
| C1 over composite (N) | **Survived.** The coefficient extraction uses only (2^{-1}), never division by a general nonzero element. The exact argument is in part (c). The author's independent sets agree on (mathbb Z/35) and (mathbb Z/49). |
| Lemma A's fiber reading | **Survived as written.** The fiber includes cuts and every per-block one-count. Concatenation is then a bijection of word sets. The page puts the false unfiltered reading in the opening definition in bold, and its mismatched control prints (216\ne96). |
| Theorem E exclusion (=\neg P) | **Survived.** Both containments are derived in part (c); all 20 author cases and four mutations agree. |
| Theorem F and a smuggled premise | **Survived.** The iff needs only the unit pivot already supplied by the (2)-(3) monomial coefficient. It needs neither fiber separability nor a prime modulus. |
| (K\le A-2) load-bearing boundary | **Survived and confirmed independently.** Exact rational ranks give reduced-quadratic kernel dimension (7=A+1) at ((A,K)=(6,4)), but (16) at ((6,5)). The hypothesis is printed in the theorem. |
| §10 control honesty | **Survived.** `add_remainder`, `drop_delta`, and `wrong_relation` each printed `status=control-detected`. The page itself refuses to credit `even_modulus` and `anchor_mislabel`; neither was counted here. |
| 121-check count | **Survived exactly.** Each generated JSON report was read, not merely exit-gated. |
| Theorem D on the setting's composite moduli | **Refuted.** The exact witness is in part (d). The author engine tests D only when `is_prime(N)` is true, although the theorem has no such hypothesis. |

### Whole-page section inventory

| pinned section | whole-section verdict |
|---|---|
| §1 setting/class | Definitions are coherent on the cycle-cell domain (K\ge1); the closure coefficients are units. |
| §2 universal wall | Survived, including composite odd (N). The (m=1) proof sentence omits a possible linear term, but the constant-remainder argument fills the gap without changing the theorem. |
| §3 fixed-partition results | Lemma A, the three-carry interpolation, Theorem B, and Corollary C survived. Theorem D is refuted on composite (N); its empty-(Z) specialization survives. |
| §4 letter/local-adaptive results | The printed (2\le K\le A-2) fence is load-bearing and correct in the checked boundary ranks. A′, G, and H follow from product factorization and the explicit carry triples. |
| §5 granularity results | E, E′, and F survived their exact quantifiers on cycle cells. The full-rule conclusions remain statements about a class that explicitly permits word/fiber conditioning. |
| §6 decision | The residue-factorization row survives, but the page as a conjunction is not “complete as stated” while its unqualified Theorem D is false. |
| §7 sign/twin accounting | The universal-wall and Theorem-E constructions are sign-blind as claimed. The sentence that the entire degree-(\le2) class “spends nothing at the sign” must be read as a homogeneous-quadratic/wall statement: mixed linear-plus-quadratic polynomials are not even under (X\mapsto-X). This scope caution is independent of the decisive D witness. |
| §8 anchors | The finite anchor computations reproduced. L573/L618 are comparisons, not consumed support. |
| §9 dead ends | The universal, separable, local, and fully conditioned walls follow at their stated granularity. The searched-witness warning needs only the surviving empty-(Z) observation, not D's false general dimension formula. |
| §10 evidence | All 121 advertised default checks and the three credited mutations reproduced. The composite-D omission and inaccurate blanket `Fraction` description are filed above. |

## Lot 1 — (c) Weakest steps re-derived

### 1. Composite-ring zero-function lemma

Divide by the unit-pivot linear form. The remainder in (n=m-1) variables
has the unique coefficient form

\[
r(x)=c+\sum_i a_ix_i+\sum_i b_ix_i^2+\sum_{i<j}d_{ij}x_ix_j.
\]

If its function is zero on (R^n), then (r(0)=0) gives (c=0). For each
(i), the equations at (e_i) and (-e_i) are
(a_i+b_i=0) and (-a_i+b_i=0). Since (2) is a unit, both (a_i) and
(b_i) vanish. Evaluation at (e_i+e_j) then gives (d_{ij}=0). No
nonunit is cancelled, so zero divisors in odd composite (N) cause no gap.
For (m=1), the remainder is just a constant and the same (r(0)) argument
applies; this also repairs the pinned proof's harmless omission of a possible
linear term in its one-variable sentence. Thus the universal wall itself
survives.

### 2. Theorem E's exact exclusion set

On a cycle cell (K\ge1), let (z) be the position of the first one. The
first block carry is (X_1=2^z), a unit modulo odd (N). Put
(c(w)=1_{\neg P(w)}) and (q_w=c(w)S(w)X_1).

- If (w\in P), then (c(w)=0), so the congruence holds.
- If (w\notin P), the containment of all closing words in (P) implies
  (S(w)\not\equiv0\pmod N). Multiplication by the unit (2^z) preserves
  nonzeroness, so the congruence fails.

Hence the exclusion set is exactly (P^c), with no “almost all” step. Also
(S(w)=L_w(X(w))), so (q_w=c(w)L_wX_1) is fiber-universal.

### 3. Theorem F's iff

Because the pivot coefficient of (L_F) is a unit, polynomial division gives
(q_F=L_Fh+r(x_1,\ldots,x_{m-1})). On a realized tuple in (Z_F),
(L_F=0\pmod N), hence (q_F=r\pmod N). Therefore (q_F) vanishes on all
closing tuples if and only if (r) vanishes on their projection. Solving the
same unit-pivot equation yields
(x_m=-u_m^{-1}\sum_{i<m}u_ix_i\pmod N). This uses neither the Cartesian
product conclusion of Lemma A nor any field assumption; no premise is
smuggled into the two-line proof.

## Lot 1 — (d) Strongest refutation attempted

The strongest attack succeeded against Theorem D's unqualified scalar
dimension identity.

Take the genuine page fiber

\[
(K,A)=(4,8),\qquad N=2^8-3^4=175,\qquad
(A_1,K_1)=(A_2,K_2)=(4,2).
\]

The block carry set and closure vector are

\[
C=\{5,7,10,11,14,20\},\qquad (u_1,u_2)=(9,16).
\]

Direct exact enumeration gives

\[
Z=\{(7,7),(14,14)\},\qquad \operatorname{proj}Z=\{7,14\}.
\]

For (m=2), a homogeneous remainder is (r_a(X_1)=aX_1^2). The nonzero
coefficient (a=25\pmod {175}) satisfies

\[
25\cdot7^2\equiv25\cdot14^2\equiv0\pmod {175}.
\]

In fact the entire coefficient kernel is

\[
\{0,25,50,75,100,125,150\}=25(\mathbb Z/175\mathbb Z),
\]

which has seven elements. It is not a free (R=\mathbb Z/175\mathbb Z)
module: free ranks (0) and (1) have cardinalities (1) and (175).
Thus no scalar (R)-dimension of the form asserted exists. If “rank” means
unit-pivot rank, the condition rows (49) and (21) have rank (0), so the
formula predicts the whole one-dimensional coefficient module, contradicted
by (a=1) (residues (49,21)). If “rank” merely counts a nonzero row, it is
(1), so the formula predicts only zero, contradicted by (a=25).

This is not a boundary cell and satisfies every three-carry hypothesis. It is
also the first test specification in the author's `main.py`; that engine
silently excludes it from D by `if not is_prime(n): continue`. The page's
Theorem D has no prime or componentwise-CRT qualification.

The narrowed empty-(Z) observation remains correct over every ring: with no
conditions, every homogeneous quadratic is vacuously allowed. The witness
therefore refutes the stated general dimension theorem, not the useful
empty-set warning, nor the universal wall, Theorem E, or Theorem F.

## Lot 1 — (e) Dependency check

The frozen-base ledger read was
`git show 1e851280c914a128a068a7a82fccfd129f5d9e4b:math/lemmas.md`.

- **Consumed premise:** L2, `proved`, tier 2, kernel
  `Collatz.L2.claim`. It supplies the exact closure/cycle equation and the
  cycle-cell fact (K\ge1). No stale mark is present.
- **Not consumed:** L526 is the open refutation target, not a premise. L573,
  L618, and L619 are tier-0 context/anchor/successor links only; no proof step
  rides on them. L5, L118, L167, L370, L371, and L372 are context or barrier
  fences, not premises of the algebraic decision. The corner sign/window used
  here is independently certified inside the frozen evidence tree.
- **Batch-internal dependencies:** none for lot 1.

Accordingly part (e) passes. The lot is refuted for its own Theorem D, not for
a dependency failure. The final pooled filing will repeat the sanctioned live
parent-ledger read and file a dual reading if any standing has moved.

## Lot 1 — harness, route disjointness, and rerun

Author route for Theorem D: form an evaluation matrix and run finite-field
Gaussian elimination, skipping every composite (N). Verifier route: use an
actual composite partition fiber and identify the coefficient kernel by exact
enumeration plus module cardinality/CRT structure. These routes do not share
the author's prime-field rank assumption—the precise bug class under attack.
The boundary leg uses exact rational rank at ((6,4)) and ((6,5)), whereas
the author legs use different finite-field cells or exhaustive coefficient
functions.

Durable harness:
`harness/lot1_degree_two_carry_forms/`. From the repository root run:

```sh
PYTHON=python3 bash .fractal/main.collatz.g0.verify_pool9/harness/lot1_degree_two_carry_forms/rerun.sh
```

The executed run, under Python 3.13.12 with stdlib only, printed:

```text
author_checks=121 failures=0
author_status=pass
status=refutation-witness-confirmed
controls=3 detected=3
status=pass
frozen_pin=fcd08fb40b8834aa267eda51b37269f495dc6fba
status=pass
```

Named failing inputs:

1. `d_unit_coefficient`: replace (25X_1^2) by (X_1^2); residues become
   (49,21), so the witness leg goes red.
2. `d_unfiltered_projection`: replace the genuine fiber projection by all of
   (C); residues include (100,50,50,25), so the witness leg goes red.
3. `boundary_off_by_one`: feed (K=4) to the claimed (K=5) boundary
   expectation; the kernel is (7), not (16), so the boundary leg goes red.

All three controls printed `status=control-detected`.

## Lot 1 — verdict

**Verdict: refuted-as-stated.** Theorem D asserts a scalar
dimension-minus-rank identity throughout a setting that permits composite
(N). At the exact fiber above, its solution module has seven elements and is
nonfree over (mathbb Z/175mathbb Z); either ordinary scalar-rank reading is
contradicted by an explicit coefficient. A valid repair would restrict the
dimension clause to prime (N), or state a componentwise CRT/Smith-normal-form
module classification. Such a repair is not present in the pin.

This verdict moves no tier. It does **not** refute the universal quadratic
collapse, fiber separability, Hamming-slice classification under its printed
hypotheses, predicate-completeness, residue factorization, or the empty-(Z)
vacuity warning; those survived the attacks recorded above.

## Lot 2 — (a) Claim restated in the verifier's own words

At the fixed corner

\[
(K,A)=(205632218873398596256,325919355854421968365),\qquad
\Delta=2^A-3^K>0,
\]

let \(C(a,k)\) be the exact integer carry set and let
\(S=C(A,K)\). The page asserts the following related wall statements.

1. For every fixed admissible block-cell partition, the closure congruence
   reduces to one surjective map
   \(\phi:\mathbb Z^{m-1}\to\mathbb Z/\Delta\). Its kernel lattice has
   determinant \(\Delta\), and its full dual is
   \(\mathbb Z^{m-1}+\mathbb Z a/\Delta\), not merely a lattice containing
   that cyclic subgroup. If \(P=\prod_{i<m}C_i\), then the phases at which the
   translated target is hit are exactly
   \(\mathcal T=\phi(P)-C_m\). There is a hit phase, but at most
   \(\prod_i|C_i|<\Delta\) hit phases, so an avoiding phase also exists.
   Therefore a bound invariant under translating \(C_m\) cannot uniformly
   prove either \(d(0)<1\) or \(d(0)>0\).
2. The corner scarcity chain, the canonical 92-block arithmetic, and the
   tracked \((7,5)\) instance instantiate that wall exactly. In particular,
   the latter has 31,939 source residues, target width 203,490, and at least
   38,336,110,289 avoiding phases modulo 44,835,377,399.
3. The same obstruction has a partition-free form and, for each fixed
   composition of \(A\), an all-\(K\)-profiles form by Vandermonde. The union
   of hit phases has density below \(2^{-1.6\times10^{19}}\).
4. Fourier magnitudes are translation-invariant. For a nonempty proper set
   \(S\subset\mathbb Z/N\), Theorem 6 asserts
   \(\sum_{\xi\ne0}|\widehat{1_S}(\xi)|\ge N-|S|\), so the ordinary
   absolute-value triangle bound for a single residue is never below one.
5. The phase-sensitive no-wrap restriction is not silently ignored. For the
   specified \(m=2\), \(2/3:1/3\) split, the page asserts both a hit and an
   avoiding phase inside its canonical non-wrapping subfamily. The hit follows
   because \(\binom{A_1}{K_1}\) exceeds the wrapping-window bound by more than
   \(5.6\times10^{19}\) bits; the avoid follows from the strengthened exact
   certificate
   \(\Delta>2^{A-74}+2^{A-100}\).
6. The pre-filter kills only instruments invariant under every target
   translation. It is expressly one-sided, proves no actual-phase exclusion,
   and leaves any argument consuming the literal arithmetic origin of the
   carry set outside the wall.

The page's candidate rungs (§§1–3) and elementary rungs (§§4–8) form one
conjunction for this whole-page verdict.

## Lot 2 — (b) Audit checklist verdicts

### Canonical and named failure modes

| checklist mode | verdict |
|---|---|
| “almost all” upgraded to “all” | **Not found.** The all-profile conclusion is a finite union bound followed by exact Vandermonde, not a density extrapolation. The phase statements quantify over all \(\Delta\) translations. |
| induction presupposing termination | **Not applicable.** No trajectory induction occurs. |
| probabilistic/averaging heuristic as proof | **Not found.** The “miss by about \(1.6\times10^{19}\) bits” sentence is explicitly called heuristic; the wall itself follows from exact set cardinalities. |
| circular use of a Collatz-equivalent statement | **Not found.** L526 is not assumed. L2 identifies the closure demand, after which the arguments are finite set, lattice, and character algebra. |
| exceptional sets dropped from density | **Not found.** The union over every \(K\)-profile of a fixed \(A\)-composition is written explicitly. The page does not upgrade that fixed-composition statement to a union over every composition. |
| 2-adic conjugacy misuse | **Not applicable.** No shift-conjugacy transport is used. |
| finite verification presented as universal proof | **Not found.** The giant-corner inequalities have exact rational/power certificates; finite models test implementations and signs. The universal lattice and Fourier statements have symbolic proofs. |
| relaxed/averaged system substituted for an orbit | **Not applicable.** Translates are method counterinstances, not asserted orbit words, and §9 says so explicitly. |
| model-class transport instead of entailment | **Not applicable.** No axiom-system extension is classified. |
| finite instances promoted to an infinite-family uniform bound | **Not found.** The determinant/dual proof is algebraic for every modulus with a unit pivot. The “every balanced \(m\ge2\)” no-wrap claim follows from the uniform worst case \((\lceil A/2\rceil,\lceil K/2\rceil)\), not the checked 92-block instance. |
| consequence sentences as independent claim surfaces | **Attacked and survived.** A common phase-blind upper bound must be at least one because an avoiding phase has integral distance at least one; a common lower bound must be at most zero because a hit phase has distance zero. Theorem 6's “never certifies zero” sentence follows because the displayed triangle bound is at least one. W6 supplies both verdicts inside the restricted phase family rather than importing §1's uncontrolled hit. |
| sequence quantifier missing an inventory bound | **Not applicable.** The only unbounded index is balanced \(m\ge2\), whose block-size inventory is explicitly dominated by the \(m=2\) ceiling. |
| reproducibility note | **Passed.** The six mathematical engines printed (23+11+17+19+19+6=95) checks with zero failures. The four primary and four RESOLVE mutations all produced named failures and the expected nonzero result. `main.py` printed ten `[OK]` orchestration lines and `status=pass`. |
| verdict words abbreviated ambiguously | **Satisfied here.** The verdict below is written `refutation-failed` in full. |
| capped bracket routine fails silently | **Passed.** The exact atanh tails are explicit geometric upper bounds. `truncated_log` and `bad_window` flip the sign and W6 legs rather than returning a cap artifact. No search cap is reported as a certificate. |
| harness leg has no failing input | **Passed.** Five verifier mutations each turn exactly one named leg red; the values are listed below. |

The neighbouring orbit-statistics discipline is not triggered: no significance
claim over an orbit ensemble occurs. Clause-to-evidence coverage was checked at
the points where it matters; in particular, the frozen extension engine's
original W6f check is not accepted as the a-fortiori proof by itself. The
pinned page's strengthened certificate and RESOLVE M6/M17 supply the missing
epsilon comparison.

### Commissioned high-risk surfaces

| surface | verdict |
|---|---|
| dual-lattice **equality** | **Survived.** The verifier proved containment and equal covolume separately. Exact Smith invariants were \([1,1,N]\) at composite \(N=9,15,25,35,49,77\). Perturbing the proposed dual generator destroys the pairing and is detected. |
| W6 entropy floor and wrapping-window exponent | **Survived.** An independent entropy floor gives \(\log_2\binom{A_1}{K_1}>2.0640592900771237\times10^{20}\), while the window exponent is below \(1.4873806796512005\times10^{20}\), a margin \(5.766786104259232\times10^{19}\) bits. |
| W6 a-fortiori avoiding count | **Survived, with a repaired-evidence caution.** Merely knowing \(\Delta>2^{A-74}\) and the window \(<2^{A-100}\) would not suffice after subtracting the hit bound. The pinned prose explicitly uses the stronger \(\Delta>2^{A-74}+2^{A-100}\); RESOLVE M6 and the verifier's fourth log decomposition certify it. |
| Theorem 6 Parseval/max chain | **Survived.** Exact autocorrelation, with no complex floats, gives the normalization \(N|S|\), off-zero energy \(N|S|-|S|^2\), and \(x^2\le |S|x\) termwise. Dropping the factor \(N\) makes the verifier leg fail. |
| \((7,5)\) fidelity to `linear_form_kernel` | **Survived.** A state-first feasibility census gives 32,444 signed-state triples; a separate residue automaton gives 31,939 residues modulo 44,835,377,399 and zero residues in \([1,203490]\). The union-bound remainder is exactly 38,336,110,289, or 85.504154337%. |
| “phase-blind” quantification and Theorem 1's consequence | **Survived within the page's stated class.** The consequence is uniform over the whole translation orbit and does not claim that translated targets are carry sets. The page explicitly excludes a theorem using the target's absolute arithmetic origin. |
| no-wrap subtlety | **Survived.** §7 does not reuse an arbitrary §1 hit. It constructs a new non-wrapping hit and counts non-wrapping avoids. With canonical \(t\in[0,\Delta)\), its wrapping window means the literal lift \(C_m+t\) leaves \([0,\Delta)\). Under the narrower convention that only a partially wrapped cyclic set “straddles” zero, the actual bad window is smaller, so the page's larger window is conservative and every conclusion remains valid. |
| per-partition scope | **Survived.** §1 is per fixed partition; §5 is all \(K\)-profiles for one fixed \(A\)-composition; §4 alone is partition-free. No sentence turns the fixed-composition union into an all-compositions theorem. |
| hit-set identity and boundary cases | **Survived.** On the page's admissible cells, every carry set is nonempty, so \(\mathcal T\) is nonempty. A definition-level scan at \(N=1967\) found exactly 72 hit and 1,895 avoiding phases and agreed with \(\phi(P)-C_m\). Here \(\phi\) is the page's pivot map, not Euler's totient. |
| exact scarcity and canonical arithmetic | **Survived.** \(3^{12}>2^{19}\), \(5^{16}>2^{37}\), and \(35K-20A-3552=678740543480511498108\) were recomputed as integers. The quotient/remainder data are \((3542601694069804003,89)\) and \((2235132813841289089,68)\); the scaled balanced no-wrap margin is \(20562450781348378940624\). |
| eight author controls and engine count | **Survived exactly.** All eight controls flipped. There are seven files serving as engines/wrappers besides `main.py`; six carry the 95 mathematical checks, while `run_all.py` exit-gates the primary engine and its controls. |

### Whole-page section inventory

| pinned section | whole-section verdict |
|---|---|
| Setting | The carry formula, integer injectivity, parity/unit facts, and scarcity chain survived. Successive \(2\)-adic valuations recover the increasing positions, so \(|C(a,k)|=\binom ak\). |
| §1 wall | The kernel determinant, full cyclic dual, hit-set equality, and both phase-blind bound consequences survived. |
| §2 canonical instantiation | The 92-block quotient/remainder, dimension, pivot, and uniform balanced-block no-wrap inequality survived. |
| §3 \((7,5)\) upgrade | All quoted figures match the lead and an independent prime-modulus census. The lead's tier-0 standing is not consumed as proof. |
| §4 partition-free | The nonempty/proper translate orbit contains both membership verdicts. The statement is method indistinguishability, not actual-phase exclusion. |
| §5 all profiles | Exact Vandermonde proves the fixed-composition union bound. The \(2^{-1.6\times10^{19}}\) density claim has an exact entropy certificate. |
| §6 Fourier | Translation invariance and Theorem 6 survived, including the normalization at composite cyclic groups. Reading \(S\) as the distinct residue set gives the printed proof; retaining word multiplicities also gives the same lower bound from \(\sum m_r^2\ge\sum m_r\). |
| §7 non-wrap | Both non-wrapping verdicts survived. The extension engine's weak W6f line is non-load-bearing because the pinned strengthened certificate closes precisely that gap. |
| §8 pre-filter | Every listed blind datum is translation-invariant; every listed control changes on some translation. The filter remains explicitly necessary, never sufficient. |
| §§9–10 scope/fences | No actual corner word, L526, fixed-conductor, descent, or twin conclusion is claimed. The qualifications match the proof's real scope. |
| §11 evidence | The frozen orchestrator, all 95 checks, the exemplar replay, and all eight advertised verdict-flipping controls reproduced. |

## Lot 2 — (c) Weakest steps re-derived

### 1. Kernel index and full dual equality

Put \(n=m-1\) and regard
\(\phi(z)=a\cdot z\pmod\Delta\). Since every \(a_i\) is a unit, \(\phi\)
is surjective, so

\[
[\mathbb Z^n:\Lambda]=\Delta,\qquad \det\Lambda=\Delta.
\]

Choose \(a_1\) as pivot. The columns

\[
\Delta e_1,\qquad
e_j-r_je_1\quad(2\le j\le n),\qquad
r_j\equiv a_1^{-1}a_j\pmod\Delta,
\]

lie in \(\Lambda\) and form a matrix of determinant \(\Delta\). Containment
plus the already known kernel index therefore proves that these columns span
all of \(\Lambda\); no field or primality assumption is used.

Let \(H=\mathbb Z^n+\mathbb Z a/\Delta\). For \(z\in\Lambda\),
\((a/\Delta)\cdot z\in\mathbb Z\), hence \(H\subseteq\Lambda^*\). The class
of \(a/\Delta\) has exact order \(\Delta\) modulo \(\mathbb Z^n\), since one
coordinate of \(a\) is a unit. Thus \(H\) and \(\Lambda^*\) both have
covolume \(1/\Delta\). Their containment and equal covolume prove

\[
\Lambda^*=\mathbb Z^n+\mathbb Z a/\Delta.
\]

For a phase \(t\), distance zero is equivalent to some
\(p\in P,c\in C_m\) satisfying \(\phi(p)=c+t\). Therefore
\(\{t:d(t)=0\}=\phi(P)-C_m\) exactly. Nonemptiness follows by choosing one
pair; the product bound follows by counting pairs. If \(t\) is not in that
set, two integer point sets are disjoint and their finite integral
\(\ell^\infty\)-distance is at least one.

### 2. The W6 hit and avoiding counts

For every carry cell,

\[
\max C(a,k)=2^{a-k}(3^k-2^k)
 <2^{a+(\log_2 3-1)k}.
\]

For the displayed split, \(a_1=\lfloor2A/3\rfloor\),
\(k_1=\lfloor2K/3\rfloor\), and the complementary \(a_2,k_2\), the exact
power inequality \(3^{200}<2^{317}\) gives both blocks no-wrap and gives the
target-window exponent

\[
w<a_2+\frac{117}{200}k_2<A-100.
\]

The binomial mode inequality

\[
\binom nk\ge \frac{2^{nH(k/n)}}{n+1}
\]

follows because the \(k\)-term is a mode of the
\(\operatorname{Bin}(n,k/n)\) distribution and the \(n+1\) terms sum to one.
Exact log intervals give

\[
\log_2\binom{a_1}{k_1}>2.0640592900771237\cdot10^{20}
 >w+5.766786104259232\cdot10^{19}.
\]

Fixing one \(c\in C_2\), the unit map \(x\mapsto a_1x\) is injective on the
unwrapped \(C_1\), so \(|\mathcal T|\ge|C_1|\). Since this exceeds the entire
canonical wrapping window, some hit phase is non-wrapping.

For avoids, pair counting and Vandermonde give
\(|\mathcal T|<2^{A-74}\). A fourth, independently implemented identity

\[
2=(5/3)(6/5),\qquad 3=(5/3)(5/4)(6/5)^2
\]

with positive atanh series and exact geometric tails proves

\[
\Delta>2^{A-74}+2^{A-100}.
\]

Explicitly, for (g=A\log 2-K\log 3) and
(\varepsilon=2^{-74}+2^{-100}), the rational enclosures give
(g>\varepsilon/(1-\varepsilon)). Since
(e^g>1+g>1/(1-\varepsilon)), it follows that
(1-e^{-g}>\varepsilon), which is exactly the displayed inequality after
multiplication by (2^A).

Consequently the number of phases that are both avoiding and outside the
canonical wrapping window is greater than

\[
\Delta-2^{A-74}-2^w
>2^{A-100}-2^w>0.
\]

This is the load-bearing epsilon comparison; the two weaker inequalities
alone would not imply the first strict positivity.

### 3. Theorem 6's normalization and max step

For \(M=|S|\), character orthogonality gives

\[
\sum_{\xi\in\mathbb Z/N}|f(\xi)|^2
=N\#\{(s,t)\in S^2:s=t\}=NM.
\]

The zero frequency contributes \(M^2\). For every other frequency,
\(0\le |f(\xi)|\le M\), so
\(|f(\xi)|^2\le M|f(\xi)|\). Hence

\[
\sum_{\xi\ne0}|f(\xi)|
\ge\frac{NM-M^2}{M}=N-M.
\]

Adding the zero-frequency term in the usual triangle bound gives at least
\(M/N+(N-M)/N=1\). Translation multiplies each \(f(\xi)\) by a unit complex
phase and therefore preserves every magnitude. The verifier checked the same
normalization through exact difference-multiset autocorrelation on all 156
nonempty proper subsets at moduli 5 and 7, with no complex arithmetic.

## Lot 2 — (d) Strongest refutation attempted

The strongest apparent break was the a-fortiori sentence in W6. The frozen
`phase_wall_extension.py` check W6f only verifies a hit bound below
\(2^{A-74}\), a window below \(2^{A-74}\), and
\(\Delta>2^{A-74}\). Those three facts alone do **not** imply that subtracting
both exceptional sets leaves a phase. Had the pinned claim stopped there, its
non-wrapping avoiding conclusion would have been unsupported.

That refutation attempt fails against the pinned page as a whole. The page
contains the stronger, separately stated certificate

\[
\Delta>2^{A-74}+2^{A-100},\qquad w<A-100,
\]

and `resolve_independent.py` M6/M17 checks exactly those two inequalities.
The verifier re-established them with a fourth log decomposition and exact
rational tails. Thus the older W6f leg is insufficient evidence in isolation,
but it is not the pinned proof's load-bearing final leg.

The other strongest attacks also failed:

- Composite moduli did not enlarge or shrink the claimed dual. Smith
  invariants, containment, and quotient order close equality without a field.
- Reversing the sign in \(\phi(P)-C_m\) disagreed with a scan of the original
  closure congruence; the page's minus sign agreed at all 1,967 phases.
- The \((7,5)\) replay's own underlying enumerator works first modulo the full
  conductor. To hunt a smuggled reduction-to-prime premise, the verifier
  recomputed directly modulo the quoted prime by a different algorithm. It
  still obtained 32,444 realized signed-state triples, 31,939 residues and no
  in-window residue. Replacing that prime by the other conductor factor gives
  31,906 residues and 682 distinct in-window hits, so this leg is sensitive to
  exactly the modulus-fidelity bug being tested.
- Reading “straddle” as only partial cyclic wrapping makes the bad phase
  window smaller than the page's canonical-lift window. It cannot invalidate
  either existence result.

No exact counterexample, false quantified consequence, or unsupported
load-bearing step remains. The strongest refutation therefore failed.

## Lot 2 — (e) Dependency check

The dependency reading for this lot is the frozen ledger at the pin, as
required by the iteration plan; the final pooled filing will repeat the
sanctioned live-parent reading.

- **Consumed premise:** L2, `proved`, tier 2, kernel
  `Collatz.L2.claim`. It supplies the closure equation and the interpretation
  of the carry congruence. It has no stale mark.
- **Re-derived rather than consumed:** the unit-pivot reduction, lattice
  determinant/dual, carry injectivity, scarcity inequalities, Vandermonde,
  Fourier lemma, corner numerical certificates, and W6 entropy floor are all
  proved inside the page/evidence and independently above.
- **Not consumed:** L371 is context for the corner threshold, but none of the
  phase-wall implications rests on its theorem. L5, L118, L167, L370 and L372
  are fences or terminology. L526 is the open target. L573, L618 and L619 are
  tier-0 successors/context and support no step.
- **Tier-0 comparison input:** `linear_form_kernel` supplies the location and
  terminology of the \((7,5)\) exemplar, but its numerical facts were rerun by
  the frozen author engine and independently recomputed by the verifier. The
  page's proof therefore does not ride on that lead's standing.
- **Batch-internal lot 1:** §7 names “Corollary C's no-wrap hypothesis,” but
  consumes it only as identification of the restriction being tested. Lot 2
  proves both of its own no-wrap inequalities and both phase counts from
  scratch; it does not use Lot 1's refuted Theorem D or any unverified
  consequence of the lot-1 page. Thus Lot 2 is not a dependent of the failed
  lot-1 conjunction.

Part (e) therefore passes. There is no tier-0 load-bearing citation and no
batch citation cycle.

## Lot 2 — harness, route disjointness, and rerun

Author routes: direct congruence/covolume checks and sampled Hermite bases;
site-first orbit enumeration followed by signed-state compression; floating
Fourier models beside the symbolic Parseval proof; and three particular exact
log decompositions. Verifier routes: determinantal-divisor Smith invariants at
composite moduli; direct scans of the unreduced closure equation; a fourth
factorization of 2 and 3 with independent rational series; exact
autocorrelation tables; and a state-multiset-first feasibility census paired
with a residue-valued adjacency automaton. The exemplar verifier never builds
the author's signed-state-triple-to-pin table. These routes do not share the
determinant-only, phase-sign, Fourier-normalization, log-window, or
site-enumeration bug classes under attack.

Durable harness: `harness/lot2_relative_phase_wall/`. From the repository root
run:

```sh
PYTHON=python3 bash .fractal/main.collatz.g0.verify_pool9/harness/lot2_relative_phase_wall/rerun.sh
```

The executed CPython 3.13.12 / standard-library-only run printed:

```text
author_checks=95 failures=0
author_controls=8 detected=8
author_status=pass
checks=5 failures=0
status=pass
controls=5 detected=5
status=pass
frozen_pin=fcd08fb40b8834aa267eda51b37269f495dc6fba
status=pass
```

Named verifier failing inputs:

1. `dual_generator_perturbed`: replace the numerator \(a\) of the proposed
   cyclic dual generator by \(a+e_1\); it no longer pairs integrally with the
   kernel basis.
2. `hitset_sign_reversed`: replace \(\phi(P)-C_m\) by \(\phi(P)+C_m\); it
   disagrees with the original closure scan.
3. `window_exponent_inflated`: add \(10^{20}\) to the W6 window exponent; the
   hit-over-window margin becomes negative.
4. `parseval_normalization_dropped`: replace the Parseval factor \(N\) by
   \(N-1\); exact autocorrelation rejects it.
5. `exemplar_wrong_factor`: use 9,378,571 instead of 44,835,377,399; the
   source has 31,906 residues and 682 distinct window hits, so the quoted
   exemplar verdict flips.

Every mutation printed its target leg `pass=false` and
`status=control-detected` while the other four legs remained green.

## Lot 2 — verdict

**Verdict: refutation-failed.** The determinant statement is accompanied by
the missing containment and equal-covolume argument; the W6 crack is closed by
the strengthened epsilon certificate; the Fourier normalization and max step
are correct; the tracked exemplar figures reproduce at the stated prime; and
the phase-blind conclusions stay within their explicit uniform-translation
scope. The legacy W6f check is inadequate alone, but the pinned page does not
rely on it alone.

This verdict moves no tier. It does not determine the actual phase, exclude a
corner word, or prove L526; it says only that the whole pinned phase-wall page
survived this refutation-first audit.

## Lot 3 — conductor_orbit admission price and state-interval law

Pending. This is the next docket lot and was not begun in the lot-2 pass.

## Lot 4 — small_order_strata_sieve succinct identity and corner elimination

Pending. Docket order forbids beginning this lot before lot 3 is filed.

## Lot 5 — m=3 corner pin

Pending. Docket order forbids beginning this lot before lot 4 is filed.

## Verification ordering and batch-internal citations

The binding order is lots 1, 2, 3, 4, 5. Lot 1 consumes no batch-internal
claim. Lot 2 was verified after Lot 1 and re-derived the only lot-1 fragment it
names, so it does not depend on Lot 1's refuted conjunction. Later lots will
treat earlier results only at the standing earned in this same report; no
citation cycle is permitted.

## Pooled verdict summary

| lot | artifact | verdict |
|---:|---|---|
| 1 | degree-two carry-form decision page | **refuted-as-stated** |
| 2 | relative_phase_wall | **refutation-failed** |
| 3 | conductor_orbit admission price | pending |
| 4 | small-order strata sieve | pending |
| 5 | m=3 corner pin | pending |

## Debts

Lots 3–5 remain to be verified, one per subsequent EXECUTE pass. The final
filing must repeat the live parent-ledger dependency read, run the steward gate
battery, post the whole-docket verdict/spend table, and finish the node in that
same final iteration.
