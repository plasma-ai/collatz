---
name: theory/g0_cycles/L13570_step_b_criterion_on_one_two_words
desc: |
  For exponent words of 1s and 2s with positive conductor: every state
  is at least 1, and at length 3 or more the nonnegative vectors of the
  dual lattice of height strictly between 0 and 1, the witnesses of
  step B, are exactly one for each position with the letters (1, 2) and
  state below 3. So step B fails when every state is at least 3, as on
  every integral word of 1s and 2s other than (2, ..., 2): step B can
  cover those words only if there are none. It excludes no cycle and
  does not move L526.
tags: []
sources: []
id: L13570
statement: |
  A word is w = (e_0, ..., e_(K-1)), K >= 1, of positive integers,
  indexed modulo K; it need not be primitive. Put A = e_0 + ... +
  e_(K-1), E_0 = 0 and E_(i+1) = E_i + e_i for every integer i. The
  conductor is Delta = 2^A - 3^K, and Delta > 0 throughout. For i
  modulo K put r_i = sum over 0 <= d < K of
  3^(K-1-d) 2^(E_(i+d) - E_i); the states are n_i = r_i / Delta,
  positive rationals with 2^(e_i) n_(i+1) = 3 n_i + 1. The word is
  integral when every state is an integer. L is the K by K matrix with
  (L x)_i = 2^(e_i) x_(i+1) - 3 x_i; it is invertible, L^T is its
  transpose, with (L^T lambda)_j = 2^(e_(j-1)) lambda_(j-1) - 3 lambda_j,
  and L^(-T) is the inverse of L^T. The lattice Lambda is the set of
  rational vectors lambda with L^T lambda in Z^K, and b_j is the j-th
  unit vector. A witness is a lambda in Lambda with every lambda_i >= 0
  and 0 < lambda_0 + ... + lambda_(K-1) < 1. Step B holds on w, written
  B(w), when w has a witness. For 0 <= i < K let v_i be the residue of
  2^(E_i) 3^(-i) modulo Delta, and for 0 <= t < Delta put
  h_i(t) = (t v_i mod Delta) / Delta, with the least nonnegative
  residue, and J(t) = h_0(t) + ... + h_(K-1)(t). The vectors h(t) lie in
  Lambda, every element of Lambda differs from exactly one of them by
  an integer vector, and t = 0 is the class of the integer vectors.
  Let w be a word with every letter 1 or 2 and Delta > 0.
  (a) Every state of w is at least 1.
  (b) If K >= 3, let I be the set of r modulo K with e_r = 1,
  e_(r+1) = 2 and n_r < 3. The witnesses of w are exactly the vectors
  L^(-T)(b_(r+2) - b_r) for r in I, and these are pairwise distinct. So
  B(w) holds if and only if I is not empty, and the number of t with
  1 <= t < Delta and J(t) < 1 is the number of elements of I.
  (c) If K = 1 or K = 2, w has no witness.
  (d) At every length, if every state of w is at least 3, B(w) fails.
  (e) Let H be any set of words of positive integers with Delta > 0
  such that B holds on every word of H. Then H contains no word with
  every letter 1 or 2 in which every r modulo K with e_r = 1 and
  e_(r+1) = 2 has n_r >= 3. An integral word with every letter 1 or 2,
  other than (2, ..., 2), has every state an odd integer at least 3, so
  it lies in no such H.
  The count in (b) is over the nonzero classes: J(0) = 0, so over all
  Delta classes the number is one more.
  [map: exact (3x+1)/2^e steps]
status: proved
tier: 0
depends_on: []
created: 2026-12-05T09:31:23Z
updated: 2026-12-05T09:53:10Z
---

# theory/g0_cycles/L13570_step_b_criterion_on_one_two_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_proof|_proof]]: Proof of the criterion for step B on words of 1s and 2s: the inverse
of the cyclic matrix and the classes of the lattice; the bounds on
the forcing of a witness; the product of the states; necessity, by
the sums of a witness over the letters 1 and over the letters 2;
sufficiency, by two rows of the inverse; the count on nonzero
classes; lengths 1 and 2; the consequence. It follows the closing
text of working notes as a second reader checked it, and names each
departure from that text.

[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/_index|evidence/]]: The programs behind the claim on step B, each run as it was written:
a second reader's scan of every nonzero class on 647 necklaces of
1s and 2s up to length 14 and seven longer words, 8,791,074,538
classes, with its census of the criterion on 26,367 necklaces up to
length 20; the exact search for witnesses of the working text that
the claim follows; and a further reader's scans of every class,
zero included, up to length 24. The entry point compares what they
print with kept figures.

***

**On a word of 1s and 2s the witnesses of step B are known exactly:
one for each position with the letters (1, 2) and state below 3. So
step B fails on every such word whose states are all at least 3, and
these include every integral word of 1s and 2s but the trivial one.
The claim excludes no cycle.**

## Statement

**The word and its states.** A **word** is
\(w=(e_0,\ldots,e_{K-1})\), \(K\ge1\), of positive integers, indexed
modulo \(K\); it need not be primitive. Put \(A=\sum_ie_i\), \(E_0=0\)
and \(E_{i+1}=E_i+e_i\) for every integer \(i\). The **conductor** is
\(\Delta=2^A-3^K\), and \(\Delta>0\) throughout. For \(i\) modulo \(K\)
put
\[
 r_i=\sum_{d=0}^{K-1}3^{K-1-d}\,2^{E_{i+d}-E_i},\qquad
 n_i=\frac{r_i}{\Delta}.
\]
The \(n_i\) are the **states**. They are positive rationals with
\(2^{e_i}n_{i+1}=3n_i+1\). The word is **integral** when every state
is an integer.

**The lattice, a witness, step B.** \(L\) is the \(K\times K\) matrix
with \((Lx)_i=2^{e_i}x_{i+1}-3x_i\). It is invertible, and its
transpose has
\((L^{\mathsf T}\lambda)_j=2^{e_{j-1}}\lambda_{j-1}-3\lambda_j\). The
**lattice** is
\[
 \Lambda=L^{-\mathsf T}\mathbb Z^K
 =\{\lambda\in\mathbb Q^K:\ L^{\mathsf T}\lambda\in\mathbb Z^K\},
\]
and \(\mathbf b_j\) is the \(j\)-th unit vector. A **witness** is a
\(\lambda\in\Lambda\) with every \(\lambda_i\ge0\) and
\(0<\sum_i\lambda_i<1\). **Step B holds** on \(w\), written \(B(w)\),
when \(w\) has a witness.

**The classes and \(J(t)\).** For \(0\le i<K\) let \(v_i\) be the
residue of \(2^{E_i}3^{-i}\) modulo \(\Delta\), and for
\(0\le t<\Delta\) put
\[
 h_i(t)=\frac{tv_i\bmod\Delta}{\Delta},\qquad
 J(t)=\sum_{i=0}^{K-1}h_i(t),
\]
with least nonnegative residues. The vectors \(h(t)\) lie in
\(\Lambda\), every element of \(\Lambda\) differs from exactly one of
them by an integer vector, and \(t=0\) is the class of the integer
vectors. So the \(t\) with \(1\le t<\Delta\) are the nonzero classes
of \(\Lambda\) modulo \(\mathbb Z^K\).

**Claim.** Let \(w\) be a word with every letter 1 or 2 and
\(\Delta>0\).

- **(a) The states.** Every state of \(w\) is at least 1.
- **(b) The criterion.** If \(K\ge3\), let \(I\) be the set of \(r\)
  modulo \(K\) with \(e_r=1\), \(e_{r+1}=2\) and \(n_r<3\). The
  witnesses of \(w\) are exactly the vectors
  \(L^{-\mathsf T}(\mathbf b_{r+2}-\mathbf b_r)\) for \(r\in I\), and
  these are pairwise distinct. So \(B(w)\) holds if and only if \(I\)
  is not empty, and the number of \(t\) with \(1\le t<\Delta\) and
  \(J(t)<1\) is \(|I|\).
- **(c) Lengths 1 and 2.** If \(K=1\) or \(K=2\), \(w\) has no
  witness.
- **(d) States at least 3.** At every length, if every state of \(w\)
  is at least 3, \(B(w)\) fails.
- **(e) A set of words on which step B holds.** Let \(\mathcal H\) be
  any set of words of positive integers with \(\Delta>0\) such that
  \(B\) holds on every word of \(\mathcal H\). Then \(\mathcal H\)
  contains no word with every letter 1 or 2 in which every \(r\)
  modulo \(K\) with \(e_r=1\) and \(e_{r+1}=2\) has \(n_r\ge3\). An
  integral word with every letter 1 or 2, other than
  \((2,\ldots,2)\), has every state an odd integer at least 3, so it
  lies in no such \(\mathcal H\).

The count in (b) is over the nonzero classes: \(J(0)=0\), so over all
\(\Delta\) classes the number is \(1+|I|\).

## What it says

**Step B.**
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_proof_map|Section B of the map of candidate proofs for L526 asks for a nonnegative vector of the dual lattice with coordinate sum strictly between 0 and 1 on every word that is not yet excluded]].
Such a vector shows that the word is not integral: for
\(\lambda=L^{-\mathsf T}m\) with \(m\in\mathbb Z^K\) the sum of the
coordinates is \(n\cdot m\), an integer when every state is one.
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/dual_rounding|The research page on dual rounding defines the lattice, its classes and the sum J(t) of a nonzero class]].

**The criterion.** On a word of 1s and 2s of length at least 3 the
claim lists every witness. Each has the form
\(L^{-\mathsf T}(\mathbf b_{r+2}-\mathbf b_r)\) at a position \(r\)
where the letter 1 is followed by the letter 2, its coordinate sum is
\(n_{r+2}-n_r=(n_r+5)/8\), and it is a witness exactly when
\(n_r<3\). For \((1,2,2,2)\): \(\Delta=47\), \(n_0=101/47\), and the
one witness is \((21,14,3,4)/47\), with sum \(42/47\).

**What it means for cycles.** The states of an integral word are
positive odd integers with \(3n_i+1=2^{e_i}n_{i+1}\): they are the odd
terms, in order, of a cycle of positive integers of the \(3x+1\) map,
and \((2,\ldots,2)\) is the word of the cycle through 1. By (e) every
other integral word of 1s and 2s has all its states at least 3, so by
(d) step B fails on it. So an argument of the form "the word lies in
a class on which step B holds" covers no such word. A proof that step
B holds on every word of 1s and 2s that the exclusions on file leave
would have to prove that they leave none.
[[research/kills_and_linear_floor/barriers|The page on what a proof must use records this beside the other barriers]].

## What it does not give

- **No cycle is excluded, and L526 does not move.** The claim says
  where step B fails. It does not say whether an integral word of 1s
  and 2s other than \((2,\ldots,2)\) exists.
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the open claim that every positive periodic point of the shortcut map is 1 or 2]],
  stays open, and so does the question whether the exclusions on file
  cover the integral words of 1s and 2s.
- **Nothing against the lattice as such.** The claim concerns one
  use of the lattice: a nonnegative vector with coordinate sum
  strictly between 0 and 1. The lattice as a whole detects
  integrality: the coordinate sums of the vectors
  \(L^{-\mathsf T}\mathbf b_i\) are the states \(n_i\), so every
  element of \(\Lambda\) has an integer coordinate sum exactly when
  the word is integral.
- **Nothing for a word with a letter 3 or more.** The proof uses
  \(2^{e_i}-3=\pm1\). The word \((3)\) has the witness \(1/5\), whose
  forcing has no negative entry, and the page on dual rounding has a
  word with the letters 1 and 3 that has no witness.
- **Nothing beyond the nonzero classes in the count.** Over all
  classes the number of \(t\) with \(J(t)<1\) is \(1+|I|\).
- **Not the other results of the text it comes from.** That text
  draws further statements from the criterion: a bound for the length
  of a word of 1s and 2s on which step B holds, a corollary at record
  cells, and a statement for words of bounded oscillation. None is
  claimed here, and the second reader's verdict covers none of them.
- **No finite check beyond length 24.** The programs test every
  nonzero class up to length 14 and on seven longer words, every
  class up to length 7 and on five longer words, the longest of
  length 24, and the criterion up to length 20. The statement at
  every length rests on the proof.

## What was on file and what is new

- **On file:** the proof map's section B, linked above, has the
  implication that a witness contradicts integrality, one word of six
  letters with no witness, and a remark on volumes; it says that its
  attempts do not prove that every special use of the lattice fails.
  The page on dual rounding has the lattice, the classes, \(J(t)\),
  the six-letter word, and the words \((2,\ldots,2)\), which have no
  witness. No page had a criterion for step B on a family of words.
- **New here:** clauses (a) to (e).

**The search behind "new".** Run on 2026-12-05 over the ledger, the
research pages, the theory pages and the library's cards, by fixed
strings: `L^{-\mathsf T}`, `L^{-T}`, `dual lattice`, `dual vector`,
`full dual`, `positive lattice vector`, `simplex-avoidance`,
`0<\sum_i\lambda_i<1`, `height strictly between`, `J(t)`, `66/59`,
`e_{r+2}`, `n_r<3`, `{1,2}-word`, `words of 1s and 2s`,
`letters 1 and 2` and `exponents 1 and 2`. The lattice of this claim
is on four research pages under
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/`: the
proof map, the sketch it maps, the page on dual rounding, and the
page on bounded digit carries. The other pages found use the same
words for other objects. No row of the ledger and no page has a
statement on the witnesses of a word of 1s and 2s. No search of the
literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No review that asserts a tier is
filed, and no Lean declaration covers the claim. The claim depends on
no other claim and on no published theorem.

- **The source.** The statement and the argument are from the closing
  text of working notes of October 2026. The notes end with a closing
  text, which re-derives the results of the notes' proposals and
  settles the disputes over them. No reader of those notes read the
  closing text's own proofs.
- **The reading.** A second reader read the closing text on
  2026-12-05, line by line, found one repair, and tested it by
  programs of its own: every nonzero class of all 647
  positive-conductor necklaces up to length 14 and of further words
  up to length 22, 8,791,074,538 classes in all; and the criterion on
  26,367 necklaces up to length 20. The reader is a session of the
  model GPT-6, as its report says, of another model family than this
  page's author. It was given the closing text up to its line 516,
  the statement of the problem that the notes were given, the run
  log, the closing text's programs for the results it read with their
  outputs, and an assignment.
- **What is the closing text's and what is the reader's.** The
  closing text has the criterion (b) with its proof, clause (a),
  clauses (c) and (d), and the consequence (e) in looser words. The
  second reader's are: the restriction of the count in (b) to the
  nonzero classes, where the closing text's sentence counts classes
  without that restriction; the zero negative part that the closing
  text's list at its line 60 omits, which the proof does not use; the
  exact form of (e); and two shorter steps, which the proof page
  names.
- **The reading of the repair.** A further reader read the repaired
  statement on 2026-12-05 and found that it stands as the second
  reader wrote it: every witness, each exactly once; \(|I|\) nonzero
  classes with \(J(t)<1\), and \(1+|I|\) such classes among all;
  no witness at lengths 1 and 2, where only the zero class has
  \(J(t)<1\); and failure of step B when every state is at least 3.
  It found the second reader's reason right for the closing text's
  sentence read as a count over all classes. The closing text
  restricts its test for a witness to the nonzero classes at its
  line 50; read with that restriction, its sentence gives the
  intended count. So the qualification of the count is the only
  change that the statement needed. The further reader derived the
  proof again line by line and tested it by a program of its own:
  every class, the zero class included, on every word of 1s and 2s
  with positive conductor up to length 7; class by class on two
  longer words, with 2,428,309 and 19,205,525 classes; and by a
  second method on three more, among them a word of length 24 with
  conductor 4,115,616,974,623, where it finds the zero class and six
  witnesses. It did not rerun the second reader's programs. By its
  report it is of the same model as the second reader. It ran in a
  session of its own, and it was given the second reader's report.
- **The records.**
  [[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report/_index|The second reader's report is filed whole, with the two texts whose lines it cites]],
  and
  [[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/verify/focused_report_2/_index|the further reader's report is filed whole beside it; one of its five sections is on this claim]].
  Both are focused reports under `docs/verification.md`, "When to
  verify": they answer questions on named results, they are not
  reviews of this card, and they carry no tier. The card claims none
  beyond tier 0.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the [proof page](_proof.md) from the closing text
  and the second reader's report, and ran the programs. No step of
  the claim was read and not derived. The second reader's report also
  covers a third result of the closing text, on words whose windows
  have small excess. It is not part of this claim;
  [[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|class 10 of the sketch for L526 reports it in one sentence]].
- **Checked by program.** The
  [[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/_index|evidence]]
  runs the second reader's two programs for this claim, the closing
  text's own check and the class scans of the further reader's
  program, each as it was written, and compares what they print with
  the kept figures.

## How to verify

Read the [proof page](_proof.md): clause (a) is its section 4, clause
(b) its sections 5 and 6, clauses (c) and (d) its section 7 and
clause (e) its section 8. Then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/evidence/main.py

The run takes about a minute and needs a C compiler. The
[evidence page](evidence/_index.md) says what the programs check and
what they do not.

## Roadmap

No gap is known in the proof as written. These things stay on record.

- [ ] The claim stands at tier 0 until a review under the
  verification contract is filed.
- [ ] Whether the exclusions on file cover the integral words of 1s
  and 2s is open. It is a case of L526, and step B cannot decide it.
- [ ] No criterion for step B is on file for words with a letter 3 or
  more.
