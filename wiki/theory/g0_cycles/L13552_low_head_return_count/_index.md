---
name: theory/g0_cycles/L13552_low_head_return_count
desc: |
  In a nontrivial positive cycle of the shortcut map with K odd
  elements, the odd elements whose next run of odd elements starts at a
  value at most Y number at most 10 c Y^(19/20) L(K)^2 ln Y, with
  c = 72/(ln 3)^3 < 54.31 and L(K) = max(ln K + 2/5, 10 ln 3); so for
  K >= 2^4400 fewer than K^(24/25) of them return to a start at most
  K, whatever the number of runs. One run that returns to the head y
  has at most c L(K)^2 ln y elements. Conditional on Theorem 3 of
  Bugeaud and Laurent (1996) at the prime 3; uses the count of L13496
  (a). It is not shown to exclude a cycle that no other claim excludes.
tags: []
sources:
  - Y. Bugeaud and M. Laurent, Minoration effective de la distance
    p-adique entre puissances de nombres algébriques, J. Number Theory
    61 (1996), 311-342, Theorem 3.
id: L13552
statement: |
  Conditional on one published statement, consumed as printed:
  Theorem 3 of Y. Bugeaud and M. Laurent, Minoration effective de la
  distance p-adique entre puissances de nombres algébriques (J. Number
  Theory 61 (1996)), applied at the prime 3 to the pair 2, -1/y with
  exponents g, 1. T is the shortcut map on the positive integers:
  T(x) = x/2 for even x and (3x + 1)/2 for odd x; ln is the natural
  logarithm. In a positive T-cycle, taken over one least period and in
  cyclic order, a run is a maximal block of consecutive odd elements,
  its head is its first element, and a nontrivial cycle is one other
  than {1, 2}. Put c = 72/(ln 3)^3, so that 54.29 < c < 54.31, and for
  an integer K >= 1 put L(K) = max(ln K + 2/5, 10 ln 3). Let a
  nontrivial positive T-cycle have K odd elements. (a) If a run of d
  elements is followed by g even elements and then by the head y of the
  next run, then y >= 5, 3 does not divide y, 3^d divides 2^g y + 1,
  and d <= c L(K)^2 ln y. (b) For a real Y >= 1 let N(Y) be the number
  of odd elements u of the cycle such that the head of the run that
  follows the run of u is at most Y. Then
  N(Y) <= 10 c Y^(19/20) L(K)^2 ln Y. (c) If K >= 2^4400, then
  N(K) < K^(24/25). Clause (b) uses L13496 (a). [map: T]
status: proved
tier: 0
depends_on:
  - L13496
created: 2026-12-03T05:50:30Z
updated: 2026-12-06T05:04:04Z
---

# theory/g0_cycles/L13552_low_head_return_count

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13552_low_head_return_count/_proof|_proof]]: Proof of the bound on the odd elements of a cycle whose next run
starts low: the identity of one run, Theorem 3 of Bugeaud and Laurent
at the prime 3 with the check of its hypotheses, the sum over the low
heads with the count of L13496 (a), and the threshold from which the
count is below K^(24/25).

[[theory/g0_cycles/L13552_low_head_return_count/evidence/_index|evidence/]]: Exact checks of the steps in the proof of the bound on the odd
elements of a cycle whose next run starts low: the constants, the
identity of one run on real orbits, the published bound on a box of
gaps and heads, the product identity and the count on cycles of the
maps with 3x + q, and the threshold 2^4400, with two controls. No
cycle of the claim's kind is known, so the checks test the steps of
the proof and not instances of the claim.

***

**The claim bounds how many odd elements of a cycle sit in runs that
return to a low start. It does not bound the number of runs, and it
is not shown to exclude a cycle that the other claims on file leave
open.**

## Statement

$T$ is the shortcut map on the positive integers, $T(x)=x/2$ at even
$x$ and $(3x+1)/2$ at odd $x$; $\ln$ is the natural logarithm. In a
positive cycle of $T$, over one least period and in cyclic order, a
*run* is a maximal block of consecutive odd elements and its *head* is
its first element. The cycle is *nontrivial* when it is not $\{1,2\}$.
Put

$$
c=\frac{72}{(\ln3)^3}\in(54.29,\,54.31),\qquad
L(K)=\max\bigl\{\ln K+\tfrac25,\ 10\ln3\bigr\}.
$$

**Claim.** Assume
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Theorem 3 of Bugeaud and Laurent (1996)]]
(claims checked; proof not verified) at the prime 3. Let a nontrivial
positive cycle of $T$ have $K$ odd elements.

- **(a) One run.** If a run of $d$ elements is followed by $g$ even
  elements and then by the head $y$ of the next run, then $y\ge5$,
  $3\nmid y$, $3^d\mid2^gy+1$ and

  $$
  d\le c\,L(K)^2\ln y .
  $$

- **(b) The count.** For a real $Y\ge1$ let $N(Y)$ be the number of
  odd elements $u$ of the cycle such that the head of the run that
  follows the run of $u$ is at most $Y$. Then

  $$
  N(Y)\le10\,c\,Y^{19/20}\,L(K)^2\ln Y .
  $$

- **(c) The threshold.** If $K\ge2^{4400}$, then $N(K)<K^{24/25}$.

## What it says

**A run cannot be long and land low.** A run of $d$ odd elements
multiplies $x+1$ by $(3/2)^d$, and the even elements after it bring the
value down to the next head $y$. Clause (a) says that the landing
value limits the run: $d$ is at most about $54\,(\ln K)^2\ln y$. The
identity behind it is $3^da=2^gy+1$, and the bound is a lower bound
for the 3-adic distance between $2^g$ and $-1/y$.

**Few elements return low, at any number of runs.**
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) bounds the number of points of all nontrivial cycles up to $V$ by $10\,V^{19/20}$]].
So a cycle has few low heads, and by (a) each receives a short run.
Clause (c): once $K\ge2^{4400}$, fewer than $K^{24/25}$ of the $K$ odd
elements lie in runs whose next run starts at most at $K$. The
statistic counts odd elements, so one long run that lands low counts
with its whole depth.

## What it does not give

- **No cycle is excluded that is known to be open elsewhere.** Clause
  (c) excludes the cycles with $K\ge2^{4400}$ and
  $N(K)\ge K^{24/25}$, whatever their number of runs. It is not shown
  that a cycle of that class escapes the other claims on file. One
  family of words in the class is reported, with more runs
  than
  [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510]]
  and
  [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (c3)]]
  reach; the reading named under Standing found that
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (i)]]
  already rules those words out as integer cycles, from their first
  three runs, and proposed a changed family that no one else has read.
  Neither family is examined here.
- **No bound on the number of runs or on $K$.** A cycle all of whose
  heads exceed $K$ has $N(K)=0$ and is not touched.
- **Not unconditional.** Clauses (a) to (c) use the published theorem,
  whose proof is not verified in the corpus.
- **Nothing for rational cycles.** The same bound is reported
  for a primitive word with reduced denominator $q$, with a
  factor $q$, and from it a lower bound $q\gg K^{1/100}/(\ln K)^2$ on
  the class of (c). That needs the count of L13496 (a) for the maps
  with $3x+q$, which is not on file. It is not derived here.
- **Nothing for several runs at once.** A statement is reported
  for the elements one of whose next $r$ heads is low, with
  no rate, from a theorem on sums of $S$-units. It is not derived
  here.

## What was on file and what is new

- [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (a)]]
  counts the low points of cycles. It says nothing of the runs that
  come into them.
- [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]],
  [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501]],
  L13510 and L13550 bound the number of runs against $K$, or the
  depth of the first runs from a start. None counts elements by where
  their run lands.
- [[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] records
  the theorem of Bugeaud and Laurent and specializes it at the prime
  2, to $v_2(3^dm-1)$. The specialization at the prime 3 to
  $v_3(2^gy+1)$ is made on the proof page here. To check, and not a
  result: a reading of a Lean form of that theorem in an outside
  library, which
  [[theory/g1_tower/L591_linear_forms_import_row/_index|the page of L591 records under its Lean forms]],
  reports that with the signs of the two bases chosen so that both are
  principal units already at exponent 1, where the proof page takes the
  bases $2$ and $-1/y$ and exponent 2, the theorem gives half the
  coefficient, 27.15 against the 54.30 of $c$. It was not checked
  against the print, and no number of this claim changes.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `next head`, `next odd run`, `low head`, `low return`,
`returns to`, `24/25`, `K^(24/25)`, `19/20`, `v_3(2^g`, `2^g y + 1`,
`Bugeaud`, `incoming run`, `at any circuit count`,
`every circuit count`, `whose next run` and `N_1(`. No ledger row and
no page counts the odd elements of a cycle by the head of their next
run, or bounds the depth of a run by the head it lands on. The ledger
rows that use the theorem of Bugeaud and Laurent (L591, L1024, L4779,
L10342) use it at the prime 2. No search of the literature was run for
this claim.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** A session of `gpt-6.2-astra` found the statistic and
  the argument on 3 December 2026: the identity of one run, a bound for
  $v_3(2^gy+1)$, and the sum over the low heads with L13496 (a). Its
  bound for the valuation is a theorem of Yu (2007), which gives one
  factor $\ln K$ where this claim has two, with a constant near
  $6.3\cdot10^{10}$ by its reader's evaluation. The library does not
  hold that paper.
- **One reading.** Another session of `gpt-6.2-astra` read that text on
  the same day and found the theorem correct, with the qualification
  on its family of words that is given above. It is not independent of
  the writer; it is independent of this page's author by model family.
- **Derived again, with another published bound.** This page's author
  (Claude Fable 5.2) derived clauses (a) to (c) from the statement,
  with the theorem of Bugeaud and Laurent in place of Yu's, because
  the library holds its statement, checked against the print. The
  constant $c$, the function $L(K)$ and the threshold $2^{4400}$ are
  this page's. The proof page checks each hypothesis of the theorem.
- **Read once, not derived.** The version for rational cycles, the
  statement for several runs, the family of words and the reader's
  changed family.

**Dependency roles.**
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) supplies the count of the points of nontrivial cycles up to $V$]],
used once, in clause (b), for the heads of one cycle up to $Y$; its
sentences that use the verified range are not used.
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Theorem 3 of Bugeaud and Laurent supplies the upper bound for the 3-adic valuation of $2^g+1/y$]],
used once, in clause (a), over $\mathbb Q$ with residue degree 1, the
two numbers $2$ and $-1/y$ multiplicatively independent because
$y\ge5$ is odd, and the principal-unit exponent 2. The library holds
the theorem at read status claims checked; its proof is not verified
here.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13552_low_head_return_count/evidence/main.py

The [[theory/g0_cycles/L13552_low_head_return_count/evidence/_index|evidence]]
checks the constants, the identity of one run on real orbits, the
theorem's bound on a box of gaps and heads, the product identity and
the count on cycles of the maps with $3x+q$, and the threshold, with
two controls. It does not rerun the theorem or L13496, and no cycle of
the claim's kind is known, so its finite checks test the steps of the
proof and not instances of the claim.

## Roadmap

- [ ] Review of clauses (a) to (c) under the verification contract.
- [ ] The count of L13496 (a) for the maps with $3x+q$, and with it
  the bound for a primitive word with reduced denominator $q$.
- [ ] The statement for several runs, with the hypotheses of the
  theorem on sums of $S$-units checked.
- [ ] A cycle word in the class of (c) that no other claim on file
  excludes, or a proof that there is none.
- [ ] A claim for the reported bound $H_C(Y)^3\le16\,q\,n^2$, where
  $H_C(Y)$ counts odd elements of one least period of a positive
  rational cycle with reduced denominator $q$, each once. A second
  reader found the statement false when the count runs over a
  traversal that is not least, repaired it to one least period, and
  judged the repaired statement correct:
  [[research/g0_cycles/second_cycle_density_criteria/cycle_word_reports|the report, its argument, and a family of rational cycles that fails its integer form $H_C(Y)\le4K^{2/3}$ while passing the numerical conditions of this claim]].
- [ ] Yu's theorem in the library, which removes one logarithm.
