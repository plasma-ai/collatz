# Wave-1 independent verification harness

This harness attacks the pinned C0CHAIN, PROPW, PSILOCK, and THMQ surfaces.
It is stdlib-only and deterministic. Every verdict-bearing comparison uses
integers or `fractions.Fraction`; no floating-point comparison grounds a
verdict.

Run all independent legs from the repository root:

`python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py`

To preserve the same printed artifact used by the report:

`mkdir -p .fractal/main.collatz.g1.verify_demand_cluster/harness/output && python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/run_all.py 2>&1 | tee .fractal/main.collatz.g1.verify_demand_cluster/harness/output/run_all.out`

Individual commands are:

- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_c0chain.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_propw.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_psilock.py`
- `python3 .fractal/main.collatz.g1.verify_demand_cluster/harness/leg_thmq.py`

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

Every orbit-generating leg includes the standing skeletons
\(2^N-1,2^N-3,2^N-5\) at exponents 12 and 16. PROPW uses them as computable
non-TENDING controls; THMQ uses them as wrong-witness mutation controls.

Fresh author-side reruns and their exact commands live in
`author_reruns/README.md`.
