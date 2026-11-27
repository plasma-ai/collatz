---
name: theory/g0_cycles/L12665_native_joint_pair_selector/_refutation
desc: "A primitive 15601-row native source defeats the complete fixed pair family combining size, a literal row and residue. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12665_native_joint_pair_selector/_refutation

***

The exact word is the `pair15601` entry of the shared
`evidence/assets/words.json`. The shared replay reconstructs the word's
entire literal native cycle, including its closing row and every paid
quotient. It gives K=15601,A=24727,G=1,q=6475. Since gcd(K,A)=1 the
word is primitive.

Exactly one unordered pair has stripped difference below 48c. It has
quotient indices 0,6473, original phases 0,15596, and preceding depths
2,2. Its exact valuations are v2=1,v3=2, and its stripped difference d
satisfies

    46.688 c < d < 46.689 c,   d*c^(-1)=19 mod48.

It fails all three alternatives. Every other pair has d>=48c and
therefore fails them as well. No equal quotient is used.

For completeness, the checker enumerates residue classes modulo 2^a3^b
until every class is a singleton. Inside each sorted class it examines
all gaps below 48c*2^a3^b, retaining those with exact valuations (a,b).
Every qualifying pair is visited at its unique exact-valuation node.
The scan is checked against all pairs on two 306-row words, then used
on the retained word. A minimum alone would not establish the residue
part; the complete threshold cover does.

As additional finite tests, all two-quotient sums, including repeated
indices, have stripped minimum between 411c and 412c. The explicit
balanced triple u_6466+u_6474-2u_6459 instead strips to a value strictly
between 0.04696c and 0.04697c. These statements concern the same source.
The triple supplies a repair of this one native witness, not a selector
for arbitrary ordinary sources.

The word, algorithm, covering justification and full replay command are
in [[research/g0_cycles/normalized_quotient_coupling/evidence/_index|the
shared evidence account]]. No finite census is used to infer an ordinary
cycle exclusion.
