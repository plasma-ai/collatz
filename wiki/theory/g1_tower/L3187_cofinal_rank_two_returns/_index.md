---
name: theory/g1_tower/L3187_cofinal_rank_two_returns
desc: A nonrational formal series has cofinally many rank-two evaluation images at cutoffs below twice the degree.
tags: []
sources: []
id: L3187
statement: |
  Let f be a formal power series over Q, theta a nonzero rational, and N_n an increasing
  integer sequence with n<N_n and N_(n+1)<2n+3 for all sufficiently large n.
  Let E_n consist of pairs (P,B) in Q[q]^2 with both degrees at most n
  and Pf-B divisible by q^N_n. If f is not rational, the image of E_n
  under (P,B) -> (P(theta),B(theta)) has rank two for cofinally many n.
  This applies to N_n=floor((19n+5)/10). It also applies to the carry
  series f=sum c_j q^j, c_j=2^E_j-2^E_(j-1), E_(-1)=0, of any infinite
  binary word with arbitrarily long finite runs of ones and infinitely
  many zeros, where E_j counts zeros before its j-th one, indexed from 0.
status: proved
tier: 0
lean: Collatz.L3187.claim
depends_on: []
created: 2026-10-26T18:10:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L3187_cofinal_rank_two_returns

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3187_cofinal_rank_two_returns/_proof|_proof]]: Reduced two-row modules and overlapping rational approximants prove cofinal rank-two return.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) supplies
an elementary polynomial-module construction and a consecutive-level argument.
The declaration named in the `lean:` field, `Collatz.L3187.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). It states every part of the claim,
the general cofinality statement, the cutoff `floor((19n+5)/10)` and the
carry series, and its proof replaces the reduced-basis construction by a
dimension count over the levels `M_N`. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded. No estimate for the height or spacing of the
rank-two returns is asserted.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/_index|prefix-selection sketch]]
uses this availability statement at recurrent deep anchors, including words
with shallow bursts. Nonrationality of the formal series does not assert
irrationality of its two-adic value.

## How to verify

Read the module update, its predictable-degree property, and the determinant
comparison in the proof. The conclusion is infinite and is not warranted by a
finite rank profile.

## Roadmap

There is no open obligation for the stated cofinality theorem. Quantitative
primitive height at these returns remains open in the linked sketch.
