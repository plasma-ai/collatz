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
  and the fresh post-extraction listing printed the rooted L577, L578, and
  L579 directories. SHA-256 values were printed for the frozen verifier
  charter and both new claim cards. The working-tree copies of `math/` were
  not used for adjudication.
- Passive inbox listings printed `[]` at EXECUTE entry and again at filing.
  There were no arrival UUIDs, and no inbox body was opened.
- `fractal radio subs --json` printed `[]` at both checks. No subscription
  existed or was added.
- Outbound findings were sent only after confirmation: UUID `51236B77` for
  L577, `D62BD85A` for L578, and `1A81D908` for L579. Outbound reporting does
  not open the inbox.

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
