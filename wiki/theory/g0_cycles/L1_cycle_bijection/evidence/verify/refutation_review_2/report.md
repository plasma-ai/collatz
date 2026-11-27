---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/report
title: 'L1 Cycle Bijection: Refutation-Charge Review'
desc: |
  Refutation-charge whole-claim review of L1 as frozen at
  2026-11-11T00:19:14Z by a fresh-context session (Claude Opus 5.5): the
  unique-preimage step, the two orbit walks and the consequence sentences
  re-derived; a parity-vector census over 13 maps 3x + k (92 C-cycles,
  104 T-cycles) with six wrong bridges caught; an audit of the author
  evidence with seven mutants and a budget survivor; definitional, zero and
  parenthetical attacks; eight defects D1-D8, none load-bearing; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-11-11T03:01:24Z
updated: 2026-11-11T03:01:24Z
---

# L1 Cycle Bijection: Refutation-Charge Review

## Subject

- **Reviewer.** The reviewer: a fresh-context session running the Claude Opus 5.5 model, working in isolation with the assignment as its only input. The reviewer did not write L1, did not help build its statement, proof or evidence, and had no earlier review context about it.
- **Frozen subject.** The files below, frozen on 2026-11-11 as they stood at 2026-11-11T00:19:14Z (UTC), read from the preparer's extraction:
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_index.md`: the `statement:` field only (lines 13-32 of the card).
  - `wiki/theory/g0_cycles/L1_cycle_bijection/_proof.md`: the whole file.
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/_index.md`: the whole file less the `evidence/verify/` link row and its blank separator (lines 19-25).
  - `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/main.py`: the whole file.
  - `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`: whole files, the required inputs of `main.py`.
- **Examination date.** 2026-11-11 (UTC).
- **Claim scope and convention.** The claim is about maps on the positive integers: the charter map C (x/2 for even x, 3x + 1 for odd x) and the shortcut map T (x/2 for even x, (3x + 1)/2 for odd x). A cycle of a map is a finite nonempty set on which the map restricts to a cyclic permutation. The trivial cycles are {1, 4, 2} for C and {1, 2} for T. The tag `[map: C <-> shortcut T]` names the two maps. The negative-integer extension in the proof's Remark 2 is commentary, not part of the statement.
- **Independent reasoning.** Parts (c) and (d) below. Part (d) also lists the defects found on the claim surfaces.
- **Code.** The code is in this folder, which is to be filed as `wiki/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review_2/`.
  - `cycle_bijection_check.py` is the main independent leg. Rerun it with `python3 cycle_bijection_check.py`. It needs only the standard library, takes no inputs, runs in about 8 s, and exits nonzero on any failure. The output from this examination is in `cycle_bijection_check_output.txt`.
  - `author_harness_audit.py` audits the author's evidence program. Rerun it with `python3 author_harness_audit.py <claim folder>/evidence/main.py`, in an environment where `import tools` provides the four names the author's program imports. In this examination the preparer's import shim over the frozen `tools/core` copies provided them. The leg runs in about 35 s, because one mutant runs to its 30 s timeout. The output from this examination is in `author_harness_audit_output.txt`.

## Independence

- **Separation from authorship.** The reviewer worked in a fresh context with only the assignment as input. No message from the author or anyone else reached the review. There was no web access and no search.
- **Material allowed and read.** The reviewer read the assignment, all eight files of the extraction (`MANIFEST.tsv` and the seven subject files), and the preparer's 22-line import shim, which only re-exports `Checker`, `evidence_parser`, `collatz_c` and `collatz_t` from the frozen copies. The reviewer read nothing in the repository, and no `wiki/standing.md` row (part (e) needs none).
- **Frozen subject unchanged.** The git blob id and byte size of each extracted file, computed locally from the extraction, match the manifest's extracted-bytes columns. All seven files match; no id is copied here. The author's program ran with bytecode writing disabled, and no file under the extraction or the shim folder changed during the review. Mutated copies of `main.py` were written only to temporary directories. So what was assessed is the frozen text of the paths above.
- **Exposure.** At the start, a directory listing of the L1 folder, run together with the first read of the assignment, displayed the names of three files in a preparer folder: `.prep/build_subject.py`, `.prep/build_assignment.py` and `.prep/assignment_template.md`. Only the names were shown. No file in that folder was opened, and the names carry no mathematical content about L1. The session's standing instructions held general coding and writing guidance with no content about L1. No other excluded material reached the review.

## (a) Restatement

Let Z+ = {1, 2, 3, ...}. Define C(x) = x/2 for even x and C(x) = 3x + 1 for odd x. Define T(x) = x/2 for even x and T(x) = (3x + 1)/2 for odd x. Both maps send Z+ into Z+.

A cycle of a map f is a finite nonempty set S ⊆ Z+ such that f maps S onto S and f restricted to S is a single cyclic permutation of all of S. In other words, S is one periodic orbit. The length of S is |S|. The trivial C-cycle is {1, 4, 2} and the trivial T-cycle is {1, 2}. A cycle of a map is nontrivial if it is not that map's trivial cycle.

For a set S, let odd(S) be its set of odd elements and let S* = {3u + 1 : u ∈ odd(S)}. For a C-cycle S, let Phi(S) = S \ S*. For a T-cycle S, let Psi(S) = S ∪ S*. The claim asserts all of the following:

1. For every C-cycle S on Z+, Phi(S) is a T-cycle.
2. For every T-cycle S on Z+, Psi(S) is a C-cycle.
3. Psi(Phi(S)) = S for every C-cycle S, and Phi(Psi(S)) = S for every T-cycle S. So Phi and Psi are mutually inverse bijections between the set of all C-cycles on Z+ and the set of all T-cycles on Z+.
4. Corresponding cycles have the same odd elements: odd(Phi(S)) = odd(S).
5. If a C-cycle S has |S| = p and |odd(S)| = w, then |Phi(S)| = p − w, and Phi(S) has the same w odd elements.
6. The trivial cycles correspond: Phi({1, 4, 2}) = {1, 2} and Psi({1, 2}) = {1, 4, 2}.
7. Consequence: C has a nontrivial cycle on Z+ if and only if T has one.
8. Consequence: for every constant B, every nontrivial T-cycle on Z+ has at least B odd elements if and only if every nontrivial C-cycle on Z+ does.
9. Parenthetical caveat: a threshold on any feature of a cycle other than its odd elements, such as its length, is not guaranteed to carry over this way.

## (b) Checklist verdicts

Canonical failure modes:

| Item | Verdict | Basis |
| --- | --- | --- |
| "Almost all" quietly upgraded to "all" | Not applicable | No density, "almost all" or measure statement appears. Every quantifier ranges over all cycles of a map on Z+, and the proof covers all of them. |
| Induction that presupposes termination | Pass | The proof uses no induction. The walks in steps (1) and (2) run over a finite set fixed by hypothesis, and no orbit is assumed to reach anything. In the evidence code, `t_cycle_from` presupposes periodicity (defect D7), but every real call satisfies that. |
| Probabilistic or averaging heuristics presented as proofs | Not applicable | None appear. |
| Circular use of a statement equivalent to the claim | Pass | The steps use only the cycle definition and arithmetic. Step (3) uses steps (1) and (2), and step (4) uses step (3). Nothing equivalent to the bijection or its consequences is assumed. |
| Exceptional sets dropped from density arguments | Not applicable | There is no density argument. |
| Finite verification cited as more than base-case coverage | Pass | The proof cites no computation. The evidence limits its claims to cycles detected in its search windows. The statement's content about possible nontrivial positive cycles rests on the proof alone. Defects D4-D6 are docstring overstatements about the evidence's own coverage, not about the claim. |
| Convergence of a relaxed or averaged system standing in for the actual objects | Not applicable | No relaxed or averaged system appears. |
| Collatz-specific: 2-adic conjugacy misuse | Not applicable | No 2-adic object or conjugacy is used. All reasoning is about integers. The reviewer's leg computes rational fixed points only to list integer cycles, and checks each one by exact integer iteration. |

Named patterns:

| Item | Verdict | Basis |
| --- | --- | --- |
| Model-class transport instead of entailment | Not applicable | No axiom system or certificate class appears. |
| Uniformity over an infinite family asserted from finitely many instances | Pass | The proof is one argument for an arbitrary cycle. B is arbitrary, and the transfer works cycle by cycle, so no constant depends on a parameter. The evidence is finite and is not cited for uniformity. |
| Extremal claims audited in the claim's own units | Not applicable | The claim has no sharpness, infimum or attainment sentence. The exact identity \|Phi(S)\| = \|S\| − w is checked in its own units (set sizes and odd counts) on every enumerated cycle by `cycle_bijection_check.py`. |
| Consequence sentences are claim surfaces | Pass | Each consequence was attacked on its own. (i) The equivalence "no nontrivial T-cycles iff no nontrivial C-cycles" needs Phi to send nontrivial cycles only to nontrivial ones. That follows because Phi(S) = {1, 2} forces S = Psi({1, 2}) = {1, 4, 2}, by steps (3) and (4). It holds. (ii) The B-threshold equivalence needs equal odd sets plus the restriction to nontrivial cycles. It holds for every real B, integer or not, including B ≤ 1, where both sides are true. (iii) The parenthetical makes sense only as "the correspondence does not carry such thresholds across", and it is true in that reading (D8). |
| Carry hypotheses actually used by a quantified argument | Pass | The argument uses finiteness, the single-orbit property and nonzero elements. The definition supplies the first two, and the domain Z+ supplies the third. Remark 2's negative-integer extension silently relies on the strict reading of "cyclic permutation" (D3). |
| A composition inherits its unproved premises | Not applicable | No other claim is consumed (part (e)). |
| Reproducibility notes are claims | Pass | The index line `python3 main.py` (and `--quick`) was run from the evidence folder with the frozen `tools` copies importable. Both modes exited 0 with "ALL CHECKS PASS (23 checks)". The docstring's runtime note "< 1 s" held: 0.13 s (quick) and 0.54 s (full) here. The rerun line does not say how `tools` becomes importable. The extraction needed the preparer's shim for that; this is an unstated environment detail, not a mismatch. The docstring's coverage sentences are audited in D4-D6. |
| Verifier quotations are claims | Not applicable to the reviewer | The subject carries no verifier quotation, because the `verify/` row was cut. This check belongs to the grader. |
| Verdict words spelled in full | Pass | This report writes refutation-failed in full. |
| Certified-bracket functions fail loudly | Not applicable as stated | No numeric bracket or enclosure appears. A related step-cap issue exists: the sweeps skip starts silently at the cap (D5), and the cycle tracer has no cap (D7). Neither affects the actual run. |
| A harness leg with no failing input is decoration | Pass, with notes | Every author leg has a failing input, demonstrated by `author_harness_audit.py`. The fixture and census legs fail under a wrong charter or shortcut step. The bridge legs fail under a wrong Psi insertion (value or position) or a wrong Phi deletion. The C-sweep leg fails when Phi deletes nothing. The trivial-Phi leg hard-codes D = {3·1 + 1} instead of computing it, but it fails when D is wrong. The census legs ("exactly the four known cycles") test a census that L1 does not claim: they fail on a new cycle, not on a broken bridge. The mutation leg is weaker than its docstring says (D4). The reviewer's own leg catches each of six wrong bridges. |
| A gate that reads caches instead of re-running is defective | Pass | `main.py` reads no file and recomputes everything, and there is no `assets/` folder. |

The two neighboring disciplines:

- **Correlated samples.** The evidence draws no statistical inference. Its 40,000 sweep starts collapse to four cycles, so the bridge is exercised on four cycles of L1's maps, only one of them positive. The reviewer's family check is likewise a complete census, not a sample: 92 C-cycles and 104 T-cycles over 13 maps, 37 of the C-cycles positive. It is not used for inference.
- **Coverage under the evidence contract.** The computation covers the bridge only on the cycles it finds. It supports the statement as a check of the construction, and the proof carries the universal content. This matches how the evidence index describes the evidence.

## (c) Weakest steps, re-derived

**1. Phi(S) is closed under T (proof step 1).** This is the only step where a counterexample could hide. Let S be a C-cycle. Because C restricted to S is a bijection of S, every element of S has exactly one C-preimage in S. Take x ∈ S \ S*.

- If x is even, then T(x) = x/2 = C(x) ∈ S. Suppose C(x) ∈ S*. Then C(x) = 3u + 1 = C(u) for some odd u ∈ S, and u ≠ x because their parities differ. That gives C(x) two preimages in S, a contradiction.
- If x is odd, then C(x) = 3x + 1 ∈ S is even, so T(x) = (3x + 1)/2 = C(3x + 1) ∈ S. Suppose T(x) ∈ S*. Then T(x) = C(u) for some odd u ∈ S, while also T(x) = C(3x + 1) with 3x + 1 even. Again T(x) has two distinct preimages in S, a contradiction.

So T maps S \ S* into itself. Two cases exhaust the parities, and the argument uses only closure and injectivity of C on S, both part of the definition of a cycle. The step is sound.

**2. Phi(S) is one T-orbit of length p − w; Psi(S) is one C-orbit of length p + w (proof steps 1 and 2).**

- *Phi side.* List S in C-order as x_0, ..., x_{p−1}. S has an odd element: if every element were even, then x_0 = C^p(x_0) = x_0 / 2^p with x_0 ≥ 1, which forces p = 0. No two odd elements are consecutive, because C of an odd number is even. If x_i is even, T(x_i) = x_{i+1}. If x_i is odd, x_{i+1} = 3x_i + 1 ∈ S* is deleted and T(x_i) = x_{i+2}. Step 1 shows that x_{i+1} (even case) or x_{i+2} (odd case) survives. So T sends each survivor to the next survivor in the cyclic C-order. A "next element" map on a nonempty finite cyclically ordered set is one cyclic permutation. The map u ↦ 3u + 1 is injective and S* ⊆ S, so |S*| = w and |S \ S*| = p − w. Deletion removes only even numbers, so the odd elements are unchanged.
- *Psi side.* Let S be a T-cycle with p elements, w of them odd. S and S* are disjoint: if 3u + 1 ∈ S for an odd u ∈ S, then T(3u + 1) = (3u + 1)/2 = T(u) with 3u + 1 ≠ u, which contradicts injectivity of T on S. From any y_0 ∈ S, C walks y_0, [3y_0 + 1], y_1, [3y_1 + 1], ..., where the bracketed term appears only after an odd element. This holds because C(y) = T(y) for even y, C(y) = 3y + 1 for odd y, and C(3y + 1) = T(y). The walk returns to y_0 after p + w steps. Its terms are pairwise distinct (S distinct, S* distinct by injectivity, S ∩ S* = ∅) and exhaust S ∪ S*. So C restricted to S ∪ S* is one cycle of length p + w, with the same odd elements.
- *Inverses (step 3).* Both maps preserve odd elements, so the starred set is the same before and after. Then Psi(Phi(S)) = (S \ S*) ∪ S* = S because S* ⊆ S, and Phi(Psi(S)) = (S ∪ S*) \ S* = S because S ∩ S* = ∅.

The step is sound.

**3. The consequence sentences (proof step 4).** Phi({1, 4, 2}) = {1, 4, 2} \ {4} = {1, 2}. If Phi(S) = {1, 2}, then S = Psi({1, 2}) = {1, 4, 2}, so Phi restricts to a bijection from nontrivial C-cycles to nontrivial T-cycles, and Psi is its inverse. One set of nontrivial cycles is empty exactly when the other is. Now suppose every nontrivial T-cycle has at least B odd elements, and let S be a nontrivial C-cycle. Phi(S) is a nontrivial T-cycle with odd(Phi(S)) = odd(S), so S has at least B odd elements. The converse uses Psi. Nothing depends on B being an integer or positive. The step is sound.

## (d) Strongest attack

**The strongest attack was on the unique-preimage step, and it failed.** The statement fails only if (i) some C-cycle S has T(S \ S*) ⊄ S \ S*, or the survivors split into several T-orbits, or (ii) for some T-cycle S, S ∪ S* is not one C-orbit. Case (i) needs an element of S with two C-preimages in S. Case (ii) needs some 3u + 1 to lie in S for an odd u ∈ S, or the walk to repeat. Each violates bijectivity of the map on its cycle, and the definition rules that out. The case split by parity is exhaustive. The one side condition, x_0 ≠ 0 in the halving argument, holds on Z+. The algebraic attack therefore found no gap.

L1's own maps have only one known positive cycle, so the reviewer also attacked computationally where the proof's mechanism can be exercised on many nontrivial cycles:

- **A census instead of a sweep.** `cycle_bijection_check.py` lists every integer cycle of bounded period. It walks parity vectors, solves for the unique rational fixed point of each vector's affine map, and keeps only integer points that reproduce the vector under exact iteration. The author's program instead sweeps a window of starting values. The leg treats Phi and Psi as plain set operations and tests "is a cycle" as a set predicate (one orbit covering the set), independent of any traversal order.
- **The 3x + k family.** The leg runs on 13 maps 3x + k with k odd (k = −1, 1, 3, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31), on both signs, with periods up to 25 for k = 1, 22 for k = −1 and k = 5, and 20 otherwise. The proof's argument applies word for word to every odd k (3u + k is even for odd u, T(u) = C(C(u)), unique preimages). L1 is the case k = 1. The map 3x − 1 on Z+ is the mirror image (x ↦ −x) of L1's maps on the negative integers. Its positive cycles include one with C-length 18 and 7 odd elements.
- **Result.** For each k, every C-cycle and every T-cycle satisfied every obligation in claims 1-5 of part (a). Phi was an exact bijection from the complete C-census of period ≤ M onto the complete T-census slice {G : |G| + w(G) ≤ M}. For k = 1 the census is exactly {1, 4, 2} / {1, 2}, the cycles through −1, −5 and −17, and {0}. An independent start sweep over [−3000, 3000] found no cycle that the enumerator missed. Six wrong versions of Phi or Psi were each caught.
- **Why the attack failed.** The proof is correct. The structure the attack targets cannot exist.

**Other attacks.**

- **Definitional attack.** Some authors call a permutation "cyclic" if it is one cycle plus fixed points. Under that loose reading, S = {−1, −5, −7, −10} counts as a T-"cycle", because T fixes −1 and permutes −5 → −7 → −10 → −5. But Psi(S) = S ∪ {−2, −14, −20} splits under C into the cycles (−1 −2) and (−5 −14 −7 −20 −10). So Remark 2 needs the strict reading. The attack does not reach the statement: on Z+ neither map has a fixed point (x/2 = x, 3x + 1 = x and (3x + 1)/2 = x have no positive solution), so the two readings coincide. The proof's C-order indexing also fixes the strict reading.
- **Zero.** On all of Z, {0} is a cycle of both maps with no odd element, and step (1)'s sub-claim "some element is odd" fails for it. Zero lies outside the statement's domain, so the attack does not reach the statement. It does sharpen Remark 2 (D3).
- **Attacks on the consequence sentences.**
  - The equivalence and the B-threshold sentence held (part (c), step 3).
  - For the parenthetical, a factual reading ("some threshold of this kind fails on Z+") cannot be the intended one. If no nontrivial cycle exists, every such threshold holds vacuously for both maps. So that reading would assert that a nontrivial cycle exists. The coherent reading is that the correspondence does not carry such thresholds across, and that reading is true.
  - Lengths shift by w ≥ 1. Witnesses: the C-cycle through −5 has length 5 and its T-partner has length 3. For 3x + 5 on Z+, the corresponding (C-length, T-length) pairs are (3, 2), (4, 3), (8, 5) and (8, 5).
  - Some thresholds not phrased in terms of odd elements do carry across. A lower bound on a cycle's smallest element is one, because on Z+ the minimum of a cycle is odd under either map: if the minimum were even, half of it would be a smaller element. That is consistent with "need not" and does not refute it.
- **Attacks on the evidence surfaces.** Seven mutants of `main.py` (wrong Psi value, Psi inserted before instead of after, wrong bridge-side Phi, C-sweep Phi deleting nothing, wrong charter step, wrong shortcut step, wrong trivial D) were all caught. Six exited 1. The wrong shortcut step made the program loop forever (D7). A budget mutant stayed green (D5). Headroom was then measured independently: every start in [−20000, 20000] \ {0} repeats a value within 187 shortcut steps or 297 charter steps, against the program's cap of 1000.

**Defects found on claim surfaces.** None of these bears load. None affects the statement or the validity of steps (1)-(4). Each should be corrected in place.

- **D1. Proof Remark 1.** "a C-cycle of length p with w odd elements is a T-cycle of length p − w" is false read literally under the statement's own definition of a cycle. Witness: {1, 4, 2} is a C-cycle (p = 3, w = 1) but not a T-cycle, because T(4) = 2 = T(1), so T does not permute {1, 4, 2}. The statement itself words this correctly: such a cycle *corresponds* (under Phi) to a T-cycle of length p − w. The remark comes after the QED and nothing uses it.
- **D2. Proof preamble and page description.** "Every element of a cycle has exactly one f-preimage inside the cycle -- the only fact used below" and the description's "from the single fact ..." overstate. The proof also uses:
  - that f maps the cycle onto itself as one orbit (the C-order indexing in step (1), the walk in step (2));
  - that 3u + 1 is even for odd u;
  - that u ↦ 3u + 1 is injective;
  - that elements are nonzero (step (1)'s halving argument).

  All of these come from the definitions or elementary arithmetic, so no step is unsupported. Only the description of the proof is inaccurate.

- **D3. Proof Remark 2.** "Nothing above uses positivity. The construction and all four steps work verbatim for cycles on the negative integers" is true of steps (1)-(3) under the strict cycle definition. Three caveats:
  - step (1) uses x ≠ 0 rather than positivity (see the zero attack above);
  - step (4) is about the positive trivial cycles and has no negative-integer content;
  - the extension depends on the strict reading of "cyclic permutation" (see the definitional attack).

  A safer wording: "uses only that elements are nonzero; steps (1)-(3) hold verbatim for cycles on the negative integers."

- **D4. Evidence docstring, item 5.** "Proving the harness detects a wrong bridge" overstates one mutant. Inserting 3u − 1 into [1, 2] gives the list [1, 2, 2], which the duplicate-element guard rejects before any map step is compared. In substance the claim is true: the seven further mutants in `author_harness_audit.py` were all caught.
- **D5. Evidence docstring, item 3; `find_cycles_in_range` and `find_c_cycles_in_range`.** Starts that use up the 1000-step budget are skipped without trace. The docstring says "exhaustion is data", but no such data is reported. As a result, the census check cannot tell a complete sweep from a mostly skipped one. With the budget cut to 20, the program stays green while 2985 of the 4000 quick-sweep starts never repeat a value. The actual run skips nothing (headroom 187 and 297 steps against a cap of 1000). So "every cycle in the searched range" is true for the program as written, but the program does not show it.
- **D6. Evidence docstring, item 4.** "Surjectivity of Psi onto C-cycles is checked directly" overstates what the code does. The code never computes Psi(Phi(S)) for a C-census cycle S. It checks that each Phi(S) is a T-cycle and that the four images have the four T-census minima. Surjectivity follows by one inference that is not in the code: Psi(Phi(S)) is a C-cycle (by the T-side bridge check), it contains Phi(S) ⊆ S, and two C-cycles that share an element are equal. The claim is true, but it is not checked directly.
- **D7. Evidence code, `t_cycle_from`.** The function has no step cap and does not check its stated precondition ("x0 must be periodic"). With a wrong shortcut step, the program loops forever instead of failing: the mutant ran past the 30 s timeout. Every call in the unmodified program satisfies the precondition, so the green result stands.
- **D8. Statement parenthetical.** As explained under the consequence attacks, only the reading "this correspondence does not carry such thresholds across" is coherent, and it is true. A wording such as "is not carried across by this correspondence" would remove the ambiguity.

## (e) Dependencies

No claim is consumed as a premise. The reviewer derived this from the frozen bytes:

- The statement field cites no other claim and no library result.
- Proof steps (1)-(4), the QED sentence and Remarks 1 and 2 cite none. The only claim id in the extracted files is L1 itself.
- The evidence program imports four names from the repository's `tools` package. All were read in full in the extraction. `Checker` accumulates named checks and returns the exit code. `evidence_parser` builds the argument parser. `collatz_c` and `collatz_t` are C and T restricted to positive inputs. This is code, not a ledger row.
- No other claim's definitional material is used: the statement defines its maps, cycles and trivial cycles itself.

Dependency reading used: no consumed claim, so no ledger row was read. Recorded 2026-11-11 (UTC). This confirms the assignment's empty premise list, and there is no assignment defect to report.

## Verdict

**refutation-failed.** The claimed proof survives the commissioned attacks under the full contract. Its one nontrivial inference, the unique-preimage step, is valid. The consequence sentences follow. An independent census by a structurally different route, across thirteen 3x + k analogues, found no failure. Defects D1-D8 are wording and evidence-quality corrections. None of them is a counterexample to the statement or a gap in proof steps (1)-(4).
