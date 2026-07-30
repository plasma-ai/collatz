# Six-lot second-cycle adversarial verification report

- **Verify vehicle:** `main.collatz.verify_second_cycle`
- **Vehicle branch:** `main.collatz.verify_second_cycle`
- **Frozen branch:** `main.collatz`
- **Pinned commit:** `91c1fca6f2386723ecd7151886b2c49aaa4deac2`
- **Artifact discipline:** docket files were extracted with `git archive` from
  the pinned commit. No docket statement, proof, or evidence file was read from
  a working tree.
- **Lot 1 rooted frozen paths read:**
  `math/spine_potential/L683_garcia_tal_floor/_index.md`,
  `math/spine_potential/L683_garcia_tal_floor/evidence/`,
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index.md`,
  `math/spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/evidence/`,
  `.fractal/main.collatz.verify_garcia_tal/frozen/garcia_tal_dossier/official.pdf`,
  and the custody extraction
  `.fractal/main.collatz.verify_garcia_tal/frozen/garcia_tal_dossier/source_numbered.txt`.
  The last two are the same primary-source dossier frozen at the pin, not a
  first-cycle plan, report, seed, or harness.
- **Lot 2 rooted frozen paths read:**
  `math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`,
  `math/g2_divergence/div/L582_finite_word_convergent_completion/_proof.md`,
  `math/g2_divergence/div/L582_finite_word_convergent_completion/evidence/`,
  and, for its one declared premise,
  `math/wall/wallb/d1/L260_schedule_rigidity/_index.md`.
- **Lot 3 rooted frozen paths read:**
  `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`,
  `math/g2_divergence/div/L581_supercritical_count_escape/_proof.md`, and
  `math/g2_divergence/div/L581_supercritical_count_escape/evidence/`;
  for the two load-bearing imported statements,
  `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md` and
  `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`.
  Only the principal implication is adjudicated; the mechanical-word
  corollary and the route/door material are outside this lot.

## Lot 1 — L683 (Garcia–Tal FLOOR)

### (a) Restatement

On the positive integers let

\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even}.
\end{cases}
\]

For every positive \(T\)-orbit that is divergent (hence has infinitely many
distinct actual values), the sum of \(1/x\) over all odd values of that orbit
is finite. The stronger assertion included in L683 is that the sum over every
actual iterate is finite. This conditional statement is what the corpus calls
FLOOR; it is allowed to be vacuous if no divergent positive orbit exists.

The statement includes the following fences. It neither asserts the existence
of a divergent orbit nor decides L526, L527, L528, or L529. It does not assert
the quoted downstream conclusion “hence kill(DIV) and kill(FD)”: that
conclusion is explicitly held behind L393(a), which is tier 0. It makes no
\(3n-1\) theorem; the twin evidence is only a finite control on machinery.
No uniform numerical bound over all orbits is claimed.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — no hit.** The proof does not promote the
   paper's Banach-density-zero headline. It uses the paper's pointwise,
   every-window inequality (6) for a complete synchronized transversal and
   then applies it to each individual infinite orbit.
2. **Induction presupposing termination — not applicable.** The source's
   induction is only on a finite iterate depth. The composition below assumes
   no Collatz termination.
3. **Probabilistic or averaging heuristic as proof — no hit.** The imported
   proposition gives a deterministic exceptional census
   \(g(k)=O(k^{\delta _2})\); the exceptional term remains in every bound.
4. **Circular use of a Collatz-equivalent statement — no hit.** The argument is
   conditional on an arbitrary divergent orbit and never assumes that such an
   orbit terminates or does not exist.
5. **Exceptional set dropped from a density argument — no hit.** The
   \(g(k)\) term is retained through the transversal bound and absorbed only
   after using \(\delta _2<1\).
6. **2-adic conjugacy misuse — not applicable.** No 2-adic transport occurs.
7. **Finite verification overclaimed — no hit.** The finite harness is reported
   only for its bounded domain. The universal conclusion comes from the
   source inequality and the analytic summation argument.
8. **Relaxed or averaged convergence substituted for the orbit — no hit.**
   The final series is the series of the actual, distinct forward iterates.
9. **Model-class transport instead of entailment — not applicable.** There is
   no axiom-system or certificate-class comparison.
10. **Finite instances promoted to infinite-family uniformity — no hit.**
    L683 claims finiteness orbit by orbit. Although the source constants are
    map-level, the page expressly leaves the stronger uniform-bound question
    open.
11. **Consequence sentences — no hit.** The full-iterate consequence is proved
    below. The kill sentence is quoted only to exclude it and is not used. The
    no-existence/no-shell/twin sentences are scope fences, not positive
    consequences.
12. **Sequence inventory omitted — no hit.** The inventory is the set of
    actual values of one specified divergent positive orbit; synchronized
    collision-freedom is proved before that inventory is inserted into a
    transversal.
13. **Reproducibility note mismatch — no hit.** The pinned L683 command was
    rerun from the archive. It printed all four named canonical verdicts,
    `OVERALL PASS -- all four verify legs green`, and
    `L683 OVERALL PASS -- canonical verify legs green`.
14. **Verdict spelling — pass.** The verdict below is written in full.
15. **Certified-bracket cap failure — not applicable.** Neither the proof nor
    the independent harness returns a numerical enclosure under an iteration
    cap.
16. **Harness leg without a failing input — no hit.** Four distinct mutations
    were executed. They respectively break the map convention, the
    synchronized time index, Abel's endpoint, and set/time multiplicity; every
    mutation printed `L683 FAIL` and returned status 1.

The neighbouring disciplines also cause no hit: no orbit-ensemble statistic is
used, and every positive mathematical clause of L683 is exercised either by
the source re-derivation or by a red-capable independent leg.

### (c) Weakest steps re-derived

1. **Window theorem to a single orbit.** Garcia–Tal use
   \(u\sim v\) iff \(H^r(u)=H^r(v)\) for some common \(r\geq0\). Their
   displayed inequality (6), verified against the rendered primary-source
   glyphs, says that for a complete transversal \(P\), every \(a,k\geq1\)
   satisfy

   \[
   \#(P\cap[a,a+k-1])
   \leq
   2(\lfloor\log_d k\rfloor+1)
   \bigl(k^{1-\delta _1}+g(k)\bigr),
   \]

   where \(0<\delta _1,\delta _2<1\) and
   \(g(k)=O(k^{\delta _2})\). If two distinct values \(x_i,x_j\) on an
   infinite forward orbit were synchronously equivalent, then
   \(x_{i+r}=x_{j+r}\), making the deterministic tail periodic and the value
   set finite. Thus its values represent distinct equivalence classes and can
   all be included in one complete transversal.

2. **Quantitative sparsity to reciprocal convergence.** Put
   \(A(N)=\#\{x_i\leq N\}\). Taking \(a=1,k=N\) in (6), and putting
   \(\alpha=\max(1-\delta _1,\delta _2)<1\), gives constants \(C,N_0\) with
   \(A(N)\leq C(1+\log N)N^\alpha\) for \(N\geq N_0\). Exact summation by
   parts gives

   \[
   \sum_{\substack{x_i\leq N}}\frac1{x_i}
   =
   \frac{A(N)}N+
   \sum_{n=1}^{N-1}\frac{A(n)}{n(n+1)}.
   \]

   The boundary term tends to zero and the tail is bounded by a constant
   times
   \(\sum_n (1+\log n)/n^{2-\alpha}\), which converges because
   \(2-\alpha>1\). All \(n<N_0\) contribute only a finite initial segment.
   This is an Abel route, structurally different from the first cycle's
   dyadic-block certificate.

3. **Set series to actual and odd series.** A divergent positive integer orbit
   has no repeated value, since a repeat makes the deterministic tail
   periodic and bounded. Its time-indexed reciprocal series therefore equals
   the reciprocal series of its value set. The odd-point series is a
   nonnegative subseries and hence also converges. At \(d=2,m=3\) with
   residue representatives \(\{0,-1\}\), the Hasse map is exactly the stated
   \(T\): an odd \(x\) maps to \((3x-(-1))/2=(3x+1)/2\).

### (d) Strongest attack

The most dangerous shortcut would be to infer reciprocal convergence merely
from Banach density zero; that inference is false in general (for example,
sets with points of order \(n\log n\) have zero Banach density while their
reciprocal series has the harmonic-logarithmic divergence). The attack
therefore targeted the stronger displayed bound (6), its synchronized-orbit
embedding, and the endpoint in summation by parts. It failed to refute L683:
the power-saving exponent is strict, the exceptional census remains
sublinear, and the exact Abel endpoint closes the series.

The structurally disjoint runner is
`.fractal/main.collatz.verify_second_cycle/harness/lot1_l683/check.py`. It is
new code with seed `68320260730`; it imports no first-cycle code. Exact rerun:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot1_l683/check.py \
  --max-start 6000 --steps 240 --sync-depth 19 --subset-width 16 \
  --synthetic-seed 68320260730
```

Printed output:

```text
L683 MAP PASS -- H_(3,2,{0,-1})(x)=T(x) for every 1<=x<=24000
L683 SYNCHRONY PASS -- starts=1..6000, steps<=260, identities=4225980, cap-without-repeat=0
L683 ABEL PASS -- exact prefix-count identity on 7 sets; synthetic-seed=68320260730
L683 PREFIX-BOUND PASS -- subsets=65536, feasible=3726, max-sum=277/144, Abel-majorant=349/144
L683 FAILING INPUTS -- --odd-adjust=-1; --collision-shift=1; --drop-abel-endpoint; --duplicate-time-term
L683 OVERALL PASS -- no convention, synchronized-collision, multiplicity, or Abel-endpoint counterexample in the bounded domain
```

The failing inputs were actually executed on the separately bounded command
domain `--max-start 64 --steps 80 --sync-depth 7 --subset-width 8
--synthetic-seed 68320260730`. Their first failures were:

```text
--odd-adjust=-1
L683 FAIL -- map seam at x=1: H=1, T=2
printed_status=1

--collision-shift=1
L683 FAIL -- synchronized-index seam at start=7,i=0,k=0: T^k(x_i)=7, x_(i+k+shift)=11
printed_status=1

--drop-abel-endpoint
L683 FAIL -- Abel endpoint seam on set=0: direct=60729833935733832015250164994018986006532668603629477352454442696089727404949/22420743474073133467425416202710647463541745876415016194519900454146520133200, rhs=60384974146596225326301463834921833500052715406656889365060397433471789161999/22420743474073133467425416202710647463541745876415016194519900454146520133200
printed_status=1

--duplicate-time-term
L683 FAIL -- time multiplicity seam on set=0: time=61560231842180985106636291520045306282960140673126329804103327898095154076549/22420743474073133467425416202710647463541745876415016194519900454146520133200, set=60729833935733832015250164994018986006532668603629477352454442696089727404949/22420743474073133467425416202710647463541745876415016194519900454146520133200
printed_status=1
```

The finite orbit scan cannot test the antecedent on an actually divergent
Collatz orbit; its warranted role is seam falsification. The universal carrier
is the independently re-derived quantitative source composition above.

### (e) Dependency check

At verdict filing, the sanctioned command
`git show main.collatz:math/lemmas.md | rg '^\| L(683|393|325) \|'` printed
L683 as proved/tier 1 with no dependency column entries, L325 as proved/tier 1,
and L393 as proved/tier 0. L683 consumes no corpus claim as a proof premise:
Garcia–Tal/Heppner is an external published theorem read from the pinned
primary-source dossier. L393 is mentioned only to exclude the kill sentence,
and L325 is named only as a consumer; neither is load-bearing for L683. In
particular, no clause of tier-0 L393 was used.

### Independence

Fresh command output for this pass recorded:

```text
git status --short --branch
## main.collatz.verify_second_cycle
?? .fractal/main.collatz.verify_second_cycle/

tracked_diff_bytes=0
merge_head=NONE
merge_commits_on_node_since_parent:

merge_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2
expected_first_iteration_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2

pin_commit=91c1fca6f2386723ecd7151886b2c49aaa4deac2
archive_bytes=109127680
archive_paths=8886

fractal radio subs
sub_id,node,target,channel,created_at
```

Thus the tracked worktree was clean, no merge was in progress or present on
the node branch, the merge-base was unmoved from the first-iteration hash, the
pin resolved, the archive was freshly read from that pin rather than a working
tree, and the subscription table was empty. The sealed inbox listing printed
`0 unread (0 total)` and `[]`; there were no arrival UUIDs and no KILL/STOP.

This pass is independent of the first-cycle **verify_garcia_tal docket
(six-rung pass)**. Its verdict carrier is my own code, my own seed
`68320260730`, and no shared code. I did not read a first-cycle plan, seed,
report, or harness implementation. After my independent carrier had run, I
executed the adopted canonical evidence only as a supplementary reproducibility
check, never as the ground of this verdict.

**Verdict: refutation-failed.**

## Lot 2 — L582 (finite-word convergent completion)

### (a) Restatement

Let \(u=(u_0,\ldots,u_{N-1})\) be a finite binary word with
\(O=\sum_j u_j\geq1\). Parity is read before each shortcut-\(T\) step. If
\(O(j)=\#\{i<j:u_i=1\}\), define

\[
c_u=\sum_{j:u_j=1}3^{\,O-O(j)-1}2^j.
\]

Conditional on following \(u\), the \(N\)-step composite is
\[
T_u(x)=\frac{3^O x+c_u}{2^N}.
\]
The claim has four universal parts:

1. \(3\nmid c_u\).
2. \(2\) has order \(2\cdot3^{O-1}=\varphi(3^O)\) modulo \(3^O\).
3. Consequently \(2^E\equiv c_u\pmod{3^O}\) for arbitrarily large integers
   \(E\). For every such \(E\) satisfying \(E\geq N+2\) and \(2^E>c_u\),
   \[
   n_E=\frac{2^E-c_u}{3^O}
   \]
   is a positive integer, its actual orbit follows \(u\), and its value after
   \(N\) steps is \(2^{E-N}\), so it reaches \(1\).
4. Thus every finite nonzero parity word occurs on a convergent positive
   integer orbit. Moreover, any D3/present-dominated certificate whose
   relevant contributions are displayed inside the finite transcript remains
   valid: the appended word is \(0^{E-N}(10)^\infty\), and its first one is
   separated from the cutoff by at least two zeros.

The map is the positive shortcut map, the clock is the shortcut clock, and the
word/cylinder identification invokes exactly L260(T1). The result does not say
that an infinite prescribed word has a positive realizer, nor that finite
transcript data alone describes a divergent orbit. The page's methodological
consequence is read in that literal scope: a predicate of the finite transcript
alone cannot distinguish divergence, because the same transcript has a
convergent completion. No stronger impossibility theorem about arguments that
also use global divergence information is part of L582.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — no hit.** “Every word” is supplied by
   the primitive-root argument and the parity-cylinder bijection, not inferred
   from a density result.
2. **Induction presupposing termination — no hit.** The only induction lifts
   the exact 3-adic valuation through the finite modulus exponent \(O\). It has
   base \(O=1\), strict increment, and no orbit-termination premise.
3. **Probabilistic or averaging heuristic as proof — not applicable.**
4. **Circular use of a Collatz-equivalent statement — no hit.** The completed
   orbit reaches a displayed power of two algebraically; Collatz is not
   assumed.
5. **Exceptional set dropped from density reasoning — not applicable.**
6. **2-adic conjugacy misuse — no hit.** L260(T1)'s finite
   words-to-residues bijection is used only at finite modulus \(2^N\).
   Positivity is then checked for the explicit integer \(n_E\); no property of
   a generic 2-adic point is transported to the positive integers.
7. **Finite verification overclaimed — no hit.** The exhaustive and seeded
   domains below are only attacks. Universality is carried by the order and
   residue-class proof.
8. **Relaxed or averaged convergence substituted for the orbit — no hit.**
   The true \(T\)-orbit is shown to hit \(2^{E-N}\) and then \(1\).
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances promoted to infinite-family uniformity — no hit.** No
    constant is extrapolated from the length-ten sweep; \(N,O,u\) remain
    arbitrary in the proof.
11. **Consequence sentences — no hit under the stated fences.** The
    every-word consequence and D3-tail consequence are separately derived
    below. The body-level obstruction applies only to methods whose input is
    the finite transcript alone; it does not license a broader metatheorem.
    The route-specific consumption note is a downstream application, not a
    premise or an added clause of L582.
12. **Sequence inventory omitted — no hit.** The quantified inventory is one
    word of a fixed finite length \(N\), with \(O\geq1\); the completion tail
    and cutoff are explicit.
13. **Reproducibility note mismatch — no hit.** The pinned command printed
    `[PASS] 502/502`, the primitive-root certificate at \(O=3039\), and
    `all L582 checks passed`.
14. **Verdict spelling — pass.** The verdict below is written in full.
15. **Certified-bracket cap failure — not applicable.** All calculations are
    exact congruences and integers, not capped enclosures.
16. **Harness leg without a failing input — no hit.** Four mutations were
    executed and returned status 1. In particular, deleting the two-zero fence
    gives the concrete D3 failure \(u=(1,0)\) at its last position.

The pinned primary runner does not directly recompute the D3 part of clause
(iv); that is an unwatched primary-evidence surface. The independent runner
below supplies a red-capable leg for it (and exhibits the red mutation). It
must travel with the verification record if the commissioner adopts this
pass. Thus the evidence-tests-its-own-clauses discipline is met by the complete
verification package, not by the frozen primary runner alone.

### (c) Weakest steps re-derived

1. **Primitive-root order, including the parity factor.** The last one in
   \(u\), at \(j_\ast\), contributes \(2^{j_\ast}\) to \(c_u\bmod3\);
   all earlier ones contribute multiples of \(3\), so \(c_u\) is a unit.
   For \(k\geq1\),
   \[
   v_3\!\left(4^{3^{k-1}}-1\right)=k.
   \]
   The base is \(4=1+3\). If
   \(4^{3^{k-1}}=1+a3^k\), \(3\nmid a\), cubing gives
   \(1+a3^{k+1}\pmod{3^{k+2}}\), because the remaining two terms have
   exponents at least \(k+2\). Hence
   \(\operatorname{ord}_{3^O}(4)=3^{O-1}\). If
   \(r=\operatorname{ord}_{3^O}(2)\), then
   \(\operatorname{ord}(4)=r/\gcd(r,2)\). The order \(r\) cannot be odd,
   since \(2^{3^{O-1}}\equiv2\not\equiv1\pmod3\). Therefore
   \(r=2\cdot3^{O-1}=\varphi(3^O)\).

2. **Endpoint congruence versus the entire branch word.** Since \(2\) is a
   primitive root and \(c_u\) is a unit, the solutions of
   \(2^E\equiv c_u\pmod{3^O}\) form one congruence class modulo
   \(2\cdot3^{O-1}\), so arbitrarily large solutions meet both size fences.
   For one of them, \(n_E\) is positive integral and
   \(3^O n_E+c_u=2^E\). It remains nontrivial to show the intermediate
   parities, not just the endpoint. The congruence
   \(3^O x+c_u\equiv0\pmod{2^N}\) is one residue class because \(3^O\) is
   odd. Every realizer of \(u\) lies in it by the affine formula. L260(T1)
   says realizers of \(u\) are themselves exactly one residue class modulo
   \(2^N\). The inclusion of one full residue class in the other forces
   equality, so \(n_E\) follows \(u\), and substitution yields
   \(T_u(n_E)=2^{E-N}\).

3. **The cutoff and D3 tail.** Put \(r=E-N\geq2\). From the endpoint, the
   parity tail is \(0^r(10)^\infty\). For a position \(j<N\), the first
   terminal odd value \(1\) occurs at time \(E\), hence at offset
   \(k=E-j\geq r+1\geq3\), and contributes \(3-2k<0\) to its D3 score.
   Later terminal ones decrease the score by four per cycle; intervening even
   values contribute \(-2k<0\). The \(k=0\) contribution is nonnegative.
   Therefore no tail term can change a maximum already displayed before the
   cutoff, and a displayed pd equality remains true. The two-zero fence is
   genuinely used: with gap zero, \(u=(1,0)\) completes at \(n=1\), and at
   the last prefix position the tail changes the D3 maximum from \(0\) to
   \(1\).

### (d) Strongest attack

The attack targeted the proof's most common false move: divisibility of the
final affine numerator does not by itself force the intermediate parity word.
I checked both directions of the cylinder equivalence independently, used a
ternary digit lift rather than the artifact's exponent-by-exponent discrete-log
walk, checked arbitrarily larger exponent representatives, and evaluated D3
through the first terminal-cycle visit. No counterexample was found.

The structurally disjoint runner is
`.fractal/main.collatz.verify_second_cycle/harness/lot2_l582/check.py`. Exact
rerun:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot2_l582/check.py \
  --max-length 10 --max-order-ones 64 --sample-count 29 \
  --seed 58220260730
```

Printed output:

```text
L582 ORDER PASS -- base=2, O=1..64, phi and both maximal proper-divisor tests exact
L582 REVERSE-IFF PASS -- positive residue representatives=2046, lengths=1..10
L582 COMPLETION PASS -- exhaustive-nonzero-words=2036, seeded-longer-words=29, seed=58220260730; ternary-lift log, positive n_E, true word, endpoint, and two larger E representatives checked
L582 D3 PASS -- inside-prefix-positions=18906, pd-certificates=13206, observed-tail-gap=[2,19683]
L582 FAILING INPUTS -- --carry-bit-shift=1; --primitive-base=4; --endpoint-shift=1; --min-gap=0
L582 OVERALL PASS -- no carry, order, word-iff, endpoint, arbitrary-E, or D3-tail counterexample in the bounded domain
```

The four failing inputs were executed with `--max-length 4
--max-order-ones 5 --sample-count 0 --seed 58220260730`:

```text
--carry-bit-shift=1
L582 FAIL -- congruence=>word failed at N=1,x=1,word=(1,),expected-residue=0
printed_status=1

--primitive-base=4
L582 FAIL -- proper divisor phi/2 already kills at O=1,base=4
printed_status=1

--endpoint-shift=1
L582 FAIL -- endpoint cut failed for word=(1,): got=8, expected=16
printed_status=1

--min-gap=0
L582 FAIL -- D3 tail changed prefix maximum for word=(1, 0), position=1: prefix=0, full=1, gap=0
printed_status=1
```

The attacks fail against the stated theorem precisely because L260 supplies
the missing branch-word implication and \(E\geq N+2\) supplies the necessary
tail separation.

### (e) Dependency check

At verdict filing,
`git show main.collatz:math/lemmas.md | rg '^\| L(582|260|527) \|'` printed
L582 as proved/tier 0, L260 as proved/tier 2 with no stale mark, and L527 as
open. L260(T1) is L582's only declared and only load-bearing corpus premise;
its live standing satisfies the contract. The formula defining D3/pd is
quoted terminology: on these constructed eventually periodic orbits, the
finite-prefix/decreasing-cycle argument above establishes the required maximum
directly and consumes no open assertion of L527. There is no batch-internal
dependency.

### Independence

Fresh command output for this pass recorded:

```text
git status --short --branch
## main.collatz.verify_second_cycle
?? .fractal/main.collatz.verify_second_cycle/

tracked_diff_bytes=0
merge_head=NONE
merge_commits_on_node_since_parent:

merge_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2
expected_first_iteration_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2

pin_commit=91c1fca6f2386723ecd7151886b2c49aaa4deac2
archive_bytes=109127680
archive_paths=8886

fractal radio subs
sub_id,node,target,channel,created_at
```

Thus the tracked worktree was clean, no merge was in progress or present on
the node branch, the merge-base was unmoved from the first-iteration hash, the
pin resolved, the archive was freshly read from that pin rather than a working
tree, and the subscription table was empty. The sealed inbox listing printed
`0 unread (0 total)` and `[]`; there were no arrival UUIDs and no KILL/STOP.

This pass is independent of the first-cycle **g2p verify_g2p_pool2 docket**:
my own code, my own seed `58220260730`, and no shared code. I did not read its
plan, seed, report, or harness. Relative to the frozen claim's author evidence,
the algorithm is structurally disjoint: unique ternary lifting plus a complete
two-direction residue table and D3 recomputation, rather than a brute-force
walk over all discrete-log exponents.

**Verdict: refutation-failed.**

## Lot 3 — L581 principal implication only

### (a) Restatement

This lot is exactly the implication in frozen `_index.md:24-32`, not the
mechanical-word corollary at lines 33-40 and not any other clause refuted by
the first-cycle pool.

Fix a tail starting at time \(r\) of a positive shortcut-\(T\) orbit and write
\(w_j=x_{r+j}\bmod2\). For \(N\geq0\), let

\[
O(N)=\#\{j<N:w_j=1\},\qquad A(N)=\frac{3^{O(N)}}{2^N}.
\]

For a fixed width \(W\), put
\[
\mathcal T_W=\{N\geq1:A(N)\leq2^W\},
\]
\[
\nu(N)=\#\{j<N:w_j=1,\ A(j)<A(N)\},
\]
and
\[
S(N)=\frac{A(N)}3
\sum_{\substack{j<N\\w_j=1\\A(j)<A(N)}}\frac1{A(j)}.
\]
Finally,
\[
\Psi^{\mathrm{sc}}_{r,W}(M)
=\max\bigl(\{S(N):N\leq M,\ N\in\mathcal T_W\}\cup\{0\}\bigr).
\]

If the positive orbit is not eventually periodic (equivalently here,
divergent) and \(\mathcal T_W\) is infinite, then
\[
\limsup_{N\in\mathcal T_{W+1}}\nu(N)=\infty.
\]
Consequently the corresponding limsup of \(S(N)\) is infinite and
\(\Psi^{\mathrm{sc}}_{r,W+1}(M)\to\infty\). The increment \(W\mapsto W+1\)
is part of the assertion and is not claimed optimal. The proof uses orbit
growth only in the null-limit subcase, via L326(iii); the other cases are
word arithmetic.

No assertion about the critical mechanical word, its realizability, L362,
L584, an H2 cap, the DIV-face reduction, or width optimality belongs to this
lot.

### (b) Checklist verdicts

1. **“Almost all” upgraded to “all” — no hit.** The implication treats one
   fixed orbit tail and every case of its tame odd-height sequence; no density
   theorem is generalized.
2. **Induction presupposing termination — not applicable.** The proof uses no
   induction on an orbit.
3. **Probabilistic or averaging heuristic as proof — not applicable.**
4. **Circular use of a Collatz-equivalent statement — no hit.** The proof
   assumes the displayed nonperiodicity/divergence hypothesis and uses the
   independent tier-1 packing consequence L326(iii); it does not assume the
   desired escape.
5. **Exceptional set dropped from density reasoning — not applicable.**
6. **2-adic conjugacy misuse — not applicable.** The scoped implication is
   positive-integer orbit arithmetic.
7. **Finite verification overclaimed — no hit on the scoped implication.**
   Its proof is analytic. The frozen B3 finite mechanical-schedule language is
   part of the excluded corollary and supplies no premise here.
8. **Relaxed or averaged convergence substituted for the orbit — no hit.**
   Case 2b uses the actual orbit's odd values and actual multiplier.
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances promoted to infinite-family uniformity — no hit.**
    Width \(W\) is fixed but arbitrary, and the factor-two crossing argument is
    exact. No constant is extrapolated from the finite sweep.
11. **Consequence sentences — no hit in scope.** Each counted term is strictly
    greater than \(1/3\), so unbounded \(\nu\) gives unbounded \(S\);
    unbounded values on arbitrarily late tame endpoints make the running
    maximum \(\Psi\) tend to infinity. The corollary and body-level reductions
    are expressly excluded.
12. **Sequence inventory omitted — no hit.** The inventory is
    \(\mathcal T_W\), the odd tame subinventory \(J\), and its complete
    time-ordered sequence \(a_i=A(j_i)\); all are named before the trichotomy.
13. **Reproducibility notes — scoped mathematical legs reproduced, but an
    out-of-scope count defect found.** The frozen main runner printed all ten A
    labels and `OVERALL PASS`. However, `evidence/_index.md:38` says
    `15/15 checks`, while the fresh whole-run output contains exactly fourteen
    `[PASS]` lines. The repair is to say `14/14` or add a genuine fifteenth
    check. Because that note counts the full runner including excluded B
    material, it is reported but does not refute this deliberately scoped
    implication.
14. **Verdict spelling — pass.** The verdict below is written in full.
15. **Certified-bracket cap failure — not applicable.** No bracket routine is
    used.
16. **Harness leg without a failing input — no hit.** Five mutations were
    executed: a too-narrow crossing band, a wrong term denominator, removal of
    the width increment, removal of nonperiodicity, and an odd-point index
    shift. Each returned status 1 with a concrete witness.

One proof-surface typo was also found: `_proof.md:23-24` states
\(S(N)>\nu(N)/3\) without excluding \(\nu(N)=0\). At \(\nu=0\), both sides
are zero. The correct universal inequality is \(S(N)\geq\nu(N)/3\), strict
when \(\nu(N)>0\). This is not load-bearing: along the asserted unbounded
\(\nu\) subsequence it gives exactly the required divergence of \(S\).
Repair shape: replace `>` by `>=` (or condition the strict form on
`\(\nu(N)>0\)`).

### (c) Weakest steps re-derived

1. **The odd tame inventory is infinite.** A positive integer orbit has
   infinitely many odd steps: an eventually all-even tail would be a strictly
   decreasing infinite sequence of positive integers. Starting from any
   \(N\in\mathcal T_W\), all steps before the next odd time \(j\geq N\) are
   even, so \(A(j)\leq A(N)\leq2^W\). Infinitely many, arbitrarily late tame
   times therefore yield infinitely many odd tame times
   \(J=\{j:w_j=1,A(j)\leq2^W\}\). Enumerate them by
   \(j_1<j_2<\cdots\) and set \(a_i=A(j_i)\in(0,2^W]\).

2. **The three elementary cases.** If \(a_i\) does not converge, choose
   \(c_1<c_2\) with infinitely many values below \(c_1\) and above \(c_2\).
   At arbitrarily late high endpoints \(N=j_i\), every preceding low
   \(j_k\) is counted by \(\nu(N)\), so the counts are unbounded. If
   \(a_i\to L>0\), use \(N_i=j_i+1\). Then
   \(A(N_i)=\frac32a_i\leq\frac32\,2^W<2^{W+1}\). With
   \(\varepsilon=L/10\), eventually all earlier \(a_k<L+\varepsilon\) while
   \(\frac32a_i>\frac32(L-\varepsilon)>L+\varepsilon\); hence
   \(\nu(N_i)\to\infty\). If \(a_i\to0\) and
   \(\mathcal T_{W+1}\setminus\mathcal T_W\) is infinite, each endpoint in
   that difference lies strictly above every sufficiently indexed \(a_k\),
   and its preceding odd tame inventory tends to infinity.

3. **The null-limit residual cannot persist.** Suppose \(a_i\to0\) but
   \(\mathcal T_{W+1}\setminus\mathcal T_W\) were finite. Non-eventual
   periodicity gives pairwise distinct values (L325(a)). L326(iii), applied
   after the tail's first odd point, supplies odd-point times with
   \(R_p\to\infty\) along a subsequence. At the \(p\)-th odd time, the exact
   multiplier identity is \(A=R_p=3^p/2^{e_p}\); shifting back to the
   original tail multiplies by one fixed positive factor. Thus \(A(N)\)
   exceeds \(2^{W+1}\) infinitely often. Since \(\mathcal T_W\) is also
   infinite, choose infinitely many later descents from above \(2^{W+1}\)
   to at most \(2^W\). On each descent, take the last time \(t\) above
   \(2^{W+1}\). The next step cannot be odd (that would multiply by \(3/2\)
   and stay above); it is even, so
   \(A(t+1)=A(t)/2\in(2^W,2^{W+1}]\). These are distinct members of
   \(\mathcal T_{W+1}\setminus\mathcal T_W\), a contradiction.

In all cases \(\nu\) is unbounded at \((W+1)\)-tame endpoints. Each of its
summands in \(S\) is \(A(N)/(3A(j))>1/3\), giving unbounded \(S\); the
definition of the running maximum gives \(\Psi\to\infty\).

### (d) Strongest attack

The strongest attack tried to delete each load-bearing fence. It represented
the walk solely by exact exponent pairs \((O,N)\), avoiding both the frozen
runner's positive-realizer construction and its length-12 evaluator. It
exhausted all length-16 paths, tested longer independently seeded paths,
reproduced the three sequence cases with exact rational inventories, and
checked the L325 odd-time index directly on integer orbits.

The runner is
`.fractal/main.collatz.verify_second_cycle/harness/lot3_l581/check.py`. Exact
rerun:

```sh
.fractal/main.collatz.verify_second_cycle/tmp/venv/bin/python \
  .fractal/main.collatz.verify_second_cycle/harness/lot3_l581/check.py \
  --exhaustive-length 16 --sample-count 37 --sample-length 193 \
  --seed 58120260730
```

Printed output:

```text
L581 WALK PASS -- exhaustive-paths=65536 at length=16, seeded-paths=37 at length=193, seed=58120260730; crossings=48328, even-runs=1634336
L581 TERM/WIDTH PASS -- supercritical-terms=2186431, odd-tame-exits=874426, term-denominator=3, width-increment=1
L581 CASE PASS -- exact terminal harvest counts case1a/case1b/case2a=40/80/80
L581 BRIDGE PASS -- odd-point A=R index identities=259, seeds=7, bridge-shift=0
L581 PERIODIC-FENCE PASS -- positive cycle (10)^inf has tame-endpoints=800, max-nu=2, and is excluded by the non-eventual-periodicity hypothesis
L581 FAILING INPUTS -- --cross-num=3 --cross-den=2; --term-denominator=4; --width-increment=0; --allow-periodic; --bridge-shift=1
L581 OVERALL PASS -- no local multiplier, crossing, term, width, case-count, or odd-point-index counterexample in the bounded domain
```

The five failing inputs were run with `--exhaustive-length 6 --sample-count 0
--sample-length 32 --seed 58120260730`:

```text
--cross-num=3 --cross-den=2
L581 FAIL -- crossing skipped band at word=(1, 1, 1, 0, 0, 0),W=0,time=4,factor=3/2
printed_status=1

--term-denominator=4
L581 FAIL -- supercritical term lost >1/3 at word=(1, 1, 0, 0, 0, 0),j=0,N=3,denominator=4
printed_status=1

--width-increment=0
L581 FAIL -- odd tame exit missed target width at word=(1, 0, 0, 0, 0, 0),W=0,time=0,increment=0
printed_status=1

--allow-periodic
L581 FAIL -- dropping non-eventual-periodicity admits the positive cycle (10)^inf: tame-endpoints=800,max-nu=2
printed_status=1

--bridge-shift=1
L581 FAIL -- odd-point multiplier/R index seam at seed=1,p=0,time=0,got=(1,1),want=(0,0)
printed_status=1
```

These controls show that the factor-two band, the \(1/3\) normalization, the
width increment, nonperiodicity, and the odd-time indexing all carry real
content. With the stated values restored, the case proof closes.

### (e) Dependency check

At verdict filing,
`git show main.collatz:math/lemmas.md | rg '^\| L(581|325|326|362|584) \|'`
printed L581 as proved/tier 0, L325 and L326 as proved/tier 1 with no stale
mark, L362 as proved/tier 1, and L584 as proved/tier 0. The scoped principal
implication consumes only L325(a,c) and L326(iii), both admissible. L362 and
L584 support only the excluded mechanical-word corollary and play no role in
this verdict. There is no batch-internal dependency.

### Independence

Fresh command output for this pass recorded:

```text
git status --short --branch
## main.collatz.verify_second_cycle
?? .fractal/main.collatz.verify_second_cycle/

tracked_diff_bytes=0
merge_head=NONE
merge_commits_on_node_since_parent:

merge_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2
expected_first_iteration_base=91c1fca6f2386723ecd7151886b2c49aaa4deac2

pin_commit=91c1fca6f2386723ecd7151886b2c49aaa4deac2
archive_bytes=109127680
archive_paths=8886

fractal radio subs
sub_id,node,target,channel,created_at
```

Thus the tracked worktree was clean, no merge was in progress or present on
the node branch, the merge-base was unmoved from the first-iteration hash, the
pin resolved, the archive was freshly read from that pin rather than a working
tree, and the subscription table was empty. The sealed inbox listing printed
`0 unread (0 total)` and `[]`; there were no arrival UUIDs and no KILL/STOP.

This pass is independent of **g2p's verify_g2p_pool1 lot 1**: my own code, my
own seed `58120260730`, and no shared code. I did not read its plan, seed,
report, or harness. Relative to the frozen primary runner, the route is
structurally disjoint: exponent-lattice enumeration without integer realizers,
exact abstract case inventories, and a separate direct-orbit index bridge.

The two small frozen-surface defects reported above do not make the scoped
principal implication false and do not open a load-bearing gap after the
displayed corrections.

**Verdict: refutation-failed.**

## Unadjudicated remainder — 45.2 isolation stop

No second-cycle verdict is filed here for **Lot 4 L594**, **Lot 5 L596**, or
**Lot 6, the repaired Lemma-SZ bridge in the L576 dossier**. Before any of
those verdicts landed, a search for L594's frozen `152,980`/`16,632`
wild-subcorpus provenance was scoped across the archive's `.fractal` tree and
printed snippets from first-cycle `verify_mint_wave_b` plan, report, memory,
and harness-README paths. Plan 45.2 expressly forbids reading those surfaces.

No first-cycle executable code was run or copied, and no 45.2 harness or
verdict was produced. Nevertheless, a verdict claiming full first-cycle
independence on this vehicle would be void. Binding order prevents bypassing
Lots 4–5 to adjudicate Lot 6. The exact incident is recorded in
`tmp/execute/RECORD.md`; priority-8 radio UUID `3A5B127E` notified
`main.collatz`. A fresh replacement vehicle must adjudicate the three named
lots from the pin.
