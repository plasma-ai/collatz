---
name: g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/fidelity_report
title: L582 whole-statement fidelity audit
desc: Non-author whole-statement fidelity audit of L582 at its pinned commit, verdict fidelity-confirmed -- Collatz.L582.claim renders the ledger statement's four clauses without a dropped quantifier, hypothesis, fence, map convention, or certificate clause, with every out-of-domain total definition fenced. The correspondence half of the tier-2 gate only; it does not audit the Lean proofs, re-prove L582, or move the tier.
tags: []
sources: []
created: 2026-07-31T13:33:49Z
updated: 2026-07-31T13:33:49Z
---

# L582 whole-statement fidelity audit

**Overall verdict: fidelity-confirmed.** At pinned commit
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`,
`Collatz.L582.claim` renders the ledger statement's four clauses without a
dropped quantifier, hypothesis, fence, map convention, or certificate clause.
The total definitions used outside their intended domains are all fenced before
they contribute to the conjunction, and the statement-support surface makes the
rendering choices visible. This is only the non-author whole-statement
correspondence half of L582's tier-2 gate. It does not audit the Lean proofs,
re-prove L582, or move the ledger tier.

**Vehicle:** `main.collatz.verify_l582_fidelity`, a fresh-context non-author
statement-fidelity steward.

**Freeze:** branch `main.collatz`; pinned commit
`5b452fa9fb5e61463189df82519fdd0ab2ec0603`.

**Frozen read surface:**

- `math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md`
- the L582 row in `math/lemmas.md`
- `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Statement.lean`
- the definition-only portions referenced by that statement in
  `lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Content.lean`
- the cited L260 vocabulary/statement surfaces
  `lean/Collatz/Wall/L260_ScheduleRigidity/Words.lean` and
  `lean/Collatz/Wall/L260_ScheduleRigidity/Statement.lean`
- the shortcut-map definition in `lean/Collatz/Core/Maps.lean`
- the L582 and L260 entries in `lean/Manifest.json`

No `_proof.md`, `Proof.lean`, `D3Bridge.lean`, or `Fidelity.lean` file was
opened. The derivation is outside this commission.

The pinned manifest entry first passed the commissioning cross-check:
statement SHA-256
`94df5eb05b330d3a137b3b1b03d31ef95a94dbdf48bd693f05a0819ac38bdf2b`;
pretty form
`Collatz.L582.partI ∧ Collatz.L582.partII ∧ Collatz.L582.partIII ∧
Collatz.L582.partIV`; module
`Collatz.G2Divergence.L582_FiniteWordConvergentCompletion.Statement`;
dependencies `[L260]`; axioms exactly `propext`, `Classical.choice`,
`Quot.sound`.

## Fixed attack list

This list was fixed in this report before any artifact `audit.md` was opened.
The pinned card tree contains no `audit.md`.

1. Clause (i): affine carry and the `O ≥ 1`/zero-one boundary.
2. Clause (ii): primitive-root equality and its positive-`O` quantifier.
3. Clause (iii): arbitrary largeness, both completion fences, the exact
   realizer, word realization, endpoint, and arrival at `1`.
4. Clause (iv): universal word completion and the exact D3/pd tail mechanism.
5. L260: the words-to-residues citation, sole dependency, and axiom closure.
6. Map seam: shortcut clock, before-step reading, affine convention, and
   total-definition behavior.
7. The statement surface's disclosure block and every nonliteral rendering
   choice.

## (a) Restatement

Let \(u=(u_0,\ldots,u_{N-1})\) be any finite binary word, read in shortcut time:
the letter \(u_j\) is the parity of the orbit value *before* step \(j\).
Let \(O\) be the number of one-letters and assume \(O\ge1\). For a one-position
\(j\), let

\[
O(j)=\#\{i<j:u_i=1\},\qquad
c_u=\sum_{u_j=1}3^{\,O-O(j)-1}2^j.
\]

Thus the prescribed word composite is

\[
T_u(x)=\frac{3^O x+c_u}{2^N}
\]

whenever \(x\) realizes the prescribed branches of the shortcut map
\(T(x)=(3x+1)/2\) for odd \(x\), and \(T(x)=x/2\) for even \(x\).
The four claims, with their quantifiers made explicit, are:

1. For every such \(u\), \(\gcd(c_u,3)=1\).
2. For every integer \(O\ge1\),
   \[
   \operatorname{ord}_{3^O}(2)=2\cdot3^{O-1}
   =\varphi(3^O).
   \]
3. For every such \(u\) and every lower bound \(B\in\mathbb N\), there is an
   \(E\in\mathbb N\) with \(E\ge B\) and
   \(2^E\equiv c_u\pmod{3^O}\). Moreover, for every pair \((u,E)\) satisfying
   that congruence and all three hypotheses
   \[
   O\ge1,\qquad E\ge N+2,\qquad 2^E>c_u,
   \]
   the explicitly defined
   \[
   n_E=\frac{2^E-c_u}{3^O}
   \]
   is an integer with \(n_E\ge1\), its before-step parities for the first
   \(N\) shortcut steps are exactly \(u\),
   \(T^N(n_E)=2^{E-N}\), and \(T^k(n_E)=1\) for some \(k\ge0\).
4. Consequently, for every finite word containing at least one one-letter
   there is some positive integer realizer whose shortcut orbit reaches \(1\).
   In addition, for *every* \((u,E)\) satisfying the same four conditions used
   in clause (3)—nonzero word, congruence, \(E\ge N+2\), and
   \(2^E>c_u\)—the completion has the exact tail
   \[
   0^{E-N}(10)^\infty.
   \]
   For each base position \(j<N\), write
   \[
   D_j(k)=3v_2(T^{j+k}(n_E)+1)-2k.
   \]
   If a value \(M\) is attained by, and dominates, all the displayed terms
   with \(j+k<N\), it remains an attained global maximum over every \(k\ge0\).
   If the displayed terms all lie below the present term \(D_j(0)\), the same
   is true globally. For every \(j<N\) and \(t\ge0\), the terminal-one term is
   \[
   3-2(E+2t-j)<0.
   \]

This is exactly the proposition built at
`lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Statement.lean:95`.

## (b) Checklist verdicts

### Canonical failure modes

- **“Almost all” upgraded to “all”: fidelity-confirmed (not applicable).**
  The card is universal and the kernel is universal. No density or genericity
  premise appears.
- **Induction presupposing termination: fidelity-confirmed (not applicable).**
  This is a statement audit, not a proof audit; no inductive derivation was
  consumed.
- **Probabilistic/averaging heuristic as proof: fidelity-confirmed (not
  applicable).** Every audited proposition is exact.
- **Circular use of an equivalent Collatz statement: fidelity-confirmed (not
  applicable).** The sole surfaced dependency is L260's finite-word
  parity-vector interface, not a convergence theorem.
- **Exceptional sets dropped from density arguments: fidelity-confirmed (not
  applicable).** There is no density argument or exceptional set.
- **2-adic conjugacy misuse: fidelity-confirmed.** L260 supplies the finite
  words-to-residues interface, but L582 constructs and replays the actual
  positive integer \(n_E\); it does not transport convergence from
  \(\mathbb Z_2\).
- **Finite verification overreach: fidelity-confirmed.** The harness below is
  explicitly a counterexample hunt, not the warrant for universality. The
  audited universal quantifiers are present in the kernel type.
- **Relaxed/averaged dynamics substituted for the orbit: fidelity-confirmed.**
  The type uses `TInt 3 1` and `collatzT`, both the actual shortcut map.

### Named patterns

- **Model-class transport instead of entailment: fidelity-confirmed (not
  applicable).** No model-class comparison occurs.
- **Finite instances asserted uniform in an infinite family:
  fidelity-confirmed.** The type itself quantifies over every positive \(O\),
  every word, every lower bound, and every admissible \(E\); no sampled bound
  is promoted.
- **Consequence sentences are claim surfaces: fidelity-confirmed.** The card's
  “hence” is `partIII`'s unbounded-exponent and every-admissible-completion
  conjunction. Its “consequently” is separately rendered by `partIV`, including
  the D3 and pd implications.
- **Sequence quantifiers carry inventory bounds: fidelity-confirmed.**
  Positions are fenced by `j < u.length`; preterminal tail positions by
  `u.length ≤ s < E`; terminal positions by \(E+2t\); words by
  `1 ≤ wordK u`; and each completion by both displayed \(E\)-fences.
- **Reproducibility notes are claims: fidelity-confirmed.** The report's exact
  rerun command was executed from the committed-path form and reproduced the
  printed counts below. Card-body evidence-history claims were neither read as
  statement premises nor used for this statement-only verdict.
- **Verdict words spelled in full: fidelity-confirmed.** This commission's
  mandated words are `fidelity-confirmed` and `fidelity-defect`; no abbreviation
  is used.
- **Certified-bracket functions fail loudly: fidelity-confirmed (not
  applicable).** No bracket/enclosure routine occurs.
- **A harness leg with no failing input: fidelity-confirmed.** Each leg below
  names a concrete falsifying input or source mutation; the strongest one is
  worked out independently below.

The two pointed-elsewhere disciplines were also checked at their home scopes:
there are no orbit-ensemble statistics requiring deduplication, and the
independent harness has a red-capable leg for every statement clause.

## Attack point 1 — clause (i), gcd and zero-one boundary

The card defines \(O(j)\) as the number of *earlier* ones
(`_index.md:17-20`). At a one-position,

\[
O-O(j)-1=\#\{i>j:u_i=1\}.
\]

L260's `wordC_eq_sum` uses exactly that suffix-one count
(`lean/Collatz/Wall/L260_ScheduleRigidity/Words.lean:214-218`), while the
recursive definition has

\[
c_{\texttt{true::v}}=3^{\#1(v)}+2c_v,\qquad
c_{\texttt{false::v}}=2c_v
\]

(`Words.lean:138-144`). Thus `wordC 3 u` is the card's \(c_u\), not a reversed
carry.

`partI` quantifies over every `List Bool` but requires `1 ≤ wordK u` before
asserting `Int.gcd (wordC 3 u) 3 = 1`
(`Statement.lean:35-37`). This correctly excludes both the empty word and every
nonempty all-zero word. The negative control `0000` has \(c_u=0\) and
\(\gcd(0,3)=3\), so the guard is load-bearing and the harness would go red if
it disappeared.

**Verdict: fidelity-confirmed.**

## Attack point 2 — clause (ii), primitive root

`partII` says

```text
∀ O : ℕ, 1 ≤ O →
  orderOf (2 : ZMod (3 ^ O)) = 2 * 3 ^ (O - 1) ∧
  2 * 3 ^ (O - 1) = Nat.totient (3 ^ O)
```

(`Statement.lean:39-44`). This is precisely the row's order and Euler-totient
equality. At \(O=1\), guarded natural subtraction gives \(O-1=0\), hence order
\(2\), so the boundary is included rather than silently skipped. Quantifying
over every positive \(O\) is not a strengthening relative to “the \(O\)
supplied by a word”: every positive \(O\) occurs for the word \(1^O\).

Direct multiplication produced the exact orders

```text
O=1..12: 2,6,18,54,162,486,1458,4374,13122,39366,118098,354294
```

and the negative control \(4\bmod9\) has order \(3\), not the claimed full
order \(6\).

**Verdict: fidelity-confirmed.**

## Attack point 3 — clause (iii), completion law

The first conjunct of `partIII` is literally
\(\forall u\,(O(u)\ge1)\,\forall B\,\exists E\ge B\) satisfying the filed
congruence (`Statement.lean:50-52`). The second conjunct universally quantifies
the pair \((u,E)\), then requires, in order:

```text
1 ≤ wordK u
congruentExponent u E
u.length + 2 ≤ E
wordC 3 u < (2 : ℤ) ^ E
```

before yielding `completionPackage u E`
(`Statement.lean:53-57`). Neither \(E\)-fence is omitted.

`congruentExponent` is equality in
`ZMod (3 ^ wordK u)` (`Statement.lean:22-25`), so it is the card's modular
congruence. `l582CompletionN` is visibly the integer quotient

```text
((2 : ℤ) ^ E - wordC 3 u) / (3 : ℤ) ^ wordK u
```

(`Content.lean:164-167`). The package then asserts positivity, before-step
realization, the exact \(N\)-step endpoint \(2^{E-N}\), and existence of an
iterate equal to \(1\) (`Statement.lean:27-33`).

The total integer-division operator has values even for a nondivisible
numerator, but no such value reaches the conclusion: the congruence is an
explicit antecedent. Similarly, natural subtraction in \(E-N\) is protected by
\(E\ge N+2\). The source-mutation leg deletes each fence separately and rejects
both mutations.

**Verdict: fidelity-confirmed.**

## Attack point 4 — clause (iv), certificate preservation

The first conjunct of `partIV` quantifies over every word with at least one
one-letter and produces an integer \(n\ge1\) realizing the word and reaching
\(1\) (`Statement.lean:80-86`). The second conjunct quantifies over every
completion and repeats the nonzero-word hypothesis, congruence, and both
\(E\)-fences before asserting `tailCertificatePackage`
(`Statement.lean:87-91`).

The tail package asserts the exact orbit values:

- for \(N\le s<E\), \(T^s(n_E)=2^{E-s}\);
- for every \(t\ge0\), \(T^{E+2t}(n_E)=1\) and
  \(T^{E+2t+1}(n_E)=2\).

These are exactly \(0^{E-N}(10)^\infty\)
(`Statement.lean:64-69`). It then contains both implications from a displayed
D3 maximum to a global maximum and from a displayed pd inequality to its
global form (`Statement.lean:70-76`), followed by the terminal-one inequality
for every \(j<N,t\ge0\) (`Statement.lean:77-78`). The corresponding definitions
of a displayed/global D3 certificate and displayed/global pd certificate are
at `Content.lean:539-564`; they formalize “displayed inside \(u\)” as
\(j+k<N\), with no hidden finite horizon.

The sign mechanism re-derives exactly. For \(N\le s<E\), the orbit value is a
positive power of two, so \(v_2(T^s(n_E)+1)=0\). At \(s=E+2t\), the orbit value
is \(1\), so the valuation is \(1\) and the contribution is
\(3-2(E+2t-j)\). At \(s=E+2t+1\), the value is \(2\), so the valuation is \(0\).
Because \(j<N\) and \(E\ge N+2\), every one of these tail terms is strictly
negative. Every displayed D3 maximum and every present pd term is at least its
\(k=0\) value \(3v_2(T^j(n_E)+1)\ge0\), so the negative tail cannot invalidate
it.

**Verdict: fidelity-confirmed.**

## Attack point 5 — L260 bijection citation

The L582 statement uses the L260 vocabulary `wordK`, `wordC`, `RealizesWord`,
and `TInt`. L260's surfaced T1 package explicitly contains:

- `residueInjective`, the same-word same-residue direction
  (`lean/Collatz/Wall/L260_ScheduleRigidity/Statement.lean:73-78`);
- `realizerExists`, the every-word existence direction
  (`L260.../Statement.lean:80-84`);
- `compositeIdentity`, the affine word composite
  (`L260.../Statement.lean:57-64`).

Thus the card's `[... bijection step cites L260(T1) ...]` is not backed by a
stronger convergence premise. At the L582 type surface there is no other claim
premise. The kernel manifest's proof-closure field is exactly `[L260]`, and its
axiom field is exactly the standard trio; adding L315 to the dependency list or
removing one standard axiom is an explicit failing input in the harness.

The live ledger check below finds L260 proved at tier 2 with no stale mark.
L315 is only the cited precedent for this audit pattern and is not consumed by
L582.

**Verdict: fidelity-confirmed.**

## Attack point 6 — map-convention seam

The card's clock and reading convention are repeated at
`Statement.lean:8-11`: `TInt 3 1` is the integer shortcut map, agrees with
`collatzT` on naturals, and a `List Bool` records parity before each step with
`true` meaning odd. The defining bytes agree:

- `TInt q c x` is `(q*x+c)/2` on odd integers and `x/2` otherwise
  (`L260.../Words.lean:32-37`);
- `collatzT n` is `n/2` on even naturals and `(3*n+1)/2` on odd naturals
  (`lean/Collatz/Core/Maps.lean:30-35`);
- `RealizesWord` compares the current \(x\)'s oddness with the current letter
  before recursively applying `TInt` (`L260.../Words.lean:333-339`).

The exact witness \(n=1,u=10\) has before-step parities `10`; reading after
each step gives `01`, so the convention leg can and does distinguish the seam.
The affine carry check independently composes the branches from left to right
and agrees with the card's closed sum on all 1,077 tested words.

All potentially junk totalizations are visible and fenced:

- `wordC` is \(0\) on a zero-one word, but every asserted L582 clause has
  `1 ≤ wordK u`;
- modulus \(3^0=1\) and the natural expression \(O-1\) never enter `partII`
  without `1 ≤ O`;
- integer division in `l582CompletionN` is consumed only after the congruence;
- `Int.toNat` in `l582CompletionNat` is consumed by `partIV` under the same
  guards whose `partIII` conjunct makes `l582CompletionN ≥ 1`;
- every natural subtraction \(E-N\) or \(E+2t-j\) is protected by
  \(E\ge N+2\) and \(j<N\);
- at an even orbit value the D3 valuation reads the odd positive integer
  \(T^s(n)+1\), hence returns the intended \(0\), not a valuation-at-zero junk
  value.

The general affine identity is supplied by the declared L260(T1) surface rather
than duplicated as a fifth L582 conjunct. `Statement.lean:8-11` discloses this
translation, and the manifest carries the dependency.

**Verdict: fidelity-confirmed.**

## Disclosure audit

The statement surface's opening disclosure block
(`Statement.lean:8-16`) lists three rendering decisions:

1. integer `TInt 3 1` versus natural `collatzT`, and the before-step
   `List Bool` convention;
2. the card carry rendered as L260's `wordC 3 u`, with the closed sum named by
   `wordC_eq_sum`;
3. four named parts in card order, with part IV carrying D3-value preservation,
   pd preservation, the exact tail, and the terminal-one contribution.

Each description matches the actual definitions. The statement-support
definitions additionally expose the quotient, the `toNat` bridge, and the
displayed/global certificate predicates. Their total values outside the
antecedent domain cannot affect `statement`, as detailed under attack point 6.

The card's parenthetical proof intuition (“the last one-position contributes
\(2^{j_*}\)”), and its body sections on significance, novelty, earlier evidence,
and verification history are not additional ledger-statement conjuncts. The
general affine identity and finite-word bijection are deliberately consumed
from the disclosed L260(T1) dependency. Nothing else in the ledger statement is
left prose-side, and no hidden strengthening was found.

**Verdict: fidelity-confirmed.**

## (c) Weakest steps re-derived

### 1. Carry-coordinate translation

For a one-position \(j\), the card's exponent
\(O-O(j)-1\) equals the number of later one-positions. L260's closed sum uses
exactly `(w.drop (j + 1)).count true`. Independently, if after \(j\) letters the
cleared numerator is \(3^o x+c\), appending a zero keeps \(c\), while appending
a one sends \(c\) to \(3c+2^j\). Induction on the letters therefore gives the
same suffix-weighted sum. This rules out the most plausible reversed-word
rendering error.

### 2. Completion package and its total definitions

Equality in `ZMod (3^O)` makes \(3^O\mid 2^E-c_u\), so the filed integer
division is exact. Substitution into the L260 affine identity gives

\[
T^N(n_E)
=\frac{3^O(2^E-c_u)/3^O+c_u}{2^N}
=2^{E-N}.
\]

The kernel does not infer positivity from a total division operator: it repeats
\(2^E>c_u\) and asserts `1 ≤ l582CompletionN u E`. Its `RealizesWord` predicate
uses the before-step convention. From the endpoint, exactly \(E-N\) even
shortcut steps reach \(1\).

### 3. Infinite certificate tail

The tail has only three value types: powers \(2^r\) with \(r\ge1\), terminal
\(1\), and terminal \(2\). Their valuations after adding one are respectively
\(0,1,0\). Hence, relative to any \(j<N\), the tail terms are

\[
-2(s-j),\qquad 3-2(E+2t-j),\qquad
-2(E+2t+1-j).
\]

The smallest possible terminal-one offset is
\(E-j\ge(N+2)-(N-1)=3\), so even the largest such term is at most \(-3\).
This proves that the kernel predicates formalize the card's mechanism rather
than merely restating its conclusion.

## (d) Strongest attack

The most revealing attack deletes the fence \(E\ge N+2\). Take

\[
u=10,\quad N=2,\quad O=1,\quad c_u=1,\quad E=2.
\]

Then \(2^E=4\equiv1=c_u\pmod3\), \(2^E>c_u\), and
\(n_E=(4-1)/3=1\). Its before-step word is indeed `10`:
\(1\mapsto2\mapsto1\). At the last displayed position \(j=1\), only \(k=0\)
is visible and the value is \(2\), so

\[
D_1(0)=3v_2(3)=0.
\]

The first undisplayed value is \(1\), so

\[
D_1(1)=3v_2(2)-2=1>0.
\]

Thus a displayed pd certificate is destroyed. This is an actual
counterexample to the silently weakened clause, not a plausibility argument.
The pinned kernel includes the fence in both `partIII` and `partIV`, and the
source-mutation leg goes red when either occurrence is removed.

The structurally disjoint reproduction is `audit_l582.py`, kept beside this
report at the claim's `evidence/verify/`. The card
describes author-side forward materialization and a prior verifier's
residue-first baby-step/giant-step route with closed-form tail evaluation. This
leg instead:

1. enumerates powers of \(2\) directly in the finite cyclic group;
2. reconstructs \(n_E\) *backwards* from \(2^{E-N}\) by inverse prescribed
   branches;
3. compares that reconstruction with the affine quotient;
4. performs a separate forward shortcut replay; and
5. evaluates displayed D3 terms from actual orbit values before applying the
   two exact tail maxima.

The inverse-branch carrier and direct cyclic enumeration do not share the
author/verifier enumeration or discrete-log primitive.

Exact rerun command:

```sh
python3 math/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/audit_l582.py \
  --root . --pin 5b452fa9fb5e61463189df82519fdd0ab2ec0603
```

Printed output from the final fresh run:

```text
L582_FIDELITY_HARNESS
pin=5b452fa9fb5e61463189df82519fdd0ab2ec0603
python=3.13.12
SOURCE_SURFACE=PASS raw_sha256=7 shape_checks=27 mutation_checks=6
SOURCE_FAIL_INPUTS=delete_wordK_guard,delete_positive_O_guard,delete_E_ge_N_plus_2,delete_two_pow_gt_wordC,delete_D3_predicate,delete_pd_predicate,replace_before_step_by_after_step
MANIFEST=PASS statement_sha256=94df5eb05b330d3a137b3b1b03d31ef95a94dbdf48bd693f05a0819ac38bdf2b depends=[L260] axioms=[propext,Classical.choice,Quot.sound]
MANIFEST_FAIL_INPUT=depends=[L260,L315]_or_axioms=[propext,Classical.choice]
CLAUSE_I=PASS words=1077 exhaustive_nonzero_words=1013 randomized_words=64 fixed_seed=58220260731 max_carry_bits=32
CLAUSE_I_FAIL_INPUT=all_zero_word_0000 carry=0 gcd=3
CLAUSE_II=PASS O_range=1..12 orders=2,6,18,54,162,486,1458,4374,13122,39366,118098,354294
CLAUSE_II_FAIL_INPUT=base_4_mod_9 order=3 claimed_full_order=6
CLAUSE_III=PASS completion_exponents=3231 words_with_three_period_spaced_exponents=1077 largest_E=32814 tail_steps_replayed=1345539
CLAUSE_III_EXACT_WITNESS=word_1 carry=1 E=4 n=5 endpoint=8
CLAUSE_III_FAIL_INPUT=word_1_E_3 numerator=7 modulus=3 remainder=1
CLAUSE_III_FENCE_FAIL_INPUTS=delete_E_ge_N_plus_2_or_delete_two_pow_gt_wordC
CLAUSE_IV=PASS prefix_positions=9468 D3_certificates=9468 pd_certificates=6849 terminal_inequalities=9468
CLAUSE_IV_FAIL_INPUT=drop_E_fence_word_10 N=2 E=2 carry=1 n=1 j=1 displayed_present=0 first_undisplayed=1
MAP_CONVENTION=PASS word_10 n=1 before=10 after=01
DEPENDENCY_AND_DISCLOSURE=PASS manifest_depends=[L260] hidden_dependencies=0 statement_totalizations_guarded=wordK>=1,E>=N+2,2^E>wordC
OVERALL=PASS words=1077 exponents=3231 positions=9468 pd_cases=6849 largest_E=32814
```

The failing inputs are therefore explicit: `0000` for a missing word guard;
base \(4\bmod9\) for a false primitive-root generalization; `word_1_E_3` for a
missing congruence; source deletion for either \(E\)-fence; `word_10_E_2` for a
missing tail-distance fence; after-step `01` for the convention swap; and a
manifest with `[L260,L315]` for a hidden dependency. No floating-point
arithmetic occurs. The finite run is counterexample evidence only; the
byte-level type comparison, not extrapolation from 1,077 words, carries the
fidelity verdict.

## (e) Dependency check

The sanctioned filing-time command was:

```sh
git show main.collatz:math/lemmas.md |
  awk 'index($0,"| L582 |") || index($0,"| L260 |") || index($0,"| L315 |")'
```

It read parent commit `fe05a1d6d8c611b19d03bf47916a36f6e64fb2b3`.
The printed rows report:

- L582: `g2_divergence`, proved, tier 1, `Collatz.L582.claim`;
- L260: `wall`, proved, tier 2, `Collatz.L260.claim`;
- L315: `spine_potential`, proved, tier 2.

No row carries a stale mark. L260 is the only premise recorded by the pinned
manifest and it meets the live dependency floor. L315 is precedent only and
does not occur in the L582 dependency closure. This report records L582's live
standing but does not adjudicate or change it.

**Dependency verdict: fidelity-confirmed.**

## Independence

The inbox stayed sealed. No sibling or author node estate was read,
and no feed was opened.

### 1. Clean frozen corpus surface and no merge

The fresh recheck printed (`<steward>/` in the quoted transcript stands for
this verifier's own session node home):

```text
BRANCH=main.collatz.verify_l582_fidelity
HEAD=5b452fa9fb5e61463189df82519fdd0ab2ec0603
## main.collatz.verify_l582_fidelity
?? <steward>/
STATUS_OUTSIDE_NODE_WRITE_SURFACE=0
TRACKED_WORKTREE_DIFF_COUNT=0
STAGED_DIFF_COUNT=0
MERGE_HEAD=ABSENT
UNMERGED_INDEX_COUNT=0
BRANCH_MERGE_COMMIT_COUNT=0
```

The sole untracked path is this verifier's mandated report/harness/seed write
surface; the frozen corpus and index have no tracked or staged modification.
There is no merge state or merge commit on the branch.

### 2. Invariant merge-base

```text
MERGE_BASE=5b452fa9fb5e61463189df82519fdd0ab2ec0603
BASELINE=5b452fa9fb5e61463189df82519fdd0ab2ec0603
MERGE_BASE_MATCH=PASS
```

The baseline recorded by PREPARE has not moved.

### 3. Resolving pin

```text
PIN_RESOLUTION=5b452fa9fb5e61463189df82519fdd0ab2ec0603
```

### 4. Archive-only artifact extraction

A second fresh extraction used `git archive` on the pin and the four
commissioned statement paths. It printed `ARCHIVE_EXTRACTION=PASS` and these
raw SHA-256 values:

```text
402aae96d4bb2cf790c46f3123c9afab2d6b8f4f4c6867c08daa77c4d602ccd9  lean/Collatz/G2Divergence/L582_FiniteWordConvergentCompletion/Statement.lean
5277cb3d75663fbcab055eacaff4a48d0828b8def74f413bfc8ebb4067e6fe9e  lean/Manifest.json
5887354ac21c9d456af17da752cefd075d3a0187422d5aa2e90c4f49445d08f9  math/g2_divergence/div/L582_finite_word_convergent_completion/_index.md
aea1dd44e3b67e6f6c62bd2b02d138f84574d37c6af3af9d652824649518f3f4  math/lemmas.md
```

All audited artifact bytes came from this extraction or an equivalent
path-scoped `git show <pin>:<path>`, never from the working-tree copies.

### Subscription and inbox checks

PREPARE found two auto-wired parent subscriptions and removed them before any
feed read; the inbox contained zero messages, so no message had been consumed.
The final checks printed:

```text
SUBSCRIPTIONS_BEGIN
[]
SUBSCRIPTIONS_END
INBOX_BEGIN
0 unread (0 total; --all shows everything)
[]
INBOX_END
```

There were no arrival UUIDs and no KILL/STOP directive.

## Overall verdict

Each of the six named attack points and the disclosure audit is
**fidelity-confirmed**. Therefore the whole pinned statement correspondence is:

**fidelity-confirmed**

This verdict asserts exactly the non-author statement-fidelity half of L582's
tier-2 gate, and nothing about proof correctness or a tier move.
