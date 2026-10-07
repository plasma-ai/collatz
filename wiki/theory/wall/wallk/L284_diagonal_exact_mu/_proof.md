---
name: theory/wall/wallk/L284_diagonal_exact_mu/_proof
desc: |
  Proof of L284 (diagonal exact mu): the composition count pins the
  cell to the all-ones word, the geometric telescope evaluates its
  rho, the unrolled margin identity forces v_0 and realizes the
  1-loop chain at c = -1, entry-letter parity (or direct evaluation
  of the forced v_0) empties the +1 diagonal, and two lines of
  algebra give both ladder-rung forms.
tags: []
sources: []
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T20:13:07Z
---

# theory/wall/wallk/L284_diagonal_exact_mu/_proof

[[theory/wall/wallk/L284_diagonal_exact_mu/_index|..]]

***

Notation as on the claim page: orbit-order INTO-1 chains
v_0 -> ... -> v_r = 1 with letters e_t >= 1 and steps
3 v_{t-1} + c = 2^(e_t) v_t; S_t = e_1 + ... + e_t, E = S_r;
rho(w) = sum_{t=1..r} 3^(r-t) 2^(S_{t-1}).

**The margin identity, unrolled.** Every step is the integer
relation 3 v_{t-1} + c = 2^(e_t) v_t. Unroll from t = r down to
t = 1: multiply the accumulated relation by 3 at each substitution
and absorb one power of 2. Concretely, by downward induction on t,
3^(r-t+1) v_{t-1} + c sum_{j=t..r} 3^(r-j) 2^(S_{j-1} - S_{t-1})
= 2^(E - S_{t-1}); at t = 1 (S_0 = 0) this is

    3^r v_0 + c rho(w) = 2^E.

(The same unrolling in suffix form is the identity of
[[theory/wall/wallk/L223_ola1_face_identification/_index|L223]] (I); it is
re-derived here to keep the page self-contained.) The identity is
linear in v_0, so a word determines its realizing start:
v_0 = (2^E - c rho)/3^r, and a word admits at most one realizing
chain -- claim (ii).

**(i) The c = -1 diagonal.** Letters satisfy e_t >= 1 always: for
odd v both 3v + 1 and 3v - 1 are even. A depth-r word with budget
E = r is therefore a composition of r into r parts each >= 1, and
the only such composition is all parts equal to 1: the cell
contains at most the all-ones word. Its rho telescopes
geometrically:

    rho(all-ones) = sum_{t=1..r} 3^(r-t) 2^(t-1) = 3^r - 2^r,

since (3 - 2) sum_{t=1..r} 3^(r-t) 2^(t-1) telescopes term by term
to 3^r - 2^r. Realization at c = -1: v_0 = 1 gives
3*1 - 1 = 2 = 2^1 * 1, so every step is the 1-loop step with
letter 1; the chain is constant at 1, has depth r, budget r, and
ends at 1. Margin check: 3^r * 1 - (3^r - 2^r) = 2^r = 2^E. The
cell is nonempty with exactly one word, so
mu_-(r, r) = 3^r - 2^r. QED (i), (ii).

**(iii) The c = +1 diagonal is empty.** The all-ones word at
c = +1 would need v_0 = (2^r - (3^r - 2^r))/3^r =
(2^(r+1) - 3^r)/3^r: at r = 1 this is 1/3, not an integer; for
r >= 2, 3^r > 2^(r+1) (true at r = 2, 9 > 8, and the ratio 3/2
per step preserves it), so v_0 would be negative. No realization
exists, and by the composition count no other word inhabits the
cell. Equivalent parity face: an anchor-entry step
3 v_{r-1} + 1 = 2^(e_r) with v_{r-1} odd forces 2^(e_r) == 1
mod 3, i.e. e_r even (2 has order 2 mod 3) -- the entry letter at
c = +1 is always even, and the all-ones word needs entry letter 1.
This is the depth-1 case of the entry-letter parity theorem
(exhibit E2 of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]]): the
+-1 diagonal pair, one-word-realized against empty, is that one-bit
sign read surfacing as a per-cell census fact. QED (iii).

**(iv) The ladder rung.** Both forms are the same integer identity:

    3 (3^r - 2^r) + 2^r = 3^(r+1) - 2^(r+1) = 3^r + 2 (3^r - 2^r).

Word-extension reading: appending letter 1 at the anchor end of the
all-ones word multiplies every generation term of rho by 3 and
appends the new low term 2^E = 2^r (append form); prepending at the
far end adds the new top term 3^r and doubles every existing term
(prepend form; this is the depth-floor case of the channel append
recursion R -> 2^e R + 3^(i-1) identified on
[[theory/wall/wallk/L263_ola3_termwise_identification/_index|L263]]). Both
extensions
carry the all-ones word of depth r to the all-ones word of depth
r + 1, so the rung is exact on the diagonal mu values. QED (iv).

**Why this cannot extend beyond the diagonal for free.** The
argument's engine is the composition count: E = r pins every letter
to its floor. One budget unit above the diagonal (E = r + 1) the
cell already contains r words as compositions, realization becomes
a genuine constraint, and no closed form is claimed: the minimum is
a table entry. Further off the diagonal, the evidence's (2, 10)
replay shows the two signs' minima differing (11 vs 7) with
distinct witness words. A closed
form there needs new structure; the door records the lead.
