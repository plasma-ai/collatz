---
name: theory/g1_tower/L13560_word_follower_elementary_floors
desc: |
  Elementary floors on the rationals that follow a word of parities.
  For each letter 0 of the word, one negative rational that ends at -1
  forces every positive follower to be large; together they give
  log2 max(p, s) >= delta_N L - N - 1 for a word of length L with N
  letters 0, with delta_N = (log2 3 - 1)/((log2 3)^(N+1) - 1). Two
  rationals of heights H, H' share at most log2(2 H H') first letters.
  If the least positive pair of a word is not its least integer
  follower, the product of the two exceeds 2^L. And one letter 0
  changes the least positive height of 1^(2m) from 2^(2m-1) to below
  2^m, and the least negative height from 2 to above 2^m. Complete on
  the page; a floor of logarithmic order on the even steps, no more.
tags: []
sources: []
id: L13560
statement: |
  T is the shortcut map on the rationals with odd denominator, with
  the parity of the numerator; alpha = log2 3. A word w has L >= 1
  letters, 1 for odd and 0 for even, at the positions 0, ..., L - 1;
  its N >= 0 letters 0 are at z_1 < ... < z_N, o_j = z_j - (j - 1) is
  the number of letters 1 before z_j, o_0 = 0 and z_(N+1) = L. A
  rational x with odd denominator follows w when T^t(x) has the parity
  of the letter at t for 0 <= t < L; the followers are one class r_w
  modulo 2^L. A pair of w is (p, s) in Z^2 with p = r_w s modulo 2^L,
  so that for odd s the rational p/s follows w exactly when (p, s) is
  a pair. h_+(w) is the least max(p, s) over the pairs with p, s >= 1;
  h_-(w) is the least a + b over a, b >= 1 with (-b, a) a pair; n_w is
  the least positive integer that follows w. (a) For 0 <= j <= N, the
  negative rational -1 - sum over i <= j of 2^(z_i) 3^(-o_i) follows
  the first z_(j+1) letters of w, and every pair with p, s >= 1 has
  max(p, s) >= 2^(z_(j+1)) / (3^(o_j) (2^j + 1)). (b) log2 h_+(w) >=
  delta_N L - N - 1 with delta_N = (alpha - 1)/(alpha^(N+1) - 1). So
  if a positive rational p/s with odd s has N even terms among its
  first L terms, then L <= (log2 max(p, s) + N + 1)
  (alpha^(N+1) - 1)/(alpha - 1). (c) Two distinct rationals P/S and
  P'/S' with odd denominators have exactly v_2(P S' - P' S) common
  first letters. With H = max(|P|, |S|) and H' = max(|P'|, |S'|) that
  is at most log2(2 H H'), and less than log2(H H') when both
  rationals are positive. (d) If an integer n follows w and (p, s) is
  a pair with p != n s, then (|n| + 1) max(|p|, |s|) >= 2^L. If
  h_+(w) < n_w, then n_w h_+(w) > 2^L. (e) For every word w and letter
  l: h_-(w l) <= 2 h_-(w), h_-(0 w) <= 2 h_-(w) and h_-(1 w) <=
  4 h_-(w). For L >= 1: h_+(1^L) = 2^(L-1) and h_-(1^L) = 2. For
  m >= 1 and 0 <= q < m: 2^(m-1) <= h_+(1^m 0 1^q) < 2^m and
  h_-(1^m 0 1^q) > 2^(q+1). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T09:43:54Z
updated: 2026-12-04T03:27:45Z
---

# theory/g1_tower/L13560_word_follower_elementary_floors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13560_word_follower_elementary_floors/_proof|_proof]]: The proof of L13560. The followers of a word are one class, given
by a sum over its letters 0. A positive pair of the class and the
negative rational that ends a prefix at -1 give a positive integer
divisible by a power of 2, which is the floor; a recursion on the
positions of the letters 0 turns it into a floor in their number
alone. Two followers differ by a multiple of the power of 2, which
gives the statements on two followers and on the integer follower.
The word with one letter 0 is worked out by hand. Complete on the
page.

[[theory/g1_tower/L13560_word_follower_elementary_floors/evidence/_index|evidence/]]: Exact checks of the floors on the followers of a word: the class of
every short word from its sum over the letters 0; the least positive
and least negative heights found by trying every denominator, held
against clauses (a), (b), (d) and the three inequalities of (e); the
common letters of random rationals against clause (c); and the words
with one letter 0.

***

**Short facts on the rationals that follow a word. The floor is of
logarithmic order; it bounds no orbit.**

## Statement

$T$ is the shortcut map on the rationals with odd denominator, with
the parity of the numerator, and $\alpha=\log_23$. A **word** $w$ has
$L\ge1$ letters, 1 for odd and 0 for even, at the positions
$0,\dots,L-1$. Its $N\ge0$ letters 0 are at $z_1<\dots<z_N$;
$o_j=z_j-(j-1)$ is the number of letters 1 before $z_j$; and
$o_0=0$, $z_{N+1}=L$.

A rational $x$ with odd denominator **follows** $w$ when $T^t(x)$ has
the parity of the letter at $t$ for $0\le t<L$. The followers are one
class $r_w$ modulo $2^L$. A **pair** of $w$ is $(p,s)\in\mathbb Z^2$
with $p\equiv r_ws\pmod{2^L}$; for odd $s$, the rational $p/s$ follows
$w$ exactly when $(p,s)$ is a pair.

- $h_+(w)$ is the least $\max(p,s)$ over the pairs with $p,s\ge1$.
- $h_-(w)$ is the least $a+b$ over $a,b\ge1$ with $(-b,a)$ a pair.
- $n_w$ is the least positive integer that follows $w$.

**Claim.**

- **(a) One negative rational for each letter 0.** For $0\le j\le N$
  the negative rational $-1-\sum_{i\le j}2^{z_i}3^{-o_i}$ follows the
  first $z_{j+1}$ letters of $w$, and every pair with $p,s\ge1$ has

  $$
  \max(p,s)\ \ge\ \frac{2^{z_{j+1}}}{3^{o_j}\,(2^j+1)} .
  $$

- **(b) A floor in the number of letters 0.** With
  $\delta_N=(\alpha-1)/(\alpha^{N+1}-1)$,

  $$
  \log_2h_+(w)\ \ge\ \delta_NL-N-1 .
  $$

  So if a positive rational $p/s$ with odd $s$ has $N$ even terms
  among its first $L$ terms, then
  $L\le(\log_2\max(p,s)+N+1)\,(\alpha^{N+1}-1)/(\alpha-1)$.

- **(c) Two followers.** Two distinct rationals $P/S$ and $P'/S'$ with
  odd denominators have exactly $v_2(PS'-P'S)$ common first letters.
  With $H=\max(|P|,|S|)$ and $H'=\max(|P'|,|S'|)$ that is at most
  $\log_2(2HH')$, and less than $\log_2(HH')$ when both rationals are
  positive.
- **(d) An integer follower and a second pair.** If an integer $n$
  follows $w$ and $(p,s)$ is a pair with $p\ne ns$, then
  $(|n|+1)\max(|p|,|s|)\ge2^L$. If $h_+(w)<n_w$, then
  $n_w\,h_+(w)>2^L$.
- **(e) One letter 0.** For every word $w$ and letter $l$:
  $h_-(wl)\le2h_-(w)$, $h_-(0w)\le2h_-(w)$ and $h_-(1w)\le4h_-(w)$.
  For $L\ge1$: $h_+(1^L)=2^{L-1}$ and $h_-(1^L)=2$. For $m\ge1$ and
  $0\le q<m$:

  $$
  2^{m-1}\le h_+(1^m0\,1^q)<2^m,\qquad h_-(1^m0\,1^q)>2^{q+1}.
  $$

## What it says

**(a) and (b): the floor that costs nothing.** After its $j$-th
letter 0 a word goes on with letters 1 up to the next letter 0. The
rational that is at $-1$ after that letter 0 follows all of them,
since $-1$ is fixed by the odd step, and it has height at most
$3^{o_j}(2^j+1)$. A positive follower differs from it by a multiple
of $2^{z_{j+1}}$, and that is (a).
[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (a) (tier 0) has the same floor for a word that goes on with any period of more odd weight than length]];
(a) is its case of the period 1, with a constant better by the
factor 3, and for the pairs with $s$ even as well.

(b) is what the $N+1$ floors give together when only the number of
letters 0 is known. The first values are $\delta_0=1$,
$\delta_1=0.3869\ldots$, $\delta_2=0.1962\ldots$ and
$\delta_4=0.0650\ldots$; $\delta_N$ falls like $\alpha^{-N}$. Read as
a floor on the even steps: a positive rational of height $H$ has
about $\log_\alpha(L/\log_2H)$ even terms or more among its first
$L$, which is about $1.5\log_2L$ for a fixed start and large $L$. For
example, a positive rational of height at most $2^{100}$ has at least
48 even terms among its first $2^{40}$.
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (b), (c) (tier 0)]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (d) (tier 0)]]
have floors of the order $(\log_2L)^2/400$, for integers and for
rationals; they say nothing for $L<2^{1000}$, where (b) does.

**(c): two followers of one word cannot both be small.** A follower
of height $H$ of a word of length $L$, of either sign, forces every
other follower to have height at least $2^{L-1}/H$.
[[theory/g1_tower/L12411_positive_affine_irrationality_criterion/_index|L12411 (tier 0) has this for a rational and a form $ax+b$ with $a,b\ge0$]].

**(d): the integer and the rational floor on one word.** The least
positive pair of a word is its least integer follower, or else the
product of the two exceeds $2^L$. So a word with a positive rational
follower of small height that is not an integer has no small integer
follower: on one word, a small rational follower is a certificate for
the integers, not a model of them. The first statement of (d) is the
same for any pair, of any sign;
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0) has it for the pairs $(-b,a)$, with $2^L\le h_+h_-<2^{L+1}$ for an odd class]].

**(e): what one letter does.** The least negative height at most
doubles when a letter is added at the end or a letter 0 at the
front, and at most quadruples with a letter 1 at the front. Nothing
of the kind holds for a letter put in the middle. At length $2m$,

| word | $h_+$ | $h_-$ |
|---|---|---|
| $1^{2m}$ | $2^{2m-1}$ | 2 |
| $1^m0\,1^{m-1}$ | below $2^m$ | above $2^m$, at most $2^{m+1}$ |

So there is no bound for $h_-(u\,0\,v)$ in terms of $h_-(u)$ and
$h_-(v)$ alone, and no recursion over the letters 0 with a bounded
loss at each. At $m=20$ the evidence finds
$\log_2h_-(1^{20}0\,1^{19})=20.6\ldots$

## What it does not give

- **Nothing beyond a logarithm.** $\delta_N$ falls like
  $\alpha^{-N}$, so (b) is empty when the letters 0 are a fixed share
  of the word. It is not the linear floor for even steps, for
  integers or for rationals.
- **No sharpness.** Whether (a) or (b) is attained is not examined.
- **Nothing special to integers** except (d).
- **No upper bound for $h_+$** beyond the two words of (e).

## What was on file and what is new

- **On file:** L13558 (a), of which (a) is a case with a better
  constant; L12411 and L12070, which have (c) and the first statement
  of (d) for a negative pair;
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (A) (tier 0)]],
  that the first $L$ parities of an integer are its class modulo
  $2^L$; L13534 and L13555, for the floors of the order of a squared
  logarithm.
- **New here:** (b); the second statement of (d); (e).

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings and patterns: `pullback of -1`, `pullback floor`,
`second vector`, `positive pair`, `negative pair`,
`rational follower`, `least positive integer follower`,
`common letters`, `common parities`, `one even letter`, `h_+`, `h_-`,
`two rationals` and `transference`. `pullback floor` is on two
research pages, in another sense. `second vector` is on nine theory
pages; of those L12411 and L3379 were read as ledger rows.
`rational follower` is on three theory pages, of L13507 and L13540,
both read on their cards: the first has a floor for one family of
plateaus, the second is about the neighbouring rows of one word.
`one even letter` is on three ledger rows, L3610, L10444 and L12060,
read as rows: none is about the heights of a word with one letter 0.
No claim or page found has (b), the product of (d), or the table of
(e). No search of the literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** The statements and their proofs come from
  sessions of Claude models on 3 December 2026; a
  further session, charged to check them, derived them again and ran
  programs of its own. No model of another family has read them.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the proof page. Three things differ from the source:
  $h_->2^{q+1}$ in (e) is proved directly, where the source went
  through L12070; the second statement of (d) is under the hypothesis
  $h_+(w)<n_w$ and asks no parity of the class; and the sharper count
  of (c) for two positive rationals is added. The author is of the
  same model family as the source, so this reading is not independent
  by family. A derivation by one reader is not a review.
- **Checked by program.** The
  [[theory/g1_tower/L13560_word_follower_elementary_floors/evidence/_index|evidence]]
  finds $h_+$ and $h_-$ by trying every denominator, on every word of
  length at most 11 for (a), (b) and (d) and at most 9 for the
  inequalities of (e), and on the words $1^m0\,1^q$ with $m\le12$;
  and compares the common letters of random rationals with (c).

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13560_word_follower_elementary_floors/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A reading by a model of another family.

*A question beside the claim, with reported data.* Is there
$\delta>0$ such that every word $w$ of length $L$ with at most
$\delta L$ letters 0 has $h_+(w)\ge2^{\delta L}$? A yes would give the
linear floor for the even steps of integers, because $h_+(w)\le n_w$.
This claim does not answer it: clause (b) gives a floor of
logarithmic order only. For a word that
begins with the letter 1,
[[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070 (tier 0) has $2^L\le h_+(w)\,h_-(w)<2^{L+1}$]],
so up to one bit the question asks for a negative pair with
$h_-(w)\le2^{(1-\delta)L}$: a construction for each word in place of
an exclusion. The remark on L12070's card says what such a pair is:
a reduced negative follower of a prefix of $w$, which need not follow
all of $w$. *Computed, and not rerun: the program is not in the
repository.* A working text reports that over every word with
$L=24$, 32 and 40 and with $e\le4$ letters 0, the least $\log_2h_+$
is within 2.1 bits of $\tfrac12\bigl(L-\log_2\binom Le\bigr)$, except
at $e=0$, where $h_+=2^{L-1}$.

*Reported, not derived here.*
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|The page on rational followers in the logarithmic-depth family reports a family of positive rational followers of small height on block words, with its relation to clauses (b), (d) and (e)]].
No second reader has read that argument.
