# Frozen adversarial verification report

- **Vehicle:** `main.collatz.g2p.verify_g2p_pool3`
- **Branch:** `main.collatz.g2p.verify_g2p_pool3`
- **Pinned commit:** `bfee10d38d829b5326df0e757213070aea9bde8d`
- **Verification order:** L571 first; L584, L581, and the
  `rung_transfer_break` lead remain pending. When reached, L584 precedes L581
  because L581's corollary consumes L584 Theorem C.
- **Frozen pages/code read for Lot 1:**
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/_index.md`
  - `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md`
  - `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md`

Every listed artifact was extracted with `git archive` from the pin. No target
file was read from a working tree. L167 was read only to audit the one
load-bearing import that L571 declares.

## Independence

1. **Committed base/no merge.** At the pre-filing snapshot,
   `git status --short --branch` printed the branch header and only
   `?? .fractal/main.collatz.g2p.verify_g2p_pool3/`; there was no tracked
   project diff. `git rev-parse -q --verify MERGE_HEAD` printed no object and
   the explicit wrapper printed `MERGE_HEAD=NONE`.
   `git log --merges main.collatz.g2p..HEAD` printed no commit. The node seed is
   the spawner-created, as-yet-uncommitted verification surface; no `math/`,
   `wiki/`, `helm/`, `lean/`, or `tools/` path changed.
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

The PREPARE template also contained the older resolving ancestor
`f372071c8d662b6387106d16d5453362d52dcf81`. The mission, `HEAD`, the
merge-base, and the quoted card text all select `bfee10d3...`; every lot read
used that mission pin. This stale template fill did not alter the freeze.

**Subscription independence.** The first PLAN check and both EXECUTE checks of
`fractal radio subs --json` printed `[]`. Nothing was auto-wired and this node
has subscribed to no channel.

**Inbox UUID log.** Passive metadata listings at PLAN, EXECUTE start, and
immediately before filing each printed `0 unread (0 total)` and `[]`. There are
no UUIDs to log. No inbox body, feed, sibling report, author plan, or author
memory was opened.

## Harness index

All three preserved legs bind themselves to a named frozen Git blob before
running. They use Python integers and `fractions.Fraction` only; no claim value
uses floating point.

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

PENDING — not read or verified under the bounded current plan.

## Lot 2 (L584) — checklist

PENDING — no checklist findings filed.

## Lot 2 (L584) — weakest steps

PENDING — no derivation filed.

## Lot 2 (L584) — strongest attack

PENDING — no attack filed.

## Lot 2 (L584) — dependency check

PENDING — no dependency ruling filed.

## Lot 2 (L584) — verdict

PENDING — no outcome filed.

## Lot 3 (L581) — restatement

PENDING — not read or verified under the bounded current plan.

## Lot 3 (L581) — checklist

PENDING — no checklist findings filed.

## Lot 3 (L581) — weakest steps

PENDING — no derivation filed.

## Lot 3 (L581) — strongest attack

PENDING — no attack filed.

## Lot 3 (L581) — dependency check

PENDING — awaits the prior L584 lot as well as its live external rows.

## Lot 3 (L581) — verdict

PENDING — no outcome filed.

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
