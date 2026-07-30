---
name: report
desc: Independent frozen-artifact verification report for the G1 five-row docket.
tags: []
sources: []
created: 2026-07-30T03:48:09Z
updated: 2026-07-30T03:51:28Z
---

# report

## Header

- **Verify vehicle:** `main.collatz.g1.verify_mint_wave_a`.
- **Vehicle branch:** `main.collatz.g1.verify_mint_wave_a`.
- **Judged branch:** `main.collatz.g1`.
- **Pinned commit:** `70354aa19b6aa4987e52373e1a79f5f6dce4df49`.
- **Read discipline:** committed bytes were extracted with `git archive` from
  the pin into the vehicle's scratch tree. No judged page was read from the
  working tree.
- **Frozen docket roots:**
  - `math/g1_tower/L591_linear_forms_import_row/`: `_index.md`,
    `evidence/_index.md`, `evidence/main.py`,
    `evidence/assets/SHA256SUMS`, and `evidence/results.json`.
  - `math/g1_tower/L592_moving_threshold_bridge_height/`: `_index.md`,
    `_proof.md`, and `evidence/` (pending adjudication).
  - `math/g1_tower/L593_first_attainer_financing_law/`: `_index.md` and
    `evidence/` (pending adjudication).
  - `math/g1_tower/L598_nonincreasing_bank_trio/`: `_index.md`, `_proof.md`,
    and `evidence/` (pending adjudication).
  - `math/g1_tower/L597_saturated_flat_family/`: `_index.md`, `_proof.md`,
    and `evidence/` (pending adjudication).
  - `math/lemmas.md` for pinned context; `main.collatz.g1:math/lemmas.md`
    for the sanctioned live dependency read.
- **Verifier harness:** `.fractal/main.collatz.g1.verify_mint_wave_a/harness/`.
  Its exact-arithmetic and disjointness contract is
  `.fractal/main.collatz.g1.verify_mint_wave_a/harness/README.md`.

The current filing adjudicates L591 only. The remaining rows retain their
binding docket positions below and are not silently omitted.

## Independence

The filing-time isolation command output is preserved verbatim at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L591_independence_filing.txt`.

1. **Worktree and merge isolation.** `git status --short` printed only this
   verifier's own seed directory, awaiting its authorized commit; there was no
   modification outside that scope. `.git/MERGE_HEAD` was absent, and
   `git log --merges main.collatz.g1..HEAD` printed no merge commit.
2. **Merge base.** `git merge-base HEAD main.collatz.g1` printed
   `70354aa19b6aa4987e52373e1a79f5f6dce4df49`, unchanged from the initial
   isolation baseline and equal to the frozen pin. `HEAD` printed the same
   hash.
3. **Pin resolution.** `git cat-file -t` identified the pinned object as a
   commit.
4. **Frozen read route.** `git archive` at that pin listed the exact L591
   `_index.md` and evidence tree. The judged copy was the archive extraction,
   not the working tree.

`fractal radio subs --json` printed `[]`; no subscription was created.
The sealed inbox contained only unread UUID `89CBF5E6`, from commissioning
parent `main.collatz.g1`, priority 6, subject
`Commissioning: docket #2A (L591,L592,L593,L598,L597) @ pin 70354aa1`.
No inbox body was opened.

Before any PDF was read, the pinned `SHA256SUMS` manifest was obtained with
`git show` and checked in two-space form. All three lines printed `OK`:

- `arxiv_1707.07229v1.pdf`:
  `9af6c7636eed929d8e24008d2969da3718ed53cf7091daf15d09dd7dd585dcef`;
- `de_weger_1989_cwi_tract_65.pdf`:
  `581a3632f6b2467282bc912dc3d1a6ee651d3df011fe0e50518487e21e38499c`;
- `bugeaud_laurent_1996_padic_distance_powers.pdf`:
  `6eb97121480918ce93b957d26e6f2817779478aecc7debe17c5551f9de1a7318`.

The command and printed output are at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L591_source_authentication.txt`.

## L591 (a) Restatement

L591 has three imported theorem faces and three derived consumer interfaces.

1. **Archimedean face.** For a nonzero multiplicative form in \(l\) algebraic
   numbers, the Ddamulira--Luca--Rakotomalala quotation of Matveev gives
   (A.1), with integer \(A_j\) above the stated height/logarithm floors and
   first-power dependence on \(\log(eD_0)\). In the rational \(l=2,3\)
   cases the row derives additive bounds (A.2)--(A.4), deliberately retaining
   integer \(A_j\)'s. Its three-log specialization controls
   \[
   r\log 3-s\log 2-\log(b/a)
   \]
   for distinct coprime positive odd endpoints.
2. **General two-adic face.** De Weger's Lemma 2.6 supplies (B.2) under all
   printed valuation, Kummer-degree, coefficient-order, and nonvanishing
   hypotheses. The row reproduces the full printed constant table. Its
   displayed specialization (B.3) uses the \(56e/15\) branch only for
   \(2\le n\le7\); the card annotation expressly replaces it by \(8e/3\)
   and \(C_1(2,n)=2770008\) at \(n\ge8\).
3. **Sharper two-log two-adic face.** Bugeaud--Laurent Theorem 3 supplies
   (C.1) for multiplicatively independent units. The row specializes it to
   \(v_2(3^dm-1)\) in (C.2) and closes the dependent \(m=3^r\) face by exact
   LTE in (C.3).

Interface C1 is the explicit archimedean bridge lower bound (I.1)--(I.2).
Interface C2 consists of the rider-free squared-log two-log cap and the
first-\(\log B\) de Weger alternative with all of its riders retained.
Interface C3 claims an effective finite ceiling for every fixed positive
type
\[
2^a\mu=3^b\mu'+c
\]
by combining (I.6)--(I.8) with the independent two-adic ceiling (I.9).
The statement ends with a five-item ledger purporting to close every
vanishing or dependent face.

The two commissioned annotations say, respectively, that the \(21/10\)
coefficient-conversion bound is tightest at \(B=1\), with margin about
\(0.0014\), and that (B.3) is only the \(n\le7\) branch.

## L591 (b) Checklist

The following labels reproduce every canonical mode and named pattern in the
governing checklist.

- **"almost all" quietly upgraded to "all": not-applicable.** No density or
  almost-everywhere premise occurs. Universal source theorems retain their
  printed hypotheses.
- **induction that presupposes termination: not-applicable.** No orbit
  termination induction is used.
- **probabilistic or averaging heuristics presented as proofs: not-applicable.**
  Every asserted bound is imported from a named theorem or
  derived deterministically.
- **circular use of a statement equivalent to Collatz: not-applicable.**
  The imported results are Diophantine inequalities and no Collatz
  conclusion is assumed.
- **exceptional sets dropped from density arguments: not-applicable.** There
  is no density argument.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers: no defect found.**
  The two-adic theorems are applied to explicit rational
  odd units and integer exponents; no shift-space conclusion is transported
  to integer orbits.
- **finite verification (~2^71) cited as more than base-case coverage: no defect found.**
  The card says explicitly that finite evidence does not
  verify the imported theorems. The author and verifier computations check
  transcription, algebra, brackets, and finite stress inputs only.
- **convergence of a relaxed or averaged system standing in for the actual orbit: not-applicable.**
  No relaxed dynamics appears.
- **Model-class transport instead of entailment: not-applicable.** L591 does
  not classify an axiom extension or claim novelty from a shared model class.
- **Uniformity over an infinite family asserted from finitely many instances: no defect found.**
  The de Weger branches are separated at \(n=8\), source
  constants retain their \(n,q,V_j\) dependence, and the annotation prevents
  (B.3) from being read uniformly beyond \(n=7\). The deliberately uniform
  replacement went red in the verifier harness.
- **Consequence sentences are claim surfaces: refuting defect found.**
  Degenerate-ledger item 5 says that, at \(c=0\), a fixed type can have an
  infinite affine family. For fixed \(\mu,\mu'\), two exponent pairs imply
  \(2^{a-a'}=3^{b-b'}\), hence are equal. There is at most one pair.
- **Sequence quantifiers carry inventory bounds in the claim text: not-applicable.**
  L591 has no claim over an orbit-position inventory. Its
  infinite algebraic families are fenced directly by theorem hypotheses.
- **Reproducibility notes are claims: no defect found.** From the archive
  extraction, `python3 main.py` printed all 23 `PASS` lines and exit 0.
  The stronger `--frozen` run additionally printed
  `PASS source_sha256_pins` and exit 0. Full output is preserved in
  `harness/logs/L591_evidence_rerun.txt` and
  `harness/logs/L591_evidence_frozen_rerun.txt`.
- **Verdict words spelled in full: no defect found in this report.** The
  verdict below uses the required full word.
- **Certified-bracket functions fail loudly: no defect found.** The author's
  exact brackets and the verifier's disjoint inverse-exp brackets raise on
  cap exhaustion. The verifier independently certifies
  \[
  0.001387711331890
  <\frac{21}{10}-(1+\log3)
  <0.001387711331891.
  \]
- **A harness leg with no failing input is decoration: no defect found.**
  The source leg fails first at
  \(N=50,k=1,m=2^{50}-1\) under `--mutate height_factor2`; the interface leg
  fails at \(N=50,k=5,m=2^{50}-5,O=3654389\), where
  \(v_2(3^Om-1)=27\), under `--mutate fake_cap10`. The \(n=8\) false-uniform
  branch also fails under `--mutate yu_uniform`.

## L591 (c) Weakest steps

1. **Source transcription and branch conditions.** Rendered PDF pages, rather
   than OCR text alone, were checked against every displayed hypothesis and
   factor. Substitution of \(l=2,3\) in
   \(1.4\cdot30^{l+3}l^{4.5}\) gives exactly \(K_2,K_3\). De Weger's
   \(B_0,B_n,B',B,W\), Kummer condition, coefficient-order condition, all
   21 table entries, and both terminal factors in (B.2) agree with the
   print. At \(p=2,d=e_P=f_P=1\), the remaining power is
   \(3^n(\log2)^{-(n+2)}\); \(56e/15\) applies only through \(n=7\).
   Bugeaud--Laurent's coefficient \(24pg/(p-1)\), \(D^4\), squared maximum,
   height factors, and weak inequality also agree.
2. **The additive conversion.** Put
   \(X=K_lA_1\cdots A_l\log(e\max(B,3))\). The split
   \(B=1,2,\ge3\) gives
   \(\log(e\max(B,3))\le(21/10)\log(eB)\). When \(|L|<1\),
   \(|e^L-1|<e|L|\); enlarging the exponent coefficient from \(21/10\)
   to \(4\) absorbs the additive 1. For (A.4),
   \(A_1A_2A_3=2\lceil\log\max(a,b)\rceil<4H(a,b)\), while
   \(24\log3\log2>16\), yielding the displayed \(C_A\) bound. A disjoint
   inverse-exp calculation reproduced these inequalities.
3. **The fixed-type ceiling and its boundary.** For \(c>0\), (I.5) makes the
   logarithmic form equal
   \(\log(1+c/(3^b\mu'))>0\). The elementary bound
   \(\max(a,b)\le R_T(b+1)\) and monotonicity beyond
   \(b\ge\lceil\kappa_T\rceil+1\) give \(b<b_T\), hence the asserted finite
   archimedean ceiling. The valuation split leading to (I.9) is also exact.
   This derivation cannot justify the later \(c=0\) infinite-family sentence:
   at that boundary the fixed-type equation has at most one exponent pair.

A full display-by-display audit table is preserved at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/L591_SOURCE_AUDIT.md`.

## L591 (d) Strongest attack

The strongest attack was to relax the positive-carry face exactly where the
claim's own degenerate ledger does and negate its consequence. It succeeds.
Assume two positive exponent pairs solve the same fixed \(c=0\) type:
\[
2^a\mu=3^b\mu',\qquad 2^{a'}\mu=3^{b'}\mu'.
\]
After cancellation,
\[
2^{a-a'}=3^{b-b'}.
\]
Taking the 2-adic and 3-adic valuations, or using unique factorization,
forces \(a-a'=b-b'=0\). Thus a fixed type has at most one exponent pair and
cannot carry the asserted infinite affine family. Allowing
\((\mu,\mu')\) to vary would change the object that the sentence calls
fixed; it is not a repair of the pinned wording.

The separate attack on source fidelity failed to find a source defect:
(A.1), (B.2), (C.1), their specializations, all three interfaces, the tight
\(21/10\) annotation, and the \(n\le7\) annotation survived. The finding is
therefore localized to a claim-surface consequence, not to the three imported
theorems or their interfaces. It does not alter L577(C)'s max entries or
L577(D)'s hop form.

Independent reruns, all from the vehicle directory:

```sh
python3 harness/l591_source_constants.py
python3 harness/l591_source_constants.py --mutate height_factor2
python3 harness/l591_source_constants.py --mutate yu_uniform
python3 harness/l591_interface_stress.py
python3 harness/l591_interface_stress.py --mutate fake_cap10
```

The green runs exit 0 and the three mutations exit nonzero. Leg A uses
rational bisection against certified Taylor enclosures for \(\exp\), not the
author's forward atanh series. Leg B constructs an exponent by target-first
two-adic bit lifting, not the author's forward rectangular enumeration.
Both cover \(2^N-1,2^N-3,2^N-5\) at \(N=50,100,500\). Printed outputs are
under `.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/`.

The refuting finding was sent to the commissioning parent at priority 7 as
radio UUID `E3FF87BC`.

## L591 (e) Dependencies

The sanctioned filing-time read was
`git show main.collatz.g1:math/lemmas.md`; its parsed output is preserved at
`.fractal/main.collatz.g1.verify_mint_wave_a/harness/logs/L591_live_ledger_dependencies.txt`.

- **L328:** conservatively treated as consumed by the statement that the
  \(u=1\) slice is served there. Its live row is proved, non-stale, and clears
  the dependency acceptance floor.
- **L381:** consumed in degenerate-ledger item 3 for the positive odd bridge
  carry and consequent nonvanishing. Its live row is proved, non-stale, and
  clears the dependency acceptance floor.
- **L579:** cited only to identify the positive Mersenne-carry scope, not as a
  premise of any imported inequality.
- **L428:** an orientation/roadmap target, not a premise.
- **L592 and L595:** named consumers of L591, not premises of L591.
- **L591:** self-identification only.

The three published theorems are sources rather than claim-ledger rows. Their
bytes, theorem locations, hypotheses, and specializations were audited
directly as described above.

The pinned frontmatter nevertheless says `depends_on: []`, while the full
statement uses L381 and, on the conservative reading, L328. The live rows
clear the validity threshold, so the omission does not add a dependency-floor
failure, but the metadata/provenance description is inaccurate. This was
radioed to the commissioning parent at priority 7 as UUID `0B812D1B`.
There is no batch-internal premise for L591.

## L591 Verdict

**refuted-as-stated.**

The fixed-type \(c=0\) infinite-affine-family consequence is false. The
source imports, their displayed specializations, all three consumer
interfaces, and both commissioned annotations survived the audit. A localized
repair is to replace the false consequence by: the logarithmic form can
vanish at the matching \(\langle2,3\rangle\)-ratio, but for fixed
\((\mu,\mu')\) there is at most one exponent pair.

## L592 (a) Restatement

PENDING (docket order).

## L592 (b) Checklist

PENDING (docket order).

## L592 (c) Weakest steps

PENDING (docket order).

## L592 (d) Strongest attack

PENDING (docket order).

## L592 (e) Dependencies

PENDING (docket order).

## L592 Verdict

PENDING (docket order).

## L593 (a) Restatement

PENDING (docket order).

## L593 (b) Checklist

PENDING (docket order).

## L593 (c) Weakest steps

PENDING (docket order).

## L593 (d) Strongest attack

PENDING (docket order).

## L593 (e) Dependencies

PENDING (docket order).

## L593 Verdict

PENDING (docket order).

## L598 (a) Restatement

PENDING (docket order).

## L598 (b) Checklist

PENDING (docket order).

## L598 (c) Weakest steps

PENDING (docket order).

## L598 (d) Strongest attack

PENDING (docket order).

## L598 (e) Dependencies

PENDING (docket order).

## L598 Verdict

PENDING (docket order).

## L597 (a) Restatement

PENDING (docket order).

## L597 (b) Checklist

PENDING (docket order).

## L597 (c) Weakest steps

PENDING (docket order).

## L597 (d) Strongest attack

PENDING (docket order).

## L597 (e) Dependencies

PENDING (docket order).

## L597 Verdict

PENDING (docket order).

## Batch ordering

The binding order is L591, then L592, then the mutually independent rows
L593, L598, and L597. L591 is adjudicated before L592 because L592's
\(u\ne1\) face cites L591 C1 batch-internally. L592, L593, L598, and L597
remain explicitly open; none has been silently dropped or prematurely
adjudicated.

***
