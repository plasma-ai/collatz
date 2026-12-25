---
name: theory/g0_cycles/L576_uniform_area2_exclusion
desc: |
  Two distinct signed unit changes to a standard convergent word
  cannot give an integer cycle at level j >= 3. From level four
  on even the formal divisibility test fails. At level three the
  four formal exceptions all have zero gaps. Proved, tier 0.
tags: []
sources: []
id: L576
statement: |
  Words are finite sequences of positive integers, the 2-adic step
  exponents of the exact dynamics x -> (3x+c)/2^e, c = +-1, on
  nonzero integers; for the convergents p_j/q_j of log2 3 write
  D_j = 2^{p_j} - 3^{q_j} and s_j for the standard word at
  (q_j, p_j) (s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2});
  rho(w) = SUM_{m<|w|} 3^{|w|-1-m} 2^{E_m} with E_m the letter
  prefix sums; a two-defect word at level j is any word obtained
  from a rotation of s_j by two seam moves (s, d), d = +-1, at
  distinct cyclic seams -- a seam move sends the letter pair
  (e_{s-1}, e_s) to (e_{s-1}+d, e_s-d) -- letter validity not
  required. CLAIM: for every convergent level j >= 4 and every
  two-defect word w' at level j, D_j does not divide rho(w'); at
  j = 3 the same holds for every letter-valid two-defect word (the
  four formal hits at j = 3 have nonpositive letters). Consequence
  (with the rotation-invariance step and Bohm-Sontacchi, as in
  L372's cycle corollary): no integer cycle of x -> (3x+c)/2^e,
  c = +-1, either sign of integers, has a parity word in the
  two-unit-defect shell of any convergent necklace at level
  j >= 4. The magnitude-2 single-defect component of the metric
  area-2 shell is NOT covered. The proof dossier consumes L372's
  (4)/(S)/(V)/theta facts and L328 at stated strength (the EIM
  tail, exactly as L372's area-1 theorem consumes it), and no
  prime of any D_j, no factorization, no quotient bound. [map:
  exact (3x+c)/2^e steps, letters = 2-adic exponents]
status: proved
tier: 0
depends_on: [L328, L372, L13576, L15014]
created: 2026-07-29T16:45:00Z
updated: 2026-12-24T11:57:56Z
---

# theory/g0_cycles/L576_uniform_area2_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L576_uniform_area2_exclusion/_proof|_proof]]: Proof dossier for L576 (candidate proof awaiting adversarial
audit; the repaired successor of the audited dossier): the exact
two-defect collapse, the normalization lemma, the two-step
Wronskian lemma W2S, absolute seam coordinates and the staircase
cover, the witness lemmas, the repaired size lemma with exact
integer predicates (49 q_{j+1} / 16 q_{j+1}), the cover lemma under
Cond2/Cond2'' with exact interlocks, and the level closure with the
exact-display four-application EIM tail.

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|evidence/]]: Machine evidence for L576, exact integer arithmetic: exhaustive
two-defect census with per-configuration soundness at j = 5, 6,
full staircase closure with the analytic cover tree at j = 7, 8,
the one-step and two-step Wronskian identities exact per level,
the Cond2/Cond2'' integer table at j = 4..13, the branch-analysis
closures at j = 14, 15, 16, the corrected four-application EIM
tail boundary instance at q_14, and the definition-first
exhaustive finite base scan at j = 3, 4, 5.

***

**Two distinct signed unit moves cannot give an integer cycle on
a convergent word of level $j\ge3$.** From level four on, the
divisibility test fails even if a gap is zero or negative.

## Statement

Let $p_j/q_j$ be the convergents of $\log_2 3$, starting with
$1/1$ and $2/1$. The standard words begin with $(1),(2)$ and
satisfy $s_j=s_{j-1}^{a_j}s_{j-2}$ for the partial quotients
$a_j$. Put $k=q_j$, $\ell=p_j$ and $D=2^\ell-3^k$.

Choose two different places on any rotation of $s_j$. At each
place add $+1$ or $-1$ to the preceding gap and subtract the same
amount from the following gap. Denote the new gaps by $e_t$, put
$H_0=0$ and $H_t=\sum_{i<t} e_i$ for $0<t\le k$, and set

$$
     \rho=\sum_{t=0}^{k-1}3^{k-1-t}2^{H_t}.
$$

For $j\ge4$, $D\nmid\rho$ in $\mathbb Z[1/2]$. For $j=3$ the
same conclusion holds whenever all gaps are positive.

## Proof

A left rotation by one gap changes $\rho$ to $\rho'$ with

$$
                 2^{e_0}\rho'=3\rho+D.
$$

All powers of two and three are invertible modulo $D$. The
test therefore commutes with rotation even for negative gaps.
By [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (1)]], $s_j$ is a rotation of the list
of successive differences of $\lfloor t\ell/k\rfloor$. Rotate
the chosen places along with the gaps. Each move changes a
single floor by one, with the same sign, including at the cut
if the changes are extended periodically. Subtracting the
changed initial height gives exactly the prefixes in $\rho$.

Here $k\ge5$, $k<\ell<2k$ and $\gcd(k,\ell)=1$.
The odd part of the reduced denominator of $\rho/D$ equals
one precisely when $D\mid\rho$ in $\mathbb Z[1/2]$. By
[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (iii)]], the only possible pair is
$(k,\ell)=(5,8)$, the third level. Of the five lists there,
four change two distinct places. In the order of that claim
their gaps are

$$
 (0,1,2,2,3),\quad(0,4,0,2,2),\quad
 (0,3,1,1,3),\quad(1,3,0,3,1).
$$

Each has a zero gap. This proves the assertion.

## What it says

An integer cycle here is a cycle of exact odd returns. Its
states are odd and its gaps satisfy $e_t=\nu_2(3x_t+c)>0$
for $c=\pm1$. Iterating $2^{e_t}x_{t+1}=3x_t+c$ gives
$Dx_0=c\rho$, so divisibility is necessary for either sign of
$c$ and of $x_0$. A formal solution with a zero gap does not
give such a cycle.

## What it does not give

One move of size two is a different case, treated in
[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]. The proof gives no classification for three
distinct changes when some gaps may be nonpositive.

## What was on file and what is new

[[theory/g0_cycles/L372_area1_shell/_index|L372]] excludes one signed unit change.
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (2)]] handles up to three when all gaps
stay positive. [[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_index|L15010]] settles the two-place formal
test through level eleven and reduces the remaining levels to
three classes. The tests at the two ends of the sum in L15014
exclude all three classes.

## Standing

Proved, tier 0. The proof here derives the conclusion from the
rotation in L13576 (1) and the classification in L15014 (iii).
It does not use the separate [staircase argument](_proof.md).
That argument uses the bounds of L372 and the effective
irrationality measure of [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. The filed audit in
`evidence/verify/` concerns that argument alone. Its verdict
of refutation-failed remains ungraded. The proof on this page
is separate from the audited text. The statement, the earlier
proof, its code and its inputs are unchanged by this deduction.

The staircase text differs from the filed audit at the
$a_j=1$ branch of the level comparison. At $j=15$ its
left side is $q_{14}-q_{13}=10\,400\,200$. A lower bound
through $q_{12}\ge q_{13}$ would fail since
$111\,202<190\,537$. The corrected argument leaves the
conclusion and the finite check unchanged.

## How to verify

Take successive differences after each change in the four
lists of L15014 (iii) with two distinct places. Check the
rotation identity also at a nonpositive gap. The finite
classification is reproducible from the
[[theory/g0_cycles/L15014_two_units_of_displacement/evidence/_index|exact check for L15014]].

## Roadmap

- [x] Exclude the formal words at all levels $j\ge4$.
- [x] Classify the four exceptions at $j=3$.
- [x] Restrict Lemma SZ of the staircase argument to $j\ge6$.
  The separate review of the header $j\ge4$ returned
  refuted-as-stated. Levels three through five use the finite
  scans. The retained index records the separate ungraded
  assessment.
- [ ] Determine the least odd denominator at each convergent
  level among the formal words with two distinct changes.

## Research

Approaches and exploratory work concerning L576 are collected in
[[research/g0_cycles/uniform_area2_exclusion_l576/_index|its research collection]].
