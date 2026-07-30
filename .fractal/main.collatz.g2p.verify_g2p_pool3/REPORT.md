# Frozen adversarial verification report

- **Vehicle:** `main.collatz.g2p.verify_g2p_pool3`
- **Branch:** `main.collatz.g2p.verify_g2p_pool3`
- **Pinned commit:** `bfee10d38d829b5326df0e757213070aea9bde8d`
- **Verification order:** L571 was verified first, L584 second, and L581
  third. The `rung_transfer_break` lead remains pending. L584 precedes L581
  because L581's corollary consumes L584 Theorem C.
- **Frozen pages/code read for Lot 1:**
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/_index.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md`
- **Frozen pages/code read for Lot 2:**
  - `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md`
  - `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/evidence/`
    (the index, all four Python legs, driver, and committed output)
  - `math/wall/wallb/d1/L261_cf_ladder/_index.md` and `_proof.md`
  - `math/g2_divergence/z/L363_rotation_constant_budget/_index.md` and
    `_proof.md`
  - `math/g2_divergence/z/L346_balanced_word_kill/_index.md`, `_proof.md`,
    and `lemma_package.md`
  - `math/wall/strips/L320_pinch_width_classification/_index.md` and
    `_proof.md`
  - `math/g2_divergence/z/L362_zk_fence_sentence/_index.md` and `_proof.md`
  - `math/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index.md`
    and `_proof.md`
- **Frozen pages/code read for Lot 3:**
  - `math/g2_divergence/div/L581_supercritical_count_escape/_index.md`
    and `_proof.md`
  - `math/g2_divergence/div/L581_supercritical_count_escape/evidence/`
    (the index and both Python legs)
  - `math/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
    and `_proof.md`
  - `math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`
    and `_proof.md`
  - `math/g2_divergence/z/L362_zk_fence_sentence/_index.md`
  - `math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md`

Every listed artifact was extracted with `git archive` from the pin. No target
file was read from a working tree. L167 was read only to audit L571's import;
the six Lot-2 rows and four Lot-3 rows were read only to audit the relevant
interfaces and dependencies.

## Independence

1. **Committed base/no merge.** At the pre-filing snapshot,
   `git status --short --branch` printed only node-local report/memory files
   and node-local untracked plan/harness paths, all below
   `.fractal/main.collatz.g2p.verify_g2p_pool3/`; there was no project diff
   outside the verifier seed. `git rev-parse -q --verify
   MERGE_HEAD` printed no object and the explicit wrapper printed
   `MERGE_HEAD=NONE`.
   `git log --merges main.collatz.g2p..HEAD` printed no commit. The verifier
   seed contains its committed prior-lot filings; all current Lot-3 changes
   remain confined to that seed. No `math/`, `wiki/`, `helm/`, `lean/`, or
   `tools/` path changed.
2. **Invariant merge-base.** The first PREPARE and every EXECUTE recheck printed
   `git merge-base HEAD main.collatz.g2p =
   bfee10d38d829b5326df0e757213070aea9bde8d`. The parent advanced while this
   pass ran, most recently to `409cdd536f2e4fb1105a7bfa19ef411c499330e0`,
   but no parent byte entered this branch. `HEAD` remains the pin.
3. **Resolving pin.** `git cat-file -t
   bfee10d38d829b5326df0e757213070aea9bde8d` printed `commit`.
4. **Archive, not working tree.** The bounded extraction command was
   `git archive bfee10d38d829b5326df0e757213070aea9bde8d
   math/wall/wallb/d4_d5/L571_affine_collapse_repair
   math/g0_cycles/L167_marf_no_decrease_certificate | tar -xf - -C
   .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/execute/frozen`.
   It printed 15 files. For each extracted file, `git hash-object` agreed with
   `git rev-parse PIN:path`; all 15 comparison lines printed `MATCH`.
   Lot 2 was independently extracted with
   `git archive bfee10d38d829b5326df0e757213070aea9bde8d
   math/g2_divergence/z/L584_canonical_word_values_form_all_scale | tar -xf -
   -C .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/execute/frozen`.
   Its nine target-file SHA-256 values are preserved in
   `tmp/execute/l584_sha256.txt`; the card's frozen Git blob is
   `2bfa9911735c9590103019a367bfb8341481c186`. The cited interfaces were
   extracted in the same archive-only manner.
   Lot 3 and its four frozen interfaces were likewise extracted by one bounded
   archive command. `tmp/execute/l581_blob_manifest.txt` records all 16 target
   files and prints `MATCHED_TARGET_FILES=16`; the card, proof, main evidence,
   and capped-stream blobs are respectively
   `298c0515f66a5bfc34f00e0ce3a46c9d3a9af685`,
   `2ebb1777ceebb72ce424238405c348fbad453d33`,
   `1609b5e28ee412dd5791703c5b6728bc627bada1`, and
   `e3a33a4a6271a96bdb3715ae6cf7afbfe086ffdc`.

The PREPARE template also contained the older resolving ancestor
`f372071c8d662b6387106d16d5453362d52dcf81`. The mission, `HEAD`, the
merge-base, and the quoted card text all select `bfee10d3...`; every lot read
used that mission pin. This stale template fill did not alter the freeze.

**Subscription independence.** The first PLAN check and every EXECUTE
pre-filing check of `fractal radio subs --json` printed `[]`. Nothing was
auto-wired and this node has subscribed to no channel.

**Inbox UUID log.** Passive `fractal radio messages --json` metadata listings
at PLAN, EXECUTE start, and immediately before each filing printed
`0 unread (0 total)` and `[]`. There are no UUIDs to log. No inbox body, feed,
sibling report, author plan, or author memory was opened.

## Harness index

Every independent preserved leg binds itself to named frozen Git blobs before
running. Verifier decisions use Python integers and `fractions.Fraction` only;
no verifier claim value uses floating point. Author rerun wrappers are
identified separately and do not count as disjoint reproductions.

1. `harness/lot1_l571/predicate_census.py`

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/predicate_census.py --root . --max-k 6 --max-period-bits 20 --max-scaling-s 6 --max-scaling-k 4
   ```

   Direct ascending census of the defining valuation predicates over complete
   periods. Printed result: 15 cells, 342426 bidirectional scaling memberships,
   all counts/disjointness exact, including `13/512`.
2. `harness/lot1_l571/reverse_word_affine.py`

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/reverse_word_affine.py --root . --max-s 14 --depth 24 --max-k 12
   ```

   Word-first backward solution of branch equations, plus large signed affine
   tests and invariant odd-label slices. Printed result: 196596
   reverse-generated words, 7200 affine/label checks, and 288 label slices.
3. `harness/lot1_l571/farkas_survival.py`

   ```sh
   python3 .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot1_l571/farkas_survival.py --root . --max-k 12 --max-odd-modulus 31
   ```

   Formal-in-\(L=\log_2 3\) certificate cancellation and positive CRT slice
   construction. Printed result: all standard and compound cancellations and
   720 invariant-label slices; deleting EVEN3X1 left a nonzero coefficient.

The author's route predicts/constructs residue classes and advances starts
forward. Leg 1 instead decides membership from the original predicates; Leg 2
starts from every word and solves preimages backward. Thus a wrong author class
derivation is not shared by either reproduction route. Leg 3 attacks the
proof/import seam that the author's L571 evidence explicitly leaves to L167.

Lot 2 adds one frozen baseline and three independent legs:

4. `harness/lot2_l584/rerun_author.sh`

   ```sh
   PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python sh .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/rerun_author.sh .
   ```

   This is a baseline only: it re-extracts the committed target into a fresh
   temporary directory and runs the author's four legs. It does not count as a
   disjoint reproduction.
5. `harness/lot2_l584/leg_a_plateau.py`

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_a_plateau.py --root . --max-h 1054
   ```

   This generates \(e(n)\) by independent big-integer binary searches and
   compares letters directly over every phase. The author advances powers and
   uses packed XOR/popcount. Five supercritical rungs through \((1054,665)\)
   gave endpoint minima \((1,2,0,1)\).
6. `harness/lot2_l584/leg_b_ladder_ineq.py`

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_b_ladder_ineq.py --root . --max-h 301994 --ln2-terms 32
   ```

   A Stern--Brocot walk discovers the ladder rather than accepting a typed
   recurrence. A rational atanh-series enclosure replaces the author's decimal
   lower surrogate. It certified D+ at seven supercritical rungs, checked six
   Theorem-C boundary rows, and recomputed the three actual-\(c_{\max}\)
   entering ceilings.
7. `harness/lot2_l584/leg_c_values.py`

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l584/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot2_l584/leg_c_values.py --root . --max-factor-h 84 --scan-limit 30000 --carry-length 24 --max-reverse-h 1054
   ```

   This enumerates the complete length-\(\Lambda\) Sturmian factor languages,
   rather than six Decimal intercepts, and solves parity residues backwards,
   rather than lifting starts forwards. It found all \(36,231,2106\) factors
   at the first three bounded rungs, checked 3274 normalized carry terms, and
   printed the three statement-arithmetic witnesses.

All Lot-2 claim decisions in the independent legs use Python integers or
`fractions.Fraction`; the only finite caps are explicit command-line
arguments. Leg A's `-1` to `+1` mid-cell mutation, Leg B's \(B_{\rm safe}+1\)
boundary, and Leg C's \(\Lambda\) to \(N\) mutation are named failing inputs.
The complete-factor and reverse-preimage directions cannot share the author's
sampled-intercept/forward-lift bug class.

Lot 3 adds one frozen baseline and three independent legs:

8. `harness/lot3_l581/rerun_author.sh`

   ```sh
   PYTHON=.fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python sh .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/rerun_author.sh .
   ```

   Baseline only: it re-extracts the frozen target and runs `main.py` and
   `capped_stream.py`. It reproduced all 15 and all four author PASS labels,
   respectively; it is not an independent reproduction.
9. `harness/lot3_l581/leg_a_word_cylinders.py`

   ```sh
   .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_a_word_cylinders.py --root . --length 15 --max-words 32768 --max-width 2
   ```

   A global affine congruence solve modulo \(2^{15}\), enumerated in Gray-code
   order, replaces the author's forward bit lift. It swept 32,768 cylinders,
   491,520 endpoints, 169,380 crossings, and 641,450 tame-exit/case-1
   instances. It printed the empty-sum strict-inequality witness and a failing
   width-\(W\)-only mutation.
10. `harness/lot3_l581/leg_b_interfaces.py`

    ```sh
    .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_b_interfaces.py --root . --seeds 27,703,871,6171,77031 --max-steps 5000 --max-odd-points 80 --root-denominator 1000000000
    ```

    This computes odd-clock multipliers both by parity counts and by
    telescoping genuine orbit values, rather than checking a single formula
    within a word census. A certified rational factorial sum replaces a
    floating exponential. It checked 331 factorizations and 326 ninth-powered
    L326 argmax inequalities; an off-by-one clock is its named failing input.
11. `harness/lot3_l581/leg_c_mechanical.py`

    ```sh
    .fractal/main.collatz.g2p.verify_g2p_pool3/tmp/venv_l581/bin/python .fractal/main.collatz.g2p.verify_g2p_pool3/harness/lot3_l581/leg_c_mechanical.py --root . --horizon 16384 --identity-samples 256
    ```

    An incremental exact \(2\)-versus-\(3\) power race replaces the author's
    floating seed and precomputed table. It analyzes both the card's
    intercept-zero word and the author's shift to the first `11`, checks 257
    direct-search identities, and recomputes the four displayed
    \(B_{\rm safe}\) values. Including \(A(0)\) in the ordinary record
    inventory is its named failing input.

Lot-3 legs A and B reproduce the main proof interfaces in enumeration
directions structurally disjoint from the author. Leg C exposes the phase and
record-inventory mismatch instead of adopting it. All caps occur explicitly
on the command line, and each independent leg prints a named failing mutation
or witness.

## Lot 1 (L571) — restatement

Under the shortcut map \(T_{q,c}\), an odd-to-odd Syracuse segment with
valuations \(a_i\) has the exact affine expansion

\[
  n_i2^{A_i}=q^i n_0+
  c\sum_{j<i}q^{i-1-j}2^{A_j}.
\]

Consequently, modulo any odd \(M\), a finite orbit-label window is determined
by its exact valuation word and the single initial label \(n_0\bmod M\).

For the finite template grid \(1\le K\le12\), \(m\in\{0,2,4\}\), the claim then
computes from first principles the dyadic AP layers used by L167. Scaling a
parameter class by \(2^k\) increases its modulus by the same factor. This gives
the four standard deep-tail cost

\[
  2^{1-T}+2^{1-(K+T)}
\]

and, at \(K=1\), the corrected compound member cost \(2^{-(T+2)}\);
the five-family total at \(T=7\) is \(13/512\), with compound class
\(170\bmod512\). The families are disjoint in the stated range.

Every such AP retains arbitrarily large members outside an upper-natural-
density-zero set. Negation transports the layers to the \(3x-1\) twin. For
each of the six \((q,c)\) instances the length-\(s\) parity-word map is its own
bijection from classes modulo \(2^s\) to binary words, with all-ones anchor
\(-c(q-2)^{-1}\); the six maps need not coincide.

The final conclusion is deliberately restricted: at \(q=3\) and its twin, and
only for the fixed standard/compound closure inventory actually carried by
L167, no MARF decrease can hold outside such an exceptional set. It does not
exclude window-tuned readers outside that inventory, claim a \(q=5,9\)
decrease kill, or infer an infinite-horizon density statement.

## Lot 1 (L571) — checklist

| Audit mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Not triggered. The conclusion is pointwise only on \(x\notin E\), and \(E\) remains universally quantified with upper natural density zero. |
| Induction presupposes termination | Not triggered. The sole induction is over a fixed finite index \(i\); it assumes no orbit termination. |
| Probabilistic/averaging heuristic as proof | Not triggered. Densities are exact AP counts and the CRT share is a finite bijection. |
| Circular use of a Collatz-equivalent statement | Not triggered. L167 is a certificate-language obstruction, not Collatz or an equivalent convergence assertion. |
| Exceptional sets dropped | Not triggered. An AP-tail has positive density, so every exact family/label-slice AP has unbounded complement in \(E\); this is used before invoking the inequalities. |
| 2-adic conjugacy misuse | Not triggered. The sign transport is the integer identity \(T_{q,-c}(-x)=-T_{q,c}(x)\), applied to residue classes; no shift-space orbit is promoted to a positive integer orbit. |
| Finite verification overreach | Not triggered. Bounded computations are reported as checks only; arbitrary \(s,T,M\) claims have algebraic proofs. |
| Relaxed/averaged convergence substituted for the orbit | Not applicable. No convergence assertion is made; the inequalities concern actual shortcut windows. |
| Model-class transport instead of entailment | Not triggered. Clause (iv) claims only per-instance bijectivity and equal class counts, not identical maps or equal dynamical strength. |
| Infinite-family uniformity from finite instances | Not triggered. The \(T\)-tail, scaling, CRT, and word-bijection formulas are proved with their parameters quantified; the evidence bounds are not used to extend them. |
| Consequence sentences as separate surfaces | Survived attack. The finite predicate substitution is exact; the price consequence follows from bijectivity; the final no-decrease consequence was separately attacked at the AP-survival/Farkas seam below. |
| Sequence quantifier missing an inventory bound | Not triggered. The template grid, \(T\ge t_{\min}\), finite-depth window, and witnessed-reader inventory are all explicit. |
| Reproducibility notes as claims | Reproduced. The frozen default command printed twelve named `[ok]` lines and `ALL CHECKS PASS (12 checks)` in about 0.4 seconds. |
| Verdict words abbreviated | Not triggered in this report. |
| Certified-bracket cap artifact | Not applicable. The target evidence uses exact integers/Fractions and no capped enclosure routine. |
| Harness leg with no failing input | Not triggered. Each verifier leg prints a rejected mutation; the frozen author's twelve checks also have concrete falsifiers listed below. |

Adjacent-discipline checks, filed outside the checklist rows as required:

- **Merged-orbit deduplication:** not applicable; there is no orbit-ensemble
  significance test.
- **Evidence tests its own clauses:** the frozen primary evidence strongly
  watches clauses (i)--(iv), including the predecessor's exact two defects. It
  openly leaves the arbitrary-\(E\) implication and L167 closure to proof and
  citation, so deleting that composition would not turn `main.py` red. The
  preserved `farkas_survival.py` is an independent, falsifiable leg on precisely
  that seam. This is a primary-evidence coverage limitation, not a contradiction
  in the proved implication.

Concrete failing inputs for the twelve frozen author checks:

| Frozen check | Input/mutation that makes it fail |
|---|---|
| Affine identity/transport | At \(q=3,c=1,n_0=5,i=1\), flip the carry to \(-c\): the right side becomes 14 instead of 16. |
| Joint reconstruction | Delete the exact word from the key: starts 1 and 7 have the same label mod 3 but different joint residue windows. |
| Scaling | Use the unscaled modulus for \(k=2,s=1,a=0\): \(x=2\) is admitted incorrectly. |
| CLIMB/DESC | Replace the exact CLIMB class at \(t=2\) by \(7\bmod8\): \(x=3\) is lost. |
| JUMP_X1/JUMP_X prices | Drop the member scaling at \(K=2,T=3\): the predicted density changes from \(1/32\) to the parameter density. |
| Compound regression | Use \(1/256\) at \(T=7\) instead of the member density \(1/512\). |
| Grid totals | Omit either of the two \(2^{-(K+T)}\) families. |
| Five-family census | Replace the member class by the parameter class; its modulus is one bit too small and intersections/counts change. |
| Twin transport | Keep rather than negate the primary residue. |
| Six word maps/anchors | Assert the \((3,+1)\) and \((5,+1)\) depth-2 maps agree; their word at class 1 differs. |
| CRT shares | Feed even \(M=2\): a power-of-two step no longer permutes all labels. |
| AP-tail count | Put the finite upper endpoint below the threshold; positivity fails. |

## Lot 1 (L571) — weakest steps

**1. The corrected compound member price.** The parameter condition
\(v_2(3z+1)=t+1\) is one class modulo \(2^{t+2}\). Multiplication by 2
does not preserve that modulus: \(x=2z\) is one class modulo \(2^{t+3}\).
Thus its exact layer density is \(2^{-(t+3)}\), and the union condition
\(v_2(3z+1)\ge T+1\) becomes one member class modulo \(2^{T+2}\).
At \(T=7\), \(-2/3\equiv170\pmod{512}\). The direct predicate census
reproduced this without using the claimed classes.

**2. Per-family word coding, not a common coding.** Given a terminal residue
modulo 1 and a proposed word, reverse one branch at a time. An even letter
forces \(x=2y\); an odd letter forces
\(x=q^{-1}(2y-c)\pmod{2^r}\). Since \(q\) is odd, each reverse step is unique,
so every word has one class. Reversing the all-ones word gives the fixed odd
branch class \(-c(q-2)^{-1}\). The inverse maps differ across \((q,c)\), but
all have the same cardinality. The reverse-generation leg checked every word
through depth 14.

**3. Exceptional-set survival through the closure.** For each fixed depth,
intersecting a dyadic family AP with any odd initial-label class is again an AP.
An upper-density-zero \(E\) cannot contain its tail, so the intersection has
arbitrarily large survivors. For the possible extra finite odd-residue table,
choose label \(-c\bmod M\) on CLIMB and \(0\bmod M\) on DESC; those labels are
fixed under the corresponding \(1^K\) and \(0^K\) windows, so the two base
table increments vanish. Table differences on the two depth-direction
families are bounded, hence disappear after division by the unbounded depth
parameter. The remaining inequalities are exactly L167's \(C1\)--\(C4\).
The standard weights

\[
  1,\quad L-1,\quad K,\quad K(L-1)
\]

cancel every coefficient and leave \(0\le-\delta L\). At \(K=1\), the fifth
EVEN3X1 direction cancels the shifted \(3x+1\) coefficient. The exact symbolic
leg checked both cancellations; removing the fifth row makes the cancellation
fail.

## Lot 1 (L571) — strongest attack

The strongest attack targeted the only place where the displayed proof is
terse rather than local algebra: it says that non-eating of the initial label
lets L167's Farkas closure “reassert,” although equidistribution by itself does
not cancel an arbitrary residue-table increment. I tried to break this first
with moduli sharing a factor with 3, where the affine label map need not be a
permutation.

The attack failed for a stronger reason than equidistribution. On the CLIMB
base family, the label \(-c\bmod M\) is fixed by the odd branch; on DESC, label
0 is fixed by division by 2 modulo odd \(M\). CRT supplies positive members of
each exact family in those labels, and density-zero \(E\) cannot swallow their
tails. The direction-family residue contribution is bounded because the reader
alphabet and window are finite. The third verifier leg constructed all these
slices for both signs and every odd \(M\le31\), while the CRT argument proves
the general case.

The next attack deleted the \(K=1\) compound direction. This did break the
certificate exactly as expected: the formal coefficient of the shifted read
became \(1-L\), printed as `(1, -1)`. But the frozen L167 proof explicitly
contains the mirrored/primary EVEN3X1 direction and assigns it only a parameter
congruence, not the erroneous density inherited by L204. Restoring that actual
fifth row cancels the coefficient.

Finally, direct complete-period scans searched for a wrong class, overlap, or
price, and backward generation searched for a missing/colliding word class,
including negative starts omitted by the author fixtures. No target
counterexample was found within those exhaustive bounds, and the algebraic
derivations cover the remaining quantified cases.

## Lot 1 (L571) — dependency check

At filing time the sanctioned live read was:

```sh
git show main.collatz.g2p:math/lemmas.md | awk -F'|' '$2 ~ /^ L167 $/ {for (i=2;i<=7;i++) {gsub(/^ +| +$/, "", $i)}; printf "id=%s area=%s status=%s tier=%s lean=%s\n", $2,$4,$5,$6,$7}'
```

It printed exactly:

```text
id=L167 area=g0_cycles status=proved tier=1 lean=
```

The live row carries no stale marker. L167 is the only premise the proof
consumes, and its fixed-window standard/compound Farkas closure is exactly the
part used. There is no batch-internal dependency for this lot.

L204 is a refuted comparison target whose compound price L571 re-proves;
L249/L560 are predecessor identifications; L48/L70/L491 are optional
corroboration explicitly disclaimed as inputs. They are not clause-(e)
dependencies. The declared `depends_on: [L167]` therefore agrees with the
actual proof consumption, and dependency check (e) passes.

## Lot 1 (L571) — verdict

**refutation-failed**

The affine, AP-price, survival, sign-transport, family-bijection, and fenced
Farkas conclusions survived the attacks above. This verdict is limited to the
pinned statement's witnessed inventory and does not enlarge its explicit
reader, multiplier, density, or finite-window fences.

## Lot 2 (L584) — restatement

For the positive shortcut Collatz map
\[
T(x)=\begin{cases}(3x+1)/2&x\ \text{odd},\\x/2&x\ \text{even},\end{cases}
\]
put \(\alpha=\log_2 3\), \(\beta=1/\alpha\), and let \(W\) be the
intercept-zero lower mechanical word of slope \(\beta\). At a supercritical
continued-fraction convergent \(h/q<\alpha\), let \(h'/q'\) and \(h''/q''\)
be the next two convergents, let \(C\) be the aligned length-\(h\) rational
mid-cell word, and set
\[
 D=3^q-2^h,\qquad N=h+h'-2,\qquad
 \Lambda=N+h''+h'-1.
\]

Lemma P claims, for every such rung, exact agreement
\(W(n)=C(n\bmod h)\) on \(1\le n\le N\), with defects at the two adjacent
endpoints, and further claims the exact minimum Hamming defects over all
\(h\) phases. Lemma D+ places \(D\) strictly between
\((\ln 2/2)2^h/q'\) and \(2^h/q'\).

For \(h'\ge8\), Theorem C defines
\[
 M=q'(2^{h'-2}-2q),\qquad
 B_{\rm safe}=\lfloor\log_2(M-1)\rfloor
\]
and claims that \(D2^B+c_{\max}<2^N\) for every
\(0\le B\le B_{\rm safe}\). L261 Theorem A at zero defects then excludes a
positive integral orbit realization of the shifted plateau at that value
scale. Theorem U combines this with the Sturmian recurrence function:
every length-\(\Lambda\) factor at every intercept contains the length-\(N\)
plateau, so no such positive orbit window can have all its values at most
\(2^B\). Its entering-value variant uses
\(x_t\le3x_0+t+1\). Corollary U-prime says \(d\) Hamming defects require
length at least \((d+1)\Lambda\), because one of at most \(d+1\) clean runs
then has length at least \(\Lambda\).

The all-scale conclusion uses the values form, not an intercept timing
hypothesis; the old residuals (R-a) and (R-b) are said to be dissolved, not
proved. The claimed new content is finite-window, per-rung, effective
exclusion, not L362's already known tail sentence. The row expressly does
not handle band-wide excursions, bound deviation cost, compose an excursion
count, or prove L528. The word arithmetic is sign-blind, but the kill is not:
the \(+1\) sign enters at L261's positive affine floor, and no \(3x-1\)
analogue is claimed.

## Lot 2 (L584) — checklist

| Audit mode | Verdict |
|---|---|
| “Almost all” upgraded to “all” | Not triggered. The factor-set and recurrence statements are deterministic and quantify every intercept; no measure-one premise is used. |
| Induction presupposes termination | Not triggered. Continued-fraction recurrences and the U-prime run decomposition are finite at each rung and assume no orbit termination. |
| Probabilistic/averaging heuristic as proof | Not triggered in the core chain. The random-orbit statistics in the scope paragraph are explicitly only measured context and do not carry the exclusion. |
| Circular use of a Collatz-equivalent statement | Not triggered in Theorems C/U. L261 is a finite parity-window floor, not convergence. The separate tier failure below is a dependency-warrant failure, not a hidden use of Collatz. |
| Exceptional sets dropped | Not applicable. No exceptional-set or density conclusion occurs. |
| 2-adic conjugacy misuse | Not triggered. The proof invokes L261 only for actual positive integral windows. The 2-adic constructions in evidence are probes, not promoted orbit existence; the minus-sign and ghost cases are fenced out. |
| Finite verification overreach | **Failed.** The exact all-phase endpoint assertion in Lemma P is universal over every supercritical rung, but the card supplies no phase/Hamming translation proof. The cited initial-power theorem does not state that translation, and the primary evidence checks only seven rungs. |
| Relaxed/averaged convergence substituted for the orbit | Not triggered. The contradiction is applied to the actual affine evolution on a finite integral window. |
| Model-class transport instead of entailment | Not triggered in the sign discussion: the row explicitly refuses to transport the \(+1\) floor to the twin. The L320 band-narrow identification is instead adjudicated as a dependency below. |
| Infinite-family uniformity from finite instances | **Failed for two ancillary clauses.** Seven phase sweeps do not prove the exact all-rung phase minima. Also, “the least serving rung has \(h'\sim b\)” is not derived from unbounded successors and would require control of overshoot across partial-quotient jumps; no such CF-growth input is carried. |
| Consequence sentences as separate surfaces | **Failed.** The claimed \(\Lambda/N\) window price lists \(\Lambda+N\), not \(\Lambda\), at all three examples. The band-narrow closure also consumes tier-0 L320(c). Both are claim surfaces even though the central U implication survives its bounded attacks. |
| Sequence quantifier missing an inventory bound | Not triggered in the theorem clauses. Rungs, factors, \(B\), \(d\), and window lengths are quantified explicitly. The informal least-serving asymptotic fails for lack of proof, not for a missing orbit inventory. |
| Reproducibility notes as claims | The frozen driver was rerun from re-extracted bytes and printed all four named legs passing. But its intercept leg checks occurrence start \(s\le\Lambda\), hence asks for \(\Lambda+N\) letters; it does not test the theorem's length-\(\Lambda\) containment. The machine-cap description therefore overstates that leg's coverage. |
| Verdict words abbreviated | Not triggered in this report. |
| Certified-bracket cap artifact | Not triggered. The author Decimal leg checks two exact convergent brackets and a \(10^{-60}\) guard; the independent complete-language leg uses no Decimal arithmetic. No capped routine returns an uncertified endpoint. |
| Harness leg with no failing input | **Triggered for the author occurrence leg as a test of Theorem U's exact length.** Moving a target start into \((\Lambda-N,\Lambda]\) still passes its assertion although the occurrence is not contained in a length-\(\Lambda\) window. The independent leg instead fails on an explicit length-\(N\) avoiding factor. |

Adjacent-discipline checks:

- **Merged-orbit deduplication:** not applicable; no ensemble significance
  claim carries mathematical load.
- **Evidence tests its own clauses:** failed on the universal all-phase
  translation, the exact length-\(\Lambda\) occurrence boundary, the
  least-serving asymptotic, and the L320-dependent band-narrow consequence.
  The independent complete-factor leg repairs only the bounded occurrence
  coverage; it cannot turn those missing universal arguments into proof.

## Lot 2 (L584) — weakest steps

**1. Lemma P's fixed phase is elementary; its all-phase endpoint is not
proved on the card.** Write
\(\varepsilon=q/h-\beta\). Consecutive-convergent bracketing gives
\[
 0<\varepsilon<\frac1{hh'}.
\]
With \(f_n=\lfloor n\beta\rfloor\) and
\(g_n=\lfloor nq/h-1/(2h)\rfloor\), compare the fractional residue
\((nq\bmod h)/h\) with \(n\varepsilon\). For
\(1\le n<h+h'\), residues at least \(2/h\) are safe because
\(n\varepsilon<1/h+1/h'<2/h\). Residue \(1/h\) occurs only at integers
congruent to \(h'\pmod h\), whose largest representative below \(h+h'\)
is \(h'\); there \(h'\varepsilon<1/h\). Multiples of \(h\) are also safe.
Thus \(f_n=g_n\) through \(n=h+h'-1\), which proves the displayed fixed-phase
agreement and the initial defect; the \(h=1\) toy rung is checked directly.

The next mediant remains on the \(q/h\) side of \(\beta\), so at
\(n=h+h'\) the residue \(1/h\) is crossed and the next defect occurs.
This proves the fixed-phase portion needed by C. It does **not** prove that
the minimum over every other rotation is exactly \(2\) at the next prefix
endpoint. Berthé--Holton--Zamboni, Proposition 3.3 and section 4.2, gives
the characteristic word's initial-power length
\(q_k+q_{k+1}-2\), but the frozen card contains no argument translating
that result to the four exact all-phase Hamming minima. The seven exhaustive
sweeps and the independent five-rung sweep are evidence, not a universal
proof.

**2. Lemma D+ and Theorem C survive exact re-derivation.** Put
\(\delta=\alpha-h/q\) and \(t=q\delta\). Then
\[
 D=2^h(2^t-1),\qquad
 \frac1{q+q'}<t<\frac1{q'}.
\]
Since \(q<q'\) and
\((\ln 2)t<2^t-1<t\), the strict D+ sandwich follows. For
\(2^B\le M-1\),
\[
\begin{aligned}
D2^B
&<\frac{2^h}{q'}(M-1)\\
&=2^N-2q\,2^h-\frac{2^h}{q'}.
\end{aligned}
\]
L363 supplies
\(c_{\max}<q3^q<q2^{h+1}=2q\,2^h\), leaving strict positive slack.
For \(h'\ge8\), \(h'/q'<2\) gives \(q'\ge5\), while \(q<h'\);
substitution in
\[
M-1-2^{h'-2}=(q'-1)2^{h'-2}-2qq'-1
\]
and \(q\le h'-1\) give the lower bound
\(4\cdot2^{h'-2}-10h'+9>0\) for \(h'\ge8\). Thus \(M>1\) and
\(M-1\ge2^{h'-2}\), hence
\(B_{\rm safe}\ge h'-2\). L261 Theorem A with \(d=0,L=N,X=2^B\)
would require \(2^N\le D2^B+c_{\max}\), exactly the contradiction used.

**3. Theorem U's recurrence and carry bounds survive, but two quantitative
glosses do not.** The denominators of the convergents of \(\beta\) are the
numerators \(h,h',h''\). Since \(h'\le N<h''\), the classical Sturmian
recurrence formula is
\[
 R_\beta(N)=N-1+h''+h'=\Lambda.
\]
Thus every length-\(\Lambda\) factor contains the shifted plateau; no extra
\(N\) letters are needed. For a carry born at a one in position \(j<t\),
1-balance applied to the length-\((t-j)\) block beginning with that one gives
\[
 \#\{\text{ones after }j\}
 \le \lceil(t-j)\beta\rceil-1
 =\lfloor(t-j)\beta\rfloor.
\]
Consequently its normalized contribution is at most
\(3^{\lfloor(t-j)\beta\rfloor}2^{j-t}\le1\). Together with
\(3^{k(t)}\le3\,2^t\), this proves \(x_t\le3x_0+t+1\); the initially
suspect carry sentence is sound.

Deleting \(d\) defects leaves at most \(d+1\) runs and \(L-d\) clean
letters. If \(L\ge(d+1)\Lambda\), then
\((L-d)/(d+1)>\Lambda-1\), so one run has integral length at least
\(\Lambda\). Finally, \(h''=a_{k+2}h'+h\) gives exactly
\[
\Lambda=(2+a_{k+2})h'+2h-3.
\]
These formulas do not imply that the *least* rung serving an arbitrary
intermediate \(b\) has \(h'\sim b\) without an overshoot bound.

## Lot 2 (L584) — strongest attack

The first attack targeted the carry estimate, the plan's likeliest local
failure. Complete factor languages through length 24 supplied 3274 individual
carry terms; none exceeded one after normalization, and the block argument
above explains why. The attack failed.

The next attack replaced the author's six sampled intercepts with complete
factor languages. Exact power-race generation found all \(36\), \(231\), and
\(2106\) factors of lengths \(35\), \(230\), and \(2105\). Every factor
contained the plateau within its \(\Lambda\) letters. Backward parity solving
then found least positive realizers of bit lengths \(9,81,564,25777\) at four
rungs, always above the corresponding \(B_{\rm safe}=8,68,491,24738\).
Stern--Brocot discovery, certified rational bounds for \(\ln 2\), and exact
integer ceiling tests likewise found no counterexample to D+ or C through the
declared caps.

That complete-language attack exposed a real statement error. Direct
substitution into the card's own definitions gives

| rung | \(N\) | \(\Lambda=N+h''+h'-1\) | stated “window” |
|---|---:|---:|---:|
| \((19,12)\) | 82 | 230 | \(312=230+82\) |
| \((84,53)\) | 567 | 2105 | \(2672=2105+567\) |
| \((1054,665)\) | 25779 | 101013 | \(126792=101013+25779\) |

The sentence says the length price is the factor \(\Lambda/N\), and U and
U-prime both quantify windows of length \(\Lambda\), but every displayed
numerator is \(\Lambda+N\). This is not rounding or convention. The frozen
`intercept_uniform.py` explains the error: it checks only that an occurrence
*starts* by position \(\Lambda\), then reports `occ_bound + N`; the recurrence
function instead says the occurrence is already *contained* in
\(\Lambda\) letters. Leg C prints all three identities.

A literature attack found an independent proof gap. The cited
[initial-powers paper](https://www.impan.pl/shop/en/publication/transaction/download/product/82056)
does supply the characteristic initial-power numerator in section 4.2, but
does not state L584's exact minimum-Hamming-\(2\) result over all rational
mid-cell phases. The card says that translation is “proved here,” yet gives
no translation argument and has no proof page. Finite sweeps cannot close
that universal clause.

Concrete falsifiers and coverage tests:

| Leg | Input or mutation |
|---|---|
| Author plateau / verifier A | Change the mid-cell numerator offset from \(-1\) to \(+1\); already \(C(0)\) changes and the endpoint tuple fails. |
| Author ceiling / verifier B | At \((3,2)\), raise the guaranteed ceiling from \(8\) to \(9\); \(D2^9+c_{\max}<2^9\) is false. |
| Author intercept | Place the first target start in \((\Lambda-N,\Lambda]\): its assertion still passes although a length-\(\Lambda\) container does not contain the target. |
| Verifier complete-language leg | Replace \(\Lambda\) by \(N=9\); the printed factor `000100010100010100` avoids the plateau. |
| U-prime pigeonhole | Lower \(L=(d+1)\Lambda\) by one and distribute defects evenly; every clean run can have length at most \(\Lambda-1\). |

Thus the central per-rung exclusion survived the strongest finite and
algebraic attacks, but the statement whole did not.

## Lot 2 (L584) — dependency check

At filing time the parent branch was
`409cdd536f2e4fb1105a7bfa19ef411c499330e0`. A fresh sanctioned read

```sh
git show main.collatz.g2p:math/lemmas.md
```

parsed on unescaped table separators as follows:

```text
id=L261 area=wall          status=proved tier=2 lean=Collatz.L261.claim
id=L320 area=wall          status=proved tier=0
id=L346 area=g2_divergence status=proved tier=0
id=L362 area=g2_divergence status=proved tier=1
id=L363 area=g2_divergence status=proved tier=1
id=L441 area=g2_divergence status=proved tier=1
id=L584 area=g2_divergence status=proved tier=0
```

No row carries `standing: stale`.

- L261 Theorem A is the kill carrier and passes (e) at tier 2.
- L363's rotation-constant bound passes at tier 1.
- L441 and L362 are comparison/scope rows, both tier 1.
- The card says its recurrence input is already imported in L346's lemma
  package and invokes L346 Theorem J3. Under the literal reading that L346
  carries this premise, (e) fails because L346 is tier 0 and is omitted from
  `depends_on`. Under the alternative reading, the card restates the complete
  classical Morse--Hedlund recurrence theorem and L346 merely identifies an
  earlier use; the primary recurrence formula
  \(R_\beta(n)=n-1+q_k+q_{k-1}\) then carries the occurrence step directly and
  L346 is not load-bearing. Both readings are filed as required.
- There is no ambiguity for the scope consequence “band-narrow =
  mechanical by L320(c).” That identification is the sole entailment turning
  U's mechanical-factor kill into the asserted band-narrow door closure.
  L320 is tier 0, is omitted from `depends_on`, and therefore fails (e) for
  the statement whole. Calling it a “plain-text pin” does not make its
  unverified mathematical content definitional.

The external recurrence formula was checked against
[Berthé--Cesaratto--Rotondo--Vallée--Viola, Proposition 2](https://www.irif.fr/~berthe/Articles/mfcs.pdf):
for \(h'\le N<h''\) it gives \(R_\beta(N)=\Lambda\). That check repairs no
corpus-tier failure in the separate L320 consequence.

## Lot 2 (L584) — verdict

**refuted-as-stated**

Three independent defects suffice: the displayed window-price consequence is
arithmetically false, the universal exact all-phase endpoint translation is
asserted without a proof that its cited theorem supplies, and the band-narrow
closure consumes tier-0 L320(c). The fixed-phase plateau, D+ sandwich,
Theorem-C inequality, recurrence-based core of Theorem U, carry bound, and
U-prime pigeonhole nevertheless survived the independent attacks above. This
verdict does not claim a counterexample to that narrower core.

## Lot 3 (L581) — restatement

For the positive shortcut map

\[
 T(x)=
 \begin{cases}
 (3x+1)/2,&x\ \text{odd},\\
 x/2,&x\ \text{even},
 \end{cases}
\]

fix a tail starting at shortcut time \(r\), write \(w_j=x_{r+j}\bmod2\),
\(O(N)=\#\{j<N:w_j=1\}\), and
\(A(N)=3^{O(N)}/2^N\). For a fixed width \(W\), the tame times are
\(T_W=\{N\ge1:A(N)\le2^W\}\). At an endpoint \(N\), L581 counts the earlier
odd times below its multiplier,

\[
 \nu(N)=\#\{j<N:w_j=1,\ A(j)<A(N)\},
 \qquad
 S(N)=\frac{A(N)}3
       \sum_{\substack{j<N\\w_j=1\\A(j)<A(N)}}\frac1{A(j)}.
\]

Its running candidate \(\Psi^{\rm sc}_{r,W}(M)\) is the maximum of \(S(N)\)
over \(N\le M\) in \(T_W\), with zero adjoined.

The main assertion is universal over positive, non-eventually-periodic
integral \(T\)-orbits: if \(T_W\) is infinite, then \(\nu\), hence \(S\), is
unbounded along \(T_{W+1}\), and
\(\Psi^{\rm sc}_{r,W+1}(M)\to\infty\). The increment \(W\mapsto W+1\) is
explicitly load-bearing in the positive-limit case and is not asserted
optimal. The claim says orbit divergence is used only through L326(iii);
all other steps are word or orbit arithmetic.

The additional corollary concerns the intercept-zero mechanical word

\[
 e(n)=\max\{j:3^j\le2^n\}=\lfloor n/\log_2 3\rfloor,\qquad
 w_n=e(n+1)-e(n).
\]

It says this word fires the same escape through record highs while its
multiplier ratio stays bounded, but no infinite positive integral orbit
realizes it: the effective prefix exclusion is assigned to L584 Theorem C
and the tail-level sentence to L362. No H2 cap, width optimality, \(3x-1\)
twin assertion, or advance of L528 is claimed.

## Lot 3 (L581) — checklist

| Audit-checklist item | Finding |
|---|---|
| 1. “Almost all” promoted to “all” | Pass. No density, genericity, or measure input occurs. |
| 2. Induction presupposes termination | Pass. There is no induction on stopping time; every selected time is finite and the recursive high/low selections use two explicitly cofinal sets. |
| 3. Probabilistic or averaging heuristic used as proof | Pass for the main theorem. The mechanical schedule is deterministic. Its finite B3 experiment does, however, overclaim an infinite conclusion under item 7. |
| 4. Circular use of a Collatz-equivalent statement | Pass. L326(iii) is a finite quantitative packing theorem on distinct odd values, not the desired escape statement. |
| 5. Exceptional sets silently dropped | Not applicable. There is no exceptional-set quantifier. |
| 6. Misuse of a \(2\)-adic conjugacy | Pass. The \(2\)-adic point \(1/5\) appears only in the separate capped-stream exhibit; it is not transported to a positive integral orbit. |
| 7. Finite verification presented as an infinite proof | **Fail.** Author B3 checks only \(N\le4096\), then labels \(S\) “unbounded.” No finite prefix can certify infinitely many future records. |
| 8. Convergence in a relaxed or averaged system substituted for orbit convergence | Pass. The main result is proved on one fixed integral orbit. The mechanical word is fenced as a word countermodel and separately subjected to realizability claims. |
| 9. Model-class transport asserted without entailment | Pass for the escape theorem. For the corollary, the word-to-orbit exclusion is not inferred from the word model; it is explicitly assigned to L584/L362 and is therefore judged under (e). |
| 10. Infinite-family uniformity inferred from finitely many instances | **Fail in the evidence contract.** Fourteen shifted records do not prove infinitely many records or an unbounded record mass. An elementary proof exists for the positive-time inventory, but it is absent from the frozen proof. |
| 11. Consequence sentences | **Fail.** “The mechanical word \(w\) ... through its record highs” omits the record index set, while the computation silently replaces \(w\) by a shift; the effective nonrealizability sentence also consumes the failed batch predecessor L584. |
| 12. Sequence quantifier and inventory bounds | **Fail.** With the ordinary inventory beginning at the defined value \(A(0)=1\), the stated unshifted word has no later all-time record. Excluding \(N=0\), or shifting to the first `11`, gives different inventories and neither choice is stated. |
| 13. Reproducibility notes agree with the executable | **Fail.** The evidence advertises “Exact int/Fraction arithmetic,” but `main.py` converts every record mass to `float` and uses those floats in the B3 predicate. It also tests a phase not named on the card. |
| 14. Verdict words are written in full | Pass in the verdict section below. |
| 15. Certified brackets fail loudly | Pass in the surviving interface. Independent leg B replaces the exponential approximation by an exact rational lower certificate and verifies the ninth-powered inequalities. |
| 16. Every evidence leg has a named input that makes it fail | **Fail for author B3.** It is hard-coded to one 4096-letter schedule and has no control capable of falsifying its infinite-record inference. Each independent verifier leg does print a named failing witness or mutation. |

Adjacent evidence-contract checks also fail in two places. First, the proof's
strict inequality \(S(N)>\nu(N)/3\) has an empty-sum counterexample. Second,
the executable's shifted finite schedule is not the corollary's unshifted
infinite sequence. The route/door material was not used to repair either
target clause.

## Lot 3 (L581) — weakest steps

The main escape mechanism survives after one local inequality repair.

1. Let
   \(J=\{j:w_j=1,\ A(j)\le2^W\}=\{j_1<j_2<\cdots\}\) and
   \(a_i=A(j_i)\). A positive integer orbit has infinitely many odd steps:
   an eventually all-even positive tail would be an infinite strictly
   decreasing chain under division by two. From any tame time, all steps up
   to the next odd time halve \(A\), so that odd time is also tame. Thus
   infinite \(T_W\) implies infinite \(J\).
2. The crossing lemma is exact. If \(A(N_1)>2^{W+1}\) and
   \(A(N_2)\le2^W\), take the last \(t<N_2\) with
   \(A(t)>2^{W+1}\). An odd step would multiply by \(3/2\) and remain above
   the upper boundary. Hence \(w_t=0\) and
   \(2^W<A(t+1)\le2^{W+1}\).
3. The bounded positive sequence \(a_i\) has three exhaustive behaviors.
   If it does not converge, endpoints above a fixed \(c_2\) count
   arbitrarily many earlier values below a fixed \(c_1<c_2\). If
   \(a_i\to L>0\), use \(N_i=j_i+1\):
   \(A(N_i)=\tfrac32a_i\le2^{W+1}\), and with
   \(\varepsilon=L/10\),
   \(\tfrac32(L-\varepsilon)>L+\varepsilon\); hence every sufficiently late
   \(N_i\) counts an increasing tail of \(J\). If \(a_i\to0\) and
   \(T_{W+1}\setminus T_W\) is infinite, every sufficiently late endpoint
   in that band counts all earlier \(J\)-points.
4. In the remaining null-limit subcase, non-eventual periodicity makes all
   orbit values distinct. L326(iii), applied after the first odd point,
   gives

   \[
   R_{j_p}\ge
   \frac{3p-5}
        {x_0(10/9)e^{1/3}(3p-2)^{1/9}}\longrightarrow\infty .
   \]

   L325(c)'s two exact factorizations give
   \(A_{t_0}(dt_{j_p})=R_{j_p}\). Rebasing to the original tail multiplies
   by one fixed positive factor, so \(A_r\) has cofinally high values.
   Cofinal \(T_W\) then supplies disjoint high-to-low intervals; the crossing
   lemma puts a distinct point of \(T_{W+1}\setminus T_W\) in each,
   contradicting that this band was finite. This is the sole use of the
   divergent-orbit input.

For each counted term, strictness of \(A(j)<A(N)\) gives
\(A(N)/(3A(j))>1/3\). Therefore the correct universal inequality is

\[
 S(N)\ge\frac{\nu(N)}3,
\]

with strict inequality when \(\nu(N)>0\). This is sufficient: unbounded
\(\nu\) implies unbounded \(S\), and the monotone running maximum then makes
\(\Psi^{\rm sc}_{r,W+1}(M)\to\infty\).

The mechanical clause also has a short *repair under an explicitly
positive-time record inventory*. Put \(\beta=1/\log_2 3\). For \(N>0\),

\[
 A(N)=\frac{3^{\lfloor N\beta\rfloor}}{2^N}
     =3^{-\{N\beta\}}\in(1/3,1).
\]

Irrational rotation gives infinitely many new minima of \(\{N\beta\}\)
among \(N\ge1\), hence infinitely many positive-time record highs of \(A\).
At each such record every earlier odd \(j\) is supercritical, and their
number is \(\lfloor N\beta\rfloor\to\infty\); the ratio is \(<3\).
This proves a nearby precise sentence, but it does not choose that inventory
for the frozen statement or make the shifted finite author computation an
exact reproduction of it.

## Lot 3 (L581) — strongest attack

The strongest direct attack is the record-inventory/phase split, reproduced
by `harness/lot3_l581/leg_c_mechanical.py`.

For the card's exact word, \(A(0)=1\), whereas irrationality of \(\beta\)
gives

\[
 A(N)=3^{-\{N\beta\}}<1\qquad(N\ge1).
\]

Thus, if “record highs” has its ordinary all-time meaning for the already
defined sequence \(A(0),A(1),\ldots\), there are no positive record times at
all, so the claimed record-high carrier is false. If records are instead
taken only over \(N\ge1\), the nearby assertion is true by the derivation
above—but that bound is missing from the card and proof. The frozen
executable makes a third choice: it finds the first consecutive `11`, which
is at shift \(3\), replaces the word by that shift, and initializes
`best = 0`. The independent leg analyzed all three interpretations through
16,384 letters and printed the divergence between them.

The same author leg then converts the exact `Fraction` masses to floats and
accepts “unbounded” when a finite list has at least ten entries, its last
value is ten times the fifth, and exceeds 30. It printed 14 records only.
Those predicates neither quantify over later records nor admit a mutation
that could make the infinite assertion fail. Hence the advertised
exact-arithmetic and infinite-coverage descriptions are both false even
though the displayed finite values happen to be correct.

Independent leg A gives a second, smaller exact falsifier. On the all-zero
length-15 cylinder, whose least positive realization is \(x=2^{15}\), at
\(N=1\)

\[
 \nu(1)=S(1)=0,
\]

contradicting the proof's unqualified \(S>\nu/3\). Its corrected
\(\ge\)-form and strict positive-count form survived all 32,768 cylinders.
The same leg demonstrated that the \(W+1\) width cannot simply be deleted:
for the word beginning `1` at \(W=0\), \(A(0)=1\) but
\(A(1)=3/2>1\).

These attacks do **not** produce a counterexample to the main escape theorem.
The complete three-case proof, the factor-two crossing, L325's clock
factorization, and L326's growing-ratio interface survived the disjoint
exact-arithmetic reproductions.

## Lot 3 (L581) — dependency check

Immediately before filing, the parent tip was
`409cdd536f2e4fb1105a7bfa19ef411c499330e0`. The sanctioned read

```sh
git show main.collatz.g2p:math/lemmas.md
```

gave:

```text
id=L325 status=proved tier=1
id=L326 status=proved tier=1
id=L362 status=proved tier=1
id=L584 status=proved tier=0
```

No row carried a stale marker.

- L325(c) is used exactly for the odd-clock equality
  \(A(dt_p)=R_p\), and its positive-orbit/pairwise-distinct hypotheses are
  satisfied. It passes (e) at tier 1.
- L326(iii) is used only in the null-limit case after non-periodicity has
  supplied pairwise-distinct values. Its lower bound tends to infinity and
  passes (e) at tier 1.
- L362 supplies the tail-level nonrealizability sentence and passes (e) at
  tier 1.
- L584 was tier 0 at the freeze and is batch-internal. The verify contract
  says such a citation satisfies (e) only if the cited claim itself passes
  this report. Lot 2 did not pass as a row whole. On the mandatory
  row-as-unit reading, L581's effective corollary therefore fails (e)
  outright.

The dual clause-local reading is materially different and is also filed.
Lot 2's attacks did not refute Theorem C's fixed-phase cell inequality or
its \(B_{\rm safe}\ge h'-2\) growth; Lot-3 leg C recomputed
\(B_{\rm safe}=8,68,491,24738\) at four rungs. Under that narrower reading,
a fixed realizer of \(W\) would, after one step, realize the excluded block
\(W(1),\ldots,W(N)\), so the effective prefix argument survives. L362
independently supplies the weaker tail conclusion. This clause-local survival
cannot cure the contract's batch rule, and the main escape theorem itself
does not consume L584 at all.

## Lot 3 (L581) — verdict

**refuted-as-stated**

The row whole fails the mandatory batch dependency check because its effective
corollary consumes L584 and Lot 2 did not pass as a row. Independently, its
record-high sentence omits a load-bearing inventory while the evidence changes
the phase, and its evidence falsely describes a finite float-based growth test
as an exact unboundedness verification. The proof also contains the real but
repairable empty-sum error \(S>\nu/3\).

The narrower main theorem—cofinal \(W\)-tameness plus non-periodicity forces
\(\nu\), \(S\), and the running candidate to escape one width up—survived.
This verdict is not a counterexample to that theorem or to the clause-local
core of L584 Theorem C.

## Lot 4 (rung_transfer_break) — restatement

PENDING — the lead's asserted-result enumeration has not been read under the
bounded current plan.

## Lot 4 (rung_transfer_break) — checklist

PENDING — no checklist findings filed.

## Lot 4 (rung_transfer_break) — weakest steps

PENDING — no derivation filed.

## Lot 4 (rung_transfer_break) — strongest attack

PENDING — no attack filed.

## Lot 4 (rung_transfer_break) — dependency check

PENDING — no dependency ruling filed.

## Lot 4 (rung_transfer_break) — verdict

PENDING — no asserted-result outcomes filed.
