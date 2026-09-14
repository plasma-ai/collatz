# L3 whole-statement fidelity examination

> Portable filing edition. The examination and verdict below are the
> examiner's. The distinct grader accepted the sealed original report
> identified in RETENTION.json; the retained grade is ../grader/GRADING.md.
> An integrator relocated command/read-set paths and added this notice.
> Policy inputs retain exact bytes as .md.txt archives; ../FILING.json
> restores their original names. Commands below assume a reconstructed
> examiner tree; ../../_index.md documents the staging driver.
> The transformation record preserves the original identities and every
> edition change. References below to later grading describe the report
> at its completion. L3 remains at tier 1 pending the separate destination
> check and eligible promotion; this filing makes no tier assertion.

## Subject, result, and scope

**Verdict: refutation-failed, for whole-statement semantic fidelity of the frozen
prose to the supplied `Collatz.L3.statement`.** All five clauses, their shared
scope, their conjunction, and the consequence sentences were examined. No
semantic discrepancy survives the attacks below under the contextual readings
stated explicitly in this report. This is not a verdict on the author's proof,
a verification of `Collatz.L3.claim`, or a tier assertion.

A semantic mismatch would mean that the prose and proposition assert different
things. A false mathematical assertion shared by both would not by itself
show a fidelity mismatch. The counterexamples in this report are to specified
alternative readings, not a disproof of the shared five-part assertion.

Reviewer: the independent Codex examiner session `main.l3_fidelity_examiner`.
The assessed isolated revision is
`baba5b5a57909ed2b4cba0b308158349af3b3eeb`, tree
`3727c5903f32f27abdf9aab4504dcba3b5d9c391`. The commission identifies its
canonical origin as `a92459adfe86c2201a19b0412a57610affb600c9`, tree
`4376b3cd1a24c5f14b5dcc58527126c2b013f0b7`.
The exact subject comprises these six repository-relative files:

| Path under `subject/` | Bytes | SHA-256 |
| --- | ---: | --- |
| ASSIGNMENT_DRAFT.md | 2556 | fe6b7da50709050b0987f6f23fcab3c5aa2f4cd4b6cd1f5286a4dd4ebc7af56e |
| PROSE_STATEMENT.yaml | 868 | c3123a2fc02198ae292b9a8c0688be3a885c23e276b3dee6d339c01bfbe64e00 |
| FORMAL_SURFACE.lean | 3072 | 3810edde7879bdf18a265b23b5d4446a32518888cb81c874b649ea9e40a60d3f |
| SUBJECT_ORIGIN.json | 3882 | 74eea54bab058a30684217dfb758a108d4d9ed15a187fa43a0b743e51805a2e7 |
| TIER_LAW.md | 1751 | e59ab2629cb91c79a4c790110d20e7087f411a8fa26963b2344f7059933b2eba |
| VERIFICATION_POLICY.md | 24138 | 69a3df62553e7efe5ac002c9312fb4957f0a9d2cc949a4071875310fb169262e |

The mathematical comparison is between the 868-byte statement field and the
five named proposition bodies, their conjunction, and five shared custom
definitions in FORMAL_SURFACE.lean. The named target type is
`Collatz.L3.claim : Collatz.L3.statement`. The supplied surface contains the
statement, **not the claim theorem**. The canonical origin and declaration
provenance are supplied facts; I did not inspect the excluded canonical
checkout to establish them afresh. The claim theorem's existence, actual type,
proof, axiom closure, and current dependency standing are not independently
certified by this report. A distinct grader/integrator must obtain the other
parts of any kernel warrant through its own authorized inputs.

The derivations are below. Exact finite witnesses, independent checks, retained
subject bytes, failing-input instructions, and rerun commands are in
[keeper/README.md](keeper/README.md), [keeper/check.py](keeper/check.py),
[keeper/witnesses.json](keeper/witnesses.json), and
[keeper/FidelityChecks.lean](keeper/FidelityChecks.lean). The copied subject
makes reconstruction independent of a private branch or this machine's paths.

## Independence, actual reads, and integrity

This is the fresh examiner session commissioned separately from the session
that produced registration commit `88b4d390` in phase
`L3_registration_author_2541`, and separately from that author's collaborators.
I have no authorship or collaboration context for that work and did not build
on it. The commission supplies the session-separation history. Inspection of
this examiner's effective node configuration confirmed blind and sealed
operation, disabled synchronization and agents, and zero delegation ceilings.
The required subscription-table check returned an empty table. Those mechanical
facts support isolation; they do not by themselves prove what a reviewer read.
The later grader has not been identified to this examiner. I have neither
graded this report nor asserted a tier.

I extracted exactly the six allowed paths using the commissioned `git archive`
command, checked their file set, lengths, and hashes, and read that extraction.
All subject identities matched. No author proof, construction rationale,
other-session memory, prior report, message-channel content, external search,
other worktree, or excluded mathematical page was read. No descendants or
collaborators were used. No excluded exposure is known. The listed operating
pages' examples were treated as operating text, without following their links.

[ACTUAL_READS.json](ACTUAL_READS.json) records **31 distinct external input
files** beyond the six subject files, with observed SHA-256 and purpose:
19 operating/environment/provenance inputs and 12 generic Mathlib source files.
This count does not inflate duplicate reads or byte-identical retained copies.
The examiner's generated checks, private continuation and mutable read ledger
are outputs rather than new external evidence; their self-inspection is not
counted as an additional scientific source. The original inventory recorded absolute observed paths as commissioned.
The retained portable edition replaces their machine-specific prefix with
explicit repository, dependency, or environment-record namespaces, preserving
every observed hash and purpose. Private operational bodies are identified
only; they are not mathematical reconstruction inputs.

Before reading the nine operating pages I compared their bytes to the
commissioned pin. They matched; their canonical Git blob identities also
matched SUBJECT_PROVENANCE.json. README, root AGENTS, anatomy, verification,
campaign verification and campaign AGENTS supplied the operating rules.
Approach-vetting, Lean README and the statement-fidelity section of Lean
authoring supplied the relevant additional disciplines. An allowed full
Lean-authoring read also displayed some generic sections; earlier portions of
that output were truncated. The fidelity section was fully inspected. Other
truncated required passages were reread in bounded chunks. Own NODE.md,
configuration, three steps and the installed Fractal skill were operating
inputs. The native `.codex/config.toml` was not opened.

The Lean manifest/toolchain matched the pin and provenance. Its nine declared
package revisions match the commission:

| Package | Revision |
| --- | --- |
| mathlib | 79aee35d9696d759b73eed71d7dde666750bc35e |
| plausible | f3c7bd5061bd81b4480295c524d4f245c8b7e4e2 |
| LeanSearchClient | c5d5b8fe6e5158def25cd28eb94e4141ad97c843 |
| importGraph | 41f407a8e85b0fdc00910633a8f14754139b63f4 |
| proofwidgets | e4952ae2afde0dd2868b313356d1ce00da677bd9 |
| aesop | 24fa6b3599743c23e6debd53d5fd09ebfa587d29 |
| Qq | 7a62bd13860cd39ac98da16ffc8c24d601353f69 |
| batteries | 9647daaa8c0bc688fcfcb04252c864b859b51f57 |
| Cli | 406ebb8c8e2f7e852a1b47764b42494022ce652c |

No package source outside Mathlib was needed. No network, fetch, update,
repository build or whole-repository gate was performed. The generic build
cache was operating support. The report does not treat cache presence as a
mathematical warrant or certify the entire package trees.

## Independent restatement and interpretation

Take a nonempty finite closed walk of the shortcut integer map, with nonzero
entries x_0,...,x_n=x_0. Count odd **visits** at positions 0,...,n-1, obtaining
k; do not count distinct odd values. Write m for the least visited integer.
The assertions are:

1. The rational product of 1+1/(3x_j) over those odd positions is 2^n/3^k.
2. If every visited integer is positive and k is positive, each factor is
   greater than one, 2^n>3^k, and, with A=n ln 2-k ln 3,
   0<A<=k ln(1+1/(3m))<k/(3m).
3. Under the same positive-cycle assumptions,
   0<n/k-ln 3/ln 2<1/(3m ln 2).
4. Under those assumptions, either sufficient condition
   2k^2<=3m ln 2 or k^2<=m implies that the rational number n/k is a principal
   simple-continued-fraction convergent of ln 3/ln 2. The latter condition is
   advertised as sufficient for the former.
5. If every visited integer is at most -1, factors lie strictly between zero
   and one and 2^n<3^k. The preceding positive-cycle deductions cannot be
   asserted on negative cycles by discarding their positive-domain assumptions.

Clauses (iii) and (iv) inherit the positivity and k>=1 conditions introduced in
(ii). The words "Approximation form" and "if moreover", and the final explicit
reference to "positivity consequences (ii)-(iv)", support that reading within
the frozen text itself. Reading (iii) unconditionally would already fail on
x_0=x_1=-1 and would ignore those contextual signals.

"Do not transfer" is a warning about extending the positive deductions, not
an assertion that each isolated formula, implication or convergent equality is
false on every negative cycle. That stronger interpretation is demonstrably
false and is explicitly rejected below. If such a universal negation were the
intended new assertion, this verdict would not cover it.

## Clause correspondence

Line references below refer to the retained frozen FORMAL_SURFACE.lean, not a
generated manifest or a changing canonical source.

| Prose surface | Formal correspondence | Adversarial comparison and result |
| --- | --- | --- |
| Shared nonzero integer shortcut traversal, period n, k odd steps | `collatzTZ` (8–9), `IsNonzeroTCycleTraversal` (11–13), odd positions/count (15–19); all five parts quantify `X : ℕ → ℤ`, `n k : ℕ` and require traversal and count equality | n>0 excludes empty cycles; X is restricted only through n. Integer quotient and residue conventions are exact on the selected branches. Repeated visits are retained. No least-period assumption appears; the traversal reading agrees, and the least-period counter-reading is addressed separately. |
| (i), entire product identity | `productIdentity` (28–32) | All nonzero closed traversals, with no sign restriction. `Finset.range n` omits the duplicated endpoint. Rational division and powers are exact; the product is over indices, not the set of values. Equality in ℚ is equivalent to the corresponding real equality. |
| (ii), factors, power consequence and all three log comparisons | `positiveCycleBound` (34–45) | `0<k` is k>=1 for natural k. Positivity through n matches all listed entries. The factor, natural-power inequality, A>0, A<=B and B<C are separate conjuncts with exactly the displayed endpoints and strictness. The minimum uses n+1 positions, which adds only x_n=x_0. |
| (iii), both approximation inequalities | `approximationForm` (47–53) | Repeats the positive hypotheses; the ratio and subtraction are in ℝ, and `Real.logb 2 3` is ln 3/ln 2, with base and argument in the right order. The denominator is 3*m*ln 2, not 3*m times a logarithm outside the denominator. |
| (iv), main window and "in particular" | `convergentWindow` (55–62) | Both implications repeat the positive hypotheses. The main square is real; the simpler bound uses the integer cast of k squared and the integer m. The conclusion is equality of rational numbers to `Real.convergent j` for some natural j; no coprimality or claim that j equals n or k is inserted. The separate implications faithfully include both advertised sufficient conditions; their advertised connection is checked below. |
| (v), factors, power reversal and nontransfer consequence | `negativeFlip` (64–72) | Negative hypotheses match entrywise. The additional conclusion k>0 follows from the traversal hypotheses alone, without a claim dependency. The open factor interval and strict power reversal match. They imply failure of the positive signs in (ii) and (iii). The windows in (iv) are impossible for m<0, so its implication formulas are vacuous on negative cycles; neither prose nor formal conclusion should be read as excluding negative convergent equalities. |
| All five clauses together | `statement` (74–75) | Exactly `productIdentity ∧ positiveCycleBound ∧ approximationForm ∧ convergentWindow ∧ negativeFlip`. Independently universal quantification in each part is equivalent to a single universal traversal followed by this conjunction of conditional clauses. No clause depends on a hidden shared existential choice. |

## Definitions, quantifiers, casts, and the three weakest correspondences

### 1. The finite closed walk and its index set

For any integer x, x mod 2 is zero or one. For negative odd x it is one,
not minus one. If x=2a, `collatzTZ x=a`. If x=2a+1,
3x+1=6a+4=2(3a+2), so `collatzTZ x=3a+2`. Thus integer division introduces
no rounding at any selected branch, including for negative x. The retained
`map_branch_equations` proves these exact equations for every integer by
integer arithmetic. `negative_odd_remainder` and `negative_map_values` check
specific sign-sensitive witnesses as well.

Nonzero integers stay nonzero: an even nonzero integer has a nonzero half;
3x+1 cannot be zero for an integer x. Both signs are preserved on their
respective nonzero domains. The formal predicate explicitly enforces
nonzeroness through n, consecutive map equations for j<n, and closure.
There is no obligation on the arbitrary tail X(n+1),X(n+2),... . Every
quantity in the statement ignores that tail, so representing a finite walk by
a total function does not enlarge its mathematical observations. Conversely,
any finite listed traversal can be extended to a total function arbitrarily.

The range is {0,...,n-1}. Filtering on `X j % 2 = 1` gives exactly the odd
positions and cardinality counts those positions. `∏ j ∈ s, f j` is the
Finset product of f over s; the membership binder does not add a spurious
factor or a second enumeration. Equal values at different positions each
contribute. This is not a deduplicated product over odd integer values.

No all-even nonzero closed traversal of positive length exists. If all its
steps are even, repeated branch equations give 2^n*x_n=x_0. Closure and
x_0≠0 force 2^n=1, contradicting n>0. This elementary definitional argument
justifies the extra k>0 in `negativeFlip`; it is not an extra restriction on
its quantified subject. The explicit positive-clause k>0 is harmless even
though the same fact makes it redundant there.

A serious period counter-reading was that "period n" means *least* period.
The frozen phrase is "T-cycle traversal of period n", with no distinctness
condition, so a traversal length is the natural reading. The alternative
would restrict the prose's presentations, whereas the formal definition also
admits repetitions. Even under that alternative the five assertions extend
from primitive traversals: write n=t*r, k=t*s, with t>=1 and primitive counts
r,s. The minimum is unchanged; the product is its primitive product to power
t; the log expressions and upper bounds scale by t; n/k=r/s. Either repeated
window implies its primitive window because s²<=t²s². Thus it does not
produce a changed substantive assertion or a false witness. This observation
uses finite deterministic traversal structure, not termination of arbitrary
Collatz orbits.

### 2. Minimum, field interpretation, and positive hypotheses

`Finset.inf'` is the infimum of a nonempty finite image. On the integer linear
order it is an attained minimum, not an absolute-value minimum, a supremum,
or a default value. The range n+1 is nonempty without a hidden hypothesis;
under n>0 and closure it has exactly the same image values as the range n.

More explicitly, for every integer z,

    z <= shortcutTraversalMin X n  iff  forall j<n, z <= X j,

provided n>0 and X n=X 0. In one direction restrict the n+1 lower bounds.
For the other direction, any index below n+1 is below n or equals n; at n
use the lower bound at 0 and closure. This universal characterization is
kernel-checked by `min_lower_bounds`. It is stronger semantic evidence than
merely seeing several minima agree numerically.

On positive traversals m>0, each odd x_j is positive, k>0 and ln 2>0.
Consequently every divisor in (ii)–(iv) is nonzero and every logarithm's
argument is positive. Mathlib's total conventions ln 0=0, ln(-x)=ln x and
field division by zero cannot change these clauses. The natural logarithm
is the inverse of the real exponential on the positive reals; `logb b x`
is defined as ln x/ln b. Here b=2 and x=3, both in the ordinary domain.

The formal product identity lives in ℚ. Every x_j cast is an integer
embedded into ℚ; 3^k is nonzero. The positive and negative power comparisons
live in ℕ and so have the same order after the injective ordered embeddings
into ℚ or ℝ. The approximation ratio casts n into ℝ before division by the
coerced k. The convergent ratio instead casts n into ℚ. Neither is integer
quotient truncation. The exponent n or k stays natural in every power; no
real-power reinterpretation is introduced. The integer square in the simpler
window and the real square in the main window agree under casting.

To check the approximation interface rather than trust its heading, divide
A by positive k ln 2. It becomes n/k-ln 3/ln 2. The upper bound A<k/(3m)
becomes exactly 1/(3m ln 2); the middle log bound remains in (ii). No factor
of k is missing from (iii). This is an algebraic comparison of the asserted
clauses, not inspection or certification of their author proof.

### 3. The continued-fraction object and the sufficient window

The generic source defines C_0(ξ)=floor ξ and
C_(j+1)(ξ)=floor ξ+1/C_j(1/fract ξ), with fract ξ=ξ-floor ξ and rational
values C_j. This is ordinary finite simple-continued-fraction evaluation.
For irrational ξ, each complete quotient is irrational: subtracting an
integer and taking a nonzero reciprocal preserve irrationality. Therefore
no fractional part vanishes. After the first quotient the complete quotients
exceed one, giving positive integral partial quotients. Unfolding the
recursion gives exactly [a_0;a_1,...,a_j], not intermediate convergents.
The generic `Real.convs_eq_convergent` also identifies these values with
`GenContFract.of ξ` convergents. I read that generic bridge, not any L3 proof.

For α=ln 3/ln 2, irrationality follows directly: if α=a/b were rational
with b>0, positivity makes a>0, and exponentiating b ln 3=a ln 2 gives
3^b=2^a, impossible by parity. Thus the generic rational-termination convention
(using reciprocal zero equal to zero) is irrelevant to this target. Index
zero is a valid first convergent; an existential over all natural indices is
unchanged by an ordinary one-based relabeling. It does not assert infinitely
many distinct matches or a specific index.

The prose says that n/k **equals** a convergent. It does not say that n and k
are its coprime numerator and denominator. If d=gcd(n,k), the rational
number is represented by p=n/d, q=k/d. Then q<=k and
1/(2k²)<=1/(2q²). Combining the asserted approximation bound with the main
window gives |n/k-α|<1/(2k²), hence the same sufficient bound with the reduced
denominator. This checks that denominator reduction is not an omitted
hypothesis in the conventional meaning of the window. It does not reverify
the generic Legendre theorem or the author's derivation.

The "in particular" is numerically legitimate, including its boundary:
ln 2>2/3, for example from the positive series
ln 2=2(1/3+(1/3)^3/3+...). If k²<=m and m>0, then
2k²<=2m<3m ln 2. Hence the simpler condition implies the main one; it is
sufficient, not necessary. Equality in the main window leaves a **strict**
approximation because (iii)'s upper bound is strict. Both implication clauses
and the prose's relationship between their antecedents are accounted for.

## Attacks and exact witnesses

| Attack | Exact input or derivation | Finding |
| --- | --- | --- |
| Empty traversal or unconstrained zero arithmetic | n=0; candidate [1]; candidate [0,0] | Excluded by the formal n>0/nonzero predicates, as required by a nonzero cycle of positive period. No totalized-division loophole. |
| Negative remainder treated as -1 | x=-5: -5 mod 2=1 and T(-5)=-7 | Lean's residue convention selects the odd branch and odd-position filter correctly. The deliberately wrong remainder lemma is rejected. |
| Integer rounding changes negative odd steps | -1→-1; -5→-7→-10→-5 | Numerators are exactly divisible by two; branch equations and concrete maps pass kernel checks. |
| Deduplication loses repeated factors or counts | [1,2,1,2,1], n=4, k=2, m=1 | Product is (4/3)²=16/9=2⁴/3². Deduplicating odd value 1 gives 4/3, which is wrong. Formal positions preserve both visits. |
| An even phase or closed endpoint changes the minimum | [2,1,2] and [-10,-5,-7,-10] | Minima are 1 and -10 respectively. The closed endpoint adds no new value; the universal lower-bound bridge proves this for every closed positive-length list. |
| Natural division sneaks into approximation/convergent meaning | repeated n=4,k=2 and negative n=3,k=2 | The formal ℝ/ℚ casts precede division. Ratios are 2 and 3/2, not a rounded integer or a specified unreduced pair. |
| Positive assumptions dropped from (iii) | [-1,-1], n=k=1 | 1-α<0 because α>1. This refutes the unconditional counter-reading; the formal positive-domain implication has the inherited hypothesis. |
| "In particular" is a necessary condition or misses a constant | ln 2>2/3 and m>0 | k²<=m suffices for 2k²<=3m ln 2. Necessity is neither claimed nor encoded. |
| A negative ratio can never be a convergent | [-1,-1], ratio 1; [-5,-7,-10,-5], ratio 3/2 | Both are actual convergents of α. This defeats the overstrong nontransfer reading, not the stated positive implications. |
| Negative factor/power reversal accidentally assumes an odd step | the all-even closed-walk argument above; [-5,-7,-10,-5] | k>0 follows from the nonzero finite traversal. Factors 14/15 and 20/21 multiply to 8/9, exactly 2³/3²<1. |
| A finite numerical coincidence is mistaken for generic semantics | independent min/branch lemmas and recursive CF derivation | Universal definition bridges are separately stated; the six numerical witnesses and eight convergents are explicitly only finite checks. |

The positive primitive traversal [1,2,1] has n=2,k=1,m=1 and product 4/3.
Its logarithmic middle bound is attained:
2 ln 2-ln 3=ln(4/3). The final inequality is strict, ln(4/3)<1/3.
It satisfies both convergent-window hypotheses and gives the convergent 2.
The repeated traversal has the same rational ratio 2 but neither window
hypothesis holds. This demonstrates why a sufficient window is not a
classification of all convergent equalities.

### Strongest attack: the nontransfer sentence

The most serious possible extra assertion is the final phrase "the positivity
consequences (ii)-(iv) do not transfer". It is absent as a separately named
formal negation, so merely matching the preceding product/power display would
not settle its fidelity.

For any negative traversal the formal negative power inequality, k>0, and
ln 2>0 imply n ln 2-k ln 3<0 and n/k-α<0. Thus extending the positive
conclusions of (ii) or (iii) to that traversal contradicts the formal
negative conclusion. Their leading factor/sign assertions do not transfer.
In (iv), m<=-1 implies 3m ln 2<0 while 2k²>0, and k²>m. Both window
antecedents are impossible. There is no positive-window conclusion to infer
for negative cycles. A formal implication with an impossible antecedent is
true; calling that implication false would be a logical error.

More strongly, genuine negative ratios can be convergents. From 8<9 and
243<256 one obtains 3/2<α<8/5. Its first three partial quotients are 1,1,1,
and its first three convergents are 1,2,3/2. Consequently the two explicit
negative cycles above are counterexamples to the statement "no negative
cycle ratio is a convergent". Rational interval certificates and the ordinary
CF recurrence independently reproduce these values in the keeper.

This attack succeeds against that proposed stronger reading. It does **not**
show the supplied prose and formal proposition disagree under the contextual
reading: the phrase concerns loss of the positive deductions, not exclusion
of coincidental convergent equalities or negation of vacuous implications.
The distinction is material and retained, rather than hidden behind a matching
display. A future claim of universal nonconvergence on negative cycles would
be false as stated and outside this fidelity verdict.

## Dependency readings and generic support

There is no theorem of another corpus claim in the supplied statement's
semantic dependency closure. I derived the closure from the bodies: map,
traversal predicate, odd-position filter, count, minimum, five proposition
definitions, conjunction, and generic arithmetic/analysis/CF objects.
The source path of `collatzTZ` is in L2's Statement.lean; copying its
definitional body does not consume an L2 assertion. Its well-defined branch
meaning was checked directly above. A closed traversal and positivity are
hypotheses of implications, not globally certified assertions that every
integer eventually enters a cycle.

No live ledger channel was authorized for this examination, and none was
used. I make no claim about the actual proof's dependency set or tiers. The
absence of a consumed corpus theorem in this **statement comparison** does
not establish an empty proof dependency closure. The resolved subject reading
is the isolated pin identified above. There is no pending dependency grade
used as a premise in this semantic verdict.

The 12 generic source files read are listed here relative to the pinned
Mathlib package; their complete observed hashes are in ACTUAL_READS.json.

| Generic source | Meaning inspected |
| --- | --- |
| Mathlib/Data/Int/Basic.lean | Integer operations and imports |
| Mathlib/Data/Int/Init.lean | Euclidean division; mod-two zero-or-one at 279–280 |
| Mathlib/Data/Finset/Range.lean | Range definition and membership at 53–65; successor range |
| Mathlib/Data/Finset/Filter.lean | Filter at 52–53 and membership at 127–128 |
| Mathlib/Data/Finset/Card.lean | Cardinality at 47–48 |
| Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean | Product over mapped multiset at 68–69; indexed-product notation |
| Mathlib/Data/Finset/Lattice/Fold.lean | Nonempty sup'/dual inf' at 508–516; lower-bound characterization and attainment |
| Mathlib/Analysis/SpecialFunctions/Log/Basic.lean | ln definition at 44–45 and ordinary positive-domain laws |
| Mathlib/Analysis/SpecialFunctions/Log/Base.lean | logb definition at 43–44 |
| Mathlib/NumberTheory/DiophantineApproximation/Basic.lean | Rational-valued convergent recursion at 323–325; imports/context; some generic theorem text encountered while locating definition |
| Mathlib/NumberTheory/DiophantineApproximation/ContinuedFractions.lean | Generic `convs_eq_convergent` at 38–42 and interface description |
| Mathlib/Algebra/Order/Floor/Defs.lean | Greatest-integer floor at 174–176 and fractional part at 258–259 |

Generic Mathlib theorem text encountered on these permitted definition reads
is disclosed; none is an author Collatz proof. I independently expanded the
correspondence rather than taking a generic theorem name as sufficient.

## Canonical checklist and neighbouring disciplines

This is a fidelity product, so proof-method failure modes cannot be adjudicated
against an excluded author proof. They are nevertheless accounted for against
the surfaces and checks actually assessed.

| Canonical mode or named pattern | Assessment within this examination |
| --- | --- |
| Almost all upgraded to all | Not present. The surface universally quantifies finite closed traversals; no density premise. |
| Induction presupposing termination | Not present in the semantic bridges. No assertion that arbitrary Collatz orbits terminate. Author proof not assessed. |
| Probabilistic/averaging heuristic as proof | Not present; no probabilistic premise or numerical probability estimate. |
| Circular use of a Collatz-equivalent statement | Not present in the comparison; cycles are explicitly assumed. Author proof not assessed. |
| Exceptional sets dropped | Not applicable: no density/exceptional-set statement. |
| 2-adic conjugacy misuse | Not applicable: integer branch definitions, not shift transport. |
| Finite verification overreach | Addressed: six named traversals and eight convergents only; universal semantic bridges have separate derivations. |
| Relaxed/averaged orbit substituted | Addressed: exact shortcut branch equations checked; no alternate dynamic system. |
| Model-class transport instead of entailment | Not applicable: no axiom-extension classification. Least-period re-expression is justified as finite traversal repetition. |
| Infinite-family uniformity from finite instances | Addressed: n,k universally quantified; no finite probe is offered as the proof of those assertions. |
| Extremal claims in their own units | Addressed: actual integer minimum and its complete lower-bound characterization; no absolute-value proxy. No extra optimality assertion. |
| Consequence sentences are surfaces | Addressed separately: positive power/log signs, approximation, in-particular window, negative reversal and nontransfer. |
| Carry hypotheses actually used | Addressed: n>0, closure, nonzero domain, exact odd count, positive k, entrywise sign and both window bounds. |
| Composition inherits unproved premises | Addressed: statement hypotheses retained; no proof dependency standing inferred. Generic CF meaning is derived, not assumed from the author's claim. |
| Reproducibility notes are claims | Addressed by execution of the retained Python and Lean checks and negative controls; exact commands below. |
| Verifier quotations are claims | Not applicable to subject: no prior verifier report or quotation is supplied or used. |
| Verdict words spelled in full | Satisfied: refutation-failed; the alternative refuted-as-stated is not abbreviated. |
| Certified brackets fail loudly | Satisfied by exact rational tail bounds and explicit rejection of ambiguous floor/reciprocal intervals. No cap artifact is accepted as a bound. |
| Harness leg with no failing input | Addressed: changed count, CF coefficient, negative remainder, subject bytes and incorrect traversal have identified rejection routes. |
| Gate reads caches rather than reruns | No such gate used. Source checks executed; cached generic objects only support elaboration. No cached success transcript is evidence. |

The overlapping-orbit discipline is inapplicable to statistical inference
because no statistical inference is made; repeated and rotated cycles are
explicitly related witnesses, not independent samples. The evidence-coverage
discipline applies: finite checks do not certify a universal theorem, and the
kernel keeper lemmas certify only their named bridges and instances.
Source fidelity is addressed by the frozen hashes and direct statement reads;
no stronger ruling is attributed to an absent verifier.

## Checks performed, reproducibility, and limits

The examiner ran the following checks in the isolated worktree. The
command spellings below are mechanically relocated for the retained files;
they are rerun instructions, not verbatim historical shell commands.
From a reconstructed examiner report directory with original keeper filenames:

```sh
python keeper/check.py
```

From an ordinary clone's `lean/` directory, with the pinned dependencies
listed above and REPORT_DIR set to a reconstructed examiner report
directory containing the keeper's original filenames (see the filing map):

```sh
lake env lean "$REPORT_DIR/keeper/subject/FORMAL_SURFACE.lean"
lake env lean "$REPORT_DIR/keeper/FidelityChecks.lean"
```

The base surface and the final retained Lean keeper each exited zero; the
final Python keeper also exited zero. The four printed keeper axiom closures
contain only subsets of `propext`, `Classical.choice`, and `Quot.sound`, with
no `sorryAx`. These are the specific keeper closures described in its README,
not the absent claim theorem. The retained checks are the source of the
results, not cached success output.
The executed source bytes are retained unchanged. keeper/README.md
also provides location-independent reruns; RETENTION.json records this
portable edition and the exact original report identity. Representative wrong-count
and wrong-CF-coefficient input mutations exited nonzero. A Lean mutation of
(-5)%2=1 to (-5)%2=-1 was also tested and rejected. These controls concern
checker sensitivity, not a new mathematical counterexample to L3.

The keeper does not contain or import the theorem `Collatz.L3.claim`.
Its own generic-import kernel checks do not substitute for the claim's
axiom audit. Failed intermediate checker elaborations were mechanical
(rational reduction and finite-product simplification); they supplied no
mathematical warrant. Only the final retained passing source is relied on.
No background checker writes the delivered files.

There are no unresolved semantic obligations under the stated contextual
reading. The principal interpretive limit is the nontransfer sentence: the
stronger universal nonconvergence reading is disproved, and is not quietly
included in the favorable fidelity verdict. The inherited positive scope of
(iii)–(iv) and traversal-length reading of period are explicit above, with
counter-readings tested. This examination is whole in **semantic coverage**,
not a complete kernel warrant. Actual theorem/type/axiom evidence, proof
correctness, canonical-source provenance beyond the frozen supplied facts,
and later revisions remain outside its coverage. No statement written after
the frozen pin was examined.

## Verdict

**refutation-failed.** The frozen prose, including its consequence sentences
under the explicit contextual readings above, corresponds to all five parts
of the supplied formal proposition and their conjunction. Exact witnesses
refute several tempting stronger or altered readings, particularly a ban on
negative convergent ratios; they do not refute the assessed correspondence.
This is an independent semantic examination awaiting distinct grading. It
confers no tier and makes no assertion that the absent claim proof or its
axiom audit has been checked.
