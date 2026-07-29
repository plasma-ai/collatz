# Verification report

## Header

- **Vehicle:** `main.collatz.g1.verify_clearance_chain`, verify steward.
- **Frozen artifact branch:** `main.collatz.g1`.
- **Pinned commit:** `a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`.
- **Adjudication paths read from `git archive` at the pin:**
  - `math/g1_tower/L577_anchor_clearance_reduction/_index.md`
  - `math/g1_tower/L577_anchor_clearance_reduction/_proof.md`
  - `math/g1_tower/L577_anchor_clearance_reduction/evidence/`
    (the complete code tree, including `main.py` and the recorded output)
  - `math/g1_tower/L578_clearance_financing_cap/_index.md`
  - `math/g1_tower/L578_clearance_financing_cap/_proof.md`
  - `math/g1_tower/L578_clearance_financing_cap/evidence/`
    (the complete code tree)
  - `math/g1_tower/L579_bounded_recycling_exclusion/_index.md`
  - `math/g1_tower/L579_bounded_recycling_exclusion/_proof.md`
  - `math/g1_tower/L579_bounded_recycling_exclusion/evidence/`
    (the complete code tree)
  - `math/g1_tower/L428_shared_break_ledger/_index.md`
  - `math/g1_tower/L428_shared_break_ledger/leads/record_margin_separation/_index.md`
  - `math/g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence/`
    (the complete code tree)
  - `math/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md`
  - `math/g1_tower/L580_bounded_bank_sunit_exclusion/_proof.md`
  - `math/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/`
    (the complete code tree)
- **Frozen context paths read:**
  - `math/lemmas.md`
  - `math/g1_tower/L379_break_rewrite_dissolved/_index.md`
  - `math/g1_tower/L379_break_rewrite_dissolved/_proof.md`
  - `math/g1_tower/L521_lock_pinch_package/_index.md`
  - `math/g1_tower/L521_lock_pinch_package/_proof.md`
  - `math/wall/foundations/L29_divergence_dichotomy/_index.md`
  - `math/wall/foundations/L29_divergence_dichotomy/_proof.md`
  - `math/wall/drift/L63_quantified_drift_floor/_index.md`
  - `math/wall/drift/L63_quantified_drift_floor/_proof.md`
  - `math/wall/drift/L134_depth_capacity_ledger/_index.md`
  - `math/wall/drift/L134_depth_capacity_ledger/_proof.md`
  - `math/spine_potential/L527_g1_tower_kill/_index.md`
  - `lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean`
  - `lean/Collatz/SpinePotential/L527_G1TowerKill/Proof.lean`
  - `wiki/nodes/verify.md`
  - `wiki/anatomy.md`
  - `wiki/approach_vetting.md`
- **Live dependency surface:** only
  `git show main.collatz.g1:math/lemmas.md`, read-only and never merged.
- **Independent harnesses:**
  - `.fractal/main.collatz.g1.verify_clearance_chain/harness/L577/`
  - `.fractal/main.collatz.g1.verify_clearance_chain/harness/L578/`
  - `.fractal/main.collatz.g1.verify_clearance_chain/harness/L579/`
  - `.fractal/main.collatz.g1.verify_clearance_chain/harness/L428_repair/`
  - `.fractal/main.collatz.g1.verify_clearance_chain/harness/L580/`

## Independence

- Before mission work, `git status` printed “nothing to commit, working tree
  clean”; `MERGE_HEAD` was absent; and
  `git log --merges main.collatz.g1..HEAD` printed no merge commit. Later
  untracked entries are this verifier's own seed/report surface.
- `git merge-base HEAD main.collatz.g1` printed
  `a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`, identical to the
  first-iteration hash recorded in
  `.fractal/main.collatz.g1.verify_clearance_chain/memory/isolation.md`.
- `git cat-file -t a5e5451d0d6605183beb2ce10b43ca6afa5ae0de`
  printed `commit`.
- The artifact was extracted by
  `git archive a5e5451d0d6605183beb2ce10b43ca6afa5ae0de | tar -x`,
  and the fresh post-extraction listings printed the rooted L577, L578, L579,
  and L428-repair directories. SHA-256 values were printed for the frozen
  verifier charter and the adjudicated cards. The working-tree copies of
  `math/` were not used for adjudication.
- Passive inbox listings printed `[]` at EXECUTE entry and again at filing.
  There were no arrival UUIDs, and no inbox body was opened.
- `fractal radio subs --json` printed `[]` at both checks. No subscription
  existed or was added.
- Outbound findings were sent only after the corresponding verdict was filed:
  UUID `51236B77` for L577, `D62BD85A` for L578, `1A81D908` for L579,
  `877694FD` for L428-repair, and `3B1FE6B6` for L580. Outbound reporting does
  not open the inbox.
- The final priority-7 report-ready signal was sent after all five verdicts
  and the batch ordering were filed, UUID `4F464D76`.

## L577 (a) Restatement

For a positive shortcut-\(T\) orbit \(x_k=T^k(n)\), put
\[
a_k=v_2(x_k+1),\qquad B_k=3a_k-2k.
\]
The attained definition of \(D_3\) says
\[
D_3(x_k)=2k+\max_{j\ge k}B_j,
\]
and \(k\) is present-dominated (pd) exactly when \(B_k\) is that
suffix maximum. If \(r\) starts a maximal odd run, then its depth
\(d=a_r\) decreases through \(d,d-1,\ldots,1\), its even exit is
\(e(r)=r+d\), and the next anchor \(r'\) occurs after an even gap
\(g=r'-e(r)\ge1\).

The claim has five mathematical parts.

1. Every suffix record may be tested against later anchors alone; this gives
   the anchor-only formula for \(D_3\) and the positional pd criterion.
2. At an anchor exit,
   \[
   Q_r:=D_3(x_{e(r)})
     =\max\!\left(0,\max_{\rho>e(r)}
       [3a_\rho-2(\rho-e(r))]\right).
   \]
3. For consecutive anchors,
   \[
   Q_r=\max\{0,\ 3d'-2g,\ Q_{r'}-2(d'+g)\}.
   \]
   The card advertises this as a carry/reset dichotomy, and the proof
   expressly says that exactly one branch occurs: reset to
   \(\max(0,3d'-2g)\), or carry with
   \(Q_{r'}=Q_r+2(d'+g)\).
4. Writing \(x_r+1=2^d m_r\), one anchor hop obeys
   \[
   x_{e(r)}=3^d m_r-1,\qquad
   m_{r'}2^{d'+g}=3^d m_r+(2^g-1);
   \]
   \((d,m_r)\) determines the next hop.
5. A run point of depth \(a\) is pd exactly when \(5a\ge Q_r\). In
   particular, a pd-anchor block with \(Q_r>0\) has minimum pd depth
   \(\lceil Q_r/5\rceil\). Consequently the exact tending horn
   \[
   \forall V\in\mathbb N\ \exists K\ \forall k\ge K,\quad
       \mathrm{pd}(k)\Longrightarrow a_k>V
   \]
   is equivalent to
   \[
   \forall W\in\mathbb N\ \exists R\ \forall\text{ pd anchors }r\ge R,
       \quad Q_r>W.
   \]
   By the closed form, the latter is equivalently the eventually-always
   demand for a later anchor whose margin exceeds \(W\).

All eventual quantifiers start after the first anchor. Thus an even seed's
finite opening even segment is excluded from the block tiling but not silently
discarded. The assertion is a reformulation, not a bound on the open horn.

## L577 (b) Checklist

The following are the item-by-item verdicts against the frozen checklist.

1. **“almost all” quietly upgraded to “all” — not-applicable.** No
   almost-everywhere input occurs; (A)–(E) are pointwise.
2. **induction that presupposes termination — not-applicable.** The proof uses
   no induction over stopping time. The finite programs stop at \(1\), but
   explicitly disclaim asymptotic force.
3. **probabilistic or averaging heuristics presented as proofs —
   not-applicable.** Every displayed step is deterministic.
4. **circular use of a statement equivalent to Collatz — pass.** The open L527
   kill is only the identification target. The reduction uses its definitions
   and separately proved attainment/recurrence lemmas, not the kill.
5. **exceptional sets dropped from density arguments — not-applicable.** There
   is no density argument or exceptional set.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers — not-applicable.** Only valuations of actual positive
   integer orbit values are used.
7. **finite verification (~2^71) cited as more than base-case coverage —
   pass.** The card says its finite evidence cannot test a divergent orbit and
   supports no asymptotic conclusion.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not-applicable.** No relaxed dynamics enter.
9. **Model-class transport instead of entailment — not-applicable.** No
   axiom-system extension or model-class classification occurs.
10. **Uniformity over an infinite family asserted from finitely many instances
    — pass.** Uniformity comes from the algebraic proof. Both computational
    sweeps state finite domains and explicit bounds.
11. **Consequence sentences are claim surfaces — finding.** The proof's
    consequence “exactly one of two things happens” after (C) is false. Seed
    \(27\) supplies a hop that is simultaneously reset and carried.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    pass.** The inventories are pd times and pd anchors, not all anchors; the
    eventual quantifiers are fenced past the first anchor. The alternating
    sequence \(1,2,1,3,1,4,\ldots\) was used as a mutation control to ensure
    merely-unbounded was not substituted for tending.
13. **Reproducibility notes are claims — pass.** The author command was rerun
    from frozen bytes and its fresh printed counts matched the committed JSON.
14. **Verdict words spelled in full — not-applicable to the frozen author
    artifact.** It contains no verification verdict. This report uses the full
    verdict word.
15. **Certified-bracket functions fail loudly — not-applicable.** There is no
    iterative bracket/enclosure routine.
16. **A harness leg with no failing input is decoration — pass for the legs
    that exist.** The author leg has six enforced mutation controls and a
    nonempty-domain guard. The independent leg names
    \(2^{32}-1\) with the mutation \(2^g-1\mapsto2^g+1\) as a concrete
    failing input, and prints separate witnesses for (A), (B), (C), carry rate,
    and (E). The absence of any author leg for *exclusivity* is instead a
    failure of the evidence-tests-each-clause discipline at the false
    consequence itself.

## L577 (c) Weakest steps

1. **The recursion and the claimed dichotomy.** Let
   \(h=d'+g\), \(R=\max(0,3d'-2g)\), and
   \(F=Q_{r'}-2h\). Splitting the closed future maximum at the next
   anchor gives exactly
   \[
   Q_r=\max(R,F).
   \]
   If \(F>R\), then \(Q_r=F\) and
   \(Q_{r'}=Q_r+2h\); if \(F<R\), then \(Q_r=R\). The proof omits the
   equality case \(F=R\). In that case both displayed descriptions hold, so
   the formula is correct but “exactly one” is not.
2. **The local \(5a\) threshold and the quantifier transfer.** A run point of
   depth \(a\) is at time \(e-a\), hence its absolute score is
   \(5a-2e\). Every score at or after \(e\) is at most
   \(Q_r-2e\), while later points in the same odd run have lower score.
   Thus pd is equivalent to \(5a\ge Q_r\). A positive-depth pd time pulls
   back to a pd anchor. A depth-zero pd time in the following even gap can
   occur only when \(Q_r=0\), in which case the exit and anchor are pd.
   Therefore every late pd time is owned by a late pd-anchor block, and the
   block minimum is \(0\) for \(Q_r=0\) and
   \(\lceil Q_r/5\rceil\) otherwise. The equivalence of the two
   eventually-always predicates follows after rescaling bounds by \(5\).
3. **Anchor-only future maxima.** Within one odd run, scores fall by \(5\)
   per time step. At even times \(j\), \(B_j=-2j\). In any later run, the
   anchor score dominates every interior score. These three exhaustive cases
   prove (A); applying them at an exit proves (B). The same run calculation
   yields
   \(x_{e(r)}+1=3^d m_r\), and stripping all powers of \(2\) from the
   even exit gives the autonomous hop identity in (D).

## L577 (d) Strongest attack

The strongest attack found a real boundary case missed by the proof and author
evidence. On the shortcut orbit of \(27\):

- at time \(r=18\), \(x_r=175\), \(d=4\), and \(e=22\);
- the next anchor is \(r'=23\), \(x_{r'}=445\), with \(d'=1\) and
  \(g=1\);
- the following anchor is at time \(26\), value \(167\), with depth \(3\).

A definition-direct suffix-maximum calculation gives
\[
Q_r=1,\qquad Q_{r'}=5.
\]
Indeed, relative to \(e=22\), the anchors at \(23\) and \(26\) both
contribute \(1\); relative to \(e'=24\), the anchor at \(26\)
contributes \(5\). Therefore
\[
\underbrace{\max(0,3d'-2g)}_{\text{reset demand}}=1=Q_r,
\]
while simultaneously
\[
Q_{r'}=5=1+2(1+1)=Q_r+2(d'+g).
\]
Thus the hop resets and satisfies the advertised exact carry equality at the
same time. This refutes the statement/proof's exclusive “carry/reset
dichotomy” reading and, unambiguously, the proof sentence “exactly one of two
things happens.” The recursion itself survives. A correct repair is to give
reset explicit tie priority and define carry by the strict condition
\(Q_r>\max(0,3d'-2g)\), or to replace “exactly one” by an inclusive
statement.

The raw confirmation command was a standard-library Python calculation bounded
at 10,000 shortcut steps; its output is
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L577_tie_raw_check.txt`.
It printed:

```text
orbit_length_to_first_1 70
anchor_count 18
5 18 175 4 22 1 1 1 5 2 True
```

The last Boolean records simultaneous reset and carry.

The author evidence was also rerun verbatim from frozen bytes:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen/math/g1_tower/L577_anchor_clearance_reduction/evidence/main.py
```

It printed PASS for the tail check, (A), (B), (C), (C2), (D), (E), the
domain guard, and all six mutation controls, with
`times=267621 anchors=69665 blocks=64651 hops=64651 carries=4632
inner=855336`. This agrees with the recorded output. It misses the defect
because (C2) checks the carry equality only under the strict guard
\(Q_r>\max(0,3d'-2g)\); it never tests the claim that reset and carry are
mutually exclusive.

The structurally disjoint reproduction leg is preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/harness/L577/main.py`.
Its exact rerun command is:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L577/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --max-threshold 64 \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L577/results.json
```

All claim-bearing operations are exact integer operations. Unlike the author's
stepwise shortcut simulation plus reverse suffix recurrence, this route jumps
by the closed anchor map, reconstructs only the run/gap depth skeleton,
evaluates maxima by direct all-pairs comparison, and models the infinite
\(1\leftrightarrow2\) tail. Those routes do not share the author's
odd-step, first-\(1\)-truncation, or reverse-recurrence bug classes.

The fresh run printed `seeds=1512 times=82378 anchors=22677`, explicitly
listed all twelve skeletons \(2^N-1,2^N-3,2^N-5\) for
\(N=32,64,128,256\), and ended:

```text
PASS all L577 finite identities and fixed-threshold quantifier checks
```

It separately printed the tie above, the boundary \(5a=Q\) at seed 27/time
15, \(Q=0\) at seed 3, an opening depth-zero pd time at seed 4/time 0, and
a positive-depth non-anchor pd time at seed 3/time 1. These strongest attacks
did not refute (A), (B), (D), or (E); they did refute the exclusive clause in
(C).

## L577 (e) Dependencies

The dependency read was repeated at verdict filing from the parent branch's
committed bytes. The parent head then printed
`3ec9fe34b2b56ee0f835951dd44ffe1f04e273ed`.

| Row | Live ledger reading | Classification for L577 |
| --- | --- | --- |
| L527 | `open`, no numeric verification value | Identification target and definitional apparatus only. The open tower kill is not assumed. The two used auxiliary facts, `d3_isGreatest` and `exists_isPd_iterate_ge`, are proved independently in the frozen Lean modules; those modules were read and contain no `sorry`, `native_decide`, or top-level `axiom`. |
| L528 | `open`, no numeric verification value | Quantifier-warning/contrast target only; no assertion of L528 is used. |
| L379 | `proved`, numeric ledger value `1`, no stale mark | THEOREM U is the named identification. L577(D) also derives the exact hop identity directly. Under either classification—identification only or imported premise—the live row satisfies the dependency threshold. |
| L378, L381, L428 | respectively `proved`/`1`, `proved`/`1`, and `open` | Freshness scope notes and lineage only; none is load-bearing for (A)–(E). |
| L578, L579 | docket consumers | Reverse-direction roadmap links, not premises. |

The frontmatter lists only L527. That edge does not import L527's open
conclusion; it points to the horn whose definitions and separately proved
machinery are being reformulated. Docket row 1 has no available batch-internal
dependency.

## L577 Verdict

**refuted-as-stated.** The main formulas and, in particular, the load-bearing
H1/clearance tending equivalence survived the attacks. Nevertheless part (C)
advertises a carry/reset dichotomy and its proof explicitly asserts that exactly
one branch occurs. Seed \(27\) gives a certified hop satisfying both branches
simultaneously. Because consequence sentences are claim surfaces, this is a
false clause of the pinned artifact, not merely a stylistic objection. The
minimal repair is to state the recursion without exclusivity, or to define the
carry case using strict dominance and give reset tie priority.

## L578 (a) Restatement

Retain L577's anchor notation.  An anchor \(r\) has depth \(d\), even exit
\(e=r+d\), and clearance \(Q_r=D_3(x_e)\).  When \(Q_r>0\), let
\(\rho=r_{j_*}>e\) be the earliest later anchor attaining the closed
clearance maximum, and put
\[
 \tau=\rho-e,\qquad D=v_2(x_\rho+1),\qquad \tau=E+O,
\]
where \(E\) and \(O\) count the even and odd shortcut steps in
\([e,\rho)\).  The statement has the following surfaces.

1. At a pd anchor,
   \[
   Q_r\le 5d\le 5\log_2(x_r+1).
   \]
2. On every positive-clearance witness window,
   \[
   Q_r=3D-2\tau
   \]
   and, with
   \(\widetilde\eta=\sum_{\text{odd }j}\log_2(1+1/(3x_j))\),
   \[
   Q_r\le 3(\log_2x_e+1)+3\widetilde\eta-5E-cO,
   \qquad c=5-3\log_2 3>0.
   \]
   The equivalent exact-integer certificate is
   \[
   2^{Q_r+5\tau}\!\prod_{\text{odd }j}(3x_j)^3
   \le
   8x_e^3\,3^{3O}\!\prod_{\text{odd }j}(3x_j+1)^3.
   \]
3. On a divergent orbit, after a finite prefix, the odd values in such
   windows are at least \(6\).  The value-floor bound then gives
   \[
   5E+c_6O<3(\log_2x_e+1),\qquad
   E<\frac35(\log_2x_e+1),
   \]
   where \(c_6=5-3\log_2(19/6)>0\).
4. The claimed packing correction uses
   \[
   \widetilde\eta\le {1\over2\ln2}+{1\over6}\log_2O
   \]
   to obtain the displayed bounds
   \[
   \tau<90X+{45\over\ln2}+15,\quad X=\log_2x_e+1,
   \]
   and \(Q_r\le3\log_2x_e+O(\log\log x_e)\) with the card's explicit
   constants.
5. Under the eventually-always tower horn H1, \(Q_r\to\infty\) along pd
   anchors.  At every sufficiently late pd anchor,
   \(d\ge Q_r/5\), \(D>2\tau/3\), and the displayed lower bound on
   \(\log_2x_e\) holds.  The attaining witness can be chosen to be the next
   pd anchor; these witness windows are pairwise disjoint and their record
   scores telescope.

The card's scope note makes the canonical-next-pd conclusion a per-anchor
statement whenever the anchor is pd and \(Q_r>0\).  H1 is used only to make
that local statement eventually applicable at every pd anchor.  No part
claims to bound the re-anchored value \(x_e\).

## L578 (b) Checklist

The following are the item-by-item verdicts against the frozen checklist.

1. **“almost all” quietly upgraded to “all” — not-applicable.** The
   unconditional windows are pointwise, and the divergent-tail statements
   explicitly discard only a finite prefix.
2. **induction that presupposes termination — not-applicable.** The only
   induction proves \(\log_2N\le N/3+1\) for positive integers; it is not an
   orbit-termination induction.
3. **probabilistic or averaging heuristics presented as proofs —
   not-applicable.** All bounds are deterministic products or pointwise
   score comparisons.
4. **circular use of a statement equivalent to Collatz — pass for the
   displayed conditional reasoning.** H1 is a named premise only in (e);
   (a)–(d) do not infer H1.  The failed batch dependency is filed in part
   (e), rather than hidden as an algebraic pass.
5. **exceptional sets dropped from density arguments — not-applicable.**
   There is no density conclusion.  The divergent tail floor is explicitly
   eventual.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers — not-applicable.** Every valuation and product is
   evaluated on actual positive shortcut-orbit values.
7. **finite verification (~2^71) cited as more than base-case coverage —
   pass as to mathematical scope.** The finite evidence is not invoked to
   prove divergence, H1, or an asymptotic orbit statement.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not-applicable.** No relaxed dynamics are used.
9. **Model-class transport instead of entailment — not-applicable.** No
   axiom-system classification or model-class extension occurs.
10. **Uniformity over an infinite family asserted from finitely many
    instances — pass for (a)–(c) and (e), finding for the unfenced packing
    boundary.** Their constants come from algebraic certificates, not the
    sweep.  But the claimed packing display is written uniformly over a
    count \(O\) whose allowed inventory includes zero.
11. **Consequence sentences are claim surfaces — finding.** Part (d)'s
    displayed consequence contains \(\log_2O\), although the claim defines
    \(O\) as a step count and neither states \(O\ge1\) nor supplies the
    \(O=0\) branch.  Its universal per-window wording is therefore undefined
    on an admitted boundary.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    finding.** Frozen L134(iii), the imported span estimate, assumes
    \(k_S=O\ge1\).  L578 does not carry that inventory bound.  A
    positive-clearance witness can contain only its opening even gap, so the
    local anchor definitions do not imply \(O\ge1\).
13. **Reproducibility notes are claims — finding.** The author command
    reproduced its printed counts and Boolean verdict, but
    `evidence/main.py:173` makes `eq21_pinch` true with `or True`.
    Moreover, the tail-floor code tests that *every* window value is at
    least \(6\), whereas the proof requires only the odd values.  Thus the
    claimed evidence coverage is strictly narrower and one advertised leg is
    tautological.
14. **Verdict words spelled in full — not-applicable to the frozen author
    artifact.** It contains no steward verdict.  This report spells the
    verdict in full.
15. **Certified-bracket functions fail loudly — not-applicable.** There is
    no capped bracket or enclosure routine.
16. **A harness leg with no failing input is decoration — finding in the
    author evidence, pass in the independent reproduction.** The author's
    `eq21_pinch` cannot fail.  The planned mutation \(5\tau\mapsto4\tau\)
    was also rejected: it only decreases the certificate's left side and
    therefore cannot expose an error.  The independent harness instead uses
    \(5\tau\mapsto6\tau\), which fails at seed \(1\), and prints concrete
    failing inputs for every other mutation.

The two neighbouring disciplines remain those pointed to by the charter:
no statistical significance is claimed, and the missing red-capable author
leg is recorded above rather than credited as evidence.

## L578 (c) Weakest steps

1. **Exact financing algebra.**  L521(e), applied at the even exit, gives
   \[
   2^{D+\tau}B\le2x_e3^OA,
   \quad
   A=\prod_{\rm odd}(3x_j+1),\quad
   B=\prod_{\rm odd}(3x_j).
   \]
   Cubing and using \(3D=Q_r+2\tau\) gives exactly
   \[
   2^{Q_r+5\tau}B^3\le8x_e^3\,3^{3O}A^3.
   \]
   Taking logarithms and substituting \(\tau=E+O\) yields the
   \(-5E-cO\) display.  This also confirms that the coefficient \(5\) in
   the integer certificate is not an arbitrary test constant.
2. **The missing \(O=0\) case.**  L134(iii)'s packing display is explicitly
   stated only for a nonempty set of odd positions.  For \(O=0\), the empty
   product gives \(\widetilde\eta=0\), while \(\log_2O\) is undefined.
   The proof invokes both that imported display and
   \(\log_2N\le N/3+1\) without establishing \(N=O\ge1\).
   This is repairable: the exact cap in part (b) separately gives
   \(Q_r\le3X-5\tau\) when \(O=0\), hence
   \(\tau<3X/5\) and an even stronger \(Q_r\) cap.  That branch is absent
   from the pinned proof and card.
3. **Canonical witness and telescope.**  The earliest attaining anchor
   dominates all later anchor scores and is therefore pd.  Every
   intermediate anchor is strictly beaten by it, so none is pd; the
   within-run score drop excludes a hidden positive-depth pd point.
   Thus it is the next pd anchor.  Writing \(p_n,\delta_n,e_n\) for
   successive pd anchors, depths, and exits,
   \[
   Q_n=S_{n+1}+2e_n,\qquad
   S_n-S_{n+1}=5\delta_n-Q_n\ge0,
   \]
   and summing gives the stated telescope.  Direct all-later score
   comparisons in the independent harness found no counterexample to this
   local, per-anchor reading.
4. **Demand transfer.**  The conclusion \(Q_r\to\infty\) on pd anchors is
   imported from L577(E), not reproved.  The independent L577 audit
   re-derived and failed to refute that particular leg, but the docket rule
   admits a batch-internal citation only if the cited claim's whole verdict
   passes.  L577 did not pass.

## L578 (d) Strongest attack

The strongest mathematical attack is the empty-odd-inventory boundary.
The independent anchor generator found \(31{,}360\) positive-clearance
witness windows with \(O=0\) in its finite domain.  The first is the orbit
of \(1\): \(Q=1\), \(\tau=E=1\), and \(O=0\).  This orbit is not divergent,
so it is not presented as a counterexample to the existence-conditional
divergent-orbit conclusion.  It does prove the needed local point: the
anchor and positive-clearance hypotheses themselves do not imply
\(O\ge1\).  The divergent-case proof therefore has an unproved boundary
obligation, and its displayed logarithm is not defined throughout its stated
inventory.  Frozen L63(ii)'s separate empty-inventory clause confirms that
this is a genuine boundary, not a convention silently inherited by the
source estimate.

The author's exact command was rerun from frozen bytes:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen/math/g1_tower/L578_clearance_financing_cap/evidence/main.py
```

It printed `S2: 3004 orbits, 196743 times, 62817 anchors`,
`A2: 47523`, and `S7: 47433`, and ended with all of its selected Boolean
verdicts true; the process exited \(0\).  The printed output is preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L578_author_evidence_output.txt`.
The source-level `or True` and strict-subdomain floor guard explain why this
run does not discharge the boundary.

The structurally disjoint reproduction is
`.fractal/main.collatz.g1.verify_clearance_chain/harness/L578/main.py`.
Its exact rerun command is:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L578/main.py \
  --seed-limit 3000 \
  --hop-cap 20000 \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L578/results.json
```

It printed `seeds=3013 anchors=49898 positive_Q_windows=34004
O_zero_positive_Q=31360`, listed all twelve required saturation skeletons,
verified every integer constant certificate, and ended
`PASS all L578 finite identity, cap, canonical-witness, and telescope
checks` with exit code \(0\).  The finite mutations have named failures:
seed \(9\) for deleting
the pd hypothesis in (a), seed \(1\) for \(5\tau\mapsto6\tau\), seed \(1\)
for \(8x_e^3\mapsto4x_e^3\), seed \(1915\) for swapping the \(E/O\)
charges, seed \(1\) for \(32^E\mapsto64^E\), seed \(27\) for weakening the
packing funding constant, and seed \(27\) for replacing “next pd anchor” by
“next anchor.”

The disjointness is algorithmic: the author steps the shortcut map and forms
suffix maxima by reverse recurrence; this verifier jumps from anchor to
anchor, reconstructs odd window values by a closed run formula, and computes
every future score comparison directly.  It therefore does not share the
author's step-classification, reverse-recurrence, or tautological-check bug
classes.  All arithmetic used by the verifier is exact integer or rational
arithmetic.

## L578 (e) Dependencies

The live dependency read was repeated from the parent branch's committed
ledger at filing; no merge was performed.

| Row | Live ledger reading | Classification for L578 |
| --- | --- | --- |
| L577 | `proved`, numeric ledger value `0`, no stale mark | Batch-internal and load-bearing for (a), the anchor formulas, the canonical witness, and H1 transfer. Under the docket rule this dependency fails because L577's verdict in this report is **refuted-as-stated**. Under the explicitly requested dual reading, the exact legs L578 uses—L577(A), (B), the inclusive recursion formula in (C), and (E)—survived independent re-derivation; only L577's exclusivity consequence failed. |
| L521 | `proved`, numeric ledger value `1`, no stale mark | Supplies the unconditional LOCK/window product inequality. Its hypotheses match \(s=e,N=\tau\), and the exact certificate above independently reproduces the specialization. |
| L134 | `proved`, numeric ledger value `1`, no stale mark | Supplies the divergent-tail value-floor and packing estimates. Its \(O\ge1\) hypothesis is satisfied for the nonempty-odd subcase but exposes the missing \(O=0\) branch. |
| L29 | `proved`, numeric ledger value `1`, no stale mark | Supplies values tending to infinity and pairwise distinctness under divergence. Those are used only in (c)–(d). |
| L63 | `proved`, numeric ledger value `1`, no stale mark | Cited only as the prefix-form ancestor, not consumed for the window estimate. Its explicit empty-inventory branch corroborates the boundary audit. |
| L527, L528 | both `open`, no numeric verification value | Identification and quantifier-warning targets only; neither open conclusion is assumed. |

Thus the strict whole-row dependency reading fails.  The fragment-level dual
reading does not repair the separate \(O=0\) proof obligation.

## L578 Verdict

**refuted-as-stated.**  Two independent defects meet the mission's
refutation standard.  First, the packing correction applies an
\(O\ge1\) source estimate and writes \(\log_2O\) without carrying that
inventory fence or treating \(O=0\); positive-clearance witness windows do
admit the empty-odd boundary.  Second, the binding batch rule rejects its
load-bearing citation to L577 after L577's whole-row failed verdict.  The
exact financing identity, even-step budget, and canonical-next-pd
construction survived the strongest finite and algebraic attacks.  A minimal
statement repair adds the explicit \(O=0\) branch and cites a repaired
anchor-clearance row (or restates the surviving needed legs).

## L579 (a) Restatement

For consecutive anchors, write
\[
m'2^{d'+g}=3^dm+(2^g-1),\qquad d,d',g\ge1,
\]
and call \((m',m,2^g-1)\) the hop type.  L579 asserts:

1. Distinct positive solutions of
   \(2^a\mu=3^b\mu'+c\) have both exponents strictly ordered in the
   same direction and satisfy
   \[
   |a_2-a_1|\,3^{v_3(\mu)+1}
      \ge2\,3^{\min(b_1,b_2)}.
   \]
   The valuation argument is also asserted for the twin sign \(c<0\).
2. A hop satisfies the two depth-pinching inequalities.  If
   \(g\le G\), \(m,m'\le M\), and
   \(d>D_0=(G+\log_2M)/(\log_23-1)\), then \(d'>d\).
3. Among \(P+1\) consecutive bounded-data hops, where
   \(P=\lceil M/2\rceil^2G\), a repeated type and the preceding sparsity
   bound force
   \[
   2\,3^{d_N-1}\le
   M\!\left((\log_23)^{P+1}
       (d_N+2\log_2(M+1))+G\right).
   \]
   The first integer \(d^*(G,M)\) at which this inequality fails is an
   effective window threshold.
4. Consequently no divergent orbit has a tail with both gaps and mantissas
   bounded.  Quantitatively, a sufficiently long gap-bounded stretch must
   either have bounded first depth or contain a mantissa exceeding \(B\).
   The statement adds
   \[
   d^*(G,M)\sim0.42\,\lceil M/2\rceil^2G
   \]
   and repeats this asymptotic for
   \(\max(D_0(G,B),G,d^*(G,B))\), then advertises an explicit constant
   \(c\) in the resulting bank floor \(B>c\sqrt{d/G}\).
5. Finally, the exact logarithmic bank telescope is
   \[
   \log_2m_N-\log_2m_0
   =\sum_{n<N}\bigl((\log_23)d_n-d_{n+1}-g_n\bigr)
      +\sum_{n<N}\epsilon_n,
   \]
   with \(0<\epsilon_n<\log_2(1+1/x_{r_{n+1}})\).  For pairwise-distinct
   values, \(\sum_{n<N}\epsilon_n<\log_2(N+1)\).

The finite window statement is unconditional.  Divergence is consumed only
for the tail and distinct-value consequences, and no assertion is made
against sparse bounded-data returns separated by unbounded excursions.

## L579 (b) Checklist

The following are the item-by-item verdicts against the frozen checklist.

1. **“almost all” quietly upgraded to “all” — not-applicable.** All finite
   window statements are pointwise, and the divergent conclusions are
   explicitly tail statements.
2. **induction that presupposes termination — not-applicable.** Depth growth
   is iterated only across a fixed finite window.
3. **probabilistic or averaging heuristics presented as proofs —
   not-applicable.** The proof uses valuations, pigeonhole, and exact
   products.
4. **circular use of a statement equivalent to Collatz — pass.** Divergence
   is a named conditional input for (iv)–(vi); no Collatz conclusion or H1
   premise is used.
5. **exceptional sets dropped from density arguments — not-applicable.**
   There is no density argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers — not-applicable.** LTE and every hop identity are
   applied to positive integers.
7. **finite verification (~2^71) cited as more than base-case coverage —
   pass for the finite core, finding for the advertised asymptotic evidence.**
   The exact proof establishes the finite window theorem.  The card's
   evidence sentence nevertheless says it verifies “every leg,” while its
   finite threshold table cannot establish the asymptotic coefficient.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not-applicable.** No averaged dynamics are substituted.
9. **Model-class transport instead of entailment — not-applicable.** No
   model-class classification occurs.
10. **Uniformity over an infinite family asserted from finitely many
    instances — finding.** The decimal asymptotic and its reuse inside a
    maximum are asserted without identifying whether \(G\), \(M\), both, or
    \(P\) tends to infinity.  The claim is false on one allowed cofinal
    sequence.
11. **Consequence sentences are claim surfaces — finding.** The
    `~ 0.42` consequences are false under standard asymptotic notation, and
    the claimed “explicit \(c\)” is not displayed or derived anywhere in
    the proof.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    finding.** No asymptotic inventory is fenced.  In particular,
    \(B=1,\ G\to\infty\) is not excluded, and on that inventory \(D_0\)
    dominates the claimed scale.
13. **Reproducibility notes are claims — finding.** The frozen author run
    reproduced all 20 selected PASS lines and the recorded counts, but its
    finite \(d^*\) table tests neither the asymptotic statement nor the
    missing explicit constant.  Hence the page's “every leg” coverage claim
    is false.
14. **Verdict words spelled in full — not-applicable to the frozen author
    artifact.** It carries no steward verdict.  This report spells the
    verdict in full.
15. **Certified-bracket functions fail loudly — not-applicable.** The
    integer threshold search is bounded and reports only thresholds found
    within its chosen domain; it does not return a certified interval on cap
    exhaustion.
16. **A harness leg with no failing input is decoration — pass for the
    independent legs; limited finding for author coverage.** The independent
    harness prints failures for deleting the LTE \(+1\), deleting its factor
    \(3\) on both carry signs, reversing the Mersenne carry, lowering a
    \(d^*\) certificate, and replacing \(N+1\) by \(N\) in the telescope
    bound.  The author run's false `N3_carry_plus_one` is neighbouring-row
    instrumentation rather than an enforced L579 control; no author leg can
    go red on either false asymptotic consequence.

The neighbouring deduplication discipline is inapplicable to significance
claims here; the missing evidence legs are recorded under the charter's
evidence-tests-each-clause pointer.

## L579 (c) Weakest steps

1. **Sparsity via LTE.**  Subtracting two ordered solutions gives
   \[
   2^{a_1}\mu(2^{\Delta a}-1)
     =3^{b_1}\mu'(3^{\Delta b}-1).
   \]
   Since \(v_3(3^{\Delta b}-1)=0\) and
   \(v_3(2^t-1)=0\) for odd \(t\), while
   \(v_3(2^t-1)=1+v_3(t/2)\) for even \(t\), the order of \(2\)
   modulo \(3^k\) yields the stated spacing.  The carry \(c\) disappears on
   subtraction, so the twin-sign transport is valid.  Independent Cartesian
   enumeration of signed carries found no counterexample.
2. **Window collision.**  Above \(D_0\), the depth pinch makes all window
   depths strictly increase.  There are at most
   \(|\{1,3,\ldots,M\}|^2G=P\) hop types, so \(P+1\) hops contain a
   repeated type.  Applying sparsity to that pair and iterating
   \(d_{n+1}<(\log_23)d_n+\log_2(M+1)\) gives the threshold inequality.
   The ratio of its exponential left side to its affine right side is
   increasing for integer \(d\ge1\), so the first failure is a valid cutoff.
3. **Tail and telescope.**  If a divergent tail had \(m_n\le M\), then
   \(x_{r_n}+1=2^{d_n}m_n\to\infty\) forces \(d_n\to\infty\), producing a
   forbidden window.  Taking logarithms of the hop factorization telescopes
   exactly.  Pairwise-distinct anchor values are bounded below, after
   sorting, by \(1,\ldots,N\), so the error product is strictly below
   \(\prod_{k=1}^N(1+1/k)=N+1\).  Exact rational recomputation confirmed
   this step.
4. **The asymptotic consequence.**  Put \(M=1\), so \(P=G\).  At
   \(d=tG+o(G)\), the logarithm of the ratio between the threshold
   inequality's two sides, divided by \(G\), tends to
   \[
   t\ln3-\ln(\log_23).
   \]
   Monotonicity of the ratio therefore gives
   \[
   {d^*(G,1)\over G}\longrightarrow
   \alpha:={\ln(\log_23)\over\ln3}.
   \]
   The leading constant is \(\alpha\), not the exact decimal \(0.42\).
   More seriously, the claim applies that scale to a maximum containing
   \(D_0\), without an inventory on which \(D_0=o(P)\).

## L579 (d) Strongest attack

The strongest attack is an exact counterinventory to the bank-churn
asymptotic.  Take \(B=1\) and let \(G\to\infty\).  Then
\[
 P=\lceil B/2\rceil^2G=G,\qquad
 D_0(G,1)={G\over\log_23-1}.
\]
The card itself certifies \(\log_23<8/5\), hence
\[
 D_0(G,1)>{5\over3}G.
\]
But the displayed comparison scale is
\((21/50)G\).  Thus
\[
 {\max(D_0(G,1),G,d^*(G,1))\over(21/50)G}
 \ge {250\over63}>1
\]
for every \(G\), so that ratio cannot tend to \(1\).  This refutes the
literal `~ 0.42` consequence under the statement's unfenced inventory.

Even the isolated \(d^*\) coefficient is not literally \(21/50\).  Two
exact integer certificates recorded by the independent harness are
\[
 3^{200}<2^{317},
 \qquad
 317^{50}<3^{21}200^{50}.
\]
The first gives \(\log_23<317/200\); the second then gives
\[
 \alpha=\log_3(\log_23)
   <\log_3(317/200)<{21\over50}.
\]
Accordingly \(d^*(G,1)/((21/50)G)\to\alpha/(21/50)<1\).
This second point treats the standard exact meaning of `\(\sim\)`; it does
not object to using \(0.42\) informally as a rounded numerical
approximation.  The first counterinventory remains decisive even under that
informal reading.

The frozen author evidence was rerun exactly:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen/math/g1_tower/L579_bounded_recycling_exclusion/evidence/main.py \
  .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L579_author_evidence_results.json
```

It printed all 20 selected checks as PASS, with `1524` orbits, `28343`
hops, `139` sparsity types, `7` recurrent pairs, threshold reports
\(17,28,261\), and `25100` telescope prefixes.  The output is preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L579_author_evidence_output.txt`.
The process exited \(0\).  None of those finite checks addresses the
counterinventory.

The structurally disjoint reproduction is
`.fractal/main.collatz.g1.verify_clearance_chain/harness/L579/main.py`.
Its exact rerun command is:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L579/main.py \
  --seed-limit 1500 \
  --hop-cap 20000 \
  --a-max 60 \
  --b-max 60 \
  --odd-max 15 \
  --carry-max 15 \
  --threshold-search-cap 1000 \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L579/results.json
```

It printed `162` inhabited signed types and `26` recurrent pairs
(`11` positive-carry and `15` twin-sign), `1513` seeds and `22724` hops,
all twelve saturation skeletons, exact threshold upper checks
\(17,28,261\), an exact `Fraction` telescope, the two integer asymptotic
certificates above, named failures for all mutations, and
`PASS all finite L579 recurrence, window, and telescope checks` with exit
code \(0\).  The
author enumerates a raw shortcut orbit, fixes \(b\), and tests whether the
resulting quotient is a power of two; the verifier jumps by whole anchor
batches and generates signed recurrence types from a Cartesian
\((a,b)\)-grid.  The author cross-multiplies a prefix accumulator; the
verifier multiplies exact rational hop factors.  These routes are
structurally disjoint in generation direction and arithmetic primitive.

## L579 (e) Dependencies

The live dependency read was repeated from the parent branch's committed
ledger at filing; no merge was performed.

| Row | Live ledger reading | Classification for L579 |
| --- | --- | --- |
| L379 | `proved`, numeric ledger value `1`, no stale mark | Supplies THEOREM U and its factor bracket.  Every used hypothesis \(d,d',g\ge1\), odd positive mantissas, and positive Mersenne carry is present.  The independent harness re-derived the hop identity on its generated anchors. |
| L29 | `proved`, numeric ledger value `1`, no stale mark | Supplies values tending to infinity and pairwise distinctness under divergence.  It is used only in (iv) and the conditional part of (vi). |
| L427, L428, L527 | open positioning targets | Their open conclusions are not premises; they only delimit sparse recurrences and the surviving tower face. |

The LTE/order statement in (i), the depth pinch, pigeonhole count, and
integer threshold comparison are self-contained.  Both declared ledger
dependencies satisfy the live dependency threshold.  The refutation is
instead internal to L579's own consequence surfaces.

## L579 Verdict

**refuted-as-stated.**  The unconditional recurrence-sparsity, depth-pinch,
window exclusion, divergent bounded-tail exclusion, and exact bank telescope
survived independent algebraic and computational attacks.  The statement
nevertheless asserts a false, inventory-free asymptotic for the quantitative
bank-churn threshold; \(B=1,\ G\to\infty\) is an exact counterinventory.
It also promises an explicit bank-floor constant that neither the card nor
proof provides.  The minimal repair states
\(d^*(G,M)=\alpha P+o(P)\) only on a specified inventory where the lower
order parameters are controlled, with
\(\alpha=\log_3(\log_23)\), treats the maximum with \(D_0\) separately,
and either displays and proves the bank-floor constant or deletes that
consequence.

## L428-repair (a) Restatement

The subject is the repaired statement surface on the open L428 card, not a
proof of its missing divergent-side rate law.  For a positive shortcut-\(T\)
orbit, let \(r\) range over maximal-odd-run anchors, let
\(d_r=v_2(x_r+1)\), let \(e(r)=r+d_r\), and put
\[
 Q_r=D_3(x_{e(r)}).
\]
The repaired headline asserts the exact eventually-always equivalence
\[
 \forall V\ \exists K\ \forall k\ge K,\quad
   \operatorname{pd}(k)\Longrightarrow v_2(x_k+1)>V
\]
if and only if
\[
 \forall W\ \exists R\ \forall\text{ pd anchors }r\ge R,\quad Q_r>W.
\]
The initial finite segment before the first anchor is fenced out only because
both predicates are eventual.

For consecutive anchors the hop identity
\[
 m_{k+1}2^{d_{k+1}+v_k}
   =3^{d_k}m_k+(2^{v_k}-1)
\]
is read as the exact coset condition
\[
 d_{k+1}+v_k
   =v_2(3^{d_k}m_k+2^{v_k}-1),\qquad
 m_k\equiv3^{-d_k}(1-2^{v_k})
       \pmod {2^{d_{k+1}+v_k}}.
\]
Thus the clearance is a global demand computed from the same anchor stream
whose individual hops satisfy these cosets.

The repaired card also asserts that the superseded condition “anchor depths
tend to infinity” is strictly weaker than H1, on any anchor index set, and
that the all-anchor reading fails in the opposite direction; it says both
failures are machine-witnessed.  The cited ladder supplies two infinite
run/gap schedules: increasing depths with gaps \(2i\), and alternating deep
and depth-1 blocks with unit gaps.  The ladder expressly says that neither
schedule is a \(T\)-orbit and that arithmetic realizability is open.

## L428-repair (b) Checklist

The following are the item-by-item verdicts against the frozen checklist.

1. **“almost all” quietly upgraded to “all” — not-applicable.** The repaired
   predicates are eventually-all predicates on explicitly named pd inventories;
   no almost-everywhere premise occurs.
2. **induction that presupposes termination — not-applicable.** The repair uses
   block identities and suffix records, not induction on stopping time.
3. **probabilistic or averaging heuristics presented as proofs —
   not-applicable.** All displayed calculations are deterministic.
4. **circular use of a statement equivalent to Collatz — pass for the repaired
   algebra, failed dependency filed in part (e).** H1 is the property being
   reformulated, not assumed to prove itself.  The open L527 conclusion is not
   consumed.
5. **exceptional sets dropped from density arguments — not-applicable.** There
   is no density argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers — finding.** The two old-depth countermodels are
   admissible abstract parity/run schedules, but no positive integer orbit is
   supplied.  Transporting their separation to the actual-orbit class is
   exactly the missing realizability step.
7. **finite verification (~\(2^{71}\)) cited as more than base-case coverage —
   pass for the abstract schedules, finding for the card's coverage
   sentence.** Closed-form tail inequalities make the two schedule statements
   genuinely infinite; however, no finite or infinite computation in the
   evidence establishes integer-orbit realizability.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — finding.** The relaxed run/gap schedules are used to advertise
   failed implications in the positive shortcut-\(T\)-orbit setting.  They
   establish only failure of derivability from the selected structural laws.
9. **Model-class transport instead of entailment — finding.** A countermodel in
   the larger class of abstract depth schedules does not refute an implication
   in the smaller class of realizable positive-integer orbits.  The ladder
   itself names the missing entailment/realizability obligation.
10. **Uniformity over an infinite family asserted from finitely many instances
    — pass within the relaxed model.** The clearance formulas follow from
    exact score differences for every block; they are not extrapolated from
    400 cases.
11. **Consequence sentences are claim surfaces — finding.** The card's
    “strictly weaker” and “both failures are machine-witnessed” consequences
    exceed the ladder's admitted scope.  In addition, “on any index set” is
    incompatible with the next clause: on all anchors the card says the
    forward implication fails, so that condition is incomparable rather than
    strictly weaker.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    finding.** The repaired \(Q_r\) predicate correctly names pd anchors, but
    the old-depth warning says “on any index set” without distinguishing
    all anchors from pd anchors or actual orbits from abstract schedules.
13. **Reproducibility notes are claims — finding.** The frozen command reran
    successfully and printed that the separations stand “over the structural
    laws.”  That output does not reproduce the stronger actual-orbit wording
    on the card.
14. **Verdict words spelled in full — not-applicable to the frozen author
    artifact.** It carries no verifier verdict.  This report uses the full
    verdict word.
15. **Certified-bracket functions fail loudly — not-applicable.** No capped
    bracket or enclosure routine is used.
16. **A harness leg with no failing input is decoration — finding for the
    actual-orbit clause.** The author has genuine mutations for both abstract
    schedule computations, but no leg can fail when THEOREM-U realizability is
    absent.  The independent leg names the missing-seed/mantissa data as the
    failing input and gives separate algebraic mutations for every retained
    formula.

The neighbouring ensemble-deduplication discipline is inapplicable.  Under
the evidence-tests-each-clause discipline, the untested actual-orbit
strictness sentence is a finding.

## L428-repair (c) Weakest steps

1. **The repaired H1 transfer.**  In a block with clearance \(Q_r\), a run
   point of depth \(a\) is pd exactly when \(5a\ge Q_r\).  Every
   positive-depth pd time pulls back to a pd anchor.  If an even exit is pd,
   then \(Q_r=0\) and its owning anchor is pd as well.  Hence all sufficiently
   late pd times lie in sufficiently late pd-anchor blocks.  The block's
   minimum pd depth is \(0\) when \(Q_r=0\), and
   \(\lceil Q_r/5\rceil\) otherwise.  Rescaling the bound by \(5\) proves
   the equivalence of the two tending predicates.  No merely-unbounded
   quantifier enters.
2. **The coset conversion.**  The next mantissa is odd, so the left side of
   THEOREM U has valuation exactly \(d_{k+1}+v_k\).  Equality gives the
   valuation formula, and multiplication by the odd inverse of \(3^{d_k}\)
   gives the congruence.  This is pointwise.  It identifies the hop data from
   which the global clearance is computed; by itself it proves no rate law.
3. **The record-margin countermodels.**  For blocks \(d_i=i,\ g_i=2i\),
   \[
   r_i={3(i-1)i\over2},\qquad S_{i+1}-S_i=3-6i<0,\qquad
   Q_i=\max(0,3-i).
   \]
   Thus every late exit is depth-zero pd in the abstract schedule.  In the
   alternating schedule \(d_i=i\) for odd \(i\), \(d_i=1\) for even \(i\),
   and \(g_i=1\),
   \[
   Q_i=3i\quad(i\ {\rm odd}),\qquad
   Q_i=3i+1\quad(i\ {\rm even}),
   \]
   while consecutive deep absolute scores differ by \(-2i\).
   Consequently only the deep late anchors are pd and their minimum pd depth
   is \(\lceil3i/5\rceil\).  These calculations are correct, but they take
   place in the abstract schedule class.  No \(m_i\) sequence or positive
   starting integer is produced.

## L428-repair (d) Strongest attack

The strongest attack is the model-class boundary in the card's own ladder.
The L428 statement is set on positive shortcut-\(T\) orbits and says the
old anchor-depth formulation is strictly weaker, with both implication
failures machine-witnessed.  Yet the cited witness page states:

- neither construction exhibits a \(T\)-orbit;
- neither construction claims to;
- realizing even the first schedule arithmetically imposes additional
  divisibility constraints; and
- the schedules establish only separation “over the structural laws.”

This is fatal to the advertised strict logical relation on actual orbits.  A
counterexample in a larger relaxed model proves that the selected structural
laws do not entail the implication; it does not prove that the implication is
false after restricting to realizable positive-integer orbits.  The forward
schedule would in particular realize an H1 orbit, so promoting it to an actual
witness would supply precisely the kind of divergent positive orbit not
presently exhibited by the artifact.

The frozen author command was rerun exactly:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen/math/g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence/main.py
```

It printed all 17 selected checks as `PASS`, reported
`zero_clearance_blocks=298`, `depth0_pd_times=22350`, and
`depth1_anchors=150`, and exited \(0\).  Its final scope sentence was
“both separations stand ... over the structural laws.”  The output is
preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L428_author_record_margin_output.txt`.

The structurally disjoint reproduction is
`.fractal/main.collatz.g1.verify_clearance_chain/harness/L428_repair/main.py`.
Its exact rerun command is:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L428_repair/main.py \
  --blocks 160 \
  --saturation-hops 8 \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L428_repair/results.json
```

Unlike the author's per-time arrays and reverse suffix recurrence, it uses
closed block formulas and direct all-later-anchor comparisons.  The fresh run
found zero formula failures, printed all twelve saturation skeletons
\(2^N-1,2^N-3,2^N-5\) for \(N=32,64,128,256\), and reproduced the exact scope
gap.  Its concrete failing inputs are: block \(3\) under
\(g_i=2i-1\), block \(3\) with the threshold \(5a\) mutated to \(4a\),
shallow block \(2\) when all anchors are mislabeled pd, block \(2\) when its
depth \(1\) is mutated to \(2\), seed \(2^{32}-1\) when \(v_2(x+1)\) is
mutated to \(v_2(x-1)\), and the first backward block when an abstract
\((r,d,g)\) record is mislabeled an actual orbit despite its missing seed,
values, and mantissas.

The repaired \(Q_r\)-along-pd-anchors equivalence itself survived this attack.
The false surface is the claim that the ladder's relaxed countermodels already
establish strictness and both implication failures for the card's actual-orbit
setting.

## L428-repair (e) Dependencies

The live dependency read was repeated from the parent branch's committed
ledger at filing; no merge was performed.

| Row | Live ledger reading | Classification for L428-repair |
| --- | --- | --- |
| L379 | `proved`, numeric ledger value `1`, no stale mark | Supplies THEOREM U and the cycle-only ledger identity.  The hop hypotheses and the pointwise coset conversion match. |
| L378 | `proved`, numeric ledger value `1`, no stale mark | Supplies only the consecutive-deep zero law whose limited scope the repaired card now states correctly. |
| L381 | `proved`, numeric ledger value `1`, no stale mark | Supplies the general cofactor/LOCK context with the stated \(2Em_B\le X_f\) fence.  The one-hop gcd consequence also follows directly from THEOREM U. |
| L577 | `proved`, numeric ledger value `0`, no stale mark | Batch-internal and load-bearing for the closed clearance, pd criterion, recursion, and H1 transfer.  Under the binding whole-row rule it fails because L577's verdict in this report is **refuted-as-stated**.  Under the requested fragment reading, L577(B), the inclusive recursion formula in (C), and (E) survived; only the false exclusivity consequence is unused here. |
| L579 | `proved`, numeric ledger value `0`, no stale mark | Batch-internal and consumed by the “first fragment in hand” sentence.  The whole-row rule fails because L579's verdict here is **refuted-as-stated**.  Under the fragment reading, its bounded-\((g,m)\)-tail exclusion survived; the false asymptotic consequence is not needed by L428's qualitative sentence. |
| L527, L427 | open identification/positioning targets | Neither open conclusion is assumed. |

Thus the strict batch-internal dependency reading fails twice.  The
fragment-level reading preserves the core repaired equivalence but cannot
repair the independent model-class overclaim in the record-margin sentence.

## L428-repair Verdict

**refuted-as-stated.**  The exact equivalence between H1 and
\(Q_r\to\infty\) along pd anchors, with the eventual initial-segment fence,
survived independent re-derivation.  The pinned repair nevertheless says that
old anchor-depth formulations are strictly weaker and that both implication
failures are machine-witnessed in its positive-orbit setting.  Its own ladder
admits that both witnesses are only abstract schedules, not \(T\)-orbits, and
that their arithmetic realizability is open.  Moreover, both batch-internal
premises L577 and L579 failed as whole rows.  A correct repair limits the
record-margin statement to non-entailment over the stated abstract schedule
laws (and says the actual-orbit relation remains open), or supplies the missing
realizability theorem, while citing repaired versions of the two failed rows.

## L580 (a) Restatement

For consecutive anchors write
\[
 x_r+1=2^d m,\qquad
 m'2^{d'+g}=3^d m+(2^g-1),
 \qquad d,d',g\ge1,
\]
with odd endpoint mantissas.  Conditional on the cited qualitative Evertse
finiteness theorem for nondegenerate projective \(S\)-unit equations, L580
asserts two exclusions on a divergent positive shortcut-\(T\) orbit.

1. For each fixed \(M\), only finitely many single hops have both endpoint
   mantissas at most \(M\).  Hence sufficiently late low-bank anchors are
   isolated, the complementary anchors have lower density at least \(1/2\) in
   all-anchor index, and the anchor mantissas have infinite limsup.
2. For each fixed \(M,K\), only finitely many pairs of anchors with both
   endpoint mantissas at most \(M\) are separated by at most \(K\) hops.
   Thus, if low-bank anchors recur infinitely often, the hop distances between
   consecutive such returns tend to infinity.

For leg (a), a fixed endpoint pair gives the four-term equation
\[
 m3^d+2^g-m'2^{g+d'}-1=0.                         \tag{1}
\]
For a \(W\)-hop bridge put
\[
 a_i=d_{i+1}+g_i,\quad A_i=\sum_{j<i}a_j,
 \quad D_i=\sum_{j=i}^{W-1}d_j.
\]
Iteration gives
\[
 m_W2^{A_W}=m_0 3^{D_0}+
   \sum_{i<W}(2^{g_i}-1)2^{A_i}3^{D_{i+1}},       \tag{2}
\]
whose expanded \(2W+2\)-term equation contains only the endpoint mantissas.
The claimed place set is generated by \(2,3,m_0,m_W\); the proof claims no
proper subsum vanishes and that labelled projective term ratios recover every
\(d_i,g_i\).  Pairwise distinct values on a divergent orbit then convert
finitely many exponent words into finitely many visits.

The imported theorem is consumed only as a published result; its proof is not
part of this audit.  The card additionally makes an auditable source-carriage
claim: its source line says a frozen-copy SHA-256 is recorded in `_proof.md`.
The result is explicitly qualitative and ineffective, per fixed \(M,K\), with
no conclusion \(m_r\to\infty\), no clearance comparison, and no transfer from
all anchors to the pd substream.

## L580 (b) Checklist

The following are the item-by-item verdicts against the frozen checklist.

1. **“almost all” quietly upgraded to “all” — not-applicable.** The theorem
   gives a finite exceptional prefix for each fixed parameter choice and its
   consequences retain that quantifier.  The density conclusion follows from
   eventual absence of adjacent low anchors, not from an almost-everywhere
   premise.
2. **induction that presupposes termination — pass.** The induction proving
   (2) is on the fixed finite bridge width \(W\), with the one-hop identity as
   base and no stopping-time assumption.
3. **probabilistic or averaging heuristics presented as proofs —
   not-applicable.** The reduction and all consequences are deterministic.
4. **circular use of a statement equivalent to Collatz — pass for the
   reduction, failed dependency filed in part (e).** No H1 conclusion is
   assumed.  Divergence is a named hypothesis and is used only for the
   visit-once fact.
5. **exceptional sets dropped from density arguments — pass.** Removing the
   finite prefix changes no lower asymptotic density.  A binary tail with no
   two adjacent low anchors has at least one high anchor in every adjacent
   pair, giving lower density at least \(1/2\).
6. **2-adic conjugacy misuse — true-for-the-shift is not
   true-for-the-integers — not-applicable.** The valuation ladder is applied
   to an integer equation satisfied by actual anchor chains; no conjugacy or
   shift-model transport occurs.
7. **finite verification (~\(2^{71}\)) cited as more than base-case coverage —
   pass.** The author computation is labelled an evidence harness, while the
   infinite finiteness statements are derived from the imported theorem.  No
   finite orbit bound is promoted to a proof.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not-applicable.** The argument embeds actual anchor equations into
   a larger \(S\)-unit solution set; finiteness of that larger set validly
   implies finiteness of its actual-orbit subset.
9. **Model-class transport instead of entailment — pass.** The only enlarged
   class is the labelled nondegenerate \(S\)-unit solution class.  The proof
   checks that every relevant anchor word maps into that class and consumes a
   finiteness statement for the larger class, the correct implication
   direction.
10. **Uniformity over an infinite family asserted from finitely many instances
    — pass.** The place set and term count are fixed only after fixing endpoint
    mantissas and \(W\).  The proof then takes a finite union over
    \(m_0,m_W\le M\) and \(1\le W\le K\).  It claims neither an effective nor
    a uniform cutoff as \(M,K\) vary.
11. **Consequence sentences are claim surfaces — finding.** The mathematical
    consequences in (a) and (b) survive re-derivation, but the source line's
    consequence “frozen copy sha256 verified at import: see `_proof.md`” is
    false in the pinned artifact: the proof has no hash and the archive has no
    copy of the cited 1984 paper.
12. **Sequence quantifiers carry inventory bounds in the claim text — pass.**
    Leg (a) ranges over consecutive anchor hops for fixed \(M\); leg (b) over
    all endpoint pairs for fixed \(M,K\); the return-distance conclusion
    quantifies over the low-bank subsequence.  Divergence is present exactly
    where visit-once is needed.
13. **Reproducibility notes are claims — finding.** The author evidence command
    reran with the recorded coverage counts, but the independently searchable
    frozen artifact does not contain the promised SHA-256 in `_proof.md` or a
    frozen 1984 source copy.  The only occurrence of the promise is on the
    card itself.
14. **Verdict words spelled in full — not-applicable to the frozen author
    artifact.** It carries no verifier verdict.  This report uses the full
    verdict word.
15. **Certified-bracket functions fail loudly — not-applicable.** Neither the
    proof nor its evidence relies on a capped enclosure or certified-bracket
    routine.
16. **A harness leg with no failing input is decoration — finding for source
    carriage, pass for the arithmetic legs.** The author's arithmetic mutations
    do fire, but it has no leg for the promised frozen-copy hash.  The
    independent harness names witnesses for reversed carry, omitted positive
    depths, a corrupted prefix exponent, swapped projective coordinates,
    omitted endpoint primes, and the wrong \(x-1\) valuation; its source leg
    would fail if a frozen Evertse-1984 carrier and its matching SHA-256 in
    `_proof.md` were present.

The neighbouring ensemble-deduplication discipline is inapplicable.  Under
the evidence-tests-each-clause discipline, the uncaptured source-carriage
sentence is the failed clause.

## L580 (c) Weakest steps

1. **Imported theorem and place sets.**  Evertse's Theorem 1, specialized to
   \(K=\mathbb Q\) and its \((1,0,S)\)-admissible case, gives finitely many
   projective solutions to a fixed labelled linear equation in nonzero
   \(S\)-units when no proper nonempty subsum vanishes.  For (1),
   \(S=\{\infty,2,3\}\cup\{p:p\mid mm'\}\).  For (2), only primes dividing
   \(2\cdot3\cdot m_0m_W\) occur.  These are finite after the endpoints are
   fixed, and the coordinate count is fixed after \(W\) is fixed.  The cited
   theorem therefore has the needed mathematical scope.
2. **One-hop nondegeneracy.**  In (1), \(m3^d\) and \(-1\) are odd while the
   other terms are even.  Opposite-sign two-term cancellations would require
   \(m3^d=m'2^{g+d'}\), \(m3^d=1\), \(2^g=m'2^{g+d'}\), or \(2^g=1\), each
   impossible using \(d,d',g\ge1\).  A zero three-term subsum would leave a
   zero singleton.  Thus every relevant four-term solution is nondegenerate.
   The fixed `-1` coordinate selects one representative of each projective
   class, and the labelled powers recover \(d,g,d'\).
3. **Bridge identity and nondegeneracy.**  Multiplying the first \(W-1\) bridge
   identity by \(3^{d_{W-1}}\) and substituting the last hop proves (2).  In
   its expanded sum exactly \(3^{D_1}\) and \(-m_0 3^{D_0}\) are odd.  The
   remaining valuations occur in the strict order
   \[
   g_0<A_1<A_1+g_1<A_2<\cdots<A_{W-1}+g_{W-1}<A_W,
   \]
   since every intervening depth is positive.  A zero subsum with one odd
   term fails by parity; one with no odd terms has a unique least valuation;
   one with both would have a nonempty zero complement with none.  Hence no
   proper subsum vanishes.
4. **Recovery and orbit count.**  With labelled positive terms \(P_i\) and
   negative carry terms \(N_i\), the projective ratios
   \(N_i/P_i=2^{g_i}\), \(P_{i+1}/N_i=(2/3)^{d_{i+1}}\), and the two endpoint
   ratios recover the complete exponent word.  A fixed word and \(m_0\) fix
   the source anchor \(2^{d_0}m_0-1\); pairwise distinctness on a divergent
   orbit permits at most one visit.  Finite unions over the bounded endpoint
   and width inventories finish both legs.

## L580 (d) Strongest attack

The strongest mathematical attack targeted vanishing proper subsums and loss
of exponent information under projectivization.  It failed.  Positivity of all
depths and gaps is load-bearing: if \(d=d'=0,m=m'=1,g=1\), the mutated
four-term list \([1,2,-2,-1]\) has the proper zero subsum \(2-2\).  Under the
stated positive hypotheses, the parity census and strict valuation ladder
exclude every subsum type.  The labelled projective ratios are invariant under
common scaling and determine all exponents, so projectivization loses no word
information.  The primary NUMDAM copy of Evertse's 1984 paper was also read:
Theorem 1 has precisely the needed fixed-field, finite-place, fixed-coordinate,
nondegenerate projective finiteness specialization.  This audit does not
purport to re-prove that published theorem.

A separate reproducibility attack succeeded.  The frozen card's citation says
that a frozen copy was SHA-256 verified and that the hash appears in
`_proof.md`.  A search of every frozen byte found only that sentence; the proof
contains neither a hash nor a carrier path, and the archived library has no
copy of the 1984 article.  For comparison only, the independently fetched
NUMDAM PDF used in this audit has SHA-256
`5b02e0e31c546f7f8c6c34071b2caa4d7137be24f16d11d483cdcc65377b2f6d`.
That post-pin scratch download cannot satisfy a frozen-artifact promise.

The frozen author evidence was rerun exactly:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen/math/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/main.py \
  .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L580_author_evidence_results.json
```

It exited \(0\), reported zero failures in seven base legs, fired all four
mutations, and printed `bridge_windows=1650930`, `hops=334324`, and
`saturation_members=513`.  Its output is preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L580_author_evidence_output.txt`.

The structurally disjoint reproduction is
`.fractal/main.collatz.g1.verify_clearance_chain/harness/L580/main.py`.  Its
exact rerun command is:

```sh
python3 .fractal/main.collatz.g1.verify_clearance_chain/harness/L580/main.py \
  --d-max 3 \
  --g-max 3 \
  --endpoint-m-max 63 \
  --source-m-cap 1000000 \
  --bridge-w-max 3 \
  --saturation-hops 6 \
  --frozen-root .fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/frozen \
  --output .fractal/main.collatz.g1.verify_clearance_chain/harness/L580/results.json
```

Unlike the author's forward orbit harvesting and direct bit-mask enumeration,
this harness generates valid chains backward from endpoints and exponent
words, checks proper subsums by a meet-in-the-middle algorithm, and recovers
words from rational projective ratios after multiplying every coordinate by
\(35\).  The accepted run generated 139, 187, and 284 chains at widths 1, 2,
and 3, respectively, with zero arithmetic failures.  It exercised all twelve
required saturation skeletons \(2^N-1,2^N-3,2^N-5\) for
\(N=32,64,128,256\).  The six concrete mathematical failing inputs are printed
in its output; the source-carriage mutation is a frozen Evertse-1984 file
together with its actual SHA-256 in the proof, which would make the
missing-carrier check fail.  The
printed output is preserved at
`.fractal/main.collatz.g1.verify_clearance_chain/tmp/execute/L580_independent_harness_output.txt`.

Thus the reduction to the imported theorem survived, but the card's frozen
source-carriage claim did not.

## L580 (e) Dependencies

The live dependency read was repeated from the parent branch's committed
ledger at filing; no merge was performed.

| Row/source | Live reading | Classification for L580 |
| --- | --- | --- |
| L379 | `proved`, numeric ledger value `1`, no stale mark | Supplies THEOREM U.  Its positive carry and all hop-domain hypotheses match both reductions. |
| L29 | `proved`, numeric ledger value `1`, no stale mark | Part (i) supplies pairwise distinct values on a divergent orbit, exactly at the visit-once step. |
| L577 | `proved`, numeric ledger value `0`, no stale mark | Batch-internal citation for transporting THEOREM U to this anchor stream.  Under the binding whole-row rule it fails because L577 is **refuted-as-stated** here.  Under the requested fragment reading, L577(D) survived and is sufficient. |
| L579 | `proved`, numeric ledger value `0`, no stale mark | Batch-internal comparison for the “strictly strengthens” consequence.  The whole-row rule fails because L579 is **refuted-as-stated** here; its qualitative bounded-tail exclusion in (iv) survived and the comparison itself remains correct. |
| L376 | `proved`, numeric ledger value `1`, no stale mark | Positioning only.  Its \(u=1\) fenced return exclusion is not used to prove either S-unit leg. |
| L381 | `proved`, numeric ledger value `1`, no stale mark | Positioning only.  Its exceptional-fiber result is not used to prove either S-unit leg. |
| Evertse 1984, Theorem 1 / Corollary 1 | Published import, not a ledger row | The original theorem statement was checked from the cited NUMDAM paper.  Fixed field, finite places, fixed coordinate count, nonzero terms, projective form, and absence of proper zero subsums all match.  The paper's proof was not audited. |

The strict batch-internal dependency check therefore fails even though the
specific L577(D) and L579(iv) fragments consumed by the mathematics survived.
Independently, the pinned source-carriage note fails its own reproducibility
check.

## L580 Verdict

**refuted-as-stated.**  Conditional on the cited Evertse theorem, the two
S-unit reductions, both nondegeneracy arguments, both place sets, exponent-word
recovery, visit-once use, and mathematical consequences survived the strongest
attacks.  The pinned card nevertheless makes a false frozen-source claim: the
promised SHA-256 is absent from `_proof.md` and no cited 1984 copy is carried by
the frozen artifact.  Its strict batch-internal L577 and L579 dependencies also
fail as whole rows.  Minimal repair is to carry the cited source and record its
verified hash (or delete the frozen-copy assertion), then cite repaired
statements of the two surviving fragments.

## Batch ordering

The docket was verified in the binding dependency order:

1. L577 — **refuted-as-stated**;
2. L578 — **refuted-as-stated**;
3. L579 — **refuted-as-stated**;
4. L428-repair — **refuted-as-stated**;
5. L580 — **refuted-as-stated**.

There is no batch citation cycle.  L577 was adjudicated before every row that
cites its anchor-stream legs; L579 was adjudicated before L428-repair and L580
used its qualitative exclusion.  Under the binding whole-row rule, those
internal citations do not pass because the cited rows did not pass.  For the
commissioner's requested dual reading, the specific fragments actually used by
later mathematics did survive: L577(B), the inclusive formula in L577(C),
L577(D), L577(E), and L579(iv).  Those fragment-level survivals do not erase
any row's independent as-stated finding.
