---
name: theory/g2_divergence/L13566_slowly_displaced_correction_exponents
desc: |
  The walk of an orbit, scaled by 3 to its number of even steps, adds
  3^j at its j-th payment. If the exponents may be permuted with a
  displacement at most g(j), for any g that tends to infinity however
  slowly, there is a walk of positive integers from 2 whose share of
  payments tends to 0; the same holds if the exponent may exceed j by
  at most g(j); and in both cases all the payments but a set of
  density 0 can keep their own exponent. So a proof of the linear
  floor has to use the exact exponent of almost every correction, up
  to a bounded displacement at most. No statement about an orbit.
tags: []
sources: []
id: L13566
statement: |
  A walk is a sequence of positive integers. The step from an even x
  is free, x -> 3x/2; the step from an odd x is a payment, and the
  payments are numbered j = 0, 1, 2, ... in order. By the scaled rule
  with exponents c_j the j-th payment is x -> 3 (x + 3^(c_j))/2; by
  the unscaled rule with exponents d_j it is x -> (x + 3^(d_j))/2.
  e_i is the number of payments among the first i steps. With
  c_j = j from n + 1 the scaled walk is 3^(E_i(n)) (T^i(n) + 1), and
  with d_j = 0 the unscaled walk is T^i(n) + 1, for the shortcut map
  T. Let g be a nondecreasing unbounded function from the nonnegative
  integers to themselves. (a) There is a permutation pi of the
  nonnegative integers with |pi(j) - j| <= g(j) for every j such that
  the walk from 2 by the scaled rule with c_j = pi(j) has e_i/i -> 0.
  (b) There are integers 0 <= d_j <= g(j) such that the walk from 2
  by the unscaled rule has e_i/i -> 0; scaled by 3^j it is a walk by
  the scaled rule with the exponents j + d_j. (c) In (a), pi can be
  taken with pi(j) = j outside a set of j of natural density 0; in
  (b), the d_j can be taken with d_j = 0 outside a set of j of natural
  density 0.
status: proved
tier: 0
depends_on: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:17:55Z
---

# theory/g2_divergence/L13566_slowly_displaced_correction_exponents

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_proof|_proof]]: The proof of L13566. Modulo 2^(k+2) the powers of 3 are the residues
1 and 3 modulo 8, each given once by 2^k consecutive exponents. So
from any odd state, two exponents of a batch of 2^k can be chosen
for the next two payments so that the state after them is divisible
by 2^k, and k free steps follow. Batches whose lengths grow as
slowly as the allowed displacement give the walks; with few such
pairs in each batch almost every payment keeps its own exponent.
Complete on the page.

[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/_index|evidence/]]: Exact checks of the proof of L13566: the powers of 3 modulo powers
of 2, the two lemmas on a pair of payments for every odd residue at
four block lengths, the walks of clauses (a) and (b) built from 2
with exact integers through 5000 payments with every batch checked,
and single batches of the kind used for clause (c). The clauses are
about infinite walks and no run decides them.

***

**A statement about walks that are not orbits. It says what a proof
of the linear floor must use, and bounds no orbit.**

## Statement

A **walk** is a sequence of positive integers. The step from an even
$x$ is **free**, $x\mapsto3x/2$. The step from an odd $x$ is a
**payment**; the payments are numbered $j=0,1,2,\dots$ in order.

- By the **scaled rule** with exponents $c_j$ the $j$-th payment is
  $x\mapsto3\,(x+3^{c_j})/2$.
- By the **unscaled rule** with exponents $d_j$ it is
  $x\mapsto(x+3^{d_j})/2$.

$e_i$ is the number of payments among the first $i$ steps. With
$c_j=j$, from $n+1$, the scaled walk is $3^{E_i(n)}(T^i(n)+1)$, and
with $d_j=0$ the unscaled walk is $T^i(n)+1$, for the shortcut map
$T$; a payment is then an even term of the orbit.

**Claim.** Let $g$ be a nondecreasing unbounded function from the
nonnegative integers to themselves.

- **(a)** There is a permutation $\pi$ of the nonnegative integers
  with $|\pi(j)-j|\le g(j)$ for every $j$ such that the walk from 2
  by the scaled rule with $c_j=\pi(j)$ has $e_i/i\to0$.
- **(b)** There are integers $0\le d_j\le g(j)$ such that the walk
  from 2 by the unscaled rule has $e_i/i\to0$. Scaled by $3^j$ it is
  a walk by the scaled rule with the exponents $j+d_j$.
- **(c)** In (a), $\pi$ can be taken with $\pi(j)=j$ outside a set
  of $j$ of natural density 0. In (b), the $d_j$ can be taken with
  $d_j=0$ outside a set of $j$ of natural density 0.

## What it says

**The floor is a statement about exact exponents.** For an orbit,
the linear floor says that $e_i/i$ stays above a positive constant
once $i$ is large against the bits of the start; from 2 the orbit
has $e_i/i=1/2$.
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563 (tier 0) shows that the size of the corrections is not enough: with a correction of size at most $3^j$, or a signed power of exponent at most $j$, there are walks whose length grows faster than any multiple of the number of corrections]].
Here the corrections are positive powers of 3 and their exponents
are almost the right ones. In (a) the walk uses each power
$3^0,3^1,3^2,\dots$ once, in an order that differs from the natural
one by at most $g(j)$ places. In (b) it uses a power that is too
large by at most $g(j)$ in the exponent. In both, by (c), all the
payments but a set of density 0 use exactly their own power. For any
$g$ that tends to infinity, however slowly, the share of payments
still tends to 0.

**What remains is a bounded displacement.** The construction needs
blocks of exponents that grow: with $2^k$ consecutive exponents at
its disposal, a walk can choose two of them so that $k$ free steps
follow the two payments. For a bounded $g$ the same argument gives
only a bounded number of free steps for each payment, and the
statement says nothing.

**How.** Modulo $2^{k+2}$ the powers of 3 are the residues that are 1
or 3 modulo 8, and $2^k$ consecutive exponents give each of them
once. From an odd state $x$, the state after payments with the
exponents $a$ and then $b$ is $\lambda(\lambda(x+3^a)+2\cdot3^b)/4$,
with $\lambda=3$ or 1 for the two rules. Half of the $b$ leave a
residue for $3^a$ that is a power of 3, and then one $a$ of the
block makes that state divisible by $2^k$.

## What it does not give

- **Nothing about any orbit.** The walks are not orbits of the
  shortcut map from the first displaced payment on.
- **Nothing for a bounded displacement.** Whether a walk with
  $|\pi(j)-j|\le D$, or with $0\le d_j\le D$, for a fixed $D$ can
  have $e_i/i\to0$ is not decided here.
- **No rate.** The share of payments tends to 0 as slowly as $g$
  grows: the batch that begins at the payment $J$ has length at most
  $\min(g(J),\sqrt{J+1})$.

## Reported, not derived

The source has two further sections on the walk of clause (a), read
once and not derived for this page.

- *Tests at completed prefixes.* For a version of the walk, the
  polynomials $2+\sum_{j<e}3^{\pi(j)}X^{p_j}$, with $p_j$ the time of
  the $j$-th payment, have at the ends of the batches all complex
  roots inside the unit circle, one root in the even 2-adic integers
  and one in the 3-adic integers, and value at $2/3$ divisible by
  $2^{p_e}$ exactly, with bounded real size: the properties that the
  native walk has, at an unbounded sequence of prefixes.
- *Divisibility kept almost everywhere.* There is a walk as in (a)
  in which, on a set of payments of density 1, the state is divisible
  by $3^j$ at the $j$-th payment, $\pi(j)=j$, and the exponents used
  before are exactly $0,\dots,j-1$. It repairs the divisibility
  after each batch by groups of four payments that permute their own
  four exponents.

## What was on file and what is new

- **On file:** L13563, with corrections bounded by $3^j$ in size and
  with signed powers of exponent at most $j$, and lengths of the
  order of $k^2$ and of $k\log k$ for $k$ corrections.
- **New here:** positive powers with exponents displaced by at most
  $g(j)$, for every unbounded $g$, with the share of payments tending
  to 0, and with almost every exponent exact.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings and patterns: `displacement`,
`permutation of the exponents` and its variants, `exact exponent`,
`exponent of each correction`, `payment density`,
`order of 3 modulo`, `correction walk` and `L13563`.
`exponent of each correction` is on the card of L13563 and the index
of its group only. `displacement` is on 27 ledger rows and
`exact exponent` on 28; their statements were not read one by one:
none is cited by L13563 or cites it, and the other terms, which name
the object, find nothing else. No claim or page found has a walk
with displaced exponents. No search of the literature was run for
this claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** The statements and the construction are from a
  working text of 3 December 2026 written with the outside model
  `gpt-6.2-astra`. Another session of that model, given the text
  alone and charged to refute it, found that the construction
  stands, with one repair of notation in the formula for the state
  after two payments, and that it is no step toward the floor, which
  the text does not say it is. That reader is independent of this
  page's author by model family and not of the writer. No record of
  the reading is filed, so it gives no tier.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  the lemmas on two payments, the batches and the three clauses
  again. In clause (b) every two payments of a batch are a pair,
  where the source uses a sixteenth of them; the rest follows the
  source. A derivation by one reader is not a review.
- **Not derived:** the two statements under "Reported, not derived".
- **Checked by program.** The
  [[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/_index|evidence]]
  checks the lemmas for every odd residue at four block lengths,
  builds the walks of (a) and (b) from 2 with exact integers through
  5000 payments, checking each batch, and runs single batches of the
  kind used for (c). The clauses are about infinite walks and no run
  decides them.

## How to verify

Read [_proof.md](_proof.md); it needs nothing else. Then run the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A bounded displacement: a walk, or a proof that there is none.
- [ ] A derivation of the two reported statements.
