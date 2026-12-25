---
name: theory/g0_cycles/L13573_closing_count_pinning_law
desc: |
  The pinning law for the closing count H of a cell (A, K), for both
  signs of 2^A - 3^K: every closing word is the word of an integer
  cycle whose least element is at most M = floor(1/|2^(A/K) - 3|);
  H <= A M; 3 D M <= K max(2^A, 3^K); and on cells with D >= 2^(A-1),
  other than (1, 1), H <= 2AK/3. With the bounds for 1 + R that
  follow. It excludes no closing word, and one sentence of clause (b)
  is conditional on a verified range.
tags: []
sources: []
id: L13573
statement: |
  T is the shortcut map on the positive integers, T(x) = x/2 for even
  x and (3x + 1)/2 for odd x, and T'(y) = y/2 for even y and
  (3y - 1)/2 for odd y. For integers 1 <= K <= A, W(A, K) is the set
  of the N = binom(A, K) binary words w = b_0 ... b_(A-1) of length A
  with K letters 1, words that are powers of shorter words included;
  S(w) is the sum, over the positions i with b_i = 1, of
  2^i 3^(number of letters 1 after position i); Delta = 2^A - 3^K and
  D = |Delta|; a word w of W(A, K) closes when D divides S(w), H is
  the number of closing words, and R is the sum over
  h = 1, ..., D - 1 of (1/N) sum over w in W(A, K) of
  exp(2 pi i h S(w)/D); h(p) = -p log2 p - (1 - p) log2(1 - p). Put
  M = floor(1/|2^(A/K) - 3|).
  (a) Each closing word w is the word of the parities (1 for odd) of
  the A successive values, starting from S(w)/D, of a cycle of
  positive integers, of T when Delta > 0 and of T' when Delta < 0,
  and the least element m of that cycle is odd with m <= M.
  (b) H <= A M. If Delta > 0, A != 2K, and every positive integer up
  to an integer X_0 >= 0 reaches 1 under T, then
  H <= A max(0, M - X_0); for a real cutoff, floor(X_0) takes the
  place of X_0. That every positive integer up to X_0 reaches 1 is a
  hypothesis of this sentence.
  (c) 3 D M <= K max(2^A, 3^K).
  (d) 1 + R = D H/N <= A K max(2^A, 3^K)/(3N), and H >= 1 implies
  1 + R >= D/N.
  (e) If Delta > 0 and 2K >= A, then
  1 + R <= (A + 1) A K 2^((1 - h(K/A)) A)/3 < (A + K)^3 2^(0.0501 A)/3.
  (f) If D >= 2^(A-1) and (A, K) != (1, 1), then 1 + R is 0 or lies
  in the interval from D/N to (2/3) A K D/N. At the cell (1, 1),
  1 + R = 1.
  [map: shortcut T and its twin with 3y - 1]
status: proved
tier: 0
depends_on: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-24T10:51:36Z
---

# theory/g0_cycles/L13573_closing_count_pinning_law

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13573_closing_count_pinning_law/_proof|_proof]]: The proof of L13573. The product of the ratios round the cycle of a
closing word bounds its least element by M, for both signs;
distinct cycles have distinct least elements, which bounds the
closing count; an elementary inequality bounds D M; the size of a
cell gives clause (e); and clause (f) has the first reader's
proof, which replaces a step of the closing text that fails. From
the foundations on the proof page of L13571.

[[theory/g0_cycles/L13573_closing_count_pinning_law/_refutation|_refutation]]: Refutation of clause (f) of the pinning law as the closing text of
the working notes printed it, without an exception: at the cell
(A, K) = (1, 1), 1 + R = 1 and the clause asks 1 <= 2/3. Its
one-line proof uses an inequality that is true and does not bound
the maximum it must bound; the cell (12, 8) shows it. The statement
of L13573, which sets (1, 1) aside and has a proof of its own, is
not what is refuted.

[[theory/g0_cycles/L13573_closing_count_pinning_law/evidence/_index|evidence/]]: Where the checks of L13573 are: the programs are filed with L13571
and run by its entry point. The parts that test the pinning law are
the first reader's function pins, the second reader's function
fence_pin, and the scripts pin_census.py, misc_exact.py and
certs.py of the working notes.

***

**The product of the ratios round a cycle pins its least element, and
with it the number of words of a cell that close, for the map with
$3x+1$ and for the map with $3y-1$ alike. No closing word is
excluded.**

## Statement

$T$ is the shortcut map on the positive integers, $T(x)=x/2$ for
even $x$ and $(3x+1)/2$ for odd $x$, and $T'(y)=y/2$ for even $y$
and $(3y-1)/2$ for odd $y$. For integers $1\le K\le A$, $W(A,K)$ is
the set of the $N=\binom AK$ binary words $w=b_0\cdots b_{A-1}$ of
length $A$ with $K$ letters 1; words that are powers of shorter
words are included. The carry of $w$ is

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}} .
$$

Put $\Delta=2^A-3^K$ and $D=|\Delta|$. A word **closes** when $D$
divides $S(w)$; $H$ is the number of closing words, and

$$
R=\sum_{h=1}^{D-1}\frac1N\sum_{w\in W(A,K)}
\exp\bigl(2\pi i\,h\,S(w)/D\bigr),\qquad\text{so that}\qquad
1+R=\frac{DH}N .
$$

$h(p)=-p\log_2p-(1-p)\log_2(1-p)$. A cycle is a periodic orbit in
the positive integers. Put

$$
M=\Bigl\lfloor\frac1{|2^{A/K}-3|}\Bigr\rfloor .
$$

**Claim.**

- **(a)** Each closing word $w$ is the word of the parities, 1 for
  odd, of the $A$ successive values, starting from $S(w)/D$, of a
  cycle of $T$ when $\Delta>0$ and of $T'$ when $\Delta<0$; and the
  least element $m$ of that cycle is odd with $m\le M$.
- **(b)** $H\le AM$. If $\Delta>0$, $A\ne2K$, and every positive
  integer up to an integer $X_0\ge0$ reaches 1 under $T$, then
  $H\le A\max(0,M-X_0)$; for a real cutoff, $\lfloor X_0\rfloor$
  takes the place of $X_0$. That every positive integer up to $X_0$
  reaches 1 is a hypothesis of this sentence.
- **(c)** $3DM\le K\max(2^A,3^K)$.
- **(d)** $1+R=DH/N\le AK\max(2^A,3^K)/(3N)$, and $H\ge1$ implies
  $1+R\ge D/N$.
- **(e)** If $\Delta>0$ and $2K\ge A$, then
  $1+R\le(A+1)\,AK\,2^{(1-h(K/A))A}/3<(A+K)^3\,2^{0.0501A}/3$.
- **(f)** If $D\ge2^{A-1}$ and $(A,K)\ne(1,1)$, then $1+R$ is 0 or
  lies in the interval from $D/N$ to $(2/3)\,AKD/N$. At the cell
  $(1,1)$, $1+R=1$.

## What it says

**(a) and (b): few cycles can be met.** A word of the cell closes
exactly when it is the word of an integer cycle, of $T$ on cells of
positive conductor and of $T'$ on cells of negative conductor. The
product of the ratios round the cycle equals $2^A/3^K$, which bounds
the least element by $M$, a number that depends on $A/K$ only and is
0 when $A>2K$. Each cycle gives at most $A$ words, so $H\le AM$.
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011 (tier 0, unreviewed) sharpens both clauses, for both signs]]:
the least element is an odd integer at most
$Q=\lfloor\rho_-/D\rfloor\le M$, where $\rho_-$ is the carry of the
word with letters 1 at the positions $\lfloor jA/K\rfloor$,
$0\le j<K$. So $H\le A\lceil Q/2\rceil$, and under the hypotheses of
the second sentence of (b)
$H\le A\max(0,\lceil Q/2\rceil-\lceil X_0/2\rceil)$.

**(c) and (d): the size of $1+R$.** $M$ is large only when $2^A$
and $3^K$ are close, and then $D$ is small: the product $DM$ is at
most $K\max(2^A,3^K)/3$. So $1+R=DH/N$ is at most
$AK\max(2^A,3^K)/(3N)$ on every cell.

**(e): an exponent on cells of positive conductor.** For
$2K\ge A$ this is at most a cubic polynomial times $2^{0.0501A}$.

**(f): deep cells.** When $D$ is at least half of $2^A$, at most
$2AK/3$ words close, so $1+R$ is 0 or lies within the factor
$2AK/3$ of the size $D/N$ of one closing word. The cell $(1,1)$ is
the one exception: its only word closes, and $1+R=1$.

## What it does not give

- **No closing word is excluded.** On the strip cells, where L526
  asks for $H=0$, the claim allows $H$ up to $2AK/3$.
- **No bound of the kind that gives L526.** The exponent $0.0501$ of
  clause (e) is above the range $\eta\le1-h(4/7)=0.0147\ldots$ in
  which
  [[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 (tier 0) shows a bound of that form to be equivalent to L526]].
- **Nothing unconditional from the second sentence of (b).** It
  holds for a cutoff $X_0$ up to which every positive integer is
  known to reach 1, and the claim does not supply such a cutoff.
- **No use of the sign.** Clauses (a) to (d) and (f) hold on cells
  of negative conductor, where words do close: $H=3$ on the cells
  $(3r,2r)$ and $H=11$ on the cells $(11r,7r)$.

## What was on file and what is new

- **On file.**
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0) has the product identity for a cycle of the nonzero integers and, for positive cycles, the bound of its excess by $K/(3x_{\min})$]];
  [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6 (tier 0), item (v), has $3^K<2^A\le(3+1/x_{\min})^K$ for a positive integer cycle, and item (vi) the exclusion under a verified floor]];
  [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 (tier 1) has the cycle equation and that the least element is odd]].
  [[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895 (tier 0) uses $M=\lfloor1/(2^{A/K}-3)\rfloor$ on cells of positive conductor as the bound for an integer least element]];
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|the route's page on minimum pinning derives it]];
  and
  [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/_index|a page on pinned comparisons uses the inequality $(3m+1)^K\ge2^Am^K$ at the least element]].
  The first reader compared clause (a) with L3, L6 and L2 and found
  that they agree.
- **New here.** The bound for the least element on cells of negative
  conductor, and the counting clauses (b) to (f).

**The search behind "new".** Run on 2026-12-05 over the ledger
`wiki/lemmas.md`, the pages under `wiki/research/` and `wiki/theory/`
and the library's cards, by the fixed strings `minimum pinning`,
`pinning law`, `M(A,K)`, `2^{A/K}`, `2^(A/K)`, `(3m+1)^K`,
`(3m-1)^K`, `H <= A M` and `H<=AM`. `M(A,K)` is on the route's page
only; `(3m+1)^K` on the two pages of the second research folder
named above; `(3m-1)^K` and the two forms of $H\le AM$ nowhere. Of
the five ledger rows with `2^(A/K)`, L895 is the one named above,
and L2648, L9669, L12281 and L12282 are on other objects. No search
of the literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No Lean declaration covers the
claim. Two focused reports are filed beside L13571, as the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]]
(first report, finding 4, lines 82 to 101; second report, section
3); both are focused reports under the verification rules of
`docs/verification.md`, and neither carries a tier.

- **The closing text's part.** The pinning law is item J8 of the
  closing text of working notes of October 2026 on L526, with six
  clauses and their proofs. No reader of those notes read the
  closing text's own proofs.
- **The first reader's part.** On 2026-12-05 a first reader, which
  its report names as an independent reader of the model GPT-6,
  found clauses (a) to (e) and their proofs correct and clause (f)
  false as printed. Its part is exactly this: the corrected clause
  (f), with the exception of the cell $(1,1)$, **and its proof,
  which is the first reader's own** (first report, line 99); and the
  closed form of $M$.
- **The failure of the printed clause (f).** As the closing text
  printed it, without an exception, clause (f) is false at the cell
  $(A,K)=(1,1)$, where $1+R=1$ and the clause asks $1\le2/3$. Its
  proof step uses the inequality $2^A\le2D$, which is true and does
  not bound $\max(2^A,3^K)$, as the cell $(12,8)$ shows. This is
  recorded as failed, with both readers' reasons, on the
  [refutation page](_refutation.md).
- **The second reading.** The same day a second reader, of the model
  GPT-6, read the first reader's statement, its counterexample and
  its proof, with a program of its own. To the question whether the
  repaired statement stands it answered that it stands. To the
  question whether the first reader's reason is right it answered
  yes: the printed clause fails at $(1,1)$, and the inequality of
  the printed proof is true at the depth asked while its use as a
  bound on the maximum in clause (d) is wrong. It checked that the
  new proof uses nothing of clauses (a) to (e) beyond what the first
  reader had read, and that $(1,1)$ is the only exception on both
  signs.
- **How both tested.** The first reader's program lists every cycle
  of $T$ and of $T'$ whose least element is below the largest $M$
  of its cells, which are all cells with $1\le K\le A\le512$ and
  thirteen larger ones, and tests every clause on each cell, the
  second sentence of (b) with the cutoff 10000001, below which the
  same program checks that every odd start descends. The printed
  clause (f) fails at $(1,1)$ and nowhere else. It also computes $M$
  and tests clause (c) at the cells $(24727,15601)$ and
  $(50508,31867)$. The second reader's program tests the definition
  of $M$, clause (c) with its case of equality and the bounds behind
  clause (f) on every cell with $1\le K\le A\le600$, and counts $H$
  at five cells.
- **Derived here.** The author of this page, Claude Fable 5.2, wrote
  the [proof page](_proof.md) from the three texts and checked that
  each step follows as written. It added no mathematics. The readers
  are of another model family than this page's author.
- **Where the statement differs from the readers'.** In nothing of
  substance. The two readers' statements for filing agree clause by
  clause; the second reader's wording is filed. The statement field
  writes out what a closing word and a cycle are, and says that the
  cutoff of clause (b) is a hypothesis.

**Dependency roles.** No claim of the corpus is used. The proof
cites the foundations F4, F7, F8 and F9 and one remark on the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]];
it does not use the statement of L13571.

## How to verify

Read the [proof page](_proof.md), with the items it cites on the
proof page of L13571, and the [refutation page](_refutation.md) for
the printed clause (f). Then run the evidence of L13571 from the
repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The [evidence page](evidence/_index.md) names the parts that test
this claim.

## Roadmap

No gap is known in the proof as written. These stay on record.

- [ ] The claim stands at tier 0 until a whole-statement review under
  the verification rules is filed; the two readings are focused
  reports.
- [ ] The second sentence of clause (b) is conditional on its
  cutoff.
