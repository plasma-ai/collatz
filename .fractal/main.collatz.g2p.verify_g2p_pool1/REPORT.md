# Frozen-artifact verification report

- **Verify vehicle:** `main.collatz.g2p.verify_g2p_pool1`
- **Branch:** `main.collatz.g2p.verify_g2p_pool1`
- **Frozen branch and commit:** `main.collatz.g2p` at
  `f372071c8d662b6387106d16d5453362d52dcf81`
- **Frozen L581 paths read:**
  `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`,
  `math/g2_divergence/div/L581_supercritical_count_escape/_proof.md`, and the
  complete code tree
  `math/g2_divergence/div/L581_supercritical_count_escape/evidence/`
  (`_index.md`, `main.py`, `capped_stream.py`).
- **Frozen dependency-fit paths read:**
  `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
  `math/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`,
  `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`, and
  `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_proof.md`.

All claim and dependency bytes were obtained by `git archive` from the pin.
No `math/` working-tree copy was used.

## Independence

1. **Committed-clean / no merge.** At the isolation check, `git status
   --porcelain=v1` printed only the untracked verifier seed
   `.fractal/main.collatz.g2p.verify_g2p_pool1/`; no tracked path was modified.
   `git rev-parse -q --verify MERGE_HEAD` printed nothing, and
   `git log --merges main.collatz.g2p..HEAD --oneline` printed nothing.
2. **Base invariant.** The recorded first-PREPARE base and the filing-time
   rerun of `git merge-base HEAD main.collatz.g2p` both printed
   `f372071c8d662b6387106d16d5453362d52dcf81`.  The parent branch had advanced
   to `dc7eab8c759a9aad567565a1301e03056373abae` by filing time, but none of it
   was merged; the verifier base remained the frozen pin.
3. **Pin resolves.** `git cat-file -e
   f372071c8d662b6387106d16d5453362d52dcf81` completed and the explicit
   follow-up marker printed `PIN_RESOLVES`.
4. **Committed-byte extraction.** The exact extraction was
   `git archive f372071c8d662b6387106d16d5453362d52dcf81
   math/g2_divergence/div/L581_supercritical_count_escape | tar -x -C
   .fractal/main.collatz.g2p.verify_g2p_pool1/tmp/artifact`.  It printed five
   files, 703 total lines, and a five-entry SHA-256 manifest.  The frozen card
   and the NODE.md statement, after removing only their container indentation,
   had the same SHA-256:
   `7a2db68d9e1eeb9e327f457b5082bccbfd9c6449c7fef29d29cf849d535d3ab7`.

The first-PLAN and filing-time `fractal radio subs --json` outputs were both
`[]`; no subscription was removed or added.  Inbox metadata was listed but no
message body was opened.  The UUID log is empty: both listings reported zero
messages (`[]`).  The inbox seal therefore remained intact.

## Lot 1 (L581) — restatement

The map is the shortcut Collatz map
\[
T(x)=\begin{cases}(3x+1)/2,&x\ \text{odd},\\x/2,&x\ \text{even}.\end{cases}
\]
Fixing a tail time \(r\), let \(w_j\) be the parity at tail time \(j\) and
\(A(N)=3^{O(N)}/2^N\) its multiplicative coefficient.  A time is \(W\)-tame
when \(A(N)\le 2^W\).  At an endpoint \(N\), \(\nu(N)\) counts earlier odd
times \(j\) whose multiplier is strictly smaller than \(A(N)\), and \(S(N)\)
is the corresponding weighted sum.

The principal assertion is: if the positive integer orbit is not eventually
periodic and has infinitely many \(W\)-tame tail times, then \(\nu\), and hence
\(S\), is unbounded along the \((W+1)\)-tame times; consequently the running
maximum \(\Psi^{\mathrm{sc}}_{r,W+1}\) tends to infinity.  The extra width is
explicitly spent when an odd \(W\)-tame time is advanced by one shortcut step.
The orbit-specific input is intended to occur only in the null-limit case via
L326(iii), with L325 supplying the exact odd-point clock bridge.

The statement also includes a corollary about the mechanical parity word
defined by \(e(n)=\max\{j:3^j\le 2^n\}\): it says this word has bounded
multiplier ratio but still has unbounded strict mass at record multipliers, and
that no single positive integer orbit realizes the infinite word.

## Lot 1 (L581) — checklist

1. **“Almost all” upgraded to “all”: not applicable.** No almost-everywhere
   premise occurs.
2. **Induction presupposing termination: passes.** The proof uses no induction
   over a stopping time.  Lemma 0 derives a next odd time from positivity, not
   from eventual arrival at \(1\).
3. **Probabilistic or averaging heuristic as proof: passes.** The principal
   argument is deterministic.
4. **Circular use of a Collatz-equivalent assertion: passes.** L325(c) is an
   identity and L326(iii) is a packing bound on distinct odd values; neither
   assumes orbit termination.
5. **Exceptional sets dropped from density arguments: not applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse: not applicable.** The theorem is explicitly on
   the \(+1\) shortcut map and does not transport an integer conclusion from a
   2-adic conjugate.
7. **Finite verification used beyond base-case coverage: fails.** Frozen
   `evidence/main.py:221-279` fixes `NMAX = 4096` but its B3 output calls a
   finite threshold comparison “S grows unboundedly.”  The proof then cites
   B1–B3 for an infinite record-high assertion
   (`_proof.md:96-108`).  A finite prefix cannot certify either infinitely many
   records or unbounded mass.
8. **Relaxed/averaged convergence substituted for the orbit: passes.** The
   principal theorem returns to an actual integer orbit in Case 2b.  The
   separate mechanical-word corollary fails for lack of proof, not because an
   averaged orbit was silently identified with an integer orbit.
9. **Model-class transport instead of entailment: not applicable.** No
   axiom-system extension is classified.
10. **Infinite-family uniformity from finitely many instances: fails.** B1 is
    explicitly scoped to \(N\le4096\), while B3 and the proof consume
    all-record/unbounded conclusions.  No symbolic argument bridges the finite
    inventory to all mechanical-word positions.
11. **Consequence sentences are claim surfaces: fails.** The corollary sentence
    “a fixed realizer would have \(\Gamma\to\infty\)” is load-bearing and is
    supported only by “evidence B1,” but B1 checks only the multiplier band and
    Part B never computes \(\Gamma\).
12. **Sequence quantifiers carry inventory bounds: fails for the corollary.**
    The main limsup is correctly inventoried by \(T_{W+1}\).  The mechanical
    corollary, however, quantifies through indefinitely many record highs
    without proving that inventory infinite; the evidence inventory stops at
    4096.
13. **Reproducibility notes are claims: fails twice.** The frozen evidence card
    says “15/15 checks,” whereas a rerun prints exactly 14 `[PASS]` rows.  It
    also advertises exact `int`/`Fraction` arithmetic, while B3 converts every
    record mass with `float(S)` and uses those floats in its pass decision
    (`evidence/main.py:264-277`).
14. **Verdict words spelled in full: passes for this report.** The frozen
    mathematical artifact carries no verifier verdict; the required report
    wording appears once in the verdict section below.
15. **Certified-bracket functions fail loudly: not applicable.** No capped
    bracket/enclosure routine is used.
16. **Harness leg with no failing input: fails for frozen B3.** Any two infinite
    schedules sharing the first 4096 symbols receive the same B3 result even if
    one later has bounded mass and the other does not.  Thus B3 cannot go red on
    the asserted infinite property.  By contrast, the verifier harness names
    and runs mutation/boundary inputs for every retained leg.

## Lot 1 (L581) — weakest steps

1. **Odd tame times and the word cases (survived).** A positive integer orbit
   cannot have an all-even tail, since repeated halving would give an infinite
   strictly decreasing sequence of positive integers.  After any \(W\)-tame
   time, the multiplier only halves until the next odd time, so that odd time
   is also \(W\)-tame.  Hence the odd tame inventory \(J=\{j:w_j=1,\,
   A(j)\le2^W\}\) is infinite.  For its multiplier sequence \(a_i\), the three
   alternatives—nonconvergence, convergence to \(L>0\), convergence to
   \(0\)—are exhaustive.  In the first, separated liminf/limsup levels provide
   arbitrarily many strict low indices before later high endpoints.  In the
   second, with \(\varepsilon=L/10\),
   \((3/2)(L-\varepsilon)>L+\varepsilon\), and \(j_i+1\) is
   \((W+1)\)-tame.  In the third, every endpoint in
   \(T_{W+1}\setminus T_W\) strictly dominates all \(a_k\).

2. **Null-limit Case 2b and dependency fit (survived).** Nonperiodicity gives
   distinct orbit values.  L326(iii), applied to the first \(p\) odd points,
   gives an odd index \(j<p\) with
   \[
   R_j\ge
   \frac{3p-5}
   {x_0(10/9)e^{1/3}(3p-2)^{1/9}},
   \]
   whose right side tends to infinity.  Since a fixed \(R_j\) is finite, the
   witnessing indices escape, so \(\limsup R_j=\infty\).  L325's identity
   \(x_j=x_0R_jP_j\), together with shortcut-time accounting, gives
   \(R_j=A_{t_0}(d_j)\) exactly; multiplying by the fixed positive prefix
   transfers unboundedness to \(A_r\).  Alternating arbitrarily late high times
   with the cofinal \(W\)-tame times and taking the last point above
   \(2^{W+1}\) forces a halving step into
   \((2^W,2^{W+1}]\), contradicting finiteness of
   \(T_{W+1}\setminus T_W\).

3. **Mechanical-word corollary (did not survive).** The claimed route is
   \[
   \text{bounded }A+\Gamma\to\infty
   \Longrightarrow x_{r+N}\to\infty
   \Longrightarrow \text{L326 contradiction}.
   \]
   Frozen B1 proves only \(1/3<A(N)<3\) for \(N\le4096\); it contains no
   \(\Gamma\) calculation.  Frozen B3 observes 14 finite record highs and
   threshold growth, using floats.  Missing are an argument that the mechanical
   schedule has infinitely many strict record highs and that their odd
   inventory tends to infinity (which would imply \(S\), hence \(\Gamma\),
   escapes), or a different proof via aperiodicity plus the L326 clock bridge.
   Neither proof is present in the pinned artifact.

## Lot 1 (L581) — strongest attack

The strongest attack was a dynamic/static audit of the exact evidence promise,
preserved as `harness/lot1_l581/scope_audit.py`.  It reruns the frozen author
driver and then inspects only its source, evidence card, and proof.  It
reproduced four independent defects:

- the card's `15/15` claim versus exactly 14 printed `[PASS]` rows;
- an \(N\le4096\) test labeled as unbounded growth;
- floating-point values used in B3's success predicate despite the exact
  arithmetic promise; and
- the proof's citation of B1 for \(\Gamma\to\infty\), although Part B has no
  \(\Gamma\) computation.

The extracted `main.py` rerun printed 14 `[PASS]` rows, the stated 4096 words
and 85,890 supercritical terms, the factor-1.4 mutation witness
`(word=1,W=0,N1=1,N2=2)`, 14 mechanical records, and `OVERALL PASS`.
The extracted `capped_stream.py` rerun printed four `[PASS]` rows:
\((100)^\infty\) multiplier decay, `max S = 1/2`, the \(1/5\) 2-adic
period point, and the hover mutation with `max nu = 253`, then `OVERALL PASS`.
Thus the companion card's `4/4` line reproduces, while the main card's `15/15`
line does not.

The decoration audit of the author legs was:

| Author leg | Input/change that can make it fail | Audit result |
|---|---|---|
| A1 | alter the affine carry update or a parity bit | meaningful; exact identity checked |
| A2–A3 | replace strict \(A(j)<A(N)\), or violate a term bound | meaningful; A6 exercises the zero-mass boundary |
| A5 | alter the \(3/2\) odd multiplier or \(+1/2\) carry | meaningful, though unused by the filed principal proof |
| A7 | narrow the factor-2 band to factor \(7/5\) | meaningful; MC1 prints a counterexample |
| A8–A9 | insert an odd step in the purported even run, or alter \(3/2\) | meaningful; independently reproduced on the multiplier tree |
| A10 | shift the shortcut time exponent by one | meaningful; the verifier prints `(seed,q,dt)=(27,1,1)` |
| B1 | perturb the integer comparison defining \(e(n)\) | meaningful only for the printed finite band |
| B2 | produce a sampled ratio at least \(9\) | meaningful only for the printed finite horizon |
| B3 | change the word after position 4096 | decorative for the infinite claim: its result cannot change |
| MB1 | require every non-record endpoint to count all previous odds | meaningful; the printed deficient endpoint is \(N=3\) |
| C1–C3 | break the period formula, cap, or \(1/5\) orbit | meaningful; exact finite/closed-form checks |
| capped-stream MC | replace the hover schedule by one whose \(\nu\) stays capped | meaningful; the committed hover reaches 253 |

The structurally disjoint reproduction did not find a counterexample to the
principal theorem.  The author enumerates integer masks, bit-lifts each word to
its least positive realizer, and simulates \(T\).  The verifier instead
depth-first traverses the abstract multiplier tree, never constructs an
integer, and updates exact \(3/2\) and \(1/2\) edges.  This removes the author's
realizer-lift, integer-simulation, and mask-order bug classes.  At length 14 it
checked all 16,384 words, 49,152 factor-2 crossings, and 910,781 strict/local
conditions; it then checked 10,000 seeded length-200 words (5,869,936 checks).
The factor-1.4 mutation fired, and the periodic \((100)^\infty\) boundary
showed why nonperiodicity is necessary: on a 600-symbol prefix,
\(\max\nu=1\) and \(\max S=1/2\).

A second exact generator used monotone integer comparisons
\(3^j\le2^n\), not the author's floating logarithm seed.  Through \(N=8192\)
it found 18 finite multiplier records, exact
\(\lfloor S\rfloor=\lfloor\Gamma\rfloor=3576\) at the last, and ratio below
9.  It explicitly declines the infinite conclusion.  Its periodic mutation
also shows that bounded \(A\) alone does not imply \(\Gamma\to\infty\):
\((100)^\infty\) keeps \(\Gamma<1\).

Finally, the dependency-fit attack on four integer orbits produced distinct odd
prefixes of lengths 42, 63, 97, and 130, passed 332 exact L325(c) clock
equalities and 328 exact ninth-power weakenings of L326(iii), and fired both an
off-by-one clock mutation and an omitted-\(x_0\) mutation.  Thus the strongest
attacks on the core implication failed because its strict inequalities and
dependency conventions are coherent; the successful attack is on the
load-bearing corollary and its claimed evidence.

## Lot 1 (L581) — dependency check

At filing time the mandated command was
`git show "${CURRENT_BRANCH%.*}":math/lemmas.md`, with parent head
`dc7eab8c759a9aad567565a1301e03056373abae`.  Its printed rows gave:

- **L325:** `proved`, tier 1, no `standing: stale` mark.  L581 consumes
  distinctness/divergence basics and the exact \(x_j=x_0R_jP_j\) bridge.
- **L326:** `proved`, tier 1, no `standing: stale` mark.  L581 consumes
  corollary (iii), the \(p^{8/9}\) lower bound on an odd-point \(R_j\).

The finite citation-fit harness confirmed the map and clock conventions.  L528
and L568 occur only as the door/target context and are not premises.  There is
no batch-internal dependency in this lot.  Contract part (e) therefore passes;
the failure is an unsupported local infinite-step assertion, not a low-standing
dependency.

## Lot 1 (L581) — verdict

**refuted-as-stated.**  The principal orbit implication survived the attacks,
but the pinned whole statement includes the mechanical-word corollary and the
artifact marks the whole as proved.  Its only offered support for the
load-bearing \(\Gamma\to\infty\) step is a finite B1 computation that never
computes \(\Gamma\); B3 separately promotes a bounded sample to
“unboundedly.”  The frozen reproducibility claims also fail exactly (`15/15`
versus 14 printed checks, and a float-based pass decision under an exact
arithmetic promise).  The statement may be repairable by adding a genuine
irrational-rotation/record proof or by narrowing/removing the corollary, but
that proof is not in the frozen artifact.

## Harness index

Bootstrap (from the worktree root):

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv"
mkdir -p "$NODE/tmp/artifact"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/g2_divergence/div/L581_supercritical_count_escape \
  | tar -x -C "$NODE/tmp/artifact"
```

- `harness/lot1_l581/walk_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/walk_attack.py" \
    --exhaustive-length 14 --random-cases 10000 --random-length 200 \
    --periodic-length 600 --seed 581326 --widths 0 1 2
  ```

- `harness/lot1_l581/mechanical_attack.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/mechanical_attack.py" \
    --horizon 8192 --periodic-control-length 600 \
    --minimum-records 10 --minimum-last-s-floor 100
  ```

- `harness/lot1_l581/citation_fit.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/citation_fit.py" \
    --seeds 27 703 6171 77031 --max-shortcut-steps 200000 \
    --max-odd 256 --minimum-distinct-odd 20
  ```

- `harness/lot1_l581/scope_audit.py`

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"
  "$NODE/tmp/venv/bin/python" "$NODE/harness/lot1_l581/scope_audit.py" \
    --author-root "$AUTHOR" --timeout-seconds 30
  ```

- Frozen author evidence reruns:

  ```sh
  NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
  AUTHOR="$NODE/tmp/artifact/math/g2_divergence/div/L581_supercritical_count_escape"
  "$NODE/tmp/venv/bin/python" "$AUTHOR/evidence/main.py"
  "$NODE/tmp/venv/bin/python" "$AUTHOR/evidence/capped_stream.py"
  ```

`harness/lot1_l581/README.md` records disjointness, every failing input, and
the same commands.  `harness/lot1_l581/runtime.txt` records the executed
CPython version and the empty third-party dependency set.
