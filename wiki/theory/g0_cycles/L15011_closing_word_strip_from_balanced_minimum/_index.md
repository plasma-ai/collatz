---
name: theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum
desc: |
  For either sign of Delta = 2^A - 3^K, the least element of
  a cycle from a closing word is odd and at most the integer
  Q = floor(rho_minus/D) <= M. Thus H <= A ceil(Q/2). For
  Delta > 0 and A != 2K, if every start through X_0 reaches 1,
  H is at most A times the number of odd integers in (X_0, Q].
  Without a cutoff Q >= 2 on the strip cells through A = 300.
tags: []
sources: []
id: L15011
statement: |
  T is the shortcut map on the positive integers, T(x) = x/2 for even
  x and (3x + 1)/2 for odd x, and T'(y) = y/2 for even y and
  (3y - 1)/2 for odd y. For integers 1 <= K <= A, W(A, K) is the set
  of the binom(A, K) binary words w = b_0 ... b_(A-1) of length A with
  K letters 1, words that are powers of shorter words included; S(w)
  is the sum, over the positions i with b_i = 1, of
  2^i 3^(number of letters 1 after position i); Delta = 2^A - 3^K and
  D = |Delta|; a word w closes when D divides S(w), H is the number of
  closing words, and M = floor(1/|2^(A/K) - 3|). Put
  rho_minus = sum_(j=0..K-1) 3^(K-1-j) 2^floor(jA/K), the carry of
  the word whose letters 1 stand at the positions floor(jA/K), and
  Q = floor(rho_minus/D).
  (a) Every word of W(A, K) has a rotation v with S(v) <= rho_minus.
  Hence, for each closing word w, the cycle through S(w)/D that
  L13573(a) gives, of T when Delta > 0 and of T' when Delta < 0, has
  an odd least element m with m <= Q.
  (b) Q <= M.
  (c) H <= A ceil(Q/2). If Delta > 0, A != 2K, and every positive
  integer up to an integer X_0 >= 0 reaches 1 under T, then
  H <= A max(0, ceil(Q/2) - ceil(X_0/2)). That every positive integer
  up to X_0 reaches 1 is a hypothesis of this sentence. By (b), the
  two bounds are never weaker than the bounds H <= A M and
  H <= A max(0, M - X_0) of L13573(b).
  [map: shortcut T and its twin with 3y - 1]
status: proved
tier: 0
depends_on:
  - L13573
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_proof|_proof]]: Rotate at a maximum of the discrepancy to bound the resulting
carry by the carry of the balanced word. The product around
the balanced cycle gives floor(rho_minus/D) <= M. Distinct
cycles have distinct odd least elements.

[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence/_index|evidence/]]: Exhaustive exact checks of the rotation bound, the least elements
and the closing count on every cell with A <= 16, and of Q <= M
and the comparison with L13573(b) on every cell with A <= 300, with
pinned values of Q and M.

***

**The integer part of the balanced carry divided by the
conductor bounds the minimum of each cycle of the cell for
both signs. This integer is at most $M$. Counting odd minima
gives the bound on the number of closing words.**

## Statement

$T$ is the shortcut map on the positive integers, $T(x)=x/2$ for
even $x$ and $(3x+1)/2$ for odd $x$, and $T'(y)=y/2$ for even $y$
and $(3y-1)/2$ for odd $y$. For integers $1\le K\le A$, $W(A,K)$ is
the set of the $\binom AK$ binary words $w=b_0\cdots b_{A-1}$ of
length $A$ with $K$ letters 1; words that are powers of shorter
words are included. The carry of $w$ is

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}} .
$$

Put $\Delta=2^A-3^K$ and $D=|\Delta|$. A word **closes** when $D$
divides $S(w)$, and $H$ is the number of closing words. Put

$$
M=\Bigl\lfloor\frac1{|2^{A/K}-3|}\Bigr\rfloor,\qquad
\rho_-=\sum_{j=0}^{K-1}3^{\,K-1-j}\,2^{\lfloor jA/K\rfloor},\qquad
Q=\Bigl\lfloor\frac{\rho_-}D\Bigr\rfloor .
$$

$\rho_-$ is the carry of the word whose letters 1 stand at the
positions $\lfloor jA/K\rfloor$, $0\le j<K$.

**Claim.**

- **(a)** Every word of $W(A,K)$ has a rotation $v$ with
  $S(v)\le\rho_-$. Hence, for each closing word $w$, the cycle
  through $S(w)/D$ that L13573(a) gives, of $T$ when $\Delta>0$ and
  of $T'$ when $\Delta<0$, has an odd least element $m$ with
  $m\le Q$.
- **(b)** $Q\le M$.
- **(c)** $H\le A\lceil Q/2\rceil$. If $\Delta>0$, $A\ne2K$, and
  every positive integer up to an integer $X_0\ge0$ reaches 1 under
  $T$, then $H\le A\max\bigl(0,\lceil Q/2\rceil-\lceil X_0/2\rceil\bigr)$.
  That every positive integer up to $X_0$ reaches 1 is a hypothesis
  of this sentence. By (b), the two bounds are never weaker than the
  bounds $H\le AM$ and $H\le A\max(0,M-X_0)$ of L13573(b).

## What it says

**The least element of a cycle that is met.** A closing word is the
word of a cycle of $T$ or of $T'$, and its least element is the
least of the numbers $S(\operatorname{rot}^tw)/D$. Some rotation has
each of its letters 1, counted in order, no later than the balanced
word's, and its carry is at most $\rho_-$. So the least element is
at most $\rho_-/D$, whatever the word.

**Never weaker than the pinning law.** The rational cycle of the
balanced word has its least one-phase equal to $\rho_-/D$, and the
product of the ratios round that cycle gives
$\rho_-/D\le1/|2^{A/K}-3|$ when $\rho_-\ge D$. At the cells
$(8,5)$, $(65,41)$, $(485,306)$ and $(24727,15601)$, which are best
upper approximations of $\log_23$, the pair $(Q,M)$ is $(24,31)$,
$(867,1192)$, $(72058,99780)$ and $(206178386,285817586)$; the last
ratio $Q/M$ is $0.7213...$. On those four cells the count
$\lceil Q/2\rceil$ of possible least elements lies between $0.36\,M$
and $0.39\,M$.

**Both signs.** On cells of negative conductor the bound can be
met: at the cell $(3,2)$ the cycle met is $\{5,7,10\}$ of $T'$, and
$Q=5$. At the cell $(11,7)$ the cycle met has least element 17,
while $Q=27$ and $M=35$.

## What it does not give

- **The bound without a cutoff excludes no closing word on the strip
  cells with $A\le300$.** On every strip cell ($4/7<K/A<\log_32$)
  with $A\le300$, $Q\ge2$, so $H\le A\lceil Q/2\rceil$ allows
  $H\ge A$ there; L526 asks for $H=0$. On cells with $A>2K$,
  $Q=M=0$, and this bound and that of L13573(b) both give $H=0$.
- **No cutoff beyond the trivial one.** The second sentence of (c)
  is conditional on a cutoff $X_0$. Its bound is 0 exactly when
  $\lceil Q/2\rceil\le\lceil X_0/2\rceil$, that is, when no odd
  integer lies in $(X_0,Q]$. The cutoff $X_0=1$ needs no computation
  and gives $H=0$ on the cells with $\Delta>0$, $A\ne2K$ and
  $Q\le2$. Among the strip cells with $A\le300$ these are 802 cells
  with $Q=2$, the first being $(12,7)$. All of them have $M\le4$, so
  L13573(b) gives $H=0$ there with $X_0=4$. For larger $Q$ the claim
  supplies no cutoff.
- **Implications for L526.** When $M>0$, the new bound is
  $\lceil Q/2\rceil/M$ times the bound $AM$. This ratio lies
  between $0.36$ and $0.39$ at the four cells above.
  Put $N=\binom AK$ and $1+R=DH/N$, as on the card
  of L13573, and let $h$ be the binary entropy function. The bound
  $1+R\le A\,D\lceil Q/2\rceil/N$ that follows is at most the
  quantity $A\,DM/N$ that L13573 bounds in its clauses (d) and (e),
  and the claim derives no exponent below the $0.0501$ of
  L13573(e). A bound by a polynomial times $2^{\eta A}$ with
  $\eta\le1-h(4/7)=0.0147...$ is what
  [[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571 shows to be equivalent to L526]].
- **No limit of $Q/M$ over all cells.** The claim proves none. On
  the best approximations of $\log_23$ from either side, two filed
  claims give one. L86 (tier 0), clause (v), concerns the rungs with
  $K\ge2$ of the ladder of best upper approximations, among them the
  four cells above. There the least odd element of the balanced
  word's cycle, which is $\rho_-/D$ by (3.2) of the proof page,
  divided by $x^*=K/(3\delta\ln2)$ with $\delta=A-K\log_23$, tends
  to $1/(2\ln2)$. Since $1/(2^{A/K}-3)$ is asymptotic to $x^*$ and
  tends to infinity on these rungs, $Q/M\to1/(2\ln2)=0.7213...$
  along them. L363 (tier 0), Prop L, gives
  $\rho_-/(K3^{K-1})\to1/(2\ln2)$ along the convergents with
  $\Delta<0$; since $D/(3-2^{A/K})$ is asymptotic to $K3^{K-1}$
  there, $Q/M$ has the same limit along them. No limit along other
  cells is proved here, and elsewhere $Q/M$ takes other values:
  $(Q,M)$ is $(2,3)$ at $(12,7)$ and $(1,1)$ at every cell $A=K$.

## What was on file and what is new

- **On file, the rotation bound.** Halbeisen and Hungerbühler (1997)
  define $M_{l,n}$, on printed page 3, as the largest, over the
  words of length $l$ with $n$ letters 1, of the least carry of a
  rotation.
  [[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Their Lemma 5 says that this maximum is the carry of the balanced word, for every $n\le l$]]:
  it is the first sentence of (a), with its sharpness, and has no
  condition on the sign of $2^l-3^n$. Display (11), in the proof of
  their Theorem 3, has $\min C\le M_{l,n}/(2^l-3^n)$ for a positive
  rational cycle $C$ of length $l>160$. This inequality follows from
  the definition of $M_{l,n}$ and holds for every $l$; it gives
  $m\le Q$ when $\Delta>0$. The same proof bounds $\rho_-/D$ by
  $0.9/(2^{A/K}-3)$ when $A>160$ and $K=\lfloor A\log_32\rfloor$,
  which at those cells is stronger than (b). These statements stand on
  printed pages 3, 5, 8 and 10 of the author copy that the library's
  card describes. They serve here for attribution. The proof
  below is independent. In display (5) on page 3 and its
  consequence on page 4 the authors also use a verified cutoff
  with the extremal carry to exclude short nontrivial positive
  cycles.
  [[../library/merle_2026_errata_halbeisen_hungerbuhler_lagarias/_index|Merle's note]]
  points out that a strict inequality in the proof of Lemma 5
  should be weak. The lemma stands. Knight (2026) credits the
  lemma in Theorems 4.4 and 4.7. López and Stoll (2021) cite it
  in their proof sketch of Lemma 40.
  [[theory/models_computation/L12780_balanced_word_height_stability/_index|L12780 (tier 0) bounds the minimum of every positive rational cycle of a word by $\rho_-/D$ when $\Delta>0$]],
  with equality exactly for the balanced necklace; its proof
  rotates at a maximum of the discrepancy, as Lemma 1 of the proof
  page does.
  [[theory/g0_cycles/L2436_top_clock_forcing_tail/_index|L2436 roots a positive rational cycle at a maximum of $A_j-\lfloor jA/K\rfloor$, nearly the same rotation]],
  and bounds a tail of the carry there. L9596, L9691, L11663 and
  L13130 are the companion statements for the maximum of the cycle,
  which the balanced necklace minimizes.
- **On file, the comparison and the count.**
  [[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573 (tier 0) bounds the least element of each cycle that is met by $M$, for both signs, and has $H\le AM$ and the bound with a cutoff]];
  its proof of clause (f) counts odd least elements up to $M$ on
  cells of negative conductor. For $\Delta>0$ and $A\ne2K$, item J10
  of the working notes kept in the folder of L13571, as
  `evidence/assets/focused_readings/judge_proofs.txt`, has
  $H\le A\,\#\{m\text{ odd}:3\le m<K/(3\lambda)\}$ with
  $\lambda=\ln(2^A/3^K)$. The second sentence of (c) with $X_0=1$ is
  never weaker, since $Q\le1/(2^{A/K}-3)<K/(3\lambda)$ when
  $Q\ge1$. The
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|route's page on minimum pinning]]
  bounds the minimum of every rational cycle by $1/(2^{A/K}-3)$ when
  $\Delta>0$. With the equality case of L12780 this gives (b) for
  $\Delta>0$.
- **On file, the size of $\rho_-/D$ on best approximations.**
  [[theory/g0_cycles/L86_rung_word_octave_law/_index|L86 (tier 0) bounds the least odd element of the balanced word's rational cycle from both sides on the rungs with $K\ge2$ of the ladder of best upper approximations]],
  with $x_{\min}/x^*\to1/(2\ln2)$.
  [[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363 (tier 0), Prop L, has the limit of the least carry of a rotation of the balanced word along the convergents with $\Delta<0$]].
  Neither bounds the carries of other words or counts closing words.
- **On file, closing of the balanced word.** L2971 shows that the
  balanced word does not close at coprime cells of positive
  conductor other than $(2,1)$.
- **New here.** For $\Delta>0$ clauses (a) and (b) follow from the
  statements just named. New are the use of the rotation bound for
  the integer cycles of $T'$, that is $m\le Q$ when $\Delta<0$; the
  comparison $Q\le M$ on every cell with $\Delta<0$ (the limit of
  L363 gives it at all large convergents with $\Delta<0$); and the
  counts of clause (c), in which $Q$ replaces $M$. Counting only odd
  least elements is on file, as named above; new is its use with $Q$
  and with a general cutoff. L13573 cites none of L12780, L9596,
  L9691, L11663 and the paper.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, the pages under `wiki/research/` and
`wiki/theory/`, and the library's cards and transcriptions. The fixed
strings were `rho_minus/D`, `rho_-/D`, `rho_minus/Delta`, `H <= A`,
`H<=A`, `H\le A`, `M - X_0`, `M-X_0`, `max(0, M - X_0)`,
`closing count`, `M_{l,n}`, `M_{\ell,n}`, `Halbeisen`, and, for the
positions of the balanced word, `floor(jA/K)`, `floor(jp/k)`,
`floor(At/K)`, `floor(tA/K)`, `floor(iA/K)` and the LaTeX forms
`\lfloor jA/K`, `\lfloor At/K`, `\lfloor tA/K` and `\lfloor iA/K`.
Two claims write these positions in other letters; for them the
strings were `floor(i n / k)` and `floor(ih/q)`, and, for the size of
$\rho_-/D$, `x_min` and `2 ln 2` with the LaTeX forms `2\ln2`,
`2\ln 2` and `2 \ln 2`. The regular expressions joined
"least element" or "minimum" to "balanced" or "lower mechanical".
Passages that cite this claim are left out of the findings below.

- `rho_minus/D` is on the pages of L12780 only. `M_{l,n}` is in the
  transcription of the 1997 paper only, and `M_{\ell,n}` in those of
  two papers of López and Stoll, which cite it. The pages under
  `wiki/` that name Halbeisen do not state Lemma 5 or display (11).
- The forms of $H\le A\cdot$ and $M-X_0$ occur for this $H$ in the
  folders of L13571 and L13573, on the route's page on minimum
  pinning, which quotes L13573, and in a focused report filed with
  L13570. The forms of $H\le A\cdot$ also occur elsewhere for other
  objects, such as heights of profiles and a slice count. None of
  these places has a bound with $Q$.
- `floor(jA/K)`, in either form, is on the cards of L1065, L2436,
  L10595, L10599 and L11663, on proof pages of L883, L1065, L11666
  and L15012, on a page of L2435, and on research pages about heights,
  carries and the jump filtration. `floor(At/K)` is on the pages of
  L2971, L2972, L2974, L2976, L2979, L2980, L2981, L2983, L13130 and
  L15012 and on research pages about cyclic lag minors. The other
  forms are on pages about mechanical words.
- `floor(i n / k)` is on the proof page of L86 only. `floor(ih/q)` is
  on the proof page of L363 and on a research page about corner words
  that quotes it. `x_min` is on many pages, mostly as the least
  element of a cycle. Its lines that also have one of the words
  "balanced", "rung", "mechanical", "Sturmian" and "Christoffel", or
  `x_0`, were read. Among them only those of L86, and pages that quote
  it, single out the least element of the balanced word's cycle. Of
  the pages with a form of `2 ln 2`, only those of L86 and L363, and
  pages that quote them, have the limit $1/(2\ln2)$ for the balanced
  word. L13714 and L13745 use that constant in averages over the odd
  elements of an integer cycle of $T$, whose word is not fixed.
- L2976 and L2983 bound the minimum of a positive rational cycle,
  for $\Delta>0$, by sums over the depths of the cycle's own word
  below $\lfloor At/K\rfloor$. None of the pages found bounds the
  least element of a cycle of $T'$ by $Q$, and none counts closing
  words by $Q$.

No search of the literature outside the library was run for this
claim.

## Standing

Proved, tier 0. The card's author derived the argument from the
cited claim and the foundations on the proof page of L13571. An
exact program checks the inequalities and the counts at the
parameters named on the evidence page. No review under the
verification rules of `docs/verification.md` is filed. The whole
result rests on L13573, an unreviewed tier-0 claim with two focused
readings, and on the items F3 and F4 and the remark of section 2 of
the proof page of L13571, also an unreviewed tier-0 claim with two
focused readings.

**Dependency roles.**
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573 (tier 0), clause (a), supplies the cycle of $T$ or $T'$ through $S(w)/D$ of each closing word and the oddness of its least element]];
the argument of its section 3 supplies the step from a cutoff to the
exclusion of the trivial cycle, and its conventions are those of
this statement. The foundations F3 (the rotation identity) and F4
(closing words are the traversals of integer cycles, and $H$ is the
sum of the least periods of the cycles met), and the remark of
section 2 (the trivial cycle has $K/A=1/2$), are cited from the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571 (tier 0, with no review under the verification rules filed)]];
as on the card of L13573, the statement of L13571 is not used, and
no edge to it is declared. L12780 and Lemma 5 of Halbeisen and
Hungerbühler are not used: Lemma 1 of the proof page proves the
rotation bound in full, for both signs. The claim rests on no
published theorem.

## How to verify

Read the [proof page](_proof.md), with clause (a) and section 3 of
the proof of L13573 and the items F3 and F4 and the remark of
section 2 on the proof page of L13571. Then run the
[evidence](evidence/_index.md) from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/evidence/main.py

## Roadmap

No gap is known in the proof as written.

- [ ] The claim stands at tier 0 until a review under the
  verification rules is filed; it rests on L13573, which stands at
  tier 0.
- [ ] The second sentence of clause (c) is conditional on its
  cutoff.
