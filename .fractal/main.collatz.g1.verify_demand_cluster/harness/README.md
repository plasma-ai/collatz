# Demand-cluster independent verification harness

This harness attacks all six pinned docket surfaces and all five reached
spares. It is stdlib-only and deterministic. Every verdict-bearing comparison
uses integers or `fractions.Fraction`; no floating-point comparison grounds a
verdict. A zero process status means that every detector behaved as specified,
including detectors expected to print a filed counterexample or proof gap; it
does **not** mean that every audited subject passed.

Run all independent legs from the repository root:

`python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py`

To preserve the same printed artifact used by the report:

`mkdir -p .fractal/main.collatz.g1.verify_demand_cluster/harness/output && python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py 2>&1 | tee .fractal/main.collatz.g1.verify_demand_cluster/harness/output/run_all.out`

Individual commands are:

- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_c0chain.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_propw.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_psilock.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_thmq.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_fidelity_transcription.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_thmacd.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s1_undercut.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s2_l614.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s3_posttape.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s4_clearwall.py --root .`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_s5_propdelta.py --root .`

## Structural disjointness

- **Lot A (C0CHAIN--PSILOCK).** The author residue leg uses the closed carry
  recurrence; `leg_c0chain.py` instead lifts residue bits by raw shortcut-orbit
  simulation. PROPW's author warrant counts asymptotic factor shapes from
  block offsets; `leg_propw.py` hashes the factors themselves, cross-checks
  the generator against a closed quadratic endpoint test, and certifies the
  repaired lower-bound families by set inclusion. The author Psi calibration
  builds a full time-indexed depth
  array and its suffix maxima and uses the carry recurrence for height;
  `leg_psilock.py` jumps anchor-to-anchor, finds records only in the anchor
  score stream, and reconstructs \(P,S,H\) from raw values and odd-step counts.
  These routes do not share the carry-recursion or full-depth-array bug classes.
- **Lot B (THMQ).** The author proof obtains \(25K^2\) from a three-case
  classification. `leg_thmq.py` builds the word from exact power comparisons
  and directly hashes every length-\(K\) window on two independently long
  prefixes. It separately audits the proof constants, so a classification
  omission cannot make the direct census agree.
- **FIDELITY.** `leg_fidelity_transcription.py` independently extracts both
  pinned pages and applies mutation-sensitive source/target predicates rather
  than re-running carrier arithmetic.
- **THMACD.** The author conditional-law route enumerates odd seeds and runs
  their shortcut orbits; its staircase route triangularly lifts words.
  `leg_thmacd.py` enumerates words, computes residues from the closed carry
  congruence, exhausts unions of prefix cylinders, and obtains staircases by
  rational modular inversion. It also independently reconstructs the exact
  level-21 G2 atom table.
- **S1-UNDERCUT.** The author checks reconstruct live pd blocks.
  `leg_s1_undercut.py` instead compares the pinned source/target clauses and
  exhausts the ceiling/slack arithmetic symbolically.
- **S2-L614.** The author builds finite source classes and raw-replays them.
  `leg_s2_l614.py` uses inverse-cylinder residues and the two possible next
  lifts to expose the finite/global quantifier splice.
- **S3-POSTTAPE.** The author scans steering values and replays all shortcut
  times. `leg_s3_posttape.py` lifts the exponent logarithm one bit at a time
  and jumps anchor-to-anchor by the maximal-run formula.
- **S4-CLEARWALL.** The author constructs two large wall witnesses and uses
  BSGS for the BANK sample. `leg_s4_clearwall.py` exhausts small reverse
  blocks, checks the schedule and gauge symbolically, and brute-forces the
  small completion logarithm.
- **S5-WELDESCAPE.** The author enumerates words and computes their residues.
  `leg_s5_propdelta.py` enumerates odd residues in the reverse direction and
  generates their actual shortcut words.

## Named failing inputs

- C0CHAIN: \(N=1,R_1=0\) makes the filed no-additive-constant coding bound
  read \(K(0)\le0\); the zero-carry mutation fails on word `(1)`, and the
  non-strict stabilization mutation fails at \(M=8,N=3\).
- PROPW: \(d=4,K=10\), offset zero, contains only one zero, rejecting the
  uncorrected \(K=2d+2\) count. A constant-depth generator mutation loses
  TENDING clearance.
- PSILOCK: replacing \(\lceil Q/5\rceil\) by \(Q\) fails at seed 27,
  anchor \(r=14\). The scope inventory also rejects the reading that the cap
  alone supplies L579's bounded-gap consecutive-tail hypotheses.
- THMQ: \(1.04=26/25\) is strictly *below* \((9/8)^{1/3}\), rejecting that
  displayed intermediate inequality. The direct census rejects
  \(p(64)\le0.7\cdot64^2\), and substituting the \(2^{16}-3\) boundary orbit
  word fails witness identity.
- FIDELITY: broaden the carrier to all \(M^+\), revive the withdrawn CAP
  statement, delete the sharp lower endpoint, call the cells a partition, or
  delete candidate conditionality.
- THMACD: the empty conditioning event; the wrong dictionary sign at
  \(2^{24}-1\); deleted \(D\ge2\) at \(D=1,m=2\); a shifted geometric tail;
  and the false five-percent G2@V=5 atom summary.
- S1-UNDERCUT: \(\delta_{13}\mapsto\beta\) at \(x=13,J=1\), \(x\ge12\),
  deletion of the \(K\)-window or \(Q>0\) fences, revived EARLY, and wrong
  carry sign at \(2^{24}-1\).
- S2-L614: exchange \(\forall W\exists n\) with \(\exists n\forall W\);
  linear \(d_0=3\); variant \(d_0=17\); wrong carry sign at \(2^{24}-1\).
- S3-POSTTAPE: floor instead of ceiling at \(V=4\), even \(q=2\), deleted
  no-hijack, and wrong carry sign at \(2^{24}-1\).
- S4-CLEARWALL: \(d_0=2\) for strict score decrease, deleted block support,
  treating the cheap completion as post-tape, and wrong carry sign at
  \(2^{24}-1\).
- S5-WELDESCAPE: extend the tail formula through \(K=N\), include even
  residues, claim a conditional grammar law, or reverse the carry sign.

Every numerical leg includes the standing skeletons
\(2^N-1,2^N-3,2^N-5\). Wave-1 legs use exponents 12 and 16; the wave-2 and
spare legs use exponents 24, 32, and 40. The FIDELITY surface-only leg has
no orbit-valued clause; its five source mutations are its falsifying inputs.

Fresh author-side reruns and their exact commands live in
`author_reruns/README.md`.
