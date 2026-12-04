---
name: theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits
desc: |
  Two statements on what a failure of the linear floor would look
  like. A least violation of t <= K (1 + b(n) + E_t(n)) ends one step
  past K times its charge with K odd terms, and for K >= 7 the word
  after its second block of even terms fixes the term there among
  all starts of no more bits. And for two orbits whose even counts
  stay within one and which do not meet, a weighted difference of the
  terms exceeds 2^(N/4) after N steps when the first orbit has few
  even terms for its length. Neither gives a second orbit or
  excludes a violation.
tags: []
sources: []
id: L13567
statement: |
  T is the shortcut map on the positive integers, E_t(n) the number
  of even terms among n, T(n), ..., T^(t-1)(n), b(n) the bit length
  of n, and C(n, t) = 1 + b(n) + E_t(n). For an integer K >= 1 a
  K-violation is a pair n >= 1, t >= 0 with t > K C(n, t); the least
  K-violation is the one with the least triple (C(n, t), t, n) in
  lexicographic order, written (Q, t, n). A gap is a maximal block of
  consecutive even terms. (a) If (Q, t, n) is the least K-violation,
  then t = K Q + 1, every i < t has i <= K C(n, i), and
  E_(t-K)(n) = E_t(n). (b) If K >= 7 and (Q, t, n) is the least
  K-violation, the first t terms of n hold at least two gaps, the
  second ends at an index j < 3 Q, and for every m >= 1 with
  b(m) <= Q and every 0 <= j' <= j: if T^(j'+i)(m) and T^(j+i)(n)
  have the same parity for 0 <= i < t - j, then T^(j')(m) = T^j(n).
  For n, m >= 1 put Y_i = T^i(n) + 1, Z_i = T^i(m) + 1,
  d_i = E_i(m) - E_i(n), a_i = min(E_i(n), E_i(m)),
  L_i = 3^(E_i(n) - a_i) Y_i - 3^(E_i(m) - a_i) Z_i and
  h_i = max(1, |L_i|). (c) For every n, m >= 1 and N >= 0:
  (3/2)^A h_0 <= h_N times the product of 2 + 3^|d_i| over the i < N
  at which T^i(n) or T^i(m) is even, where A is the number of i < N
  with T^i(n) and T^i(m) odd and L_i != 0. (d) If |d_i| <= 1 and
  T^i(n) != T^i(m) for 0 <= i <= N, then
  log2 h_N >= 5 (N - b(n))/16 - 3 (2 E_N(n) + 1); and if moreover
  N >= 1024 C(n, N), then |L_N| > 2^(N/4). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-04T06:52:07Z
---

# theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_proof|_proof]]: The proof of L13567. A least violation ends exactly one step past K
times its charge, with K odd terms last, because each of its
prefixes costs no more. Its first two blocks of odd terms are
shorter than three times the bits of the start, so the second block
of even terms ends early, and the long word after it fixes the term
there among the integers of that size. For two orbits, a weighted
difference is multiplied by 3/2 at each step where both terms are
odd and loses at most a bounded factor elsewhere; when the even
counts stay within one and the orbits do not meet, it vanishes in
one block of odd terms at most. Complete on the page.

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/_index|evidence/]]: Exact checks of the proof of L13567: the least violations for
K = 1 and K = 2 with clause (a) on both, the two steps of clause
(b) apart from it, the recurrence and the product inequality of
clause (c) on every pair of starts up to 150, and the lemma on
zeros with the first inequality of clause (d) on every pair up to
300. No instance of clause (b) or of the second part of clause (d)
is known, and none is tested.

***

**Statements about a failure of the linear floor that is not known
to exist. They exclude none.**

## Statement

$T$ is the shortcut map on the positive integers, $E_t(n)$ the number
of even terms among $n,T(n),\dots,T^{t-1}(n)$, $b(n)$ the bit length
of $n$, and $C(n,t)=1+b(n)+E_t(n)$, the **charge**.

For an integer $K\ge1$, a **$K$-violation** is a pair $n\ge1$,
$t\ge0$ with $t>K\,C(n,t)$. The **least** $K$-violation is the one
with the least triple $(C(n,t),t,n)$ in lexicographic order, written
$(Q,t,n)$. A **gap** is a maximal block of consecutive even terms.

For $n,m\ge1$ put $Y_i=T^i(n)+1$, $Z_i=T^i(m)+1$,
$d_i=E_i(m)-E_i(n)$, $a_i=\min(E_i(n),E_i(m))$,

$$
L_i=3^{\,E_i(n)-a_i}\,Y_i-3^{\,E_i(m)-a_i}\,Z_i,\qquad h_i=\max(1,|L_i|).
$$

**Claim.**

- **(a)** If $(Q,t,n)$ is the least $K$-violation, then $t=KQ+1$,
  every $i<t$ has $i\le K\,C(n,i)$, and $E_{t-K}(n)=E_t(n)$: the
  last $K$ terms are odd.
- **(b)** If $K\ge7$ and $(Q,t,n)$ is the least $K$-violation, the
  first $t$ terms of $n$ hold at least two gaps, and the second ends
  at an index $j<3Q$. For every $m\ge1$ with $b(m)\le Q$ and every
  $0\le j'\le j$: if $T^{j'+i}(m)$ and $T^{j+i}(n)$ have the same
  parity for $0\le i<t-j$, then $T^{j'}(m)=T^j(n)$.
- **(c)** For every $n,m\ge1$ and $N\ge0$,

  $$
  \Bigl(\frac32\Bigr)^{A}h_0\ \le\ h_N\prod_{i\in U}\bigl(2+3^{|d_i|}\bigr),
  $$

  where $U$ is the set of the $i<N$ at which $T^i(n)$ or $T^i(m)$ is
  even, and $A$ is the number of $i<N$ with $T^i(n)$ and $T^i(m)$ odd
  and $L_i\ne0$.

- **(d)** If $|d_i|\le1$ and $T^i(n)\ne T^i(m)$ for $0\le i\le N$,
  then

  $$
  \log_2h_N\ \ge\ \frac5{16}\,(N-b(n))-3\,(2E_N(n)+1);
  $$

  and if moreover $N\ge1024\,C(n,N)$, then $|L_N|>2^{N/4}$.

## What it says

**Violations and the floor.** There is no $K$-violation exactly when
$E_t(n)\ge t/K-(1+b(n))$ for all $n$ and $t$, and the linear floor
(LF) of
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0)]]
holds exactly when some $K$ has no violation. $K=1$ and $K=2$ have
violations, with the least ones $(4,5,1)$ and $(14,29,27)$; none is
known for a larger $K$.

**(a), (b): a least violation is rigid past its second gap.** Its
length is exactly $KQ+1$ and it ends with $K$ odd terms, because
every proper prefix costs no more and so is no violation. Its first
two runs of odd terms are shorter than $3b(n)$ together, so its
second gap ends before the index $3Q$. From there on come more than
$(K-3)Q$ letters. A word that long fixes the term at its start among
all integers of the size that $Q$ bits and $3Q$ steps allow. So a
start of at most $Q$ bits that reaches that word no later, after
other first terms and other first two gaps, arrives at the same integer
$T^j(n)$: it cannot arrive lower. A cheaper orbit has to change the
word after the second gap.

**(c), (d): two orbits with matched even counts stay apart.** $L_i$
is the difference of the two terms plus one, the orbit with more
even steps so far weighted by a power of 3. At a step where both
terms are odd it is multiplied by $3/2$, and at any other step it
loses at most the factor $2+3^{|d_i|}$; that is (c), for any two
orbits. If the even counts stay within one and the orbits do not
meet, $L$ can vanish only when the terms plus one are $3v$ and $v$,
and then the orbits meet or part by two payments within two steps
of the first odd $v$. So $L$ vanishes in one run of odd terms at
most, and an orbit of at most $N/1024$ charge has most of its steps
odd for both: (d). The orbit $m=n+2^N$ has the same word as $n$ for
$N$ steps and $|L_N|=3^{N-E_N(n)}$, so large differences are
consistent with the hypotheses.

## What it does not give

- **No violation is excluded,** and no cheaper start is built. (b)
  says where a cheaper start cannot rejoin; (d) says that a second
  orbit with matched counts ends far away, and gives no second
  orbit.
- **Nothing unless the orbit is sparse.** The second part of (d)
  asks $N\ge1024\,C(n,N)$. Then $(n,N)$ is a 1024-violation itself,
  except at equality, where it is not one.
  For a start whose even terms are a fixed share of the steps the
  first part of (d) is negative and says nothing.
- **Not for counts two apart.** With $|d_i|\le2$ the difference can
  vanish in two runs: the orbits of 331 and 330 have $L_1=0$ and
  $L_8=0$, with a payment between.
- **(b) needs $K\ge7$,** and no instance of it is known.

## What was on file and what is new

- **On file:**
  [[theory/spine_potential/L1551_synchronous_ratio_rigidity/_index|L1551 (tier 0), for two divergent orbits: if the ratio of the terms stays between two positive bounds and the orbits do not coalesce, its upper and lower limits differ by a factor 3 at least]];
  [[theory/g2_divergence/L4552_bounded_zero_relocation_transport/_index|L4552 (tier 0), for two orbits whose even terms stay a bounded number of places apart]].
  Both are about infinite orbits and limits.
- **New here:** the least violation and its rigidity past the second
  gap; the product inequality for two orbits over a finite window;
  and the lower bound for the weighted difference when the even
  counts stay within one.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings and patterns: `least violation`, `least violator`,
`least counterexample`, `least triple`, `two orbits`,
`even counts differ`, `never meet`, `companion orbit`, `coalesc` and
`merger of orbits`. `two orbits` is on eight ledger rows, L1545,
L1551, L4294, L4538, L4552, L4554, L4860 and L11818, each read as a
row: six build a second orbit below a divergent one from its word,
and L1551 and L4552 are the two named above. `least violation` and
`least violator` are on no page. `coalesc` is on 23 ledger rows,
which were not read one by one. No claim or page found has a least
violation of a bound of this form, or a lower bound for a difference
of two orbits over a finite window. No search of the literature was
run for this claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** Clause (b) for $K\ge1024$ and clauses (c), (d) are
  from a working text of 3 December 2026 written with the outside
  model `gpt-6.2-astra`; clause (a) is used there and proved in a
  text that was not read. Another session of that model, given the
  text alone and charged to refute it, found that it builds no
  cheaper start, which the text does not say it does, and that both
  statements stand; it supplied the proof of (a). That reader is
  independent of this page's author by model family and not of the
  writer. No record of the reading is filed, so it gives no tier.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  the four clauses again. Clause (b) is stated for $K\ge7$, which is
  what its proof uses, and for every start of at most $Q$ bits, where
  the source has the starts of no larger charge. The first inequality
  of (d) is stated without the condition on $N$. A derivation by one
  reader is not a review.
- **Not read:** the source's searches for cheaper starts by programs,
  which are no part of the claim.
- **Checked by program.** The
  [[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/_index|evidence]]
  finds the least violations for $K=1,2$ and checks (a) on them,
  checks the two steps of (b) apart from it, checks (c) on every pair
  of starts up to 150, and the lemma on zeros and the first
  inequality of (d) on every pair up to 300. No instance of (b) or of
  the second part of (d) is tested: none is known.

## How to verify

Read [_proof.md](_proof.md); it needs nothing else. Then run the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A second orbit: a start that keeps the even counts of a least
  violation within one, or a proof that none exists.
- [ ] The least 3-violation, or a proof that there is none.
- Two reports stand beside the claim and are no part of it.
  [[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has them with their arguments: at a least $K$-violation, for every $K\ge1$, $n$ is odd and 3 does not divide $n+1$; and the starts 1 and 2 meet the hypotheses of the first part of (d) at every $N$, with $L_N$ equal to $-1$ or $-3$, so the second part needs its hypothesis $N\ge1024\,C(n,N)$, and no constant below 2 serves in the place of 1024. A second reader judged that both stand]].
  Nothing is shown for the constants between 2 and 1024.
