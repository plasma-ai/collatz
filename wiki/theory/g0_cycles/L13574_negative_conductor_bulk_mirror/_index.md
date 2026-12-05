---
name: theory/g0_cycles/L13574_negative_conductor_bulk_mirror
desc: |
  The sign fence. On cells of negative conductor, 3^K >= 2^(A+1),
  with K/A in any window just above log_3 2, the kernel average
  G'_(3^m) exceeds C A^d 3^(eps m) at some level m <= sqrt(K): for
  eps below 0.5807... by the fixed point 1 of the map with 3y - 1,
  and below 0.1271... and 0.0623... by its cycles through 5 and 17.
  So the mirror of the bulk estimate is false, and an argument for
  that estimate must use the sign. The estimate on cells of positive
  conductor stays open.
tags: []
sources: []
id: L13574
statement: |
  A statement about cells of negative conductor; the estimate on
  cells of positive conductor that it mirrors stays open. For
  integers A >= 1 and 1 <= K <= A with 3^K > 2^A, W(A, K) is the set
  of the N = binom(A, K) binary words w = b_0 ... b_(A-1) of length A
  with K letters 1, words that are powers of shorter words included;
  S(w) is the sum, over the positions i with b_i = 1, of
  2^i 3^(number of letters 1 after position i); D = 3^K - 2^A. For an
  integer m >= 1 put q = 3^m and n = floor(q/4); theta_q(w) is the
  class modulo 1 of (S(w) q' mod D)/D, with q' an inverse of q modulo
  D; F_n(t) = sin^2(pi (n + 1) t)/((n + 1) sin^2(pi t)), with the
  value n + 1 at the integers t; J_q(t) = F_n(t)^4/(n + 1)^3, so that
  J_3 = 1; and G'_q(A, K) = (1/N) sum over w in W(A, K) of
  J_q(theta_q(w)). kappa = log_3 2 and
  h(p) = -p log2 p - (1 - p) log2(1 - p). For (y, a, b) = (1, 1, 1),
  (5, 3, 2) and (17, 11, 7), where a is the period and b the number
  of odd elements of the cycle through y of the map that sends an
  even y to y/2 and an odd y to (3y - 1)/2, put
  B_0 = kappa^b (1 - kappa)^(a - b) and E_y = 1 + (log_3 B_0)/b; then
  0.5807795407 < E_1 < 0.5807795408, 0.1271307450 < E_5 < 0.1271307451
  and 0.0623237742 < E_17 < 0.0623237743.
  For each of the three y, all reals delta > 0, eps < E_y, C >= 1 and
  d >= 0 and every integer A_* >= 1, there are integers A >= A_*,
  1 <= K <= A and 1 <= m <= sqrt(K) with 3^K >= 2^(A+1),
  kappa < K/A < kappa + delta and G'_(3^m)(A, K) > C A^d 3^(eps m).
  In particular put kappa_1 = ln 2/(ln 3 + 1/600000) and
  alpha_* = 1 - h(kappa_1)/(kappa_1 log2 3), with
  0.0500422912 < alpha_* < 0.0500422913. For all C >= 1 and d >= 0,
  the estimate G'_(3^m)(A, K) <= C A^d 3^(eps m), asked for every
  cell with 3^K >= 2^(A+1) and kappa < K/A < 2 kappa - kappa_1 and
  every integer 1 <= m <= sqrt(K), is false for every eps < E_1, so
  for every eps < 0.58, and for every eps < alpha_* it fails by each
  of the three y; the same holds when the window is
  kappa < K/A <= 2 kappa - kappa_1.
  [map: shortcut T and its twin with 3y - 1]
status: proved
tier: 0
depends_on: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:34:48Z
---

# theory/g0_cycles/L13574_negative_conductor_bulk_mirror

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/_proof|_proof]]: The proof of L13574. The carry of a word made of a cycle word of
the map with 3y - 1, a free middle word and the cycle word again
is, modulo the conductor and after division by a power of 3, a
small multiple of the distance from the middle word's fixed point
to the cycle point. Many middle words have a small fixed point, a
short prefix pins their phases at the peak of the kernel, and
explicit cells with a count give the bound. The cells and the
count are the first reader's.

[[theory/g0_cycles/L13574_negative_conductor_bulk_mirror/evidence/_index|evidence/]]: Where the checks of L13574 are: the programs are filed with L13571
and run by its entry point. The parts that test the false mirror
are the function mirror of each reader's program and the scripts
shadow_check.py and certs.py of the working notes.

***

**The estimate that one route to L526 asks on cells of positive
conductor is false when it is mirrored to cells of negative
conductor. So an argument for it must use the sign. The estimate
itself stays open.**

## Statement

For integers $A\ge1$ and $1\le K\le A$ with $3^K>2^A$, $W(A,K)$ is
the set of the $N=\binom AK$ binary words $w=b_0\cdots b_{A-1}$ of
length $A$ with $K$ letters 1; words that are powers of shorter
words are included. The carry of $w$ is

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}},
$$

and $D=3^K-2^A$. For an integer $m\ge1$ put $q=3^m$ and
$n=\lfloor q/4\rfloor$. The **phase** $\theta_q(w)$ is the class
modulo 1 of $\bigl(S(w)\,q'\bmod D\bigr)/D$, with $q'$ an inverse of
$q$ modulo $D$. The kernel and its average over the cell are

$$
F_n(t)=\frac{\sin^2\bigl(\pi(n+1)t\bigr)}{(n+1)\,\sin^2(\pi t)},
\qquad
J_q(t)=\frac{F_n(t)^4}{(n+1)^3},
\qquad
G'_q(A,K)=\frac1N\sum_{w\in W(A,K)}J_q\bigl(\theta_q(w)\bigr),
$$

with $F_n(t)=n+1$ at the integers $t$, so that $J_3=1$. Put
$\kappa=\log_32$ and $h(p)=-p\log_2p-(1-p)\log_2(1-p)$.

The map $T'$ sends an even $y$ to $y/2$ and an odd $y$ to
$(3y-1)/2$. Its cycles through 1, 5 and 17 have the periods $a=1$,
3, 11 and $b=1$, 2, 7 odd elements. For each put

$$
B_0=\kappa^b(1-\kappa)^{a-b},\qquad E_y=1+\frac{\log_3B_0}{b}.
$$

Then $0.5807795407<E_1<0.5807795408$,
$0.1271307450<E_5<0.1271307451$ and
$0.0623237742<E_{17}<0.0623237743$.

**Claim.** For each $y$ in 1, 5, 17, all reals $\delta>0$,
$\varepsilon<E_y$, $C\ge1$ and $d\ge0$ and every integer $A_*\ge1$,
there are integers $A\ge A_*$, $1\le K\le A$ and
$1\le m\le\sqrt K$ with

$$
3^K\ge2^{A+1},\qquad\kappa<\frac KA<\kappa+\delta,\qquad
G'_{3^m}(A,K)>C\,A^d\,3^{\varepsilon m}.
$$

In particular put $\kappa_1=\ln2/(\ln3+1/600000)$ and
$\alpha_*=1-h(\kappa_1)/(\kappa_1\log_23)$, with
$0.0500422912<\alpha_*<0.0500422913$. For all $C\ge1$ and $d\ge0$,
the estimate

$$
G'_{3^m}(A,K)\le C\,A^d\,3^{\varepsilon m}
$$

asked for every cell with $3^K\ge2^{A+1}$ and
$\kappa<K/A<2\kappa-\kappa_1$ and every integer
$1\le m\le\sqrt K$, is false for every $\varepsilon<E_1$, so for
every $\varepsilon<0.58$; and for every $\varepsilon<\alpha_*$ it
fails by each of the three $y$. The same holds when the window is
$\kappa<K/A\le2\kappa-\kappa_1$.

## What it says

**What is mirrored.**
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|The research page on the coarse bulk]]
states an estimate for the same kernel average on cells of positive
conductor, $2^A\ge2\cdot3^K$, with $K/A\ge\kappa_1$ and levels
$m\le\sqrt K$: $G_{3^m}(A,K)\le C\,A^d\,3^{\varepsilon m}$ for some
$\varepsilon<\alpha_*$. That page proves that the estimate would
give L526, given that every start up to 200000 reaches 1. The claim
is about the statement with the sign of the conductor reversed and
the window reflected in $\kappa$.

**Why the mirror fails.** Take a word of a cycle of $T'$, repeat it
before and after a free middle word, and reduce the carry modulo the
conductor. After division by the power of 3 that the suffix
contributes, what is left is a small multiple of the distance from
the fixed point of the middle word to the cycle point, and the
prefix shrinks it by the factor $(2^a/3^b)^i$, which is below 1
exactly because the conductor of the cycle is negative. At least a
share $1/L$ of the middle words has a fixed point of size at most
$2k/3$, so a prefix of logarithmic length puts all their phases at
the peak of the kernel. The count of such words against the size of
the cell gives the exponents $E_1$, $E_5$ and $E_{17}$, each above
$\alpha_*$.

**What it means for the route.** A proof of the estimate on cells of
positive conductor cannot be an argument that works for both signs
of the conductor: on cells of the other sign the same statement is
false. It must use that $2^A>3^K$.

## What it does not give

- **Nothing on cells of positive conductor.** The estimate that the
  route needs is neither proved nor refuted, and it stays open.
- **Nothing about L526.**
- **No statement that cycles of $T'$ are harmless on cells of
  positive conductor.** The research page named above has a word of
  such a cell, built from the cycle through 5, whose phase is within
  $1/36$ of an integer at the level $q=9$; both readers checked it.
  The closing text's remark that only cycles of $T$ can create such
  shadows there is not part of the claim.
- **No best exponent.** $E_1$ is what the fixed point gives by this
  construction.

## What was on file and what is new

- **On file.** The research page named above has the identity for a
  decorated word (its equation (33)), the bound for the decoration
  by the fixed point 1 (its (34)), and a lower bound
  $G_q\ge(64/(\pi^8L))\,(3/5)^i\,q^{\log_3(9/5)}$ (its (35)), from
  which it concludes that a version of its estimate that is blind to
  the sign is false. The exponent $\log_3(9/5)=0.535\ldots$ is
  smaller than $E_1$, and the page uses the fixed point only.
  [[theory/g0_cycles/L905_coarse_negative_cycle_burden/_index|L905 (tier 0) shows that the estimate on cells of positive conductor, if it held, would bound the negative cycles of the shortcut map as well]],
  and
  [[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|L907 (tier 0) refutes a relaxation of that estimate]];
  both are statements on cells of positive conductor.
- **New here.** The mirror as a statement with its quantifiers; the
  decorations by the cycles through 5 and 17, each of which refutes
  it below $\alpha_*$; the exponent $E_1$; explicit cells in every
  window above $\kappa$; and explicit constants.

**The search behind "new".** Run on 2026-12-05 over the ledger
`wiki/lemmas.md`, the pages under `wiki/research/` and `wiki/theory/`
and the library's cards, by the fixed strings `BULK`, `log_3(9/5)`,
`J_q` and `mirror-shadow`. `BULK` is on ten pages of the route, on
the card of L901, and on a page and a card for L260, whose ledger
row is the only one with the string, on another object. `log_3(9/5)`
is on the page named above only, and `mirror-shadow` nowhere. `J_q`
is in four ledger rows: L905, named above, and L3354, L4403 and
L4801, where the letters mean other things. Of the pages of the
route with these strings, the one named above was read whole and the
others were not. No ledger row states the estimate on cells of
negative conductor. No search of the literature was run for this
claim.

## Standing

Proved, tier 0: author-recorded. No Lean declaration covers the
claim. Two focused reports are filed beside L13571, as the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]]
(first report, finding 6, lines 133 to 181; second report, section
4); both are focused reports under the verification rules of
`docs/verification.md`, and neither carries a tier.

- **The closing text's part.** The identity for a decorated word,
  the bound for its phase, the lemma on middle words, the kernel
  bound, and the conclusion that the mirror is false for every
  exponent below 0.58, with a count in orders of magnitude, are
  items J19, J22 and part of J20 of the closing text of working
  notes of October 2026 on L526. No reader of those notes read the
  closing text's own proofs.
- **The first reader's part.** On 2026-12-05 a first reader, which
  its report names as an independent reader of the model GPT-6,
  found the algebra correct and repaired the statement. Its part is
  exactly this: the centered distance, without which the printed
  bound for the phase is false; the definitions that the closing
  text left out, of the average $G'_q$, of the kernel at $q=3$ and
  of the mirrored window; and the explicit construction with its
  count, which replaces a count in orders of magnitude.
- **The second reading.** The same day a second reader, of the model
  GPT-6, read the first reader's statement and argument with a
  program of its own. To the question whether the repaired statement
  stands it answered that it stands. To the question whether the
  first reader's reason is right it answered yes: the printed bound
  needs a centered distance; the closing text leaves the average and
  the mirrored window unspecified; and an upper bound for the order
  of the prefix length does not give the pinning. It checked each of
  the four conditions of the construction.
- **How both tested.** The first reader's program encloses the four
  constants in rational arithmetic; checks the kernel bound at six
  levels; checks the identity and the bound for the phase, for each
  of the three cycles, on sampled middle words of eight cells and on
  all words of the cell $(8,6)$; checks the count at $t=400$; and
  checks that the cells at $t=10^6$ lie in the reflected window. The
  second reader's program encloses the constants by another series;
  checks the identity as an equality of integers on all words of the
  cell $(13,9)$; and checks the properties of the cells of the
  construction at $t=400$, 4211, $10^6$ and 2000003, its four
  conditions at the last three, the count at the first two, and
  the final lower bound against $10^5A^4q^{\alpha_*}$ in the
  reflected window at the last two. Neither sums the kernel over a
  whole large cell: the lower bound there comes from counting the
  pinned words.
- **Derived here.** The author of this page, Claude Fable 5.2, wrote
  the [proof page](_proof.md) from the three texts and checked that
  each step follows as written. It added no mathematics. The readers
  are of another model family than this page's author.
- **Where the statement differs from the readers'.** In nothing of
  substance. The second reader's form is filed; it adds to the first
  reader's the remark that the open reflected window serves also for
  a window that includes its outer end. The statement field gives
  the enclosures of the four constants in place of their names
  alone.

**Dependency roles.** No claim of the corpus is used. The proof
cites the foundations F1, F2, F3 and F5 on the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]];
it does not use the statement of L13571.

## How to verify

Read the [proof page](_proof.md), with the items it cites on the
proof page of L13571. Then run the evidence of L13571 from the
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
- [ ] The estimate on cells of positive conductor is open.
