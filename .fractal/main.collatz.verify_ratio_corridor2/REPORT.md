# Ratio-corridor TIF kill candidate: independent audit

## Header

- **Verify vehicle:** `main.collatz.verify_ratio_corridor2`, branch
  `main.collatz.verify_ratio_corridor2`; non-author fresh-context steward,
  charged to refute.
- **Author and freeze:** scout branch `main.collatz.scout`, committed ledger
  pin `02a6bcdb`; corpus-context pin
  `e6870cdc2986eeecde8f1314de3e7c2674313b85`.
- **Frozen proof inputs, rooted at the scout node directory:**
  `tmp/experiment/04_fibonacci_mahler_ray/depth/CANDIDATE_PROOF.md` and
  `tmp/experiment/04_fibonacci_mahler_ray/depth/output.json`.
- **Author code read, only after the independent attack was fixed:**
  `tmp/experiment/04_fibonacci_mahler_ray/depth/gap_criterion_audit.py`.
  Copied-byte SHA-256:
  `100f15b2f813e9cf184b6684c29312f3b4a0ca85ee0d6d7e20ba63c08f59c236`.
  No author audit prose or adjacent candidate was read.
- **Committed statement of record:**
  `02a6bcdb:.fractal/main.collatz.scout/memory/leads.md`, row
  `ratio_corridor_tif_kill` at line 3248, with its section header at line
  3244 and custody note at lines 3284--3295.
- **Corpus inputs read:** `e6870cdc:math/lemmas.md`,
  `e6870cdc:math/g1_tower/L601_tape_infinitude_form/_index.md`, and
  `e6870cdc:math/spine_potential/L527_g1_tower_kill/_index.md`; the live
  dependency reading is `main.collatz:math/lemmas.md` at parent tip
  `6b38cf3451f33071e9edb484f8c7f2d749120905`.
- **Frozen-byte digests:**
  `CANDIDATE_PROOF.md` =
  `ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664`;
  `output.json` =
  `c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79`.
- **Standing audited:** a **tier-0 candidate proof**, not a claim of record
  and not promoted by this verifier.

## (a) Restatement

Let \(\lambda=\log_2 3\). The frozen Theorem A quantifies over every
nondecreasing sequence of nonnegative integers
\(e_0\le e_1\le\cdots\) and every sequence of positive integers \(c_i\).
Put

\[
 \ell_i=e_i+v_2(c_i),\qquad
 S=\sum_{i\ge0}c_i(2/3)^{e_i}\quad\text{in }\mathbb Q_2.
\]

It assumes all four of the following: \(\ell_i\) is strictly increasing;
the displayed series converges in \(\mathbb Q_2\); the positive real series
with the same rational terms converges in \(\mathbb R\); and

\[
 \limsup_{n\to\infty}\bigl(\ell_n-\lambda e_{n-1}\bigr)=+\infty.
\]

The conclusion is that the \(2\)-adic sum \(S\) is not rational. The real
and \(2\)-adic limits are not identified; the real series supplies only a
uniform bound on its finite positive partial sums.

For positive integer run lengths \(d_i,g_i\), define

\[
 w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots,
 \quad D_i=\sum_{h\le i}d_h,
 \quad G_i=\sum_{h\le i}g_h,
\]

with \(D_{-1}=G_{-1}=0\). The frozen finite whole-run identity implies, in
\(\mathbb Z_2\),

\[
 \nu(w)=-1-\sum_{i\ge0}
 2^{G_{i-1}}(2^{g_i}-1)(2/3)^{D_i}. \tag{R}
\]

For the single-zero schedule \(g_i=1\), writing \(E_i=D_i\), this is exactly

\[
 \nu\!\left(\prod_{i\ge0}1^{d_i}0\right)
 =-1-\sum_{i\ge0}2^i(2/3)^{E_i}. \tag{R1}
\]

The frozen Corollary B quantifies over every such block word for which there
is a fixed finite \(G\) with \(1\le g_i\le G\) for all \(i\), and for which
the ratio limit exists and satisfies the **open** corridor condition

\[
 \frac{d_{i+1}}{d_i}\longrightarrow\rho,
 \qquad \log_2 3<\rho<\frac53.
\]

It concludes that the abstract word satisfies `DIV*` and `WordH1`, that its
seed \(\nu(w)\) is irrational in \(\mathbb Q_2\), and hence that the seed has
infinitely many nonzero binary digits. Thus this word class satisfies the
TIF* conclusion; it does **not** prove L527. The two endpoints, unbounded
zero gaps, the structureless III-d remainder, II-b, and other word classes
are expressly outside the frozen conclusion.

For \(F_0=0,F_1=1\), every \(m\ge1\) and \(c\ge4\) gives the included
single-zero family

\[
 d_i=mF_{i+c},\qquad
 E_i=m(F_{i+c+2}-F_{c+1}),
\]

including the designated Fibonacci ray \((m,c)=(1,4)\). The frozen artifact
claims no literature novelty and leaves that question unresolved.

**Statement-fidelity verdict.** The committed row is a compressed but faithful
statement of these hypotheses and consequences: it carries positive integer
coefficients, nondecreasing exponents, strict \(\ell_i\), both completions'
convergence, the limsup fence, the open ratio endpoints, bounded gaps, the
DIV*/WordH1 conclusion, irrationality, the Fibonacci quantifiers, and the
tier-0 rung. “Bounded-gap block word” in the row expands to
\(1\le g_i\le G\) in the frozen proof. The row suppresses the frozen theorem's
normalization \(e_0\ge0\): subtracting the fixed integer \(e_0\) from every
exponent reduces the row's integer-exponent reading to that normalization,
scales the series by a nonzero rational, and changes the gap by only a constant.
Thus the omission is not a mathematical strengthening. I found no material
lost quantifier. The commissioning premise that the row itself recorded SHA
values was false: it records custody paths and the freeze order, but no SHA or
34,903 count. That is a provenance defect in the commission description, not a
mathematical mismatch between row and proof; the byte ground used here is
recorded under Independence.

## (b) Checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all” — pass.** The universal conclusions are
   proved from universal hypotheses. No density or genericity result is used.
2. **Induction presupposing termination — not applicable.** No orbit-termination
   induction occurs. Fibonacci recurrences and finite summation are ordinary
   identities, not an induction on eventual Collatz behavior.
3. **Probabilistic or averaging heuristic as proof — pass.** The proof is exact
   algebra, valuation, positivity, and deterministic asymptotics. The bounded
   searches below are not offered as the quantified proof.
4. **Circular use of a Collatz-equivalent assertion — pass.** Theorem A is a
   stand-alone two-completion lemma. The word corollary uses the shortcut-map
   recurrence and positional definitions; L527/TIF* is the target vocabulary,
   not a premise.
5. **Exceptional sets dropped from density arguments — not applicable.** No
   exceptional-set or density argument appears.
6. **2-adic conjugacy misuse — pass.** The conclusion concerns the abstract
   word's \(2\)-adic seed. It does not infer that the seed is a positive
   integer or that an abstract word is an integer orbit. Irrationality is
   stronger than the needed nontermination of the binary expansion.
7. **Finite verification overreach — pass.** The frozen JSON says its scope is
   a finite exact audit and points to the prose proof for the quantified claim.
   The independent 192-bit/222-schedule hunt below is equally fenced.
8. **Relaxed or averaged convergence substituted for the orbit — pass.** The
   actual compressed terms of the actual word are used. Real convergence is a
   separate hypothesis used only to bound the same finite numerator; no real
   limit is equated to the \(2\)-adic limit.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or model-class extension is classified.
2. **Infinite-family uniformity from finitely many instances — pass.** The
   bound \(G\) is fixed in each quantified word, constants may depend on the
   word and \(G\), and the proof derives eventual estimates from the ratio
   limit. The finite checkers make no uniformity claim.
3. **Consequence sentences are claim surfaces — pass.** I separately checked
   Theorem A, the compressed seed identity, real convergence, DIV*, WordH1,
   irrationality/infinite digits, the Fibonacci inclusion, the positive-realizer
   cross-check, and the sign-covariant twin sentence. None requires the claimed
   L527 closure, and the artifact expressly denies that closure.
4. **Sequence quantifiers carry inventory bounds — pass.** Theorem A states
   nondecreasing \(e_i\), strict \(\ell_i\), both convergence hypotheses, and
   the limsup. Corollary B states positive block lengths, a fixed gap bound,
   existence of the ratio limit, and open endpoints. In the corridor the
   suffix-score maxima defining WordH1 are attained because anchor scores
   eventually decrease.
5. **Reproducibility notes are claims — pass.** The frozen checker rerun printed
   34,903 and regenerated a byte-identical `output.json`. The independent
   harness was rerun through its scratch-venv interpreter and its full printed
   output is reproduced in (d).
6. **Verdict words spelled in full — pass.** This report uses only the full
   verdict word `refutation-failed`.
7. **Certified-bracket functions fail loudly — not applicable.** Neither
   checker returns capped numerical brackets or phase-sensitive enclosures.
8. **Harness leg with no failing input — pass.** Each of the six independent
   legs names its falsifying input in its docstring; `main()` refuses a leg
   without that contract, and each claimed equality or boundary is connected
   to an assertion.

**Pointed discipline: orbit-ensemble deduplication.** Not applicable: neither
the proof nor either harness performs statistical testing on orbit ensembles.

**Pointed discipline: evidence tests its own clauses.** Checked in (d), not
restated as a checklist mode: the author leg directly asserts its advertised
finite identities/controls, while the independent leg exercises all five
load-bearing derivations, both named controls, both endpoint fences, prefix
stability, and a counterexample hunt. The quantified theorem stands on the
derivation, not on finite coverage.

## (c) Weakest steps re-derived

### 1. Whole-run summation

The pinned map convention gives

\[
 2x_{k+1}=3^{\omega_k}x_k+\omega_k.
\]

Iteration gives the cylinder recurrence and, after division by the odd unit
\(3^{O_N}\), the raw seed series

\[
 \nu(w)=-\sum_{k\ge0}\omega_k2^k3^{-O_{k+1}}.
\]

Block \(i\) starts at \(r_i=D_{i-1}+G_{i-1}\). Its unsigned contribution is

\[
 \sum_{j=0}^{d_i-1}
 \frac{2^{r_i+j}}{3^{D_{i-1}+j+1}}
 =2^{G_{i-1}}
 \left((2/3)^{D_{i-1}}-(2/3)^{D_i}\right). \tag{1}
\]

Set \(a_i=2^{G_{i-1}}\) and \(x_i=(2/3)^{D_i}\). Finite summation by parts,
with \(a_0=x_{-1}=1\), gives exactly

\[
 \sum_{i=0}^Na_i(x_{i-1}-x_i)
 =1+\sum_{i=0}^{N-1}a_i(2^{g_i}-1)x_i-a_Nx_N. \tag{2}
\]

The final term has \(2\)-adic valuation \(G_{N-1}+D_N\to\infty\), proving
(R). If the positive compressed real series converges, the boundary also tends
to zero in \(\mathbb R\), since it is at most its \(N\)-th positive term.
For \(g_i=1\), (R) becomes (R1).

### 2. Unique first-tail valuation

For \(t_i=c_i(2/3)^{e_i}\), \(v_2(t_i)=\ell_i\). After factoring
\(2^{\ell_n}\) from the tail beginning at \(n\), the first term is an odd
\(2\)-adic unit and every later term is even because the integral valuations
are strictly increasing. Their sum is therefore odd. Hence

\[
 v_2\!\left(\sum_{i\ge n}t_i\right)=\ell_n,
\]

and the tail is nonzero. In (R), \(2^{g_i}-1\) is odd, so
\(\ell_i=D_i+G_{i-1}\), with successive difference
\(d_{i+1}+g_i>0\). The independent leg checked this simultaneously by a
direct 2048-bit expansion, symbolic valuation bookkeeping, and exact
`Fraction` tails.

### 3. Archimedean bound on the identical numerator

Assume the \(2\)-adic sum is \(a/b\), where \(a,b\in\mathbb Z\), \(b>0\),
without assuming \(b\) odd. For \(n\ge1\), nondecreasing exponents make

\[
 P_n=\sum_{i<n}c_i2^{e_i}3^{e_{n-1}-e_i}\in\mathbb Z,
 \qquad N_n=a3^{e_{n-1}}-bP_n\in\mathbb Z.
\]

The exact \(2\)-adic tail gives
\(v_2(N_n)=\ell_n+v_2(b)\) and \(N_n\ne0\). At the real place, only the
finite partial sum is bounded, by positivity and real convergence:

\[
 0<|N_n|\le (|a|+bC_{c,e})3^{e_{n-1}}. \tag{3}
\]

Since \(2^{v_2(N_n)}\le |N_n|\) for the same nonzero integer \(N_n\),

\[
 \ell_n-\lambda e_{n-1}
 \le \log_2(|a|+bC_{c,e})-v_2(b)
\]

for every \(n\), contradicting the stated limsup. This step neither divides
by zero nor compares the two infinite limits.

### 4. Corridor membership: irrationality, DIV*, and WordH1

Bounded gaps and \(d_{i+1}/d_i\to\rho>1\) imply \(d_i\to\infty\). The ratio
of successive positive terms in (R) is at most

\[
 2^G(2^G-1)(2/3)^{d_{i+1}}\longrightarrow0,
\]

so the real hypothesis holds. Stolz--Cesàro gives
\(D_{n-1}/d_n\to1/(\rho-1)\), while \(G_{n-1}/d_n\to0\). Therefore

\[
 \frac{D_n+G_{n-1}-\lambda D_{n-1}}{d_n}
 \longrightarrow \frac{\rho-\lambda}{\rho-1}>0,
\]

which supplies Theorem A's limsup and irrationality.

For DIV*, \(P_N=3^{O_N}/2^N\) is multiplied across block \(i\) by
\(3^{d_i}/2^{d_i+g_i}\to\infty\). Eventually every block multiplier is
greater than one, the block-start values tend to infinity, and the at most
\(G\) gap halvings do not change that conclusion. Thus
\(P_N\to\infty\), hence `divScale` \(=P_N(1+S_N)\to\infty\).

For WordH1, at time \(t\) let \(q_t\) be the remaining 1-run length and
write the global score \(B(t)=3q_t-2t\). Present domination is exactly the
condition that \(B(t)\) is a suffix maximum. At block anchor
\(r_i=D_{i-1}+G_{i-1}\), put \(A_i=3d_i-2r_i\). Then

\[
 \Delta_i=A_i-A_{i+1}=5d_i+2g_i-3d_{i+1}>0
\]

eventually because \(\rho<5/3\). Later anchors therefore descend. The next
anchor beats a zero at offset \(z\) after block \(i\) by
\(3d_{i+1}-2(g_i-z)>0\). A 1 at offset \(j\) has score \(A_i-5j\), so it is
present-dominated exactly when \(5j\le\Delta_i\). The least depth among
those positions is

\[
 d_i-\lfloor\Delta_i/5\rfloor,
 \qquad
 \frac{d_i-\lfloor\Delta_i/5\rfloor}{d_i}\longrightarrow\frac{3\rho}{5}>0.
\]

Thus every sufficiently late present-dominated position has depth tending to
infinity, which is WordH1.

### 5. Prefix stability

For fixed first \(N\) parity bits, the cylinder recurrence fixes
\(-C_N3^{-O_N}\pmod {2^N}\). Every later raw term contains \(2^k\) with
\(k\ge N\), so appending any continuation changes no seed bit below \(N\).
In the compressed calculation, this is preserved only if the finite boundary
in (2) is retained until the limit. The independent harness compared two
different continuations of the same 65-bit prefix, both against the bitwise
cylinder recurrence, at moduli \(2^{31},2^{47},2^{63},2^{65}\); all agreed.

## (d) Strongest attack

### The two named rational controls

Both mutation teeth fired exactly.

- For \(c_i=2^i,e_i=i\), \(\ell_i=2i\), the \(2\)-adic terms form the
  geometric series of ratio \(4/3\) and sum to \(-3\). The gap tends to
  \(+\infty\) because \(2-\lambda>0\), but the positive real terms do not
  tend to zero. This exhibits necessity of real convergence.
- For \(c_i=2^i,e_i=2i\), \(\ell_i=3i\), both completions have geometric
  ratio \(8/9\) and sum \(9\). The gap tends to \(-\infty\), since
  \(3-2\lambda<0\) is exactly \(2^3<3^2\). This exhibits necessity of the
  limsup condition.

The frozen checker also tested nonreduced even-denominator presentations; the
independent derivation above retains the required \(v_2(b)\) term.

### Endpoint and quantifier attacks

The lower endpoint is a real fence, not a cosmetic strict inequality. Starting
with \(d_0=200\), the harness constructs exactly

\[
 d_n=\lfloor(\lambda-1)D_{n-1}\rfloor-2n,
\]

where the floor is computed as `bit_length(3^D)-1-D`. Then
\(d_{n+1}/d_n\to\lambda\), but the word gap lies in
\((-n-1,-n)\), so the ratio endpoint alone does not imply Theorem A's limsup.
At the upper endpoint,
\(d_{n+1}=\lceil(5d_n+n)/3\rceil\) has ratio tending to \(5/3\), while
\(\Delta_n\le2-n\); anchor descent fails. The outside schedules of ratios
\(3/2\) and \(17/10\) likewise fired the lower and upper teeth. These are
not counterexamples to the open-corridor statement; they demonstrate that its
fences are used.

To attack “eventually” rather than merely small examples, a hostile finite
prefix followed the lower-endpoint construction for six blocks and then
switched permanently to a bounded perturbation of ratio \(13/8\). It initially
failed the gap separation but recovered after the switch, exactly as the
limsup proof requires. Thus arbitrarily bad finite prefixes do not expose a
quantifier leak.

### Interior counterexample hunt

The keeper enumerated **backward from the terminal depth** all 222 six-block
integer schedules with terminal depth 90--180 and local ratios
\(8/5<d_{i+1}/d_i<5/3\), then continued each permanently by a bounded
perturbation of \(\lceil13d_i/8\rceil\). Each continuation has limit
\(13/8\), strictly inside the corridor by the exact comparisons
\(3^8<2^{13}\) and \(39<40\).

For every schedule it computed the seed independently from the raw bitwise
cylinder recurrence and from whole-block compression at 192 bits. It searched
all reduced possible \(2\)-adic rationals with \(|a|\le4096\) and odd
\(b\le31\): there were **zero** residue matches. Using an exact geometric
upper bound for the positive real series, the valuation and Archimedean bounds
separated every rational in that height box by block 3. This is a finite,
height-bounded counterexample hunt, not a proof of irrationality.

Separately, direct suffix maxima checked the WordH1 formula at 15,555 positions
of an irregular perturbed-\(13/8\) schedule and 10,981 positions of a
Fibonacci schedule with gaps cycling through \(4,1,3,2\). Eleven compressed
tails agreed among a direct 2048-bit expansion, symbolic unique-minimum
bookkeeping, and exact `Fraction` valuation. No open-corridor schedule was
found for which the proof's two bounds fail to separate, and no rational seed
counterexample was found in the stated box.

### Structurally disjoint reproduction

The author's route tabulates forward Fibonacci families and forward rounded
rational powers, then checks the already-compressed formulas. The keeper's
verdict-bearing route instead:

- expands the cylinder recurrence one parity bit at a time before comparing it
  with compression;
- enumerates schedules backward from terminal depth;
- computes present domination by a raw suffix maximum at every word position;
- uses bounded rational reconstruction and an independently derived exact real
  tail bound; and
- constructs endpoint failures directly from integer floor/ceiling recurrences.

These routes do not share the author's forward-generation or closed-form H1
bug classes. They do share Python's exact integer and `Fraction` primitives,
which is why the human derivations in (c), not agreement of scripts, carry the
verdict.

Keeper: `harness/ratio_corridor_audit.py`; instructions:
`harness/README.md`. Exact rerun:

```sh
python3 -m venv \
  .fractal/main.collatz.verify_ratio_corridor2/tmp/venv
PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 timeout 90s \
  "$PWD/.fractal/main.collatz.verify_ratio_corridor2/tmp/venv/bin/python" \
  .fractal/main.collatz.verify_ratio_corridor2/harness/ratio_corridor_audit.py
```

Recorded interpreter: Python 3.13.12; no third-party packages. Printed output,
verbatim:

```text
ratio-corridor independent audit: exact integers/Fraction only
PASS leg_controls [7 checks]: controls: e_i=i gives Q2=-3, real ratio=4/3>1, gap sign 2^2>3; e_i=2i gives Q2=real=9, ratio=8/9<1, gap sign 2^3<3^2
PASS leg_whole_run_and_prefix [14 checks]: whole-run: 7 exact Fraction identities; bitwise/compressed agreement and two-completion prefix stability through N=65 bits
PASS leg_tail_valuation [46 checks]: tail valuation: 11 tails, direct 2048-bit expansion = symbolic unique minimum = Fraction v2
PASS leg_corridor_and_h1 [26626 checks]: corridor: perturbed-13/8: H1 formula from block 5, 15555 direct positions; fibonacci-irregular-gaps: H1 formula from block 0, 10981 direct positions; DIV* factors exact
PASS leg_endpoint_mutations [34 checks]: edges: lower endpoint exact W-gap in (-n-1,-n), n=1..15; upper endpoint anchor descent fails from block 2; 3/2 lower tooth from block 6; 17/10 upper tooth from block 0
PASS leg_counterexample_hunt [670 checks]: hunt: 222 backward-generated interior schedules; 0 rational matches for |a|<=4096, odd b<=31 at 192 bits; all Arch/valuation bounds separated by block 3; hostile lower-endpoint prefix recovered after permanent 13/8 switch
PASS total_checks=27403
```

Each leg's named failing input is in its function docstring. For example, the
hunt raises on either a bounded-height rational residue match or a generated
interior continuation whose two exact bounds fail to separate; the whole-run
leg raises on unequal finite sides or two same-prefix completions with different
residues.

### Frozen author checker rerun

Only after the attack list, derivations, and keeper leg were fixed, I copied
the three allowed frozen/checker files into `tmp/author_rerun/`, inspected the
checker, and ran:

```sh
cd .fractal/main.collatz.verify_ratio_corridor2/tmp/author_rerun
timeout 90s python3 gap_criterion_audit.py > output.rerun.json
```

The printed JSON contained

```text
"checks": 34903
```

and the comparison printed

```text
BYTE_IDENTICAL rerun=frozen
c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79  output.rerun.json
c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79  output.frozen.json
```

Thus the clean rerun and frozen output both carry exactly 34,903 checks. This
rerun is corroboration only, not the verdict's carrier.

## (e) Dependency check

The live ledger was read from `main.collatz:math/lemmas.md` at parent tip
`6b38cf3451f33071e9edb484f8c7f2d749120905`.

- **L260:** proved, tier 2, no stale mark. It supplies the shortcut-map,
  parity-before-step convention, and elementary cylinder-realizer convention.
  I used only that convention and re-derived the cylinder and block identities.
- **L261:** proved, tier 2, no stale mark. It repeats the same map/parity
  convention for its CF-ladder statement. No CF-ladder theorem or quantitative
  consequence of L261 is consumed here; the row is convention corroboration.
- **L527:** open statement shell, no tier and no stale mark. It is the target
  whose H1 terminology and class are being discussed, not a premise asserting
  the kill.
- **L601:** proved, tier 0, no stale mark. The frozen text names “L601's
  cylinder/Bernstein identity” and uses its `DIV*`, `WordH1`, seed, and TIF*
  vocabulary. On the minimal proof reading, these are definitions/target
  identification, while the potentially substantive cylinder identity,
  positional H1 test, and DIV* estimate are all re-derived in (c) from the
  tier-2 map convention. Therefore the mathematical proof does not consume
  L601's unverified TIF* equivalence or any other tier-0 assertion.

For completeness, under a strict syntactic-citation reading that treats the
phrase “L601's cylinder/Bernstein identity writes” as consumption of L601's
whole proposition rather than attribution of a re-derived elementary identity,
contract item (e) would fail because L601 is tier 0. The repair shape would be
to inline the one-line cylinder derivation and cite L601 only for definitions.
I classify the actual argument under the first reading: the derivation is
present in this audit and no L601 theorem is needed. The commissioner should
retain this dual reading when filing.

No Mahler functional equation, p-adic irrationality theorem, inaccessible
literature theorem, Collatz-equivalent assertion, or wall claim is consumed.
Beyond elementary two-completion valuation arithmetic, the only named textbook
tool is Stolz--Cesàro for the ratio of cumulative run lengths; it can equally
be proved by the standard geometric-tail epsilon argument. The positive-realizer
paragraph uses only the same finite cylinder identity and integer divisibility
and is a redundant cross-check. The compatibility-with-walls and literature
paragraphs are scope/novelty context, not premises.

## Independence

The following facts were re-read from command output at EXECUTE start.

1. **Committed-clean/no merge:** `git status --short` printed only the expected
   untracked `.fractal/main.collatz.verify_ratio_corridor2/` node surface;
   `MERGE_HEAD` was `ABSENT`; and
   `git log --merges main.collatz..HEAD --oneline` printed `NONE`. No merge or
   foreign tracked edit entered the worktree.
2. **Invariant merge-base:** `git merge-base HEAD main.collatz` printed
   `fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3`, identical to PREPARE.
3. **Pins and committed-byte extraction:** both
   `e6870cdc2986eeecde8f1314de3e7c2674313b85` and `02a6bcdb` printed
   `RESOLVES`; `git archive e6870cdc... math/lemmas.md | tar -tf -` printed
   `math/` and `math/lemmas.md`. Committed row/corpus reads used `git show` or
   `git archive`, never another working tree.
4. **Blind subscription table:** PREPARE found two auto-wired parent
   subscriptions (`public`, sub 322; `outbox`, sub 321), while the inbox had
   zero total messages. Both were removed before any artifact read. The EXECUTE
   recheck printed only the subscription header, hence an empty table.

The verifier inbox printed `0 unread (0 total)` and `[]`; no KILL/STOP or other
message arrived. No subscription or feed content was consumed.

The frozen proof and JSON necessarily came from the commission's custody-held
scratch paths rather than a commit. Their PREPARE self-pins were rehashed before
the proof was opened and matched exactly:

```text
ddfd1b4c1b5ee4ea12ff7836c8f2cb14625e1d621f2314d9e168e66e88418664  CANDIDATE_PROOF.md
c6f9fc9c30affa39888dc2f5f1d6fd06986f271610dd1eb03f207037f89b8a79  output.json
```

The committed row contains no SHA values to compare. PREPARE reported that
commission-description discrepancy to the commissioner (radio `5DD59941`);
the operative ground is the exact custody-path match, the self-pinned digests,
the frozen/rerun 34,903 count, and byte-identical regenerated JSON.

The search perimeter remained bounded. Two PREPARE locator greps within the
single seed-named committed ledger file printed fragments of unrelated scout
rows; no sibling-verifier, prior-cycle, or verdict surface appeared. A custody
directory listing exposed only the names of author audit files; none was
opened. This EXECUTE used exact line ranges thereafter. No `.fractal` node
directory other than this node was read except the three expressly permitted
frozen/checker files and the committed scout row. The prior-cycle verifier was
never read, cited, or searched. No repository-wide search and no forbidden
process-listing command was run. The fixed independent attack list is preserved
at `tmp/execute/attack_list.md`; it predates the frozen proof and author checker
read.

## Verdict

refutation-failed

The tier-0 ratio-corridor candidate survived this independent fresh-context
refutation cycle. The whole-run identity, unique tail valuation, same-numerator
Archimedean bound, open-corridor DIV*/WordH1 derivation, prefix stability,
Fibonacci inclusion, and both necessity controls were re-derived and survived.
The strongest exact attack found no theorem counterexample and no proof gap;
the finite search scope is stated above. This verifier does not promote the
candidate. The commissioner must grade the report, retain the L601 dual-reading
note, and make any tier or filing decision.
