# L601 whole-statement fidelity re-audit (post-repair)

## Header block

- **Research outcome:** Disproved — the proposition that the repaired surface is
  now wholly disclosed is false at one exact disclosure seam.
- **Audit verdict:** `fidelity-defect`.
- **Vehicle:** `main.collatz.verify_l601_fidelity2`, a fresh-context non-author
  verify steward.
- **Branch:** `main.collatz` (the frozen commit below is on this branch; the
  verifier's own branch `main.collatz.verify_l601_fidelity2` is cut from it).
- **Frozen commit:** `7840f2ce30cbd07cdf88029c005e29590e612c18`.
- **Subject bytes:**
  `lean/Collatz/G1Tower/L601_TapeInfinitudeForm/{Statement,Fidelity,Minimal,Proof}.lean`,
  the L601 row in `math/lemmas.md`, and
  `math/g1_tower/L601_tape_infinitude_form/_index.md`, all extracted with
  `git archive` from the frozen commit.
- **Location convention:** every source location below refers to those frozen
  bytes. Reproducible audit code is under `report_checks/`; captured output is
  under `tmp/execute/`.
- **Scope of the finding:** the kernel equivalence itself survived this audit.
  The defect is in the repaired disclosure and source custody, not in
  `Collatz.L601.claim`.

The frozen-file check

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_pin_bytes.sh
```

resolved the requested commit exactly, extracted all six subject files, found
exactly one L601 ledger row, and printed `RESULT=PASS`. Its six SHA-256 values
are recorded in `tmp/execute/check_pin_bytes.out`.

## (a) Restatement

### Named check 1 — whole-statement restatement of the L601 row

Let \(T:\mathbb N\to\mathbb N\) be the shortcut Collatz map,

\[
T(x)=\begin{cases}
x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2.
\end{cases}
\]

A **word** is an unrestricted function \(w:\mathbb N\to\{0,1\}\). Put

\[
\omega_k=w_k,\qquad O_N=\sum_{k<N}\omega_k,
\]

and define the cylinder carry by

\[
C_0=0,\qquad
C_{N+1}=3^{\omega_N}C_N+\omega_N2^N.
\]

If a positive integer \(n\) realizes \(w\), meaning that \(\omega_k\) is
the parity of \(T^k(n)\) **before** the \(k\)-th step, then for every
\(N\in\mathbb N\)

\[
2^N T^N(n)=3^{O_N}n+C_N. \tag{1}
\]

The tape's 2-adic seed is

\[
\nu(w)=\sum_{k\ge0}-\omega_k2^k3^{-O_{k+1}}
       =\lim_{N\to\infty}-C_N3^{-O_N}\in\mathbb Z_2. \tag{2}
\]

The second equality means convergence of the prefix-compatible residues, not
a junk value assigned to a divergent series. Set

\[
S_N=\sum_{k<N}\omega_k2^k3^{-O_{k+1}},\qquad
P_N=\frac{3^{O_N}}{2^N}.
\]

Then \(C_N=3^{O_N}S_N\). The positional cylinder scale is

\[
D_N(w):=\frac{3^{O_N}+C_N}{2^N}=P_N(1+S_N),
\]

and

\[
\operatorname{DIV}^*(w) :\Longleftrightarrow D_N(w)\longrightarrow+\infty.
\]

For a realized positive tape, (1) gives the exact sandwich

\[
D_N(w)\le T^N(n)\le nD_N(w), \tag{3}
\]

so \(\operatorname{DIV}^*(w)\) is equivalent to
\(T^N(n)\to+\infty\).

For \(k\in\mathbb N\), let \(d_w(k)\in\mathbb N\cup\{\top\}\) be the
least \(r\ge0\) with \(w_{k+r}=0\), and \(\top\) when there is no such
\(r\). A position \(k\) is word-present-dominated when

\[
\operatorname{WordIsPd}(w,k)
\quad:\Longleftrightarrow\quad
\forall j\in\mathbb N,
3d_w(k+j)\le3d_w(k)+2j. \tag{4}
\]

The word form of H1 is the literal implication-form statement

\[
\operatorname{WordH1}(w)
\quad:\Longleftrightarrow\quad
\forall V\in\mathbb N\ \exists K\in\mathbb N\ \forall k\ge K,
\operatorname{WordIsPd}(w,k)\Rightarrow V<d_w(k). \tag{5}
\]

In particular, (5) is vacuously true if pd positions are eventually absent.
For \(z\in\mathbb Z_2\), `HasFiniteBinarySupport z` means that the
successive canonical binary approximants eventually stop changing. The
in-file vocabulary theorem identifies this exactly with

\[
\exists n\in\mathbb N,\ z=n\quad\text{in }\mathbb Z_2. \tag{6}
\]

Now

\[
\operatorname{TIF}^*:\Longleftrightarrow
\forall w:\mathbb N\to\{0,1\},
\operatorname{DIV}^*(w)\Rightarrow
\operatorname{WordH1}(w)\Rightarrow
\neg\operatorname{HasFiniteBinarySupport}(\nu(w)). \tag{7}
\]

L527 says, with all quantifiers shown,

\[
\forall n\in\mathbb N,
1\le n\Rightarrow
\bigl(T^k(n)\to+\infty\bigr)\Rightarrow
\neg\operatorname{PdDepthsTendToInfinity}(n). \tag{8}
\]

The L601 row is precisely the equivalence

\[
\boxed{\text{L527}\ \Longleftrightarrow\ \operatorname{TIF}^*.} \tag{9}
\]

Both directions are load-bearing.

- **L527 ⇒ TIF\*.** Given an arbitrary word satisfying DIV\* and WordH1,
  suppose its seed has finite binary support. By (6) it is some
  \(n\in\mathbb N\); the residue identity makes \(n\) realize the word.
  DIV\* rules out \(n=0\), (3) makes its orbit divergent, and the realized
  H1 transfer makes its L527 checkpoint depths tend to infinity along pd
  times. This contradicts L527.
- **TIF\* ⇒ L527.** Given \(n\ge1\) with a divergent orbit and L527-H1,
  take its canonical parity word. It satisfies DIV\* by (3), WordH1 by the
  exact realized transfer, and \(\nu(w)=n\), hence has finite support. TIF\*
  supplies the contradiction.

The formal carriers are `Statement.lean:53-57,80-120,131-141,167-203,
269-345`, `Proof.lean:225-240,253-357,430-518,549-589`, and
`Statement.lean:335-339`. The ledger row and claim-page statement at
`_index.md:21-60` render the same equivalence, not merely one implication.

## (b) Checklist verdicts

### Named check 2 — per-hypothesis rendering table

| Row surface | Lean carrier | Rendering verdict |
|---|---|---|
| \(w=(\omega_k)\), every Boolean stream | `Statement.lean:53-57`; unrestricted binder at `335-336`; `Fidelity.lean:24-28` | Exact; no realizability, periodicity, or eventuality restriction is hidden. |
| Shortcut \(T\), parity before the step | imported `Maps.lean:30-35` and `ParityVec.lean:20-28`; realization at `Statement.lean:328-332` | Exact and agrees with L260. |
| \(O_N=\sum_{k<N}\omega_k\) | `Statement.lean:55-57` | Exact. |
| \(C_0=0,\ C_{N+1}=3^{\omega_N}C_N+\omega_N2^N\) | `Statement.lean:131-133`; cylinder theorem `Proof.lean:253-281` | Exact sign, exponent, and index. |
| \(\nu(w)=\sum-\omega_k2^k3^{-O_{k+1}}=\lim -C_N3^{-O_N}\) | `Statement.lean:80-120,287-345`; realization iff `Proof.lean:225-240` | Exact 2-adic convergent series and exact prefix limit. |
| \(S_N,P_N,C_N=3^{O_N}S_N\) | `Statement.lean:136-176`; `Fidelity.lean:43-59` | Exact rational formulas. |
| DIV\* is \(P_N(1+S_N)\to+\infty\) | `Statement.lean:167-180`; sandwich/equivalence `Proof.lean:284-357` | Exact filter convergence; no limsup, subsequence, or unboundedness weakening. |
| \(d_w(k)\), pd, and H1 | `Statement.lean:182-195`; realized transfers `Proof.lean:430-518` | Exact `WithTop` boundary and eventual-always quantifier order. |
| finite nonzero binary digits iff a natural integer | `Statement.lean:198-203,269-284` | Exact; nonnegative integer, not arbitrary rational 2-adic. |
| TIF\* and L527 ⇔ TIF\* | `Statement.lean:335-339`; proof `Proof.lean:571-589`; packaging `Fidelity.lean:18-28` | Exact, with both implications. |

There is no theorem-hypothesis mismatch in this table. The exact surface
mismatch is instead a disclosure mismatch: `Statement.lean:31-41` and the
consumer card `_index.md:190-198` disclose vacuity but omit the material
continuum-sized DIV\*–H1 pd-free stratum asserted at
`Fidelity.lean:153-155`; the latter assertion points only to “the fidelity
report,” for which no source exists in the sanctioned frozen paths. This is
the defect adjudicated below. A secondary wording hazard appears in the
heading/frontmatter `_index.md:11-15,200-207`: “H1 implies DIV*” is true for
natural realizers, and the logical removal of DIV\* from TIF\* is valid by
localization, but it is false as a pointwise assertion about arbitrary words.
The body at `206-227` supplies the needed natural-realizer/localization scope,
so this audit does not count that heading alone as a second formal mismatch;
the counterexample under check 4 shows why the scope should be made explicit.

### Named check 3 — disclosure at the repaired pd-free/WordH1 seam

**Verdict: fail, at one compound seam.** The logical convention itself is now
stated truthfully:

- `Statement.lean:31-41` says that (5) is deliberately vacuous whenever pd
  positions are eventually absent and that TIF\* ranges over every word.
- `Fidelity.lean:150-157` kernel-checks the implication
  “eventually no pd positions ⇒ WordH1.”
- `_index.md:190-198` repeats the implication-form quantifiers, the vacuous
  reading, and the localization reason the convention cannot alter TIF\*'s
  truth.

But the disclosure is not whole. `Fidelity.lean:153-155` additionally says
that a `w_b` family from “the fidelity report” gives a continuum-sized
pd-free stratum **inside the DIV\*–H1 hypothesis class**. Neither
`Statement.lean:31-41` nor `_index.md:190-198` tells the consumer that this
material stratum exists, and neither gives its construction. The card and the
statement therefore agree about the bare truth table but do not agree with the
full materiality claim made on the Lean fidelity surface. Worse, the named
source is not a frozen source: the source-location harness found zero matches
for the `w_b` family and zero matches for the continuum ruling in the
sanctioned source paths.

The repair shape is narrow: replace the ephemeral “fidelity report” reference
with a durable, self-contained construction (the family proved under check 4
is sufficient), pin at least its pd-free and DIV\* properties in Lean, and add
the same continuum/materiality sentence and durable source to both the
statement-facing convention and the claim-page convention note. No change to
`TIFStar`, `WordH1`, or `claim` is indicated.

### Named check 4 — vacuity hunt and boundary-pin scope

The repair delta is semantically inert. From the pre-repair commit
`009a3af42b189bd38eb6cf0a99a102c5c69b9313` to the frozen commit, the subject
changes are comments in `Statement.lean`, one propositionally correct
`example` in `Fidelity.lean`, the card note, and the generated ledger row.
`Minimal.lean` and `Proof.lean` did not change. Thus the boundary pin did not
weaken or widen any definition or theorem.

The vacuous stratum is nevertheless large and meets DIV\*. For every
\(b=(b_m)_{m\ge0}\in\{0,1\}^{\mathbb N}\), set

\[
L_m=16\cdot4^m+b_m,
\qquad
w_b=1^{L_0}0\,1^{L_1}0\,1^{L_2}0\cdots. \tag{10}
\]

For any position \(k\) in block \(m\), let \(j\) reach the start of the next
ones-run. Then \(d_{w_b}(k)\le L_m\), \(j\le L_m+1\), and
\(d_{w_b}(k+j)=L_{m+1}\). Hence

\[
3d_{w_b}(k+j)\ge192\cdot4^m
>80\cdot4^m+7
\ge3d_{w_b}(k)+2j.
\]

So every \(k\) fails (4), and WordH1 holds vacuously with \(K=0\). Zeros are
at least 17 positions apart. Writing \(N=17q+r\), \(0\le r<17\), gives
\(O_N\ge16q+r\), and therefore

\[
P_N\ge
\left(\frac{3^{16}}{2^{17}}\right)^q
\left(\frac32\right)^r\longrightarrow\infty,
\qquad 3^{16}=43{,}046{,}721>131{,}072=2^{17}.
\]

Since \(D_N=P_N(1+S_N)\ge P_N\), every \(w_b\) satisfies DIV\*. Its ones-run
lengths recover every \(b_m\), so \(b\mapsto w_b\) is injective. Thus this is
indeed a continuum-sized pd-free stratum in the DIV\*–H1 class.

The independent exact harness

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_pdfree_family.py
```

printed 80 local inequalities, the exact factor
`43046721/131072`, the run-length injection, and `RESULT=PASS`. With
`--growth-base 1` it printed
`RESULT=FAIL ... 3Lnext=48, 5L+2=82`, so the check detects a construction that
does not have the required separation.

A second family rules out a tempting scope error. Let

\[
u=\prod_{m\ge0}1^{6^m}0^{6\cdot6^m}. \tag{11}
\]

The next ones-run gives the strict pd-violation
\(18\cdot6^m>17\cdot6^m\) at every position, so WordH1 is vacuous. If
\(E_m\) is `divScale` at the end of block \(m\), one bit `1` sends
\(D\mapsto(3D+1)/2\), while one bit `0` sends \(D\mapsto D/2\). Therefore

\[
E_m\le\left(\frac3{128}\right)^{6^m}(E_{m-1}+1)
\le2\left(\frac3{128}\right)^{6^m}\longrightarrow0.
\]

Thus \(u\) satisfies WordH1 but not DIV\*. The command

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_h1_not_divstar.py
```

printed the exact certificate `18>17`, contraction base `3/128`, six endpoint
sizes, and `RESULT=PASS`; `--zero-multiplier 7` failed with `18 <= 19`.
This does **not** refute `Minimal.lean:217-236`: its elimination of DIV\* from
TIF\* is a logical localization through finite-support natural realizers, not
the false pointwise implication WordH1 ⇒ DIV\* on all words.

Boundary probes also remain coherent. The all-even word has seed zero but
fails DIV\* (`Fidelity.lean:87-102`). The all-ones word has depth \(\top\),
satisfies both DIV\* and WordH1, and has seed \(-1\) with infinite binary
support (`Fidelity.lean:104-173`). The canonical word of seed 6 starts even
and reconstructs 6 (`Fidelity.lean:175-185`). No vacuity-based counterexample
to the equivalence was found; the finite-support localization at
`Minimal.lean:187-213` explains why off-realizer conventions cannot change
TIF\*'s truth.

### Named check 5 — convention audit against L260

**Verdict: pass.** The live tier-authority row L260 fixes the shortcut map and
parity-before convention. Those are exactly the imports used by L601. The
independent exact reproduction

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_cylinder_numerics.py
```

used integers and `Fraction` arithmetic for all seeds \(1\le n\le128\) and
all depths \(0\le N\le96\). It checked 61,952 assertions covering the
cylinder identity, \(C_N=3^{O_N}S_N\),
`divScale = P_N(1+S_N)`, both sandwich bounds, and
\(-C_N3^{-O_N}\equiv n\pmod{2^N}\). It printed `RESULT=PASS`. The deliberately
wrong parity-after run

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_cylinder_numerics.py --inject-parity-after
```

failed at `seed=1 N=1: 4 != 1`; the independent seed-2 control has
`lhs=2`, `wrong_rhs=7`. Thus the harness distinguishes the exact L260
convention from the adjacent wrong convention.

### Named check 6 — verbatim location of repaired ruling summaries

**Verdict: fail.** The bounded source-location command

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_quote_location.sh
```

located:

- the superseded false sentence “The only junk convention is intentional” at
  pre-repair `Statement.lean:31` in commit `009a3af...`;
- the repaired L527 “depths TEND to infinity” source and
  `PdDepthsTendToInfinity` definition at the frozen L527 statement
  (`Statement.lean:16,183-191` there); and
- the older claim-page phrase “in full, forever” verbatim at line 201 of the
  claim page in ancestor `a43c9c6af41728c96bac08a6f448e12359b1fabd`.

It did **not** locate any source for the current sentence at
`Fidelity.lean:153-155` about “the fidelity report's `w_b` family” and its
continuum-sized pd-free DIV\*–H1 stratum. The printed counts were
`WB_FAMILY_SOURCE_MATCH_COUNT=0` and
`CONTINUUM_SOURCE_MATCH_COUNT=0`. Its strict mode

```sh
.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_quote_location.sh --require-located
```

printed `CURRENT_DISCLOSURE_LOCATION_STATUS=UNLOCATED` and
`RESULT=FAIL one or more ruling summaries have no verbatim source in the
sanctioned pinned paths`. Under this docket, unlocatable is a finding.

### Canonical verifier checklist

| Failure mode | Result |
|---|---|
| Almost-all silently promoted to all | Not present: `TIFStar` and all transfer lemmas have explicit universal binders. |
| Termination or boundedness hidden in induction | Not present: the proof inductions are structural finite-prefix inductions; no infinite conclusion is extrapolated from them. |
| Probabilistic/averaging conclusion without exceptional control | Not used. |
| Circular use of an equivalent Collatz statement | Not present: each direction of `claim` assumes only the corresponding side of the iff. The open truth of L527 is never assumed. |
| Exceptional word class silently dropped | Not present in the theorem. The disclosure defect is precisely that a material pd-free class is not exposed uniformly across consumer surfaces. |
| 2-adic limit or integrality misuse | Not present: summability, prefix convergence, finite support ⇔ natural integer, and realization are separate kernel lemmas. |
| Finite verification promoted to theorem | Not present: the proof is kernel code; every empirical output here and on the card is explicitly bounded. |
| Convergence weakened to unboundedness/subsequence behavior | Not present: both DIV\* and divergent orbit use `Tendsto ... atTop atTop`; WordH1 uses eventual-always quantifiers. |

### Named evidence-pattern checklist

| Pattern | Result |
|---|---|
| Model-class transport | Exact only on realized tapes; arbitrary-word conclusions use localization, not transport by analogy. |
| Uniformity inferred from finite samples | No. Quantified claims are proved; finite runs state their ranges. |
| Consequence sentences stronger than proved carriers | One disclosure/source finding at `Fidelity.lean:153-155`; the H1/DIV\* heading is scoped correctly only in its body and should say so in the heading. |
| Sequence inventory incomplete | No: every Boolean stream, finite-support seeds, all-even, all-ones, pd-free DIV\* words, and pd-free non-DIV\* words were checked. |
| Reproducibility note inaccurate | The three pinned evidence legs reran successfully. The asserted external “fidelity report” source did not reproduce because it is absent. |
| Verdict abbreviation or drift | This report uses `fidelity-defect` in full. Older card verdict language is quoted only where located. |
| Certified bracket/rounding issue | Not applicable; all new arithmetic is exact integer/rational arithmetic. |
| Harness unable to fail | Every load-bearing harness has an exhibited failing mutation; the strict quotation mode fails on the actual defect. |

## (c) Weakest steps re-derived

### 1. Cylinder sign, scale, and divergence transfer

From \(2T(x)=3^{x\bmod2}x+(x\bmod2)\), multiplying the \(N\)-th step by
\(2^N\) gives exactly the carry injection \(+\omega_N2^N\); induction yields
(1). Dividing (1) by \(2^N\), using \(n\ge1\) and \(C_N\ge0\), gives

\[
\frac{3^{O_N}+C_N}{2^N}
\le T^N(n)
\le n\frac{3^{O_N}+C_N}{2^N}.
\]

Multiplication by the fixed positive constants \(1\) and \(n\) preserves
filter divergence, proving the iff in `Proof.lean:335-357`. The exact numeric
reproduction and its parity-after mutation independently checked the sign and
index site.

### 2. Finite 2-adic support localizes to a natural realizer

`Statement.lean:269-284` first proves that eventual equality of successive
binary approximants is equivalent to equality with a natural integer in
\(\mathbb Z_2\). `Proof.lean:225-240` separately proves
\(\nu(w)=n\iff n\) realizes \(w\), using the prefix congruences. Therefore any
putative TIF\* counterexample is automatically on the natural-realizer slice.
If that natural were zero, realization forces the all-even word, whose scale
is \(2^{-N}\), contradicting DIV\*. This is the only positivity step and is
carried explicitly at `Proof.lean:549-567`.

### 3. H1 transfer and the pd-free boundary

On a realized tape, the least next zero is exactly
\(v_2(T^k(n)+1)\) (`Proof.lean:430-450`). Substitution into (4) identifies
word-pd with L527-pd (`478-496`), and the quantifiers in (5) then transfer in
both directions without reordering (`498-518`). Off the realizer slice, the
implication convention can be vacuous; the localization in step 2 proves that
this cannot manufacture a finite-support TIF\* counterexample. That proves
truth-inertness. It does **not** make the pd-free class immaterial as a
whole-statement disclosure matter: family (10) lies inside the stated
DIV\*–H1 domain in continuum many ways.

## (d) Strongest attack

The strongest semantic attack was not a finite search. It was the pair of
explicit infinite families (10) and (11): the first proves that the repaired
vacuity seam is materially inhabited inside the exact hypothesis class, while
the second separates the natural-realizer theorem from the false arbitrary-word
reading of “H1 implies DIV*.” Both arguments are quantified above; the scripts
only reproduce their exact inequalities and detect mutations.

The complete runnable attack inventory is:

| Command | Printed decisive output | Input that makes it fail |
|---|---|---|
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_pin_bytes.sh` | six frozen SHA-256 values, one L601 row, `RESULT=PASS` | `PIN_OVERRIDE` naming a commit without the subject paths |
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_cylinder_numerics.py` | 61,952 exact assertions, `RESULT=PASS` | `--inject-parity-after`: `seed=1 N=1: 4 != 1` |
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_pdfree_family.py` | 80 inequalities, `43046721 > 131072`, injection, `RESULT=PASS` | `--growth-base 1`: first separation inequality fails |
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_h1_not_divstar.py` | `18>17`, base `3/128`, six endpoints, `RESULT=PASS` | `--zero-multiplier 7`: `18 <= 19` |
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_repair_delta.sh` | exact repair hunks and disclosure matrix, `RESULT=PASS` | a pin whose delta does not contain the repaired surfaces |
| `.fractal/main.collatz.verify_l601_fidelity2/report_checks/check_quote_location.sh` | current source counts both zero, classification complete | `--require-located`: fails on the actual unlocated ruling-summary |
| `PYTHON_BIN="$(pwd)/.fractal/main.collatz.verify_l601_fidelity2/tmp/venv/bin/python" .fractal/main.collatz.verify_l601_fidelity2/report_checks/check_pinned_evidence.sh` | primary evidence, two adopted verifier legs, final `RESULT=PASS` | wrong parity/carry controls embedded in the adopted reproduction are rejected |

The pinned author evidence was inspected before execution and rerun with
Python 3.13.12. Its primary leg printed nine seeds by 120 exact prefixes with
zero mismatches, three H1 sanity checks with `failures: 0`, and
`TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS`. The adopted reproduction printed
nine boundary seeds, all-even and eventually-zero controls, rejection of a
shifted carry, and the linear-corner exact lower bound 55 at \(N=512\). The
adopted H1-weakening leg rejected a `2→5` mutation and printed 44 anchors,
maximum sampled depth 265, and 7 recurrent depth-2 anchors. The wrapper output
is `tmp/execute/check_pinned_evidence.out`.

The Lean worktree matched the frozen pin over `lean/`, but `lean/.lake` was
absent. In accordance with the bounded plan, no cold mathlib build was started;
this report makes no new kernel-greenness claim from that skip. The theorem
audit instead reads the complete frozen Lean proof and independently
reproduces its weakest arithmetic leg.

## (e) Dependency check against the live ledger

Immediately before filing the verdict, the sanctioned read-only command

```sh
git show main.collatz:math/lemmas.md
```

was taken at parent tip `02cb3887e59ab745142e3375a5f82503eeae3b6e` and
preserved in `tmp/execute/live_dependency_check_final.out`; the separately
selected L261 row is in `tmp/execute/live_L261_row.out`.

| Row | Live standing | Use in this audit |
|---|---|---|
| L260 | `proved`, tier 2 | Shortcut-map and parity-before convention only. |
| L261 | `proved`, tier 2 | Same shortcut-map/parity convention; none of its floor or ladder results is consumed. |
| L315 | `proved`, tier 2 | The landing decomposition mentioned by `Minimal.lean`; not needed to prove L601. |
| L379 | `proved`, tier 1 | Claim-page positionality prose consumes only its hop identity; not load-bearing for the kernel L601 iff. |
| L577 | `proved`, tier 1 | Claim-page anchor setting; not load-bearing for the kernel L601 iff. |
| L527 | open | Identification target and definitions only. Its truth is one side of an iff, never assumed. |
| L529 | open | `DivergentOrbit` definition only. Its truth is never assumed. |
| L601 | `proved`, tier 0 | Correct current authority. This audit does not promote it. |

No tier-0 or open mathematical assertion is smuggled in as a premise of the
equivalence. No external literature theorem is needed for this fidelity
verdict. The claim page's classical-contact prose is not used to support any
step here.

### Write-surface gate status

Fresh final runs gave two green gates and one pre-existing two-command wiki
blocker:

- `tools reflint` printed `No reference issues found`.
- `tools ledger --check` printed `lemmas.md is up to date`.
- `wiki update --path=math --check` printed that one committed index would
  change: it would add a `main.out` link to
  `spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/evidence/_index.md`.
- `wiki lint --path=math` reported that same `Requires update` condition as its
  one issue, together with 458 nonblocking notes.

`git status --short -- math wiki helm lean` and
`git diff --name-only -- math wiki helm lean` both printed nothing, so this
verifier did not introduce the wiki condition and cannot repair it without
crossing the mission's write fence. Exact outputs are
`tmp/execute/gate_{wiki_update_check,wiki_lint,reflint,ledger_check}.out`.
The commissioner was notified at priority 9. Consequently the mathematical
audit product is filed, but the node's separate “all 04-COMMIT gates green”
completion condition is not yet met.

All seven audit legs were also rerun after the report was written. Their normal
statuses were zero; the three designed arithmetic mutations and strict
quotation requirement each returned one with their expected printed failures.
The consolidated output is `tmp/execute/final_harness_summary.out`.

## Independence

1. **Clean start and branch custody.** PREPARE recorded a committed-clean
   branch before this node's seed artifacts appeared. EXECUTE found no
   `MERGE_HEAD` and no merge commit above the parent. The merge-base with
   `main.collatz` remained the frozen commit. The older pin in the generic
   PREPARE surface was radioed to the commissioning parent as a seed defect
   (outbound message `4E58118B`, priority 9); no reply was received or
   required — the inbox seal admits only KILL/STOP and none arrived — and the
   mission pin governs this docket per the seed's own custody clause: it is
   the Mission's named freeze, it contains the merged repairs under audit,
   and it equals the branch's merge-base.
2. **Pinned reads only.** Every audit subject and ancillary Lean definition was
   read from `git archive`/`git show` at the frozen commit. No working-tree
   subject file was read as evidence.
3. **Blindness.** No prior verify-steward report, grading record, author
   scratch, author plan, or sibling `.fractal` directory was read. The attack
   list was derived from the statement surface itself before any historical
   ruling source was located.
4. **Sealed communications.** The inbox printed zero unread and zero total
   messages at every step of the run. PREPARE found two auto-wired
   subscriptions (`main.collatz` public and outbox, created at node init) and
   removed both before any feed read — zero messages were consumed, so the
   blind held — and the subscription table printed empty for the rest of the
   run. No inbound merge or directive entered the run. Outbound sends only:
   the seed-defect notice `4E58118B` and the gate-status notice `5A65306F`,
   both to the commissioning parent. The seed named no pinned correspondence
   paths, and none were read.

The authors of the repaired surfaces are the kernel lane and the g1 front.
This verifier is independent of both.

## Verdict

**`fidelity-defect`.** The repaired logical definitions and the L527 ⇔ TIF\*
kernel equivalence are semantically unbroken, and the boundary pin introduces
no weakening or scope change. Nevertheless, the repaired whole-statement
surface is not yet faithful: `Fidelity.lean:153-155` makes a material
continuum-stratum ruling by reference to an unavailable “fidelity report,”
while `Statement.lean:31-41` and the consumer-facing card note
`_index.md:190-198` omit that materiality and its witness. The strict verbatim
source check fails exactly there.

Repair by landing a durable self-contained source and Lean pins for a family
such as (10), then repeat the continuum/materiality disclosure consistently in
`Statement.lean`, `Fidelity.lean`, and the card note. It would also be prudent
to qualify the card's “H1 implies DIV*” heading as “on natural realizers” and
state separately that deleting DIV\* from TIF\* is by finite-support
localization; family (11) shows why those claims must not be conflated.

Because the docket's unblock condition is `fidelity-confirmed`, this verdict
does **not** unblock the downstream tier-2 gate. Acting on that consequence
belongs to the commissioner and port lane, not this verifier.
