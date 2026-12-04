---
name: theory/g1_tower/L13558_balanced_plateau_floor_every_length
desc: |
  A floor for the height of every positive rational that follows a
  balanced plateau, at every length. For d >= 4 and a balanced word b
  of length M, a rational p/s with odd denominator whose orbit begins
  1^d 0^(1+b_0) ... 1^d 0^(1+b_(M-1)) has
  log2 max(p, s) >= (1 - (log2 3)/2) d M - d - 2. It comes from two
  short facts: a word that begins like X Y Y ..., with a sparse period,
  forces every positive follower to be large; and a balanced word has
  two equal factors of half its length that start early. L13546 (c)
  had the plateau for integers, with M at most 2^(d/2) and the
  constant 1/25. The same statement for rotations coded by four arcs
  is reported and not derived. It is a statement about one family of
  words.
tags: []
sources: []
id: L13558
statement: |
  T is the shortcut map on the rationals with odd denominator, with
  the parity of the numerator, and alpha = log2 3. A word is a finite
  sequence of letters 1 and 0; a rational x with odd denominator
  follows a word of length L when x, T(x), ..., T^(L-1)(x) are odd at
  its letters 1 and even at its letters 0. (a) Let X and Y be words,
  Y with K >= 1 letters 1 and 3^K > 2^|Y|; let k_X be the number of
  letters 1 of X, and N_X and N_Y the numbers of letters 0 of X and of
  Y. Let w' be a prefix of length L of the infinite word X Y Y Y ...
  If p, s >= 1 are integers with s odd and p/s follows w', then
  max(p, s) >= 2^L / (3^(k_X + K) (2^(N_X + N_Y) + 1)). (b) A binary
  word b_0 ... b_(M-1) is balanced when any two of its factors of the
  same length differ by at most 1 in their number of ones. A balanced
  word has at most n + 1 distinct factors of each length n, and with
  n = floor((M - 1)/2) there are integers 0 <= i < j <= n + 1 with
  b_(i+r) = b_(j+r) for 0 <= r < n. (c) Let d >= 4 and M >= 1 be
  integers and b_0 ... b_(M-1) a balanced binary word. If p, s >= 1
  are integers with s odd and p/s follows the word
  1^d 0^(1+b_0) 1^d 0^(1+b_1) ... 1^d 0^(1+b_(M-1)), then
  log2 max(p, s) >= (1 - alpha/2) d M - d - 2. In particular a
  positive integer that follows it is at least
  2^((1 - alpha/2) d M - d - 2). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T09:10:55Z
updated: 2026-12-04T03:27:45Z
---

# theory/g1_tower/L13558_balanced_plateau_floor_every_length

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_proof|_proof]]: The proof of L13558. A word that begins like X Y Y Y ..., with a
period Y that has more odd weight than length, is followed by one
negative rational of small height, and a positive rational that
follows the same letters is then large. A balanced word of length M
has two equal factors of half its length that start early. Applied
to the blocks of a plateau, the two give the floor at every length.
Complete on the page.

[[theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/_index|evidence/]]: Exact checks of the steps in the proof of the floor for balanced
plateaus: the affine form of a word, the negative rational that
follows an eventually periodic word, clause (a) by trying every
small denominator, the count of factors of balanced words and their
early repetition on every word of length at most 14, and clause (c)
through its proof on plateaus of up to 200 blocks.

***

**A floor for one family of words, the balanced plateaus, at every
length and for rational followers. It says nothing about words
outside the family.**

## Statement

$T$ is the shortcut map on the rationals with odd denominator, with
the parity of the numerator, and $\alpha=\log_23$. A **word** is a
finite sequence of letters 1 and 0. A rational $x$ with odd
denominator **follows** a word of length $L$ when
$x,T(x),\dots,T^{L-1}(x)$ are odd at its letters 1 and even at its
letters 0.

**Claim.**

- **(a) A repetition gives a floor.** Let $X$ and $Y$ be words, $Y$
  with $K\ge1$ letters 1 and $3^K>2^{|Y|}$. Let $k_X$ be the number of
  letters 1 of $X$, and $N_X$ and $N_Y$ the numbers of letters 0 of
  $X$ and of $Y$. Let $w'$ be a prefix of length $L$ of the infinite
  word $XYYY\cdots$. If $p,s\ge1$ are integers with $s$ odd and $p/s$
  follows $w'$, then

  $$
  \max(p,s)\ge\frac{2^L}{3^{k_X+K}\,(2^{N_X+N_Y}+1)} .
  $$

- **(b) Balanced words repeat early.** A binary word
  $b_0\cdots b_{M-1}$ is **balanced** when any two of its factors of
  the same length differ by at most 1 in their number of ones. A
  balanced word has at most $n+1$ distinct factors of each length
  $n$, and with $n=\lfloor(M-1)/2\rfloor$ there are integers
  $0\le i<j\le n+1$ with $b_{i+r}=b_{j+r}$ for $0\le r<n$.
- **(c) The plateau.** Let $d\ge4$ and $M\ge1$ be integers and
  $b_0\cdots b_{M-1}$ a balanced binary word. If $p,s\ge1$ are
  integers with $s$ odd and $p/s$ follows

  $$
  1^d0^{1+b_0}\;1^d0^{1+b_1}\cdots1^d0^{1+b_{M-1}},
  $$

  then

  $$
  \log_2\max(p,s)\ge\Bigl(1-\frac\alpha2\Bigr)dM-d-2 .
  $$

  In particular a positive integer that follows it has at least that
  many bits.

## What it says

**The plateau, at every length.** The word of (c) has $M$ runs of $d$
odd steps, separated by one or two even steps, and the choice between
one and two is a balanced word: a periodic or Sturmian pattern, as
near to evenly spread as a binary word can be. Its length is at most
$(d+2)M$, and $1-\tfrac\alpha2=0.2075\ldots$, so a follower has at
least about $0.2\,d/(d+2)$ of the length in bits, for every $M$.
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|Clause (c) of L13546 (tier 0) has the plateaus whose partial sums of gap choices stay within 1 of a line, for integers, with $d\ge7$, $64\le M\le2^{d/2}$ and the bound $2^{dM/25}$]].
A word whose partial sums stay within less than 1 of a line is
balanced, since two integers in an open interval of length 2 differ
by at most 1. For those words $M$ is not limited here, $d$ starts at
4, the constant is larger, and the follower may be a rational with
odd denominator.

**How.** A balanced word of length $M$ has two equal factors of
length about $M/2$ whose starts are at most about $M/2$ apart from
the beginning, by counting factors. So the plateau begins like
$XYYY\cdots$ for about $M$ blocks with $X$ and $Y$ of about $M/2$
blocks together. The periodic word has a negative rational follower
of height about $3^{dM/2}$, and by (a) a positive follower of the
same letters is then at least $2^{(d+1)M}/3^{dM/2}$, up to the even
letters of $X$ and $Y$.
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|Clause (d) of L13507 (tier 0) has this for the integer followers of its plateaus, whose gaps are near the critical length]],
and
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|Proposition U of L346 (tier 0) has it for a periodic stretch of the parity word of an integer orbit]].
Clause (a) is the form for a rational follower and any word.
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) works out the case in which the period is the one letter 1, with a constant better by the factor 3, and the floor that it gives in the number of even letters alone]].

**Not the parity word.** In L346 the balanced word is the parity word
of the orbit. Here it is the word of the gap lengths. The parity word
of a plateau with a gap of length 2 is not balanced: it has the
factors 00 and 11.

**Clause (a) on one plateau of the logarithmic-depth family.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The section "A repeated context inside a plateau" of the page on amplification and a count has reports that apply this principle to one plateau of a realizer of the logarithmic-depth family]];
no second reader has read them.

## Reported, not derived

Two statements are also reported for words that code a
rotation of the circle by at most four arcs. They were
read in the wording of their prover and of the reader named under
Standing, and they are not
derived here. For a word $w$ of length $M$ let $\Pi_k(w)$ be the
largest value of $L-k(x+y)$ over integers $x\ge0$, $y\ge1$ and
$L\le M$ with $x+y\le L$ and $w_r=w_{r+y}$ for $x\le r<L-y$.

- For every angle and phase, every partition of the circle into at
  most four half-open arcs, every assignment of letters to the arcs
  and every $M$, the word of the first $M$ points of the rotation has
  $\Pi_{4/3}(w)\ge2^{-40}M-3$.
- For $M$ blocks $1^{4+\epsilon_i}0^{1+b_i}$, where the pairs
  $(\epsilon_i,b_i)$ code one rotation by at most four arcs, every
  positive rational follower $p/s$ in lowest terms with $s$ odd has
  $\log_2\max(p,s)\ge2^{-52}M-2^{56}$. So no positive integer follows
  an infinite word of that form.

Clause (b) gives $\Pi_k(b)\ge(1-k/2)M-1$ for a balanced word and
$1\le k\le2$; the rotation statement is the harder case, where the
number of factors of length $n$ can be $4n$.

## What it does not give

- **Nothing outside the family.** The gaps are 1 or 2, the runs have
  one length $d\ge4$, and the pattern is balanced. The even steps are
  at most a third of the word.
- **Nothing about divergence or cycles as such.** A positive integer
  that follows a long balanced plateau is large; the claim does not
  say that no orbit contains one.
- **No statement for other words of low complexity** beyond the
  report above.
  [[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 (tier 0) has a floor of $3N/5$ bits for a tape of the blocks $1^{d+e}0^{1+g}$ at every depth $d\ge4$ and every length $N\ge N_0(h)$, when the kind of block changes at most $h$ times in each window $[s,4s)$; the threshold $N_0(h)$ is not effective]].
- **Not a linear floor for the even steps.** It is a floor for the
  height of a follower of given letters.

## What was on file and what is new

- **On file:** L13546 (c), the balanced plateau for integers up to
  $M=2^{d/2}$; L13507 (d), the repetition bound for integer followers
  of plateaus; L346, Proposition U, the repetition bound on the parity
  word of an integer orbit, and its theorem on balanced parity words.
- **New here:** clause (a) for rational followers of any word; the
  plateau at every length, with the constant $1-\tfrac\alpha2$ and
  $d\ge4$.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `balanced tape`, `balanced plateau`, `balanced word`,
`mechanical tape`, `Sturmian`, `factor complexity`, `right-special`,
`repetition floor`, `eventually periodic`, `X Y^infinity`,
`rational follower`, `height of a follower`, `Bugeaud and Kim` and
`Dubickas`. `X Y^infinity` is on one ledger row, L13507; the ledger
rows read were L346, L13507 and L13546. No claim or page found has
the plateau beyond $M=2^{d/2}$ or for rational followers. The
reader named under Standing names, for the count of factors behind
(b), Lemma 2.2 of Bugeaud and Kim (Transactions of the American
Mathematical Society 371, 2019); that paper is not in the library and
was not opened here, and the proof page proves what it uses.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **Who found and proved it.** Clause (a) comes from sessions of
  Claude models on 3 December 2026. Clauses (b) and (c),
  with the rotation statements, are from one session of the outside
  model `gpt-6.2-astra` the same day.
- **One adversarial reading of that session's text**, by another
  session of `gpt-6.2-astra` on 3 December 2026. Its verdict was that
  the text stands, with two repairs: a comparison of coefficients in
  the summary, and the reading of one bound as a lower bound. It
  proved directly the step that uses (a), which the text cited.
  Neither repair touches the statements here. The
  reader is independent of this page's author by model family and
  not of the prover. No record of the reading is filed, so it gives
  no tier.
- **Derived again for this page**, by hand, by the page's author,
  Claude Fable 5.2: clauses (a), (b) and (c), every step. The proof
  page is that derivation. It is complete on the page and uses no
  other claim.
- **Not derived:** the two statements under "Reported, not derived".
- **Checked by program.** The
  [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/_index|evidence]]
  checks clause (a) by trying every small denominator on 40 words,
  Lemma 3.1 and clause (b) on every balanced word of length at most
  14, and clause (c) through its proof on 168 plateaus of up to 200
  blocks.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13558_balanced_plateau_floor_every_length/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] The rotation statements: derive them or commission a review of
  the text.
- [ ] Runs of two lengths, as in the reported statement, by the
  argument of clause (c).

*Reported, not derived here: a proposed floor for Thue–Morse gaps.*
The Thue–Morse word is not balanced, so clause (c) does not cover the
blocks $1^d0^{1+t_i}$ with $t_i$ the Thue–Morse sequence. Put
$s_i=t_0+\dots+t_{i-1}$ and $G(X)=\sum_{i\ge0}t_iX^i$. A working text
proves the decomposition

$$
\sum_{i\ge0}2^{s_i}z^i=\frac{1+z}{1-2z^2}+z\,G(2z^2),
$$

which follows from $t_{2i}+t_{2i+1}=1$. It then proposes a floor at
every length from the bound
$\mu(\xi_d)\le(4d+6)/((4-2\log_23)\,d+6)$ for the 2-adic
irrationality exponent of $\xi_d=G(2^{2d+3}/3^{2d})$. That bound is
not proved: it rests on
[[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|the Remark after Theorem 3.1 of Bugeaud and Yao (2017), on rational arguments]],
which, as the text reads the paper, is printed there without proof,
and the text does not carry out the Remark's modification at the
argument needed, where the denominator $3^{2d}$ exceeds $2^{2d+3}$.
So the proposed floor is not proved either. No second reader has
judged the proposal. Computed, and not rerun: the text reports that
the heights of the convergents of the Thue–Morse series grow
linearly, with ratio at most $0.43$ to the degree for degrees up to
320.
