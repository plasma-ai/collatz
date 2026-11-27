---
name: theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent
desc: "Fixed entry, interior and exit words give ordinary half-period descent on three explicit classes of actual paired source returns."
tags: []
sources: []
id: L10623
statement: |
  Let b be a positive odd integer and let x be one positive odd integer
  3x+b cycle with ORIGINAL primitive odd period 2v and exponent total 2a.
  Suppose its actual half-pairing starts at (8Y+b,Y) and follows a cyclic
  word sigma of the paired returns A,B,C specified in Conventions, with an
  odd number of physical strand exchanges, returning to the starting pair
  with its strands exchanged. Suppose either sigma uses only A,B, or only
  A,C, or uses A,B,C with every C immediately followed cyclically by B.
  Then the fixed packet substitutions in the proof construct a positive
  odd integer 3x+b cycle of counts (v,a), with every exact exponent and the
  full seam proved, and primitive odd period at most v. For b=1 and a
  nontrivial source the target is nontrivial, hence strictly below the
  original source in lexicographic primitive-odd-period/maximum rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10623_buffered_paired_return_descent/_proof|_proof]]: Exact buffered word identities, denominator cancellation from one ordinary source, and strict descent from its original primitive period.

***

## Conventions and scope

An exponent word $w=(w_0,\ldots,w_{k-1})$ means
$2^{w_i}x_{i+1}=3x_i+b$, with all $w_i\ge1$ exact. Its carry and
unit-forcing affine map are

$$
C(w)=\sum_{i=0}^{k-1}3^{k-1-i}2^{\sum_{j<i}w_j},\qquad
L_w(z)=\frac{3^kz+C(w)}{2^{\sum w}}.
$$

At an ordered boundary $(8Y+b,Y)$ each return follows the two words
in this table and ends at $(F_b(Y),8F_b(Y)+b)$. Subsequent returns
interchange the physical strands. The words are chronological.

| Return | Word from the heavy coordinate | Word from the light coordinate | $F_b(Y)$ | Half counts |
| --- | --- | --- | --- | --- |
| $A$ | $(2,1,2,1,2,3,1,3,1,1,2,1)$ | $(1,1,1,1,1,2,2,1,1,1,1,1)$ | $(531441Y+607537b)/131072$ | $(12,17)$ |
| $B$ | $(2,1,2,1,3,1,1,3,4,1)$ | $(1,1,1,1,2,2,1,2,1,1)$ | $(59049Y+70025b)/65536$ | $(10,16)$ |
| $C$ | $(2,1,2,1,7)$ | $(1,1,1,1,3)$ | $(243Y+83b)/1024$ | $(5,10)$ |

The hypothesis concerns two simultaneous length-$v$ paths of the SAME
primitive source, separated by $v$ actual phases. Their concatenation
is its full exponent word. It is not a pair of unrelated paths, a
source repetition, or a requirement imposed only on a rational orbit.
Both normalized source quotient admissions are retained by requiring
the entire ordinary source when $b=1$.

## Significance and standing

The [proof](_proof.md) includes a common affine chart, entry and exit
words, all intermediate target phases, its conductor and the original
rank comparison. The native fixtures show that the grammar has complete
closed examples, but their nonunit rational conductors remain nonunit.
They are not ordinary counterexamples or ordinary existence proofs.

Tier 0: author-recorded, without independent whole-statement review.
This is a conditional class descent, not a proof of L526. No uniform
source-shape supplier is assumed or established.

[[research/g0_cycles/higher_support_literal_descent/paired_return_packets/_index|The packet sketch keeps the uncovered source patterns and coprime-total branch explicit]].
[[research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/_index|The fixed evidence reconstructs all words, seams, conductors and controls]].
From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/paired_return_packets/evidence/main.py`.

## Roadmap

The stated conditional theorem has no open clause. Extending its actual
source grammar or supplying a different lower return outside it is open
in the linked sketch.
