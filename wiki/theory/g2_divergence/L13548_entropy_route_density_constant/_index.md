---
name: theory/g2_divergence/L13548_entropy_route_density_constant
desc: |
  The explicit lower density of the entropy route, as a claim: the
  starts whose Collatz orbit reaches 1 have lower natural density at
  least Delta = Lambda^N 3^(-q) 2^(-K) / (450 log(4/3)) >
  2^(-3^327513), with every deadline c log n for c > 3/log(4/3) and
  half of it at the critical deadline. Conditional on one imported
  exponential-sum bound, through L13549. No onset is given. The proof
  is the route's Sections 2 to 8 and 14, with clause (a) of L13549. A
  fresh-context review and a separate grade are filed: tier 1, for the
  implication from that bound to the statement, while L13549 stands at
  tier 1.
tags: []
sources:
  - Joseph Vandehey, Differencing methods for Korobov-type exponential
    sums, arXiv:1606.07911, version 1, Theorem 5.1.
id: L13548
statement: |
  Conditional on one statement whose proof is not verified in the
  corpus: Theorem 5.1 of J. Vandehey, Differencing methods for
  Korobov-type exponential sums (arXiv:1606.07911, version 1), which
  enters through L13549. C(n) = n/2 for even n and 3n + 1 for odd n;
  on odd n, S(n) = (3n + 1)/2^(v_2(3n+1)); logarithms are natural;
  the lower density of a set A of positive integers is the liminf of
  #{n < X : n in A}/X as X tends to infinity. Put q = 3561250,
  N = 240000, Lambda = 2 * 3^327501, K = N (Lambda + 1),
  L = log(4/3) and Delta = Lambda^N 3^(-q) 2^(-K) / (450 L). Then
  Delta > 2^(-3^327513) > 2^(-2^(2^19)), and the set of positive
  integers whose orbit under C reaches 1 has lower density at least
  Delta. For every fixed c > 3/L the set of n that reach 1 within
  c log n steps of C has lower density at least Delta, and at c = 3/L
  at least Delta/2. For odd n, counted among all positive integers,
  the set of n with S^k(n) = 1 for some k <= c_S log n has lower
  density at least Delta/2 for every fixed c_S > 1/L, and at least
  Delta/4 at c_S = 1/L. The statement is about the limit; no X from
  which a bound holds is given. [map: C and Syracuse S]
status: proved
tier: 1
depends_on: ["L13549"]
created: 2026-12-03T01:20:00Z
updated: 2026-12-03T04:29:09Z
---

# theory/g2_divergence/L13548_entropy_route_density_constant

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13548_entropy_route_density_constant/evidence/_index|evidence/]]: The review record of L13548 and the text it examined. The claim has
no evidence program of its own: its certificates are clauses (a) to
(e) and the Section 14 lines of clause (g) of the entropy route's
evidence.

***

**The claim is conditional on one imported bound. What is reviewed is
the implication from that bound to the statement, with L13549 taken
as stated.** It states Theorem 1.2 of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]],
which that route proves as Theorem 14.1 and Corollary 14.2 of
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|its Section 14]].

## Statement

$C(n)=n/2$ for even $n$ and $3n+1$ for odd $n$; on odd $n$,
$S(n)=(3n+1)/2^{v_2(3n+1)}$; logarithms are natural. For a set $A$ of
positive integers,
$\underline d(A)=\liminf_{X\to\infty}X^{-1}\#\{n<X:n\in A\}$. Put

$$
q=3561250,\quad N=240000,\quad \Lambda=2\cdot3^{327501},\quad
K=N(\Lambda+1),\quad L=\log\tfrac43,\quad
\Delta=\frac{\Lambda^N3^{-q}2^{-K}}{450L}.
$$

**Claim.** Assume the bound of
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's Theorem 5.1]]
(claims checked; proof not verified), which enters through
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549, the modular bridge, whose clause (a) supplies the routing words and their count]].
Then $\Delta>2^{-3^{327513}}>2^{-2^{2^{19}}}$, and:

- the set $\mathcal B$ of positive integers whose orbit under $C$
  reaches 1 has $\underline d(\mathcal B)\ge\Delta$;
- for every fixed $c>3/L$, those that reach 1 within $c\log n$ steps
  of $C$ have lower density at least $\Delta$, and at $c=3/L$ at
  least $\Delta/2$;
- for odd starts, counted among all positive integers, those with
  $S^k(n)=1$ for some $k\le c_S\log n$ have lower density at least
  $\Delta/2$ for every fixed $c_S>1/L$, and at least $\Delta/4$ at
  $c_S=1/L$.

## What it says

**An explicit constant, with a smaller exponent than the record.**
[[../library/lau_2026_explicit_positive_lower_density/corollary_1_2|Lau's Corollary 1.2 has the denominator $2^{2^{2^{163}}}$]]
at the clock $10.46\log n$, which is $2^{2^k}$ with $k=2^{163}$. Here
the density is above $2^{-3^{327513}}$, which is $2^{-2^k}$ with $k$
near $519097$, and the clock is every $c\log n$ with
$c>3/L\approx10.428$. The route's index page says why this does not
remove an exponential level: its seed is still exponential in the
precision it must reach.

**How the proof runs, by the route's own account.** An entropy tail
for the digits of the offset law (Sections 2 to 6) gives one unit
cylinder of depth $q$ on every lift of which the selected densities
have square root above $1/30$ (Sections 7 and 8). The routing words of
L13549 lead from 1 into that cylinder. Section 14 keeps the total
valuation in the information bound, sums over all routing words, shows
that they count first hits at 1, and evaluates the count by a local
limit.

## What it does not give

- **Not unconditional.** It rests on Vandehey's Theorem 5.1 through
  L13549.
- **No onset.** The limits of Section 14 (the joint mixing, the local
  limit for a sum of geometric variables, the equidistribution of an
  irrational rotation) carry no explicit threshold. The all-scale
  statement is
  [[theory/g2_divergence/L13547_entropy_route_all_scale_count/_index|L13547, which has a larger constant and two further imported lemmas]].
- **Not a practical estimate** of the true density, which the claim
  does not approach.

## Standing

**Tier 1, for the implication from Vandehey's Theorem 5.1 to the
statement, while L13549 stands at tier 1.** On 2026-12-03 a
fresh-context reviewer (Claude Opus 5.5), not the author of this page
nor of the proof, and given only its assignment, the review contract
and a frozen extraction, was charged to refute the claim and returned
the verdict **refutation-failed**, on the reading that L13549 holds
as stated. A separate fresh-context grader (Claude Opus 5.5), distinct
from both authors and from the reviewer, graded the report **pass**,
accepted that verdict and asserted tier 1 as of 2026-12-03 on the
seven conditions its grade lists. The grade's opening sentences on the
tier:

> tier 1 is asserted as of 2026-12-03, but only on conditions. The
> main one is that L13549 stands at tier 1 or higher in the live
> ledger before L13548's record is filed. Under the ledger standing as
> it was at the freeze, part (e) fails and the record warrants no tier
> above 0.

[[theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs.

- **The order of the two records.** The record of L13549 was filed
  first, and L13549 stands at tier 1; this record was filed after it.
  If L13549 loses tier 1, this tier lapses with it.
- **How L13549 is used.** Once: its clause (a), at display (84) of
  Section 14.4, with $H=q+d_*=4041250$, a unit lift of the cylinder
  and $r=1$. Its clause (b) and its sentence on the size of $K$ are
  not used.
- **The finite inputs are needed at thin margins.** The cylinder, and
  with it $\Delta$, rests on a sum that is at most 1.299279 against
  the $13/10$ it must stay below (display (37)). The least margin of
  the fifteen kernel bounds $J_h<2/p_h$ is $8.1\cdot10^{-5}$, at
  $h=15$. The seed inequality (39) has a margin of $2.2\cdot10^{-3}$
  as written. The reviewer and the grader each recomputed these inputs
  by routes of their own, and they agree with the route's evidence.
- **Three sentences of the report that the grade corrects.** The
  report says that each of the fifteen kernel bounds is needed: by the
  grader's runs, levels 12, 16 and 17 each are, and levels 3 and 8 are
  not. The report puts the onset at $X\approx e^{LK}$: the condition
  is $\log X\gtrsim L\,K^2$. And the report's finding that $N$ in
  Section 14.3 does not control the final error is not accepted: the
  page's order of choices is valid.
- **No finite count can confirm or refute the claim.** It concerns a
  lower limit, and the bound applies only once $\log X$ is of the
  order of $L\,K^2$. A computation can defeat an inequality of the
  proof, and none failed.
- **Two disclosures of the grader, ruled immaterial.** While making
  its scratch folder the grader once listed the folder that holds it
  and saw names only, among them scratch folders named after the two
  other claims of the batch and their reviews and grades; it opened
  none, the names carry no verdict, and its assignment had already
  said that two other reviews ran and that L13549 had been graded at
  tier 1. And one of its reruns was started with a change of
  directory inside the command, against its instructions; the program
  reads no file and its output matches. The grader rules each
  immaterial, and a second ruling, sought on 2026-12-03 from a
  non-author distinct from the author, the reviewer and the grader,
  is the same. Each session's environment also supplied a general
  instruction file for agents, which carries no mathematics and
  nothing about this claim.
- **What the tier does not cover.** Vandehey's theorem, whose proof is
  not verified in the corpus, and the fidelity of the library's page
  to the paper: a page that uses this claim must carry the hypothesis.
  The proof of L13549, which its own review covers. Any onset.
  Theorem 1.1 of the route and its Sections 10 to 13 and 15;
  Corollary 14.3 and Section 14.8. Whether the two deadlines hold
  together, and whether a natural density exists.
- **The conditions of the grade.** L13549 stands at tier 1 with its
  record filed first, and its `statement:` field is as it was frozen.
  The conditions of L13549's own tier hold. Vandehey's theorem stays
  an explicit hypothesis of this claim. This page's `statement:` field
  stays as it was frozen, and a correction that is made is made
  exactly as the grade gives it and is listed below. The other
  requirements of the tier law are met. This page and the record's
  index state the grader's disclosures and their ruling.
- **Whose it is.** The theorem and its proof are those of the entropy
  route, the project's own derivation, recorded by its author. Its
  index page credits the frameworks it builds on and says which
  arguments its pages give themselves. This card states the result
  and adds nothing to the proof.
- **What this card's author read.** The author of this card (Claude
  Fable 5.2) read, on 2 December 2026, the index page, Section 9 in
  full, and Sections 14.2 to 14.6, and recomputed the comparisons of
  Section 14.6 ($K<3^{327513}$,
  $327513\cdot\tfrac{317}{200}<2^{19}$,
  $\Delta>2^{-K-10}$). No wrong step was found in what was read. That
  reader did not read Sections 2 to 8, on which the cylinder rests,
  nor Section 14.1; the reviewer and the grader did.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, Sections 2 to
8 and 14 of the route, the conventions and the list of numbered items
of the route's index page, the route's evidence, and the statement
field and Statement section of L13549, as they stood on 2026-12-03 at
02:44:42Z; the record keeps a snapshot. The statement field is
unchanged. The grade gave seven corrections, each word for word, none
in the statement field and none required. All seven are made:

- Section 14.4: the sentence that the routing words are valid at
  positive odd targets now rests on the validity criterion of Section
  7, and no longer on the argument of Section 9;
- Section 14.5: the sentence that the counted paths are genuine
  predecessor paths, likewise;
- Section 14.3: the choice of $N$ and then of $n$ is spelled out;
- Section 14.6: "first hitting can only be earlier" now reads "by
  Section 14.5 they are its first hitting times";
- Section 4, the closing step: the comparison now carries the factor
  $(1+1/m)^7$ that it needs;
- the certificate of Section 4,
  `util/certify_sharpened_adaptive_entropy.py`: the same factor;
- the route's `evidence/main.py`: the label of stage (e) now names the
  finite gates, the sum (37) and the seed mass, and no longer the
  floor on every lift.

Other reviewed text has changed since the freeze, by corrections that
the grade of L13549's review gave word for word:

- the Statement section of L13549, clause (b), which this proof does
  not use, now says what "reaches" means;
- the route's evidence, in the lines for clause (f), which checks the
  proof of L13549: the index page, the docstring of `main.py` and the
  docstring of `util/certify_korobov_bridge_audit.py` now say that the
  two computations of the conductor intervals are two implementations
  of the same bounds, and `util/certify_korobov_routing.py` has lost
  two checks that could not fail.

## How to verify

Read the route's pages in the order its index gives. Its evidence
checks the finite certificates, not the proof:

    uv run --no-sync python \
        wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py

The reviewer's and the grader's programs recompute the kernels, the
profile, the start-up sum and the constants by other routes; the
[[theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/_index|record's index page]]
says how to rerun them.

## Roadmap

- [x] An independent review under the verification contract, of
  Sections 2 to 8 and 14 with L13549 taken as stated: filed, tier 1
  for the implication.
- [ ] An explicit onset for the density bound.
- [ ] A check recorder of the evidence's own, or a later commission
  that names the repository's recorder, so that the summary line of
  the evidence run rests on reviewed code.
