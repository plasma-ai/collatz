---
name: theory/models_computation/L5822_ranked_inverse_budget
desc: A finite exact inverse query uses an original-threshold rank, with no separate bound on P depth, and agrees with the complete smaller-orbit union under the induction hypothesis.
tags: []
sources: []
id: L5822
statement: |
  Fix n>0, y>=0, and K>=0. For the literal S inverse
  branches P(y)=4y+2, U(y)=4y/3 when 3|y, and
  V(y)=(2y-1)/3 when y=2 mod 3, existence of a word
  with at most K letters from {U,V} ending at 0<=m<n
  is decided by this finite recursion: accept y<n;
  reject when (y+1)*2^K>n*3^K; otherwise recurse on
  P with the same K and on each legal U or V with K-1.
  On unaccepted, unpruned states the lexicographic
  natural rank (K,n*3^K-(y+1)*2^K) strictly decreases.
  If every m<n has a certified orbit to 0 and K_n is
  the largest number of o/u letters on those orbits
  before first zero, then this query at (n,y,K_n)
  accepts exactly the complete union of the orbits
  of 0,...,n-1. No universal claim that an arbitrary
  original's forward orbit meets an accepting query
  is made.
status: proved
tier: 0
lean: Collatz.L5822.claim
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L5822_ranked_inverse_budget

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5822_ranked_inverse_budget/_proof|_proof]]: A lower bound on inverse shrinkage yields a complete finite query and identifies its exact remaining global coverage gap.

[[theory/models_computation/L5822_ranked_inverse_budget/evidence/_index|evidence/]]: Independent exhaustive words, complete smaller-orbit unions and guarded infinite-family samples test the finite query.

***

The query accepts an ordinary integer endpoint immediately. It repairs
the restriction identified by
[[theory/models_computation/L5821_center_reset_obstruction/_index|L5821]]:
reaching a prescribed formal center is optional. The original $n$ stays
unchanged throughout the search, and every successful word is an exact
integer common-future certificate.

There is no independent cutoff on inverse length or the number of $P$
letters. The budget $K$ bounds only divisions by $3$ and may be chosen
arbitrarily large. The union of all these finite queries is the complete
inverse reserve. This mathematical completeness does not prove that the
forward orbit of every positive integer enters that reserve below its
original threshold.

## Standing and evidence

Author-recorded proof, tier 0. The declaration named in the `lean:`
field, `Collatz.L5822.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded. Run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5822_ranked_inverse_budget/evidence/main.py
```

The entry point compares the recursion with independent word enumeration
and with complete, justified smaller-orbit unions. It replays the required
small and large certificates and the growing packet tails.

## Roadmap

The finite query and its calibration have no remaining author proof gap.
A rule forcing a paying forward prefix for every unchanged original remains
open. The displayed rank belongs to one inverse query; forward steps can
start new queries and do not satisfy that rank.
