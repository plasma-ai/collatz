---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/report
desc: |
  The retained lot-1 record of the pooled fresh-context verification that
  carries L571's tier: restatement, checklist, weakest steps, strongest
  attack, dependency check and verdict (refutation-failed) reproduced
  verbatim from the report at commit 50226448, with its source,
  shared-section pointers, historical-path note and the attribution
  exactly as the report records it.
tags: []
sources: []
created: 2026-09-09T05:26:58Z
updated: 2026-09-09T05:26:58Z
---

# theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/report

Retained lot 1 of the four-lot pooled fresh-context verification report of
the independent verification node, recorded at commit 50226448 — the report
the card's Tier 1 paragraph cites, charged to refute L571 frozen at the pin
below. The lot's own sections — restatement, checklist, weakest steps,
strongest attack, dependency check, verdict — are reproduced below verbatim
apart from two disclosed substitutions, recorded under Source.

**Source.** Commit `50226448d37e831c855005480698a6a1ca3bf7a4` (2026-07-30), the
tracked runtime record `REPORT.md` of the independent verification node, blob
`3f241806047c4acf76091f2ed453be671f1282ee`. Commit
`c38df5acb4c6030d2f47bd8c6b657f8bbabbbcb2` (2026-09-04) removed the runtime
records from the tree, and the report never had a home in the corpus proper
(theory, research, library), which is why it is filed here. The original is
1291 lines and is read from the repository history with
`git cat-file -p 3f241806047c4acf76091f2ed453be671f1282ee`. Its exact bytes
are preserved as the archive
`evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md.gz` beside the
readable copy `evidence/verify/assets/verify_g2p_pool3_REPORT_50226448.md`,
which differs from it by the disclosed substitutions its index records; both
sit under
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/_index|L571's
verification home, the first lot's claim, whose index records the provenance
and those substitutions]]. The substitutions touch the header's vehicle and
branch lines, the shared Independence and Harness index sections, and the
dependency-check ledger reads. The lot sections below reproduce lines
311–500 of the original byte for byte except at two points. The line break
inside the hyphenated word at the end of original line 337
(`upper-natural-` / `density-zero`) is removed, rejoining lines 337 and 338,
because the wiki linter rejects a hyphenated word split across lines. In the
dependency check's `git show` command (original line 474) the author branch
name is replaced by the commit the branch stood at when the lot was filed,
`409cdd536f2e4fb1105a7bfa19ef411c499330e0`, which the report's Independence
section records as the parent's most recent advance, so that the command
replays from the repository history; it prints the same row. The readable
copy carries the same resolution at that line, so the sections below differ
from it only at the rejoined line break. No other character differs.

**Shared sections.** The report's subject block (pinned commit, verification
order, per-lot frozen read sets), its `## Independence` section (lines
54–119: committed base with no merge, invariant merge-base at the pin,
`git archive` extraction with every target blob matched, no subscriptions,
empty inbox) and its `## Harness index` (lines 120–310: every preserved leg
with its rerun command and printed result) are shared by all four lots and
apply to this lot. They are retained in the preserved original and are not
repeated here. Harness items 1–3 are this lot's three legs; they are adopted
beside this page as `predicate_census.py`, `reverse_word_affine.py` and
`farkas_survival.py`, with their run commands and route relation to the
author evidence in the README.

**Frozen subject.** Pin `bfee10d38d829b5326df0e757213070aea9bde8d`;
verification order L571, L584, L581, then the `rung_transfer_break` lead.
The Independence section records that the 15 files of L571 and L167
extracted from the pin all matched their Git blobs.
Frozen pages and code read for this lot, quoted verbatim from the subject
block:

- `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md`
- `math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md`
- `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/_index.md`
- `math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py`
- `math/g0_cycles/L167_marf_no_decrease_certificate/_index.md`
- `math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md`

**Historical paths.** Paths inside the report are kept verbatim and refer to
the tree at the pinned commit, not to the present layout: `math/<area>/…` is
now `collatz/theory/<area>/…` for claim rows and `collatz/research/…` for
leads; `harness/…` and `tmp/execute/…` name files of the verification node's
own runtime directory at commit 50226448, written `<verify-node>/` in the
readable copy; the dependency check's ledger read is the author branch's
`math/lemmas.md` as it stood at filing time, commit 409cdd53 (see Source). No
path has been repointed, so the audited subject is unchanged.

**Attribution, as the report records it.** The report identifies the
reviewer only as the independent verification node, by its branch name
(written `<verify-node>` in the readable copy); its prose is first person
and names no person, model, or seat beyond that name. It names no grader
and contains no grading section. The card's sentence that
the commissioning node's review seat graded this record and adjudicated the
move is the card's own record, not the report's. Nothing is added here.

**Verdict of this lot.** **refutation-failed** — the whole pinned
statement, limited to its witnessed inventory and explicit fences, as the
verdict section below states.

## Lot 1 (L571) sections, verbatim (lines 311–500 of the original; one line wrap rejoined, one branch name resolved)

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

Every such AP retains arbitrarily large members outside an upper-natural-density-zero set. Negation transports the layers to the \(3x-1\) twin. For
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
git show 409cdd536f2e4fb1105a7bfa19ef411c499330e0:math/lemmas.md | awk -F'|' '$2 ~ /^ L167 $/ {for (i=2;i<=7;i++) {gsub(/^ +| +$/, "", $i)}; printf "id=%s area=%s status=%s tier=%s lean=%s\n", $2,$4,$5,$6,$7}'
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
