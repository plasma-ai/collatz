# Assignment: refutation review of claim L13549

You are the independent reviewer of one mathematical claim. You are not its
author and you had no part in constructing it. This assignment, the contract
beside it and the frozen subject are everything you are given.

## 1. The charge

Refute the claim. Find a real error, a counterexample, an unproved step that
the proof's validity rests on, or a failure from the audit checklist.
Agreement is not the goal. If the claim survives, your report must exhibit
serious attacks and say why each failed.

## 2. The claim, its convention, and the ledger rows it consumes

- The exact claim statement is the `statement:` field, copied whole at the
  head of `subject/statement.md`, followed by the card's Statement section.
- Convention: `[map: C and Syracuse S]`. `C(n) = n/2` for even n and
  `3n + 1` for odd n; on odd n, `S(n) = (3n + 1)/2^(v_2(3n+1))`, where `v_2`
  is the exponent of 2. An inverse step of valuation `e >= 1` takes x to
  `I_e(x) = (2^e x - 1)/3`.
- Ledger rows consumed by the frozen statement and proof: **none**. This
  list was derived from the frozen text: the proof page names no claim of
  the corpus.
- Published results consumed: **one**, Theorem 5.1 of J. Vandehey,
  *Differencing methods for Korobov-type exponential sums*
  (arXiv:1606.07911, version 1), with the constant of its Lemma 4.2 and the
  quantity of its display (3). The library's page for it is copied whole
  into `subject/premises/vandehey_theorem_5_1.md`. The library holds it at
  read status "claims checked": its statement was compared with the print,
  and its proof was not verified. The theorem's own proof is outside your
  subject, and the claim is conditional on it as stated. What is in your
  subject is whether the proof applies it exactly as that page states it,
  including the specialization to base 2 and the prime set {3}.
- If you find that the proof rests on anything else outside itself, that is
  a defect of this assignment: disclose it in your report.

## 3. The exact subject

Frozen on 2026-12-03 at 02:44:42Z. By the repository's convention a subject is named by
its paths and the UTC time of the freeze, not by a revision identifier; the
checkout that the hand-off message names stands at the frozen text.
Repository-relative paths:

- `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`:
  its `statement:` field and its Statement section only;
- `wiki/research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing.md`,
  the proof;
- `wiki/research/g2_divergence/positive_density_constant/entropy_route/_index.md`:
  its Section 1 up to the comparison with other constants, its section
  "How the argument runs" and its list of where each numbered item lives;
- `wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/`,
  whole;
- `library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1.md`.

Read the frozen extraction of these, built for you, in the folder `subject/`
beside this file:

- `subject/statement.md`
- `subject/s09_common_total_routing.md`
- `subject/route_index_extract.md`
- `subject/evidence/` (`_index.md`, `main.py`, `util/`, `assets/`); the
  parts that concern this claim are clause (f) of `main.py` and the modules
  `util/certify_korobov_routing.py`, `util/certify_korobov_bridge_audit.py`
  and `util/require.py`
- `subject/premises/vandehey_theorem_5_1.md`. The lines at its end that say
  which pages use the theorem, and its lines on what was read, are not
  evidence for anything.

The card's standing, roadmap and other text, its tier, and the sentences of
the route's pages about their own standing are outside your subject and are
not in the extraction. The proof page is one section of a longer derivation;
the other sections are not part of this claim and are not supplied.

## 4. The contract

`contract.md`, beside this file, holds the report contract, the rules for
independent routes, the grading rules with the verdict words, and the
complete audit checklist with this repository's addition, copied whole from
the repository's verification page. Your report must meet the report
contract in every part, or it is void. Give a verdict for every checklist
item and named pattern, marking the inapplicable ones explicitly.

## 5. Where your work is kept

The claim's durable verification home is
`wiki/theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/`.
You cannot write there. Instead:

- Your final message is the report, complete, in Markdown. It is filed
  unchanged as `report.md`.
- If your verdict relies on any computation, put the final code in the
  report, each program in its own fenced block under a line giving its file
  name, with the exact command that reruns it and the output you rely on. It
  is filed unchanged beside the report. Use exact arithmetic where the claim
  needs it.
- Keep temporary work in a scratch folder of your own. Nothing there is
  kept.

## 6. Dependencies at verdict filing

The proof consumes no claim. Part (e) of the report is the check that the
one published theorem is the only thing outside itself that the frozen proof
rests on, and that it is used as stated. If you find another consumed
premise, name it and say that its standing was not supplied.

## 7. Batch and cycle

This is a single claim, and the first review cycle of it.

## What you may read and run

- Read only this folder: this file, `contract.md` and `subject/`.
- Open no other file on this machine: not the repository, not any other
  folder beside or above this one, not any other claim. Do not search the
  web. If you believe you need something else, stop and say so in the
  report.
- You may rerun the frozen evidence. The message that hands you this
  assignment names a checkout that stands at the frozen text. In it, run the
  command line of `subject/evidence/_index.md`, with and without `--quick`,
  without opening the checkout's files.
- You may write and run programs of your own, in your scratch folder, with
  that checkout's interpreter, as the same message says. Run them at low
  priority, one at a time.
- Change nothing outside your scratch folder.

## The report

Open with the subject block and the independence section that the contract
requires. In them, state your role as: a fresh-context reviewer, not the
author, given only this assignment; model Claude Opus 5.5. Record what you
read, what you ran, and whether anything outside the allowed material
reached you.

Then give parts (a) to (e) of the contract under identifiable headings,
your findings numbered F1, F2, ... with their exact witnesses or arguments,
and your verdict in full words, one of: **refutation-failed**,
**refuted-as-stated**, or **proof defective; statement unresolved**.

Attack, among whatever else you find: clause (a) against display (45) of the
proof page, including the order of composition of the block maps, the start
at an arbitrary unit residue modulo 3^H, and the passage from a probability
above 3^(-H) to a count of words; whether clause (b) follows from clause
(a); whether the `statement:` field, the
Statement section and Theorem 9.1 with Corollary 9.2 of the proof page say
the same thing, quantifier by quantifier (every q up to 3570000, every
positive x prime to 3 including even x, every unit residue y, the exact
number of odd steps, the exact total valuation, the range of each
valuation, which states are odd and prime to 3, the two forward statements
for C and for S); the block map and its inverse; the claim that the
transform of the law of N blocks is a phase times N factors, and the list
of conductors it meets; the values of the factor at conductor 1 and at
conductors 2 to b + 2, and whether the added constant 3 in the numerator
matters; whether every character of conductor between 2 and 2N + b meets a
vanishing factor, at both parities; the equality with the uniform law at
conductor 1; the application of the published bound, hypothesis by
hypothesis against `subject/premises/vandehey_theorem_5_1.md`: the base,
the prime set, Q, M and s, the starting values and the two recursions, the
range of summation and its length against the period, and the factor with
the logarithm; Lemma 9.3 for every k, at k = 1 and k = 2 as well as in the
induction; the two brackets for log 2 and log 3; the two inequalities
behind display (43), each with the direction of every rounding and the sign
of every coefficient; whether the intervals for k = 0 to 12 overlap and
cover every conductor that is used, at the largest q; display (44) and the
constant e^(-19); the inversion and the count of characters; display (45);
the passage from a congruence modulo 3^(q+d) to an integer end point in the
class of y; the argument that every intermediate value is an integer,
positive, odd and prime to 3, for odd x and for even x; the forward step
counts K + d and d; the comparison K < 3^327513. Check by computation what
can be checked: the construction end to end at small parameters of your own
choosing in place of (b, N, q), the vanishing of the factors, and the
certificates' arithmetic. Say exactly which step fails if the claim fails,
and say what a small-parameter check does and does not show for the stated
parameters.
