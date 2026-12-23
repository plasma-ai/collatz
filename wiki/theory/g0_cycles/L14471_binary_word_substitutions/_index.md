---
name: theory/g0_cycles/L14471_binary_word_substitutions
desc: |
  Four slopes fixing one give nonbinary targets for binary
  words with at most three ones and for several languages
  of concatenations. At four ones this method can fail.
  Through length 23 every source has a target with exactly
  the same numerator gcd. General descent remains open.
tags: []
sources: []
id: L14471
statement: |
  For a word w over {1,2} of length K and sum A with
  K<A<2K and D=2^A-3^K>0, write
  N(w)=sum_(0<=i<K) 3^(K-1-i) 2^(sum_(j<i) w_j),
  g=gcd(D,N(w)). A target t has K positive integer letters
  of sum A, at least one >=3. If w has at most three ones
  or no cyclic 11, there are a rotation u and a target t
  with N(t)-D=lambda (N(u)-D) for lambda in
  {7/9,5/9,19/27,37/27}. For any cyclic concatenation of
  2, (12)^r 2 (r>=1), 112222, 12112222 and 11222122,
  one can use 7/9. In each case gcd(D,N(t)) is
  g gcd(num(lambda),D/g) using the reduced numerator.
  At (K,A)=(10,16) exactly two rotation classes admit
  no such equation even allowing any lambda in Z[1/6],
  namely 1122122122 and 1122122212, both with g=1.
  For all w with K<=23 there exists a target with
  gcd(D,N(t))=g, across 297 triples (K,A,g) in 103 cells
  (K,A). [map: odd returns with 3x+1=2^e x_next]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:47:12Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14471_binary_word_substitutions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14471_binary_word_substitutions/_proof|_proof]]: Compose substitutions with the same affine map at their
boundaries. Strip factors of two and three to decide when
such a map exists. Test exact gcds separately.

[[theory/g0_cycles/L14471_binary_word_substitutions/evidence/_index|evidence/]]: Exact substitution identities, all compositions at length
ten and sum sixteen, and binary source gcds compared with
explicit nonbinary targets through length 23.

***

**Four affine maps fixing one suffice when at most three
letters are ones. With four ones, even allowing arbitrary
slopes in $\mathbb Z[1/6]$ can fail.**

## Statement

Let $w$ be a word over $\{1,2\}$ of length $K$ and sum $A$
with $K<A<2K$ and $D=2^A-3^K>0$. For any positive word
$v$ of the same length put
$$
 N(v)=\sum_{i=0}^{K-1}3^{K-1-i}2^{\sum_{j<i}v_j},
 \qquad g=\gcd(D,N(w)).
$$
A target $t$ is a word of $K$ positive integers summing to $A$
with at least one letter at least three. Consider the equation
$$
 N(t)-D=\lambda(N(u)-D) \tag{1}
$$
for a rotation $u$ of $w$.

If $w$ has at most three ones or has no cyclic $11$, equation
(1) has a solution with $\lambda$ among $7/9,5/9,19/27,37/27$.
The slope $7/9$ works for every cyclic concatenation of
$2$, $(12)^r2$ for $r\ge1$, $112222$, $12112222$ and
$11222122$. Digits in a word are separate letters.
The resulting gcd is
$$
 \gcd(D,N(t))=g\gcd(\operatorname{num}(\lambda),D/g)
$$
with the numerator in lowest terms.

For $(K,A)=(10,16)$ exactly two rotation classes admit
no solution of (1) with $\lambda\in\mathbb Z[1/6]$.
They are $1122122122$ and $1122122212$, both with $g=1$.

For every $w$ through $K=23$ some target has $\gcd(D,N(t))=g$,
without requiring (1). There are $297$ triples $(K,A,g)$
in $103$ cells $(K,A)$.

## What it says

The condition $g\mid N(t)$ in
[[theory/g0_cycles/L2445_binary_denominator_descent/_index|L2445]]
means the reduced denominator of $N(t)/D$ divides that of $N(w)/D$.
Each construction gives that divisibility. At fixed $A-K$ a
nonbinary target has fewer letters above one than its binary source.

## What it does not give

The slopes need only have denominator supported on two and three.
Their inverses need not have this property. The two exceptional
words rule out the map fixing one even after rotation. They
both have targets under L2445. The general question is open.

## What was on file and what is new

The isolated ones substitution is the case $h=0$ of
[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|L2926]].
[[theory/g0_cycles/L9033_isolated_one_exchange/_index|L9033]]
gives another map there.
[[theory/g0_cycles/L9043_four_state_literal_grammar/_index|L9043]]
mixes several types of runs using different boundary maps.
The construction here combines the isolated ones substitution
with three further blocks at the same slope and covers every
placement of up to three ones with four slopes in all.
[[theory/g0_cycles/L9057_complete_anchor_contraction/_index|L9057]]
tests contractions from the least phase. The two failures here
allow all rotations and slopes of either sign and any size.
[[theory/g0_cycles/L9039_finite_recursive_gcd_targets/_index|L9039]]
gives exact gcds and additional properties for the $206$ retained
presentations through length $20$. The census here extends the
exact gcd conclusion alone.

**The search behind "new".** A search on 2026-12-23 of the ledger,
cycle theory, [[research/g0_cycles/integral_return_folding/binary_descent|binary descent]]
and recursive denominator research covered L2445, isolated ones,
same-total targets, $7/9$, $37/27$, both exceptional words
and the class $272927$. The comparison concerns the corpus only.

## Standing

Proved at tier 0 without claim dependencies. The substitutions,
two examples and divisibility census come from working notes on
binary descent. A separate GPT-6.2-Astra referee checked these
results there. Independence from the notes' writer is unconfirmed.
The referee was distinct from the card author and did not review
this version. The card author derived the substitutions and gcd
calculation, classified the full cell of four ones at length ten
and constructed and checked the exact gcd census. The proof uses
no numerical inference about longer words.

## How to verify

In the [proof](_proof.md) check that each concatenation uses
only one slope, and that the case of a single gap after the
third one is rotated correctly. The [finite checks](evidence/_index.md)
verify the seven fixed substitutions, exhaust the cell $(10,16)$
and match the exact source and target gcd sets through length $23$.

## Roadmap

A construction covering arbitrary binary words must allow more
than a fixed point at one or give separate targets outside
the range of that method.
