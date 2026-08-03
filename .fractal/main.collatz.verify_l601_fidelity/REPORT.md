# L601 whole-statement fidelity audit

**Outcome: Disproved**

**Whole-statement fidelity verdict: `fidelity-defect`.**  
**Verify-channel verdict: `refuted-as-stated`.**

The core equivalence is semantically sound under the kernel's literal H1
convention, and the `nu`, finite-digit, DIV*, realized-word H1, and L527-left-side
renderings all survived. The two offered surface-reduction certificates and
the separately rendered H1-implies-DIV* theorem also exist under their exact
offered names in the frozen `Minimal.lean` module and have the required types.
The whole fidelity claim nevertheless fails because the pd-free-word vacuity
convention is material and undisclosed, while the statement file instead says
that the all-ones depth is the *only* junk convention.

This verdict is only the non-author statement-correspondence half of L601's
tier-2 gate. It audits no derivation or proof and moves no tier.

**Vehicle:** `main.collatz.verify_l601_fidelity`  
**Branch:** `main.collatz.verify_l601_fidelity`  
**Frozen branch:** `main.collatz`  
**Pinned commit:** `e6870cdc2986eeecde8f1314de3e7c2674313b85`

Frozen mathematical surfaces read:

- `math/g1_tower/L601_tape_infinitude_form/_index.md`;
- `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean`;
- `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean`;
- `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean` (certificate
  declarations only);
- the L601 row of `lean/Manifest.json`;
- cited dependency surfaces
  `math/spine_potential/L527_g1_tower_kill/_index.md` and
  `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`.

The live dependency ledger was read, without merging, from
`main.collatz:math/lemmas.md`. No dedicated derivation/proof module or
`audit.md` was opened. The authorized `Minimal` certificate module contains
theorem bodies, but it was read and compiled only to locate the three offered
declarations and query their *types*; no proof term or proof correctness was
audited.

The pinned manifest contains exactly one L601 row, with pretty statement
`Collatz.L527.statement ↔ Collatz.L601.TIFStar` and SHA-256
`b9f18c203b181dddbfb8dd0ed1e70b31f0502f0b73511739dba7c3982287f4cb`,
exactly the mission pin.

## Restatement

Let a word be an unrestricted stream \(w:\mathbb N\to\{\mathtt{false},
\mathtt{true}\}\), and write \(\omega_k\in\{0,1\}\) for its bit,
\[
O_N=\sum_{k<N}\omega_k,\qquad
C_0=0,\qquad
C_{N+1}=3^{\omega_N}C_N+\omega_N2^N.
\]
The kernel defines
\[
\nu(w)=\sum_{k\ge0}-\omega_k2^k3^{-O_{k+1}}\in\mathbb Z_2
\]
and
\[
\operatorname{divScale}_N(w)=\frac{3^{O_N}+C_N}{2^N}.
\]
`DivStar w` says that this exact rational sequence tends to \(+\infty\).

The run depth \(d_w(k)\in\mathbb N\cup\{\top\}\) is the distance to the next
zero, with \(d_w(k)=\top\) for an all-ones tail. A position \(k\) is word-pd
when
\[
3d_w(k+j)\le 3d_w(k)+2j\quad\text{for every }j\ge0.
\]
The literal kernel H1 is
\[
H_K(w):\quad
\forall V\in\mathbb N\ \exists K\in\mathbb N\ \forall k\ge K,\quad
\operatorname{pd}_w(k)\Longrightarrow V<d_w(k).
\]
This implication-form condition is true when pd positions are eventually
absent.

For \(z\in\mathbb Z_2\), its \(k\)-th binary digit is declared nonzero when
the canonical approximants differ:
\[
z.\operatorname{appr}(k+1)\ne z.\operatorname{appr}(k).
\]
`HasFiniteBinarySupport z` means those differences vanish eventually.

The kernel's TIF* is, with no word-class restriction,
\[
\forall w,\quad
\operatorname{DivStar}(w)\Longrightarrow H_K(w)\Longrightarrow
\neg\operatorname{HasFiniteBinarySupport}(\nu(w)).
\]
Finally,
\[
\texttt{Collatz.L601.statement}
\;:=\;
\texttt{Collatz.L527.statement}\ \longleftrightarrow\ \mathrm{TIF}^*.
\]
The L527 left side is itself
\[
\forall n\in\mathbb N,\quad
1\le n\Longrightarrow
\operatorname{DivergentOrbit}(n)\Longrightarrow
\neg\operatorname{PdDepthsTendToInfinity}(n),
\]
where the last predicate has the same eventual-always quantifier order as
\(H_K\), on the actual orbit.

## Checklist verdicts

### Canonical failure modes

| Mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | **Not applicable.** No density premise occurs; the all-word binder is literal and visible. |
| Induction presupposes termination | **Not applicable.** This statement audit uses no termination induction. |
| Probabilistic/averaging heuristic used as proof | **Not applicable.** All load-bearing checks are definitional, exact algebra, theorem-type inspection, or exhaustive finite attack explicitly scoped as finite. |
| Circular use of a Collatz-equivalent statement | **Passed.** L527 is the equivalence target, not a premise assumed true. The replacement realizer chain does not assume either side of the equivalence. |
| Exceptional sets dropped from density arguments | **Not applicable.** There is no density argument. The pd-free stratum is instead exhibited explicitly below. |
| 2-adic conjugacy misuse | **Passed.** Finite binary support is transferred to a natural seed through the frozen `realized_of_hasFiniteBinarySupport` certificate (itself typed in terms of the digit predicate); no shift fact is silently transported to positive integers. |
| Finite verification cited beyond base-case coverage | **Passed.** The independent \(8190\)-word run is reported only as bounded attack evidence; the mathematical conclusions use exact definitions and displayed certificate types. |
| Relaxed/averaged convergence substituted for an orbit | **Passed.** `DivStar` is `Tendsto divScale atTop atTop`; on realized words `divStar_iff_divergentOrbit` identifies it with L529's actual-orbit `Tendsto`. |

### Named patterns

| Pattern | Verdict |
|---|---|
| Model-class transport instead of entailment | **Not applicable.** No axiom-system classification is made. |
| Infinite-family uniformity from finitely many cases | **Passed.** No universal conclusion is inferred from the harness. |
| Consequence sentences are claim surfaces | **Failed.** The statement comment's “only junk convention” sentence is false as a disclosure claim. The separately rendered H1-implies-DIV* theorem, by contrast, exists in the frozen `Minimal` module with the offered type. |
| Sequence quantifiers carry inventory bounds | **Failed for disclosure.** The kernel deliberately ranges over every word but does not state whether a cofinal pd inventory is presupposed. On pd-free words the implication-form H1 is true; the recurrence-presupposing prose reading is false. |
| Reproducibility notes are claims | **Passed after rerun.** All commands below were run. The corrected Minimal-import probe resolves all offered declarations, and the exact-arithmetic and mutation checks reproduce. |
| Verdict words spelled in full | **Passed.** The report uses `refuted-as-stated`, `fidelity-confirmed`, and `fidelity-defect` in full. |
| Certified-bracket routines fail loudly | **Not applicable.** No numeric enclosure or capped certification occurs. |
| Harness leg has a named failing input | **Passed.** Three mutation inputs were run and each exited nonzero with its first exact witness. |

The neighboring dedupe-before-testing discipline is not applicable: no orbit
statistics are used. The evidence-tests-its-own-clauses discipline bites at the
vacuity seam: `Fidelity.lean` probes all-even and all-ones words but has no
pd-free-word boundary probe.

### Surface reduction

The frozen module
`Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal`, listed exactly once in
the frozen manifest's module universe, contains the two exact offered
declarations:

```text
Collatz.L601.realized_of_hasFiniteBinarySupport :
  ∀ (w : Collatz.L601.Word),
    Collatz.L601.HasFiniteBinarySupport (Collatz.L601.nu w) →
      ∃ n, Collatz.L601.Realizes n w

Collatz.L601.tifStar_iff_canonical :
  Collatz.L601.TIFStar ↔
    ∀ (n : ℕ), 1 ≤ n →
      Collatz.L601.DivStar (Collatz.L601.wordOf n) →
      Collatz.L601.WordH1 (Collatz.L601.wordOf n) → False
```

These types say exactly what the offered reduction claims. A TIF* violation
has finite binary support, so the first certificate puts it on the natural
realizer slice. The second certificate identifies the whole unrestricted
TIF* proposition with its positive canonical-word restriction. Therefore
rendering choices away from realizers cannot move TIF*'s truth value; there is
no need to audit their semantics further.

The names occur zero times in the two narrower Statement/Fidelity files
because neither imports `Minimal`. That is module topology, not
nonexistence and not a statement discrepancy: the docket did not assert that
the declarations lived in either narrower file. A card-side kernel-fidelity
block naming `Minimal` would improve discoverability, but no mathematical
rendering repair is required.

**Point verdict: `fidelity-confirmed`.**

### Attack point 1 — `nu`

`summable_nuTerm` precedes the `tsum` definition and proves summability for
every word, so there is no divergent-series junk value. The finite prefix is
\[
\nu_N=-\sum_{k<N}\omega_k2^k3^{-O_{k+1}}.
\]
Unrolling the carry gives
\[
C_N=\sum_{k<N}\omega_k2^k3^{O_N-O_{k+1}},
\]
hence \(\nu_N=-C_N3^{-O_N}\). This is exactly the type of
`nuPrefix_eq_neg_carry`; `tendsto_nuPrefix` identifies its limit with `nu`.
The sign-flip mutation first fails at \(N=2,w=(1,0)\): the wrong residue is
\(3\), while the series-prefix residue is \(1\bmod4\).

**Point verdict: `fidelity-confirmed`.**

### Attack point 2 — `HasFiniteBinarySupport`

`BinaryDigitNonzero z k` is defined as the inequality of successive canonical
approximants, and finite support is eventual negation of that predicate
(`Statement.lean:190-195`). Only later does
`finiteBinarySupport_iff_exists_nat` prove equivalence to
\(\exists n:\mathbb N,\ z=n\). Thus natural-integer representability is not
built into the digit definition. For \(p=2\), successive approximants can
change only by the \(2^k\) digit, so this is literally eventual vanishing of
binary digits.

**Point verdict: `fidelity-confirmed`.**

### Attack point 3 — `DivStar`

The kernel definition is
\[
\frac{3^{O_N}+C_N}{2^N},
\]
and `carry_eq_three_pow_mul_sValue` plus
`divScale_eq_pValue_mul_one_add_sValue` give exactly
\[
\frac{3^{O_N}+C_N}{2^N}
=\frac{3^{O_N}}{2^N}(1+S_N).
\]
The naive \(3^{O_N}/2^N\) occurs only in the auxiliary `pValue`; neither
`DivStar` nor `TIFStar` uses it. The naive mutation fails already at
\(N=1,w=(1)\): exact numerator \(4\), naive numerator \(3\), denominator
\(2\).

**Point verdict: `fidelity-confirmed`.**

### Attack point 4 — `WordH1` on realized words

The compiled types state:

- `runDepth_eq_padicVal`: realized run depth is exactly
  \(v_2(T^k(n)+1)\);
- `wordIsPd_iff_isPd`: the subtraction-free `WithTop` predicate is exactly
  L527's attained-max pd predicate;
- `wordH1_iff_pdDepths`: the whole eventual H1 predicate is equivalent to
  L527's `PdDepthsTendToInfinity`;
- `divStar_iff_divergentOrbit`: DIV* is L529 divergence for a positive
  realizer.

For finite depths, \(3d_{k+j}\le3d_k+2j\) is exactly
\(3d_{k+j}-2j\le3d_k\), so no truncated subtraction changes the realized
class. The quantifier pattern is the repaired
\(\forall V\,\exists K\,\forall k\ge K\), not the retired merely-unbounded
\(\forall V\,\exists k\).

**Point verdict: `fidelity-confirmed`.**

### Attack point 5 — L527 as the left side

The L601 source contains the single byte-exact declaration
`def statement : Prop := Collatz.L527.statement ↔ TIFStar`
(`Statement.lean:330-331`); it does not copy or alter L527. The manifest pretty
statement is identical. The referenced L527 declaration retains \(1\le n\),
L529 divergence, and the negation of the repaired tending horn
(`lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean:180-191`).

**Point verdict: `fidelity-confirmed`.**

### Attack point 6 — the vacuity-convention seam

There are two exact readings:

1. **Literal implication reading \(H_K\), used by the kernel.**
   \[
   \forall V\,\exists K\,\forall k\ge K,\quad
   \operatorname{pd}(k)\Rightarrow V<d(k).
   \]
   It is true when pd positions are eventually absent.
2. **Recurrence-presupposing reading \(H_R\), suggested by “depths tend to
   infinity along pd times” together with the card's statement that pd
   recurrence is what makes the horn non-vacuous.**
   \[
   [\forall K\,\exists k\ge K,\operatorname{pd}(k)]\ \wedge\ H_K.
   \]
   It is false on every pd-free word.

The first is the literal kernel definition at
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean:185-187`;
the second is the natural recurrence-bearing reading inherited from the
card's positive-orbit discussion. The literal expanded L527 sentence supports
\(H_K\), so under that reading the
kernel is faithful. Under \(H_R\), the kernel has enlarged the hypothesis
class and is not faithful. The L601 card never chooses between them for
abstract words, while `Statement.lean:31-33` says the all-ones depth is the
*only* junk convention. That disclosure is false.

The seam is not empty. For each \(b\in\{0,1\}^{\mathbb N}\), form
\[
w_b=1^{r_0}0\,1^{r_1}0\,1^{r_2}0\cdots,
\]
with \(s_0=0\), \(r_0=4+b_0\),
\(s_{m+1}=s_m+r_m+1\), and
\(r_m=6s_m+4+b_m\) for \(m\ge1\). Given any position \(k\), choose a later
block start \(s_m>k\), put \(j=s_m-k\), and let \(d_k\) be the current run
depth. A separator occurs before \(s_m\), so \(d_k<j\), whereas
\(d_{s_m}=r_m\). Therefore
\[
3d_{s_m}=3r_m>5s_m\ge 3d_k+2j,
\]
which witnesses that \(k\) is not pd. Thus every \(w_b\) is pd-free and
satisfies kernel `WordH1` vacuously. Moreover the number of zeros below \(N\)
is \(O(\log N)\), because \(s_{m+1}\ge7s_m+5\); hence
\[
pValue_N=(3/2)^N3^{-Z_N}\longrightarrow\infty,
\]
so `DivStar` holds. The map \(b\mapsto w_b\) is injective, yielding a
continuum-sized stratum in the formal DIV*–H1 hypothesis class. The harness
prints four exact finite fronts and \(8743\) explicit non-pd witnesses.

The semantic equivalence is not broken: any word that could falsify the TIF*
conclusion has finite support and is forced by the replacement realizer chain
onto the integer slice, where pd times recur. What fails is whole-surface
disclosure.

**The one-paragraph card note owed (repair shape):**

> **Convention on pd-free words.** `WordH1(w)` uses the literal
> implication-form quantifiers
> `∀ V, ∃ K, ∀ k ≥ K, WordIsPd w k → V < runDepth w k`; consequently it
> is vacuously true when pd positions are eventually absent. This differs
> from a recurrence-presupposing reading of “tends to infinity along pd
> times.” TIF* deliberately uses the vacuous reading on every Boolean
> stream. The choice cannot change TIF*'s truth: a violation of its
> finite-support conclusion yields a natural realizer, and the realized-word
> transfer pins recover L527, where pd times recur.

`Fidelity.lean` should add a pd-free boundary pin. If recurrence was instead
intended, the repair is not prose-only: define a cofinal-pd `WordH1`, change
TIF*, and re-prove the equivalence.

**Point verdict: `fidelity-defect`.**

### Disclosure audit

The bank-direction/THEOREM U material and the finite template table are indeed
absent from `Collatz.L601.statement`, as they should be. The H1-implies-DIV*
card note is absent from that proposition but is rendered separately in the
frozen `Minimal` module by the stronger declaration

```text
@Collatz.L601.divergentOrbit_of_pdDepths :
  ∀ {n : ℕ},
    Collatz.L527.PdDepthsTendToInfinity n →
      Collatz.L529.DivergentOrbit n
```

(the card assumes \(n\ge1\), whereas the theorem shows that the H1 premise
itself excludes the remaining natural boundary). Thus all three
mission-relevant non-rendered items are classified accurately.

The card also contains a naive-form witness, the external
\(\nu=\Phi\)/periodicity identification, and measured finite evidence. Those
are explicitly presented as a remark, prior-art/significance prose, and finite
evidence rather than clauses of the corollary; they are not additional
rendering choices for `Collatz.L601.statement`. Relative to the pinned
corollary surface, the disclosure inventory is therefore complete. As a
navigation improvement only, the card could name `Minimal` beside the
separate H1 theorem.

**Point verdict: `fidelity-confirmed`.**

## Weakest steps re-derived

### 1. The `nu` limit is the carry limit

Induction on the carry recurrence gives
\[
C_N=\sum_{k<N}\omega_k2^k3^{O_N-O_{k+1}}.
\]
Multiplying by \(-3^{-O_N}\) gives the finite series prefix exactly, not merely
modulo \(2^N\). The norm of its \(k\)-th term is at most \(2^{-k}\), because
the factor \(3^{-O_{k+1}}\) is a 2-adic unit. The terms tend to zero, which in
the complete nonarchimedean target gives summability. Thus `nu` is never an
arbitrary `tsum` default, and its prefixes converge to the card's residues.

### 2. Every possible TIF* counterexample is realized

Assume `DivStar w`, `WordH1 w`, and finite support of `nu w`. The digit theorem
gives \(n\in\mathbb N\) with \(\nu(w)=n\); equivalently, the exact frozen
certificate `realized_of_hasFiniteBinarySupport` directly gives
`Realizes n w`. DIV* rules out \(n=0\), so \(1\le n\). The realized-word iff
pins then give a divergent orbit satisfying L527's H1. Conversely, from any
positive divergent L527-H1 orbit \(n\), take `wordOf n`; its seed is \(n\),
its support is finite, and the two iff pins give the TIF* hypotheses. The
frozen theorem `tifStar_iff_canonical` packages precisely this two-way
localization.

### 3. The subtraction-free pd predicate is exact on realizers

For a realized word, the next-zero distance at time \(k\) is
\(v_2(T^k(n)+1)\). L527's assertion that the \(k=0\) term attains the D3
maximum is the family of inequalities
\[
3v_2(T^{k+j}(n)+1)-2j\le3v_2(T^k(n)+1)
\quad(j\ge0).
\]
Moving \(2j\) to the right yields exactly `WordIsPd`; no natural subtraction
or truncation remains. Substituting this equivalence and the run-depth equality
under the same eventual quantifiers gives `wordH1_iff_pdDepths`.

## Strongest attack

The preserved independent leg is
`.fractal/main.collatz.verify_l601_fidelity/harness/l601_statement_attack.py`.
It uses only Python integers and modular inverses; no claim evidence script,
floating point, random seed, or third-party package is used.

Rerun from the workspace root:

```text
/usr/bin/python3 .fractal/main.collatz.verify_l601_fidelity/harness/l601_statement_attack.py --frozen-root .fractal/main.collatz.verify_l601_fidelity/tmp/execute/frozen --max-prefix 12 --blocks 5
```

Printed output (the final `EXIT_CODE` line is the capture wrapper's recorded
exit status; the bare command prints the lines above it):

```text
L601_STATEMENT_BYTES_SHA256=492502af52080dc13edd6cb513c71ee34559b7c72e30013bf0438fb8bfdeac86
L527_STATEMENT_BYTES_SHA256=701d4bb06e16f8cede428424173edf98561834d64903e69353d266b0eb8fbb1f
TIFSTAR_BYTES_SHA256=bba25b9ae25e2e94061849704dac108709ea473f0121e605b7a7291c27c90e41
WORDH1_BYTES_SHA256=5ceb4942133637596c6bfb21f484e9f0431cb2affc70439c986629019eca4031
DEFINITION_ORDER=summable_before_tsum,digits_before_integer_theorem
TIFSTAR_BINDER=all_Boolean_streams
TIFSTAR_USES_NAIVE_PVALUE=0
JUNK_DISCLOSURE_ONLY_CLAIM_PRESENT=1
OFFERED_NAME_realized_of_hasFiniteBinarySupport=0
OFFERED_NAME_tifStar_iff_canonical=0
OFFERED_NAME_divergentOrbit_of_pdDepths=0
CARD_NO_CLASS_RESTRICTION_CLAUSE=present
EXHAUSTIVE_MAX_PREFIX=12
EXHAUSTIVE_WORDS=8190
EXHAUSTIVE_BITS_CHECKED=90114
NONZERO_CARRIES=8178
PREFIX_RESIDUE_BIJECTION=PASS
CARRY_NU_DIVSCALE_IDENTITIES=PASS
PD_FREE_SELECTOR=0 STARTS=0,5,40,285,2000 LENGTHS=4,34,244,1714,12004 POSITIONS_CERTIFIED=2000 PD_POSITIONS=0
PD_FREE_SELECTOR=0 CHECKPOINT_N=2000 CHECKPOINT_ONES=1996 PVALUE=3^1996/2^2000 POW3_GT_POW2=1
PD_FREE_SELECTOR=1 STARTS=0,6,47,334,2343 LENGTHS=5,40,286,2008,14062 POSITIONS_CERTIFIED=2343 PD_POSITIONS=0
PD_FREE_SELECTOR=1 CHECKPOINT_N=2343 CHECKPOINT_ONES=2339 PVALUE=3^2339/2^2343 POW3_GT_POW2=1
PD_FREE_SELECTOR=5 STARTS=0,6,47,335,2350 LENGTHS=5,40,287,2014,14104 POSITIONS_CERTIFIED=2350 PD_POSITIONS=0
PD_FREE_SELECTOR=5 CHECKPOINT_N=2350 CHECKPOINT_ONES=2346 PVALUE=3^2346/2^2350 POW3_GT_POW2=1
PD_FREE_SELECTOR=10 STARTS=0,5,41,292,2050 LENGTHS=4,35,250,1757,12304 POSITIONS_CERTIFIED=2050 PD_POSITIONS=0
PD_FREE_SELECTOR=10 CHECKPOINT_N=2050 CHECKPOINT_ONES=2046 PVALUE=3^2046/2^2050 POW3_GT_POW2=1
PD_FREE_POSITIONS_TOTAL=8743
KERNEL_VACUOUS_WORDH1=1
RECURRENCE_REQUIRED_WORDH1=0
PD_FREE_FAMILY_FRONT=PASS
MUTATION=none
HARNESS_RESULT=PASS
EXIT_CODE=0
```

The author's recorded route samples selected templates and nine seeds. This
leg is structurally disjoint: it enumerates every Boolean prefix first,
computes its residue by modular inversion, and then uses a separate forward
shortcut-orbit iterator to check realization. Agreement on all \(8190\)
prefixes cannot share a selected-seed or template-generation omission.

Three failing inputs were run:

- `--mutation naive-divscale` exits 1 at
  `N=1 bits=(1,) exact_numerator=4 comparison_numerator=3 denominator=2`;
- `--mutation flip-carry-sign` exits 1 at
  `N=2 bits=(1,0) residue=3 nu_prefix=1`;
- `--mutation require-pd` exits 1 with
  `pd_positions=0 kernel_vacuous=1 recurrence_required=0`.

Their captured outputs are respectively
`tmp/execute/mutation_naive_divscale.out`,
`tmp/execute/mutation_flip_carry_sign.out`, and
`tmp/execute/mutation_require_pd.out` within this node directory.

The three `OFFERED_NAME_*=0` lines in the canonical output count occurrences
only in the two named Statement/Fidelity files (the harness source states this
scope). They are file-topology observations and are not a declaration-existence
test. The earlier Fidelity-only `unknownIdentifier` probe is withdrawn as a
verdict carrier: it fails identically when the names exist in an unimported
module.

The corrected declaration probe imports the frozen Minimal module:

```text
cd lean &&
lake build Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal &&
lake env lean ../.fractal/main.collatz.verify_l601_fidelity/tmp/audit/AuditCheckMinimal.lean
```

Fresh capture `tmp/execute/minimal_elaboration.out` prints:

```text
Build completed successfully (2078 jobs).
BUILD_EXIT_CODE=0
Collatz.L601.realized_of_hasFiniteBinarySupport : ∀ (w : Collatz.L601.Word),
  Collatz.L601.HasFiniteBinarySupport (Collatz.L601.nu w) → ∃ n, Collatz.L601.Realizes n w
Collatz.L601.tifStar_iff_canonical : Collatz.L601.TIFStar ↔
  ∀ (n : ℕ), 1 ≤ n → Collatz.L601.DivStar (Collatz.L601.wordOf n) →
    Collatz.L601.WordH1 (Collatz.L601.wordOf n) → False
@Collatz.L601.divergentOrbit_of_pdDepths : ∀ {n : ℕ},
  Collatz.L527.PdDepthsTendToInfinity n → Collatz.L529.DivergentOrbit n
PROBE_EXIT_CODE=0
COMBINED_EXIT_CODE=0
```

This leg fails if the frozen Minimal module does not build, an offered name
does not resolve under the correct import, or an elaborated type differs.

## Dependency check

The verdict-time command is:

```text
git show main.collatz:math/lemmas.md |
  rg -n '^\| L(315|379|527|529|577|601) \|'
```

The printed live rows record L601 proved at tier 0, L527 and L529 as open
statement shells with no tier, L315 at tier 2, and L379/L577 at tier 1.
The parent reference had advanced to
`5b452fa9fb5e61463189df82519fdd0ab2ec0603` when this refresh ran.
A scoped exact diff of these six rows against the freeze printed
`ROW_DELTA=(none)` (`tmp/execute/ledger_delta.out`), so the live move changes
none of the dependency facts used here.

For contract item (e), there is no external load-bearing theorem premise in
the proposition under audit. L527 is the identification target on the left
side, and L529 occurs as quoted definitional material inside that target and
the realized-word bridge; neither statement's truth is assumed. Both are
well-defined independently of any unproved assertion. L379 and L577 belong to
card exposition outside `Collatz.L601.statement` and are not consumed by this
statement-fidelity verdict. Thus item (e) passes under the charter's
definitional-target exception. This report does not upgrade any row.

## Independence

The four checks were rerun by:

```text
bash .fractal/main.collatz.verify_l601_fidelity/tmp/execute/prev/85.1/run_independence.sh
```

(the script and its output were archived under `tmp/execute/prev/85.1/` when
the repair pass began its own fresh capture set)

and printed:

```text
HEAD=e6870cdc2986eeecde8f1314de3e7c2674313b85
BRANCH=main.collatz.verify_l601_fidelity
--- git status --short --branch ---
## main.collatz.verify_l601_fidelity
?? .fractal/main.collatz.verify_l601_fidelity/
--- MERGE_HEAD ---
MERGE_HEAD absent
--- git log --merges main.collatz..HEAD --oneline ---
(empty)
MERGE_BASE=e6870cdc2986eeecde8f1314de3e7c2674313b85
PIN_RESOLVES=e6870cdc2986eeecde8f1314de3e7c2674313b85
--- subscriptions ---
[]
```

The sole untracked path at the boundary was this verifier's own seed directory;
the tracked project surface was clean. There was no merge state and no merge
commit on the verifier branch. The first-iteration merge base was
`e6870cdc2986eeecde8f1314de3e7c2674313b85`; the rerun returned the identical
hash. The authoritative pin resolved, and `git archive` extracted the named
card, statement, fidelity, and manifest files into this node's scratch; the
L527 dependency surfaces were extracted by separate path-exact archives.
`Minimal.lean` was read by path-exact `git show` at the same pin; before
elaboration, `git diff <pin> HEAD --stat -- lean/` printed an empty diff with
zero output bytes.

The next PREPARE reran the four isolation checks before any repair work. Its
command outputs were recorded as:

```text
HEAD=fc262c76622c104a4d6526c10de9b996bdc039a0
BRANCH=main.collatz.verify_l601_fidelity
GIT_STATUS=committed-clean
MERGE_HEAD=absent
MERGE_COMMITS_main.collatz..HEAD=(empty)
MERGE_BASE=e6870cdc2986eeecde8f1314de3e7c2674313b85
FIRST_ITERATION_MERGE_BASE=e6870cdc2986eeecde8f1314de3e7c2674313b85
MERGE_BASE_LITERAL_MATCH=1
AUTHORITATIVE_PIN_RESOLVES=e6870cdc2986eeecde8f1314de3e7c2674313b85
TEMPLATE_PIN_RESOLVES=363fde285d4b853069cfe1c820ea5d7b50278498
SUBSCRIPTIONS=[]
```

During the repair the parent reference advanced, but the fresh isolation
capture `tmp/execute/outward_integration_check.out` printed verifier
`HEAD=fc262c76622c104a4d6526c10de9b996bdc039a0`, parent
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`, and the same
`MERGE_BASE=e6870cdc2986eeecde8f1314de3e7c2674313b85`, with no merge state,
no merge commits, the pin resolving, and subscriptions still `[]`. Thus only
the parent reference moved; nothing upstream entered this blind worktree.

The subscription table was empty. One priority-9 parent message,
`C076897E`, was read under the step's radio-first commissioning-directive
exception: it identified the stale PREPARE literal as a seed defect, confirmed
the full authoritative freeze above, stated that no artifact bytes had been
read before confirmation, and directed this audit to proceed. It supplied no
expected verdict or mathematical content and explicitly confirmed that
isolation remained intact. No other `.fractal` node directory was read, no
subscription was added, and no `audit.md` was read.

## Overall verdict

The literal kernel formula is a correct semantic reformulation of the card's
corollary once `WordH1` is read as the implication-form predicate actually
written. But the audit question also requires every junk-value and rendering
choice to be disclosed. The pd-free vacuity convention is omitted and is
contradicted by the statement comment's “only junk convention” claim; the
continuum family above shows that the omitted stratum is large and satisfies
the formal DIV*–H1 antecedent. The corrected Minimal-import probe establishes
that all three offered certificates exist and have the required types, so the
prior nonexistence ground is withdrawn; the surface reduction and
non-rendered-item inventory are fidelity-confirmed. The surviving
vacuity-convention seam alone is sufficient to refute whole-surface fidelity
as stated.

**Overall whole-statement verdict: `fidelity-defect`.**  
**Overall verify-channel verdict: `refuted-as-stated`.**
