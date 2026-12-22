---
name: theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints
desc: |
  The full list of live incoming words at a uniform
  positive endpoint approaches its ternary Haar law in
  total variation. Even this entire count fails to supply
  the uniform bound together with the two payments.
tags: []
sources: []
id: L14119
statement: |
  For positive shortcut T a parity word is live if
  every nonempty prefix has multiplier above one.
  List all live words, including the empty word,
  admitted at z by the terminal congruence of L9024.
  Keep all visits with multiplicity. The law of this
  full list at a uniform positive endpoint through X
  is within O(X^(-1/64)) in total variation of its
  ternary Haar law. The lists are finite at every
  positive integer and almost surely under Haar.
  No constant C gives (8/5)^N <= C max(H(z),R_W,O_W)
  for all positive realizations of live words W, where
  H counts the listed words, N is the primitive factor
  count and R_W,O_W are the complete payments of L9019.
  Thus the global hypothesis of L9026 fails even for
  this enlargement of distinct ancestry. [map: shortcut T]
status: proved
tier: 0
depends_on: [L9019, L9024, L9025]
created: 2026-12-19T13:25:20Z
updated: 2026-12-19T22:09:17Z
---

# theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L14119_live_words_at_positive_endpoints/_proof|_proof]]: Count distinct endpoints after a long path by the size
of a short image. Select an endpoint with few live words.

***

**Even counting every incoming live word separately
cannot make the global inequality in
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|L9026]]
hold.** Its conditional implication remains valid.

## The endpoint law

Use $T(2v)=v$, $T(2v+1)=3v+2$. A word is live if
$3^j>2^i$ at every positive prefix length $i$ with
$j$ odd departures. For the affine map
$(3^h x+B_W)/2^l$ of a word $W$ of length $l$, list
$W$ at $z$ if it is live and
$$
                  2^l z\equiv B_W\pmod{3^h}.
$$
Order the list by length and then lexicographically,
including the empty word. Write $H(z)$ for its size.

At every positive integer $z$ this is a finite list
of actual incoming words. Different visits from the
same source count separately. The list is also finite
almost surely for normalized Haar measure on $\mathbb Z_3$.
At a uniform integer $1\le z\le X$ the full list law
differs in total variation from its Haar law by
$O(X^{-1/64})$. This controls event probabilities.
It gives no such comparison for unbounded moments.

## Consequence

Take the primitive factor count $N$ and the two
complete payments $R_W,O_W$ of
[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_index|L9019]].
Over positive realizations of finite live words,
$$
             \sup_{W,z}
             \frac{(8/5)^N}{\max(H(z),R_W,O_W)}=\infty.
$$
Thus replacing $H$ by the number of distinct positive
live ancestors, including $z$, also fails.

## Roadmap

The endpoint
is allowed to vary over its whole class. This does not
address the least endpoint problem in
[[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|L9005]].

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_index|L9019]]
defines the two complete payments $R_W$ and $O_W$.
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|L9024]]
bounds the Haar tail and truncated count.
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025]]
supplies the words with both payments small.
