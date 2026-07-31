---
name: report
desc: |
  Independent refutation-charged verification report for the pinned
  L600, L601, L599 tape-pair docket.
tags: []
sources: []
created: 2026-07-30T10:16:19Z
updated: 2026-07-30T10:16:19Z
---

# report

[[_index|..]]

[[report/harness/_index|harness/]]: Exact-integer independent reproduction and adversarial legs for the
tape-pair verification docket.

***

## Header

- **Verify vehicle:** `main.collatz.g1.verify_tape_pair`.
- **Branch audited:** `main.collatz.g1`.
- **Pinned commit:** `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`.
- **Subject roots read from the pin:**
  `math/g1_tower/L600_post_tape_universality/` (`_index.md`,
  `_proof.md`, and the complete `evidence/` tree);
  `math/g1_tower/L601_tape_infinitude_form/` (`_index.md` and the
  complete `evidence/` tree); and
  `math/g1_tower/L599_record_skeleton_package/` (`_index.md`,
  `_proof.md`, and `evidence/`).
- **Pinned context roots read:** `math/lemmas.md`,
  `wiki/nodes/verify.md`, `wiki/anatomy.md`,
  `math/g1_tower/L577_anchor_clearance_reduction/`, and
  `math/g1_tower/L379_break_rewrite_dissolved/`;
  for L599, also `math/g1_tower/L578_clearance_financing_cap/`,
  `math/g1_tower/L579_bounded_recycling_exclusion/`, and
  `math/spine_potential/L527_g1_tower_kill/leads/flat_face_bank_price/`.
- **Preserved independent harness:**
  `.fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/`.
  All verifier computations use exact integers (and, where L601 requires
  them, exact rational numbers); no floating-point comparison is used.

## Independence

- At the boundary check, `git status` showed no project change outside this
  verifier's own commissioned, then-untracked seed scaffold. There was no
  `MERGE_HEAD`, and
  `git log --merges main.collatz.g1..HEAD` printed no merge commit. All writes
  since that check remain under `.fractal/main.collatz.g1.verify_tape_pair/`.
- `git merge-base HEAD main.collatz.g1` printed
  `3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`, the first-check hash. A later
  recheck printed the same merge-base and `HEAD`; the parent tip had advanced
  outward to `4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`, without entering this
  branch.
- `git cat-file -t 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6`
  printed `commit`. The artifact was extracted by
  `git archive 3b0c8dd015a468cb76a32bcfa4713e108c2b27e6 ... | tar -xf -`,
  and the printed inventory contained every subject page and evidence script
  named above. No audited claim byte was read from a working tree.
- `fractal radio subs --json` printed `[]` at the first check and again before
  the verdict. No subscription was added.
- Sealed-inbox arrivals: UUID `5CC529CC`, from `main.collatz.g1`, priority 7,
  subject `Commission: tape-pair docket #3 (L600, L601, L599), pin
  3b0c8dd0`. Its body was not read because it was not a parent KILL/STOP
  directive.

## L600 (a) Restatement

L600 first sets up the inverse parity cylinder for the shortcut map. A
length-\(N\) parity prefix has a unique residue
\(R_N=-C_N3^{-O_N}\pmod {2^N}\), its next lift differs by
\(\eta_N2^N\), and on an actual nonnegative seed the \(\eta_N\) are exactly
the seed's binary digits.

THEOREM 1 then asserts that every finite odd-start parity word \(w\) of length
\(H\) occurs at
\[
y=(9^q-1)/8=T^{2q+3}(2^{2q}-1)
\]
for a unique odd \(q\in[1,2^H)\); the Mersenne seed has exhausted all its
nonzero binary digits three steps before this word starts. LEMMA A gives the
exact bank-comparison inequality and its large-mantissa sign simplification.
LEMMA B says depth is read from odd-run lengths and further labels \(D3\), pd,
and clearance positional when the observed window contains the relevant
attainer. LEMMA C says the mantissas' 3-adic valuations on this Mersenne family
eventually depend only on the fixed word and the limiting 3-adic residue
\(-8^{-1}\).

THEOREM 2 extends \(q\) through its class
\(q=q_0+t2^H\). It claims not only the fixed parity word and zero post-tape
access, but eventual equality, for all large \(t\), of every listed
anchor-stream datum, including pd flags and the exact clearances. The
COROLLARY then excludes every finite-window positional implication forcing
positive access, classifies the only surviving inputs as an infinite tail,
seed bitlength, or orbit-versus-seed archimedean data, and adds the stronger
claim that a minimal lift has access about half the word length while a
post-tape lift has access zero.

The card additionally reports 1,781,129 tested bank hops, the finite
THEOREM-1 and THEOREM-2 evidence coverage, a nonempty post-tape type-B block,
no claim about a divergent orbit, and no novelty claim for the classical
parity-vector and LTE ingredients.

## L600 (b) Checklist

Canonical modes:

- **"almost all" quietly upgraded to "all": not applicable.** No
  density-one premise is promoted. The defect is instead a false uniform
  eventual assertion over all representatives.
- **induction that presupposes termination: not applicable.** The proof uses no
  induction on an orbit's termination.
- **probabilistic or averaging heuristics presented as proofs: survives this
  attack.** The bank census and informal half-density remark do not carry
  THEOREM 1 or LEMMA A. The half-density consequence is separately defective
  as a consequence sentence below.
- **circular use of a statement equivalent to Collatz: survives this attack.**
  The constructed seeds are finite ordinary integers; no all-orbits-home
  statement is invoked.
- **exceptional sets dropped from density arguments: not applicable.** No
  density argument carries a proved clause.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  survives for THEOREM 1.** The residue construction is followed by the
  explicit positive integer \(2^{2q}-1\), so this part returns from
  \(\mathbb Z_2\) to an actual orbit. It does not rescue the clearance clause.
- **finite verification (~2^71) cited as more than base-case coverage:
  fails on the advertised THEOREM-2 coverage.** The author run checks six
  words at \(t=0,\ldots,3\), and one two-representative comparison, while the
  statement is uniform over an infinite representative family. There is a
  purported proof, but its clearance inference is false.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not applicable.** Every computed trajectory uses the stated shortcut
  map.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No
  certificate class is classified by a syntactic analogy.
- **Uniformity over an infinite family asserted from finitely many instances:
  fails.** More strongly than a finite-evidence gap, the fixed \(H=2,w=10\)
  family has unbounded clearance on arbitrarily large \(t\); see part (d).
- **Consequence sentences are claim surfaces: fails.** The COROLLARY includes
  clearance among finite-window positional data even though clearance reads
  the unbounded future. Its claim that THEOREM 2 rules out every unrealizable
  antecedent is also too strong: THEOREM 2 realizes every parity word, not
  every arbitrary conjunction of derived values. Finally,
  \(I_J\approx H/2\) for the minimal lift is not universal; for
  \(w=1^H\), the minimal lift is \(2^H-1\) and has \(H\), not about \(H/2\),
  nonzero bits. The useful zero-versus-nonzero conclusion survives without
  that estimate.
- **Sequence quantifiers carry inventory bounds in the claim text: fails.**
  LEMMA B's qualifier requires a window containing the future attaining
  index. THEOREM 2 drops that inventory bound when it quantifies over a fixed
  length-\(H\) window and nevertheless asserts stable pd and clearance data.
- **Reproducibility notes are claims: partially reproduces, but fails as
  coverage for the full statement.** The fresh author driver printed
  `FAILURES: 0`, `hops = 1781129`, and
  `POST-TAPE UNIVERSALITY EVIDENCE: ALL CHECKS PASS`. None of its four
  subordinate scripts computes \(D3\) or \(Q\), so no printed check covers the
  clause that fell.
- **Verdict words spelled in full: applicable here and satisfied.** This report
  uses `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** No certified
  numerical bracket routine is used.
- **A harness leg with no failing input is decoration: author coverage fails
  for clearance; verifier legs satisfy the rule.** The independent
  reproduction rejects a flipped first parity letter, and the refutation leg
  rejects a flipped top bit of the lifted \(q\) residue. Those are the named
  inputs on which the corresponding check fails.

Pointed-elsewhere disciplines: merged-orbit deduplication is not applicable.
The evidence-tests-its-own-clauses discipline fails at the untested clearance
and pd stability clause.

## L600 (c) Weakest steps

1. **THEOREM 1 re-derived.** LTE gives
   \(v_2(9^h-1)=3+v_2(h)\), hence
   \(v_2(f(q)-f(q'))=v_2(q-q')\) for
   \(f(q)=(9^q-1)/8\). Thus \(f\) permutes every residue ring
   \(\mathbb Z/2^H\mathbb Z\), preserves parity, and reaches the unique
   odd residue for \(w\). In \(u=x+1\), each of the first \(2q\) odd steps
   sends \(u\) to \(3u/2\); then \(9^q-1\) has valuation exactly 3, giving
   exactly three halvings to \(f(q)\). The Mersenne seed's last nonzero bit
   is at index \(2q-1\). The disjoint backward-cylinder/Hensel harness checked
   all 255 odd-start words through \(H=8\).
2. **The large-representative local data re-derived.** THEOREM U rearranges
   exactly to
   \[
   m'\le m\iff(2^{d'+g}-3^d)m\ge 2^g-1.
   \]
   Every fixed-window mantissa has a fixed positive coefficient of
   \(y\), so it tends to infinity and the finite collection of LEMMA-A
   thresholds is eventually active simultaneously. For LEMMA C, the
   3-adic limit of each numerator is nonzero: equality
   \(C_r+2^r=3^{O_r}/8\) would give an even left side after multiplying by
   8 and an odd right side. Hence each 3-adic valuation, unlike clearance,
   is eventually constant.
3. **The earliest unsupported implication.** A finite parity prefix fixes
   depths only inside that prefix. It does not fix the future maximum defining
   \(D3\), pd, or clearance unless the attainer is known to lie inside the
   prefix. THEOREM 2 supplies no such uniform attainer bound. The isometry
   actually supplies the opposite: every finite extension can be imposed
   within arbitrarily late representatives.

## L600 (d) Strongest attack

The attack succeeds. Fix \(H=2\), \(w=(1,0)\), so \(q_0=1\bmod 4\).
For any \(r\ge1\), prescribe the longer parity prefix
\[
W_r=(1,0,0,\underbrace{1,\ldots,1}_{r\ \mathrm{times}},0)
\]
of length \(K=r+4\). The parity-cylinder bijection gives its unique residue
\(R_r\bmod2^K\), and the proved isometry gives a unique
\(q_r\bmod2^K\) with \(f(q_r)\equiv R_r\pmod{2^K}\). Prefix compatibility
forces \(q_r\equiv1\pmod4\). Every
\(q=q_r+s2^K\), \(s\ge0\), therefore belongs to the original
\(q=1+4t\) family, realizes \(W_r\), and makes \(t\) arbitrarily large.

At time 0 this word starts an anchor of depth 1, whose even exit is \(e=1\).
At absolute time 3 it starts an anchor of depth \(r\). Directly from the
definition,
\[
Q_0=D3(x_1)\ge 3r-2(3-1)=3r-4.
\]
Given any proposed eventual onset \(T\) and any bound \(M\), first choose
\(r>(M+4)/3\), then choose \(s\) so that \(t\ge T\). Thus the clearance is
unbounded on arbitrarily late representatives of one fixed \(H,w\) family.
It cannot take the same value for all large \(t\).

Exact bounded rerun:
`.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python
.fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/l600_clearance_refutation.py
--max-depth 64`. It printed compatible classes through depth 64, the largest
checked lower bound \(Q_0\ge188\), arbitrary progressions
\(t=t_0+s2^{K-2}\), and rejection of the deliberately flipped \(q\)-bit.

The structurally disjoint reproduction command is
`.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python
.fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/l600_reproduction.py
--max-h 8 --boundary-max-n 64`. It constructs residues backward and lifts
\(q\) bitwise, whereas the author enumerates candidate residues and \(q\)
forward. It printed 255 THEOREM-1 words and all nine seeds
\(2^N-1,2^N-3,2^N-5\) at \(N=16,32,64\), with every cylinder prefix and
\(\eta\)-bit checked.

The author rerun command, executed under a 900-second wrapper from the pinned
tree, was:
`ROOT=$(pwd); PY="$ROOT/.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python";
EVID="$ROOT/.fractal/main.collatz.g1.verify_tape_pair/tmp/pin/math/g1_tower/L600_post_tape_universality/evidence";
"$PY" -c 'import subprocess,sys; p=subprocess.run([sys.argv[1],
"main.py"], cwd=sys.argv[2], timeout=900); raise SystemExit(p.returncode)'
"$PY" "$EVID"`.
Its full 53-line output is preserved at
`.fractal/main.collatz.g1.verify_tape_pair/tmp/execute/l600_author_main_retry.out`.

## L600 (e) Dependencies

At this verdict filing, the sanctioned live read
`git show main.collatz.g1:math/lemmas.md` printed L379 as proved with ledger
field `1`, L577 as proved with field `0`, L527 as open with no numeric field,
and no stale mark on these rows. L326, cited by the COROLLARY's cross-horn
sentence but omitted from `depends_on`, printed proved with field `1`.

The only external theorem premise needed by the surviving proof is L379's
THEOREM U hop identity, so it meets clause (e). L527 supplies definitions and
L577 supplies anchor terminology; neither unproved assertion is needed:
attainment of \(D3\) follows directly from
\(x_j+1\le(3/2)^j(x_0+1)\) and \(27<32\), and the run/anchor formulas were
re-derived above. The refutation's clearance lower bound follows from the
definition of \(D3\), independently of L577's ledger standing. L326 is a
substantive undeclared citation only for the card's additional claim that
archimedean input is pre-killed; its live field would satisfy clause (e), but
the missing dependency disclosure is a card defect. None of these readings
repairs the false THEOREM 2 clause.

## L600 Verdict

**refuted-as-stated.** THEOREM 2(3) falsely asserts eventual constancy of
clearance on a fixed finite word, and the COROLLARY consequently misclassifies
clearance as finite-window positional data. THEOREM 1, LEMMA A, the local
depth-run statement, the corrected 3-adic stability argument, and zero
post-tape access survive this refutation.

## L601 (a) Restatement

For an infinite parity word \(w\), L601 forms its compatible inverse-cylinder
residues and their 2-adic limit \(\nu(w)\). It rewrites the exact cylinder
identity as
\[
x_N=P_N(n+S_N),\qquad
P_N=\frac{3^{O_N}}{2^N},\quad
S_N=\sum_{k<N}\omega_k2^k3^{-O_{k+1}},
\]
and defines the word-only divergence condition
\(\mathrm{DIV}^*(w): P_N(1+S_N)\to\infty\). For every fixed positive
integer seed realizing \(w\), the sandwich
\[
P_N(1+S_N)\le x_N\le nP_N(1+S_N)
\]
makes DIV* equivalent to actual divergence.

The PROPOSITION says that if DIV* and H1 hold and \(\nu(w)\) has finitely
many nonzero binary digits, then \(\nu(w)\) is a positive integer realizing
the word and is an L527 counterexample; conversely every such counterexample
gives such a word. TIF* is the negation of that counterexample class: every
word satisfying DIV* and H1 has infinitely many nonzero digits in
\(\nu(w)\). It is claimed as an exact iff with L527, without restricting the
word class and without claiming a reduction.

The card's positionality inventory also imports L600 LEMMA A for bank
direction and the associated regime labels. Its hypothesis-economy note says
that on positive integer orbits H1 alone forces divergence: arbitrarily deep
late pd times make the orbit unbounded, and an unbounded deterministic positive
integer orbit cannot have finite liminf without repeating a value and becoming
bounded. The naive \(P_N\to\infty\) condition is fenced as sufficient but not
the exact DIV* condition. Finally, the evidence prose asserts that two
explicit infinite templates have 2-adic residues with bitlength and one-count
growing forever at density about one half.

## L601 (b) Checklist

Canonical modes:

- **"almost all" quietly upgraded to "all": not applicable.** The core
  proposition is pointwise in every word satisfying its hypotheses.
- **induction that presupposes termination: not applicable.** Prefix
  compatibility is finite at each \(N\); no orbit-termination induction is
  used.
- **probabilistic or averaging heuristics presented as proofs: fails on one
  card note, not on the core iff.** The observed approximately one-half
  one-bit density of five prefixes is used to say the templates pay access
  forever. That inference is empirical, not a proof.
- **circular use of a statement equivalent to Collatz: survives.** TIF* is
  expressly reported as an equivalent formulation, not as evidence for L527.
  The proposition itself is a direct correspondence of counterexamples.
- **exceptional sets dropped from density arguments: not applicable.** No
  density exceptional set carries the iff.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  survives the boundary attack.** The proof returns to an actual integer only
  after finite binary support makes \(\nu(w)\in\mathbb Z_{\ge0}\). Equality
  of every prefix residue then forces the integer orbit to realize the word.
- **finite verification (~2^71) cited as more than base-case coverage: fails
  on the template note.** Five tabulated prefix lengths cannot prove that
  bitlength and one-count grow without bound, or that a later binary tail
  never terminates. The algebraic proposition has an independent proof and
  does not rely on those tables.
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not applicable.** DIV* is related to actual integer trajectories by
  an exact identity and fixed-factor sandwich.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No
  axiom-system extension is classified syntactically.
- **Uniformity over an infinite family asserted from finitely many instances:
  fails.** `tape_infinitude.py` prints \(K=8,16,32,48,64\) and then says the
  infinite 2-adic expansions do not terminate and pay density about one half
  forever. No uniform argument follows the table.
- **Consequence sentences are claim surfaces: partially fails.** The
  template's “in full, forever” sentence exceeds its evidence. The
  naive-form warning itself survives when scoped to abstract words: the
  exact critical word in part (d) has \(1\le P_N<3\) but DIV* growing at
  least linearly. It does not exhibit a divergent positive integer orbit, so
  the phrase “an orbit” must not be read as such an existence claim.
- **Sequence quantifiers carry inventory bounds in the claim text:
  survives for H1 and fails if weakened.** H1 uses the full infinite pd
  inventory and the eventually-always quantifier. The exact witness in part
  (d) has DIV* and unbounded pd depths but recurrent shallow pd anchors, so
  mere unboundedness is a strictly different word class.
- **Reproducibility notes are claims: mixed verdict.** The fresh author driver
  printed zero identity mismatches,
  `VERDICT: PASS h1_implies_div_check`, and
  `TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS`, matching its finite runs. Its
  final infinite-template interpretation is not reproduced by a finite run,
  and one supposedly exact display converts a rational to `float`.
- **Verdict words spelled in full: applicable here and satisfied.** This report
  uses `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** No certified
  bracket routine carries the proof.
- **A harness leg with no failing input is decoration: verifier legs satisfy
  the rule.** The identity leg rejects a cylinder carry with its injected term
  shifted from \(2^k\) to \(2^{k+1}\); the H1-weakening leg rejects the
  forbidden depth jump \(2\to5\), which would violate the pd-score condition.

Pointed-elsewhere disciplines: merged-orbit deduplication is not applicable.
The evidence-tests-its-own-clauses discipline fails for the card's asserted
infinite template behavior, but the independent boundary leg covers every
clause of the finite cylinder/sandwich calculation.

## L601 (c) Weakest steps

1. **Finite support and genuine realization.** A 2-adic integer has finitely
   many nonzero standard binary digits exactly when it is a nonnegative
   ordinary integer. If \(\nu(w)=n\), then
   \(n\equiv R_N\pmod{2^N}\) for every \(N\); uniqueness of the parity
   cylinder gives every finite prefix of the actual orbit of \(n\), hence the
   whole word. If \(n=0\), every \(R_N=0\), so \(w\) is all even and
   \(P_N(1+S_N)=2^{-N}\), contradicting DIV*. Thus the proposition obtains
   \(n\ge1\). The all-even, eventually-zero, and \(w_0=0\) attacks all fail at
   exactly these fences.
2. **Exact divergence equivalence.** The carry expansion gives
   \(C_N=3^{O_N}S_N\), hence the displayed identity. For \(n\ge1\),
   \(1+S_N\le n+S_N\le n(1+S_N)\). Both directions of convergence to
   \(+\infty\) follow from this fixed-factor sandwich, with no class
   restriction. Conversely an integer counterexample has \(\nu(w)=n\) and
   satisfies the word conditions, so the TIF* correspondence is exact.
3. **Integer-slice H1 note and its fence.** H1 plus recurrence of pd times
   supplies arbitrarily deep pd values, and
   \(2^d\mid x+1\), \(x\ge1\), gives \(x\ge2^d-1\). If an unbounded
   positive deterministic orbit did not tend to infinity, one value in a
   finite initial interval would recur, making the tail periodic and bounded.
   Thus the note is valid. Replacing H1 by unbounded pd depths does not give
   the same iff: it enlarges the abstract DIV* word class, as the explicit
   ramp witness shows.

## L601 (d) Strongest attack

The direct boundary attacks fail:

- all-even \(w\) has \(\nu=0\) but DIV* \(=2^{-N}\), so it never enters the
  proposition;
- a nonzero eventually-zero word has fixed \(O,C,S\), a nonzero negative
  odd-denominator 2-adic rational seed, and exponentially decaying DIV*;
- an even-start word is harmless: the seed 6 was reconstructed from all 32
  tested cylinder prefixes, beginning with \(w_0=0\);
- every tested positive seed obeyed both sides of the exact sandwich.

The weakening attack succeeds only as a fence test, not as an integer
counterexample. Concatenate anchor blocks \(1^{d_i}0\). Repeatedly ramp from
depth 2 by
\[
d_{i+1}=\left\lfloor\frac{5d_i+2}{3}\right\rfloor
\]
to increasing peaks, then reset to 2. Since
\(3d_{i+1}\le5d_i+2\), the absolute anchor scores are nonincreasing, so every
anchor is pd. Peak depths are unbounded, but depth 2 recurs forever, so H1
fails. Each block multiplies \(P\) by
\(3^d/2^{d+1}\ge9/8\), so DIV* holds. Thus “unbounded” cannot replace H1 in
an equivalent reformulation of L527.

The exact naive-form witness sets
\[
O_N=\min\{o:3^o\ge2^N\},\qquad \omega_{N-1}=O_N-O_{N-1}.
\]
Then \(1\le P_N<3\). Every odd contribution to \(S_N\) is
\(1/(2P_{k+1})>1/6\), while \(O_N\ge N/2\); hence
\(P_N(1+S_N)\ge1+N/12\to\infty\), even though \(P_N\) is bounded.

Exact reruns:

- `.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python
  .fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/l601_reproduction.py
  --boundary-max-n 64 --linear-length 512` printed all nine boundary
  seeds \(2^N-1,2^N-3,2^N-5\) at \(N=16,32,64\), the three boundary-word
  classes, and the exact linear corner through \(N=512\).

- `.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python
  .fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/l601_h1_weakening.py
  --max-peak 256` printed 44 checked anchors, sampled maximum depth 265,
  seven depth-2 resets, nonincreasing scores, and the negative control.

- The fresh author driver used the same 900-second wrapper form as L600 with
  `EVID=.../tmp/pin/math/g1_tower/L601_tape_infinitude_form/evidence`;
  its complete 56-line output is
  `.fractal/main.collatz.g1.verify_tape_pair/tmp/execute/l601_author_main.out`.

The attack that defeats the whole pinned audit is dependency-structural:
positionality item 2 expressly consumes L600 LEMMA A batch-internally. L600's
prior verdict is `refuted-as-stated`, so the binding batch rule refuses the
citation even though this report independently recovered LEMMA A as a surviving
fragment.

## L601 (e) Dependencies

Immediately before filing, the sanctioned live ledger read printed:
L379 proved with numeric field `1`; L527 open with no numeric field; L577
proved with field `0`; L600 proved with field `0`; and no stale mark on the
listed rows. The parent tip remained
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9`.

L379's hop identity meets clause (e). L527's definitions and helper facts and
L577's vocabulary need not be taken as unproved premises: prefix uniqueness,
\(D3\) attainment, and recurrence of suffix maximizers were re-derived
directly. The reference to L529 is definitional only. The external
parity-cylinder fact is also derived by the closed residue formula in the
independent harness.

The batch-internal L600 citation fails clause (e), decisively. The contract
states that an internal citation is admissible if and only if the cited claim
passes earlier in the report. L600 did not pass. A surviving LEMMA A fragment
does not change that whole-row verdict; the pinned L601 card still declares and
uses the L600 edge. This failure is independent of the surviving core
proposition.

## L601 Verdict

**refuted-as-stated.** The exact \(\nu\)/DIV*/H1 proposition, its converse,
the no-class-restriction TIF* formulation, the boundary cases, the exact
sandwich, the naive-form fence, and the integer-slice H1 note survive. The
pinned full card nevertheless fails the mandatory batch dependency rule after
L600's refutation, and its finite template tables additionally do not prove the
asserted infinite nontermination and one-bit-density behavior.

## L599 (a) Restatement

L599 consolidates the plus-lane anchor bookkeeping.  With
\(a_t=v_2(x_t+1)\), \(B_t=3a_t-2t\), anchor depth \(d_i\), exit
\(e_i=\rho_i+d_i\), gap \(g_i=\rho_{i+1}-e_i\), mantissa \(m_i\), and
clearance \(Q_i=D3(x_{e_i})\), it asserts:

1. the exact global decay bound
   \(2^{a_t+t}\le3^t(x_0+1)\), equivalently
   \(B_t\le3\log_2(x_0+1)-(5-3\log_2 3)t\);
2. for every anchor, including \(Q_i=0\), the first later anchor attaining
   the future maximum score is the first later pd anchor, yields the clipped
   formula for \(Q_i\), and gives disjoint windows between consecutive pd
   anchors;
3. the pd cap \(Q_i\le5d_i\le5\log_2(x_{\rho_i}+1)\), together with
   L578(a)–(d)'s imported financing, divergent-tail, and packing bounds;
4. THEOREM U's plus-carry telescope with
   \(f_i=1+(2^{g_i}-1)/(3^{d_i}m_i)>1\),
   \(\epsilon_i=\log_2 f_i>0\), and
   \(\sum_{i<H}\epsilon_i<\log_2(H+1)\) on a pairwise-distinct-value
   segment;
5. every tied future-score maximizer is pd;
6. on the positive-clearance face, the immediate reset term attains exactly
   when the next anchor is pd, with reset priority at ties and no such iff at
   \(Q_i=0\);
7. for consecutive pd anchors \(i<j\), with \(h\) the immediately preceding
   member of the complete anchor list, the exact terminal-deferral identity
   \(3d_j-2g_h=Q_i+2(e_h-e_i)\); and
8. the cited score/bank identity
   \[
   B_{\rho_i}-B_{\rho_{i+1}}
     =5d_i+2g_i-3d_{i+1}
     =3\beta_i+(5-3\log_2 3)d_i+5g_i-3\epsilon_i.
   \]

The full pinned statement and its card notes additionally say that every part
is bookkeeping only, opens no door, inherits L577's initial-segment and
eventual-quantifier fences, and is “twin-symmetric throughout.”  The evidence
note claims exact checks of (a)–(g), including all \(Q_i=0\) anchors, in
1,003- and 10,003-orbit modes; part (h) carries the flat-face lead's separate
347,947-hop reproduction note.

## L599 (b) Checklist

Canonical modes:

- **"almost all" quietly upgraded to "all": not applicable.** No
  density-one premise is used.
- **induction that presupposes termination: not applicable.** The
  mathematical derivations are suffix-max and hop identities, not induction
  on orbit termination. The finite author harness does run sampled orbits to
  1, but the proof does not infer universal termination from those runs.
- **probabilistic or averaging heuristics presented as proofs: not
  applicable.** Every load-bearing display is deterministic.
- **circular use of a statement equivalent to Collatz: survives.** The
  pairwise-distinct-value qualification is explicit; no divergent orbit is
  asserted to exist, and no L527 conclusion is assumed.
- **exceptional sets dropped from density arguments: not applicable.** There
  is no density argument.
- **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers:
  not applicable.** The card works on ordinary positive orbits and finite
  anchor hops.
- **finite verification (~2^71) cited as more than base-case coverage:
  survives for the plus-lane identities, fails to cover the twin
  consequence.** Parts (a)–(h) on the stated plus lane have algebraic proofs;
  they are not inferred from the sweep. Neither author harness executes the
  \(3x-1\) twin, so they cannot support “twin-symmetric throughout.”
- **convergence of a relaxed or averaged system standing in for the actual
  orbit: not applicable.** No relaxed dynamics occurs.

Named patterns:

- **Model-class transport instead of entailment: not applicable.** No
  certificate class is classified by syntactic similarity.
- **Uniformity over an infinite family asserted from finitely many instances:
  survives on the plus lane.** The quantifiers there follow from exact
  inequalities and direct suffix-max arguments, not finite extrapolation.
  The twin defect is an exact sign counterexample rather than merely a missing
  uniformity argument.
- **Consequence sentences are claim surfaces: fails.** The unqualified
  “twin-symmetric throughout” sentence is false. On the twin cycle
  \(5\to7\to10\to5\), the hop factor is \(8/9<1\), whereas part (d)'s
  displayed plus factor is \(10/9>1\); see part (d) below.
- **Sequence quantifiers carry inventory bounds in the claim text:
  survives.** The carry sum names the pairwise-distinct-value segment, the
  imported L578(c)/(d) statements name divergence and their \(O=0\) boundary,
  and the card inherits the initial-segment fence.
- **Reproducibility notes are claims: reproduced.** The fresh L599 modes
  printed exactly 1,003 and 10,003 seeds, all stated counts, zero failures,
  and positive M1–M4 mutation counts. M3 fired 3,881 and 47,554 times, so
  \(Q=0\) anchors were not skipped. The cited flat-face command
  `python3 main.py 40000` reproduced 347,947 hops, no failures, all four
  controls, and `RESULT GREEN`.
- **Verdict words spelled in full: applicable here and satisfied.** This
  report uses `refuted-as-stated`.
- **Certified-bracket functions fail loudly: not applicable.** No certified
  enclosure routine appears. The verifier trajectory cap raises an exception
  on exhaustion rather than returning a partial result.
- **A harness leg with no failing input is decoration: satisfied.** The author
  mutations all fired. The direct-pair leg names seed 3 at \(Q=0\), seed 27
  for both the tie and the wrong predecessor convention, and the
  \(5\to7\to10\to5\) twin cycle for the consequence failure; deleting the
  \(3^t\) factor in (a) failed 28,862 swept comparisons.

Pointed-elsewhere disciplines: merged-orbit statistics are not used. The
evidence-tests-its-own-clauses discipline fails specifically for the
twin-symmetry consequence: both author harnesses are plus-lane only.

## L599 (c) Weakest steps

1. **Decay and suffix-record logic.** On an odd step,
   \(x_{t+1}+1=3(x_t+1)/2\); on an even step,
   \(x_{t+1}+1=(x_t+2)/2\le3(x_t+1)/2\). Combining
   \(2^{a_t}\le x_t+1\) with the resulting product bound gives (a) exactly.
   For an anchor \(i\), let \(M\) be the maximum later anchor score. Every
   attainer dominates all still-later anchors and hence is pd. Conversely a
   pd anchor before the first attainer would have score both at least and at
   most \(M\), contradicting first attainment. This proves (b) and (e);
   unclipping at \(Q_i>0\) proves (f), while substituting
   \(\rho_j=e_h+g_h\) proves (g). The \(Q_i=0\) clip is essential.
2. **Carry and bank identities.** THEOREM U gives
   \[
   m_{i+1}2^{d_{i+1}+g_i}
     =3^{d_i}m_i+(2^{g_i}-1).
   \]
   Dividing and taking logs gives (d). For \(H\) distinct positive next-anchor
   values, the strict factor bound is majorized by
   \(\prod_{k=1}^H(1+1/k)=H+1\). Eliminating \(d_{i+1}\) from the logarithmic
   equation yields (h), while the integer score definition directly yields
   \(5d_i+2g_i-3d_{i+1}\).
3. **Imported cap and the sign fence.** The local pd cap follows immediately
   from \(5d_i\ge Q_i\) and \(2^{d_i}\mid x_{\rho_i}+1\). The remaining
   financing and packing assertions are not proved on L599; they are
   substantive imports from L578(a)–(d), and the carry-sum bracket is an
   import from L579(vi). Moreover THEOREM U explicitly negates its carry on
   the twin lane. Thus the plus proof cannot justify the card's final
   sign-blind consequence.

## L599 (d) Strongest attack

The boundary attacks on the stated plus lane fail:

- seed 3 at anchor 0 has \(Q=0\), a pd next anchor, and raw immediate margin
  \(-3\), exactly demonstrating why (f) excludes \(Q=0\);
- seed 27 at anchor \(r=18\) has tied future maxima at \(r=23,26\), so reset
  priority does not assume uniqueness;
- on seed 27, consecutive pd anchors \(r=26,33\) have immediate all-anchor
  predecessor \(h=30\). That \(h\) satisfies (g), while using the previous pd
  anchor's actual next-anchor gap gives \(16\ne Q_i=10\).

The consequence attack succeeds. For the twin map
\[
T_-(x)=\begin{cases}(3x-1)/2,&x\text{ odd},\\x/2,&x\text{ even},\end{cases}
\]
the positive cycle \(5\to7\to10\to5\) is one anchor hop with
\((d,m,g,d',m')=(2,1,1,2,1)\), using the twin depth
\(d=v_2(x-1)\). Its exact hop equation is
\[
1\cdot2^{2+1}=3^2\cdot1-(2^1-1)=8.
\]
Consequently the twin telescope factor is
\[
1-\frac{2^1-1}{3^2}=\frac89<1,
\]
not L599(d)'s displayed factor \(1+1/9=10/9>1\); its logarithmic error is
negative, not positive. The phrase “twin-symmetric throughout” is therefore
false as written. A sign-adjusted twin analogue exists, but that is not the
displayed claim.

The structurally disjoint exact rerun was:
`.fractal/main.collatz.g1.verify_tape_pair/tmp/venv/bin/python
.fractal/main.collatz.g1.verify_tape_pair/memory/report/harness/l599_direct_pairs.py
--seed-max 1000 --boundary-max-n 64 --step-cap 2000000 --tail-steps 96`.
It compares each relevant time and anchor directly with every later one,
instead of using the author's backward suffix-array dynamic primitive. The
explicit post-1 \(1,2\) cycle and four-unit two-step score decrease certify
the finite suffix. It printed 508 seeds, 6,584 anchors, all nine standing
boundary seeds \(2^N-1,2^N-3,2^N-5\) at \(N=16,32,64\), the three plus-lane
boundary controls, and the exact twin refutation. All verdict arithmetic is
integer or `Fraction`.

The fresh author outputs are
`.fractal/main.collatz.g1.verify_tape_pair/tmp/execute/l599_author_default.out`,
`.fractal/main.collatz.g1.verify_tape_pair/tmp/execute/l599_author_full.out`,
and, for cited part (h),
`.fractal/main.collatz.g1.verify_tape_pair/tmp/execute/l599_flat_face_author_40000.out`.
They were run from the frozen extraction under explicit 900-second subprocess
timeouts. The two L599 commands were pinned `main.py` with no argument and
with `20000`; the cited flat-face command was pinned `main.py 40000`.

## L599 (e) Dependencies

Immediately before filing, the sanctioned live read at parent tip
`4baa7f02ed7c86a9e66dea1b93b5f1f499e5e4d9` printed L29, L134, and L379 as
proved with numeric ledger field `1`; L577, L578, L579, and the target L599
as proved with field `0`; L527 as open with no numeric field; and no stale
mark on these rows.

L379's quantifier-free THEOREM U and the L29/L134 rows satisfy clause (e).
L527 supplies definitions; suffix attainment and recurrence were also
re-derived directly. In contrast, the pinned proof explicitly consumes
L577(A),(B),(D),(E), cites L578(a)–(d) verbatim for substantive financing and
packing assertions, and cites L579(vi) for the strict carry-sum bound. Those
three direct, load-bearing imports each have live numeric field `0`. Under the
report contract, each is independently fatal to part (e). No concurrent move
occurred, so no dual current/pending reading is needed. This dependency
failure is separate from the exact twin counterexample.

## L599 Verdict

**refuted-as-stated.** The plus-lane mathematical package (a)–(h), including
the \(Q=0\) fence, seed-27 tie, all-anchor predecessor convention, and exact
score/bank algebra, survives the attacks. The full pinned claim nevertheless
falls twice: its unqualified twin-symmetry consequence has the exact
\(5\to7\to10\to5\) sign counterexample, and its three substantive direct
imports fail the mandatory live-ledger dependency check.

## Batch ordering

L600 was adjudicated before L601. Because L600 is `refuted-as-stated`, L601's
batch-internal L600 citation fails despite LEMMA A's fragment survival; no
citation cycle occurs. L599 is independent of both and was adjudicated last.
The commissioned rows are exhausted in the binding order: L600, L601, L599.
