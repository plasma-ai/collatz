---
name: theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_proof
desc: |
  Proof of L195: the window-calculus identities behind the fresh
  evaluator (endpoint identity by induction, schedule exactness from
  the defining inequalities, symbolic-sign soundness from integer
  power comparison), and the finite cross-check against the
  canonical evaluator that instantiates the claim.
tags: []
sources: []
created: 2026-07-24T02:35:00Z
updated: 2026-10-07T20:41:36Z
---

# theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_proof

[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|..]]

***

Throughout, T(n) = (3n+1)/2 for odd n, n/2 for even n, and q = 3.
The claim is a finite, machine-checkable proposition — agreement of
two evaluators on a fixed battery plus per-window integer identities
— so the proof has two parts: the identities that make the fresh
evaluator's outputs well-defined exact quantities (so that
"match-exact" is meaningful), and the exhaustive check itself.

## 1. The endpoint identity

**Lemma.** Let x_0, ..., x_k be a T-window and o the number of odd
values among x_0, ..., x_{k-1}. Then 2^k x_k = 3^o x_0 + cp with an
integer cp >= 0, and cp is determined by the window.

*Proof.* Induction on k. At k = 0 take cp = 0. For the step: if x_j
is even, x_{j+1} = x_j / 2, so 2^{j+1} x_{j+1} = 2^j x_j and the
accumulated identity is unchanged (o and cp unchanged). If x_j is
odd, x_{j+1} = (3 x_j + 1)/2, so 2^{j+1} x_{j+1} = 3 (2^j x_j) +
2^j; substituting the inductive identity 2^j x_j = 3^{o_j} x_0 +
cp_j multiplies both terms by 3 and adds 2^j to the remainder, so
cp_{j+1} = 3 cp_j + 2^j >= 0 whenever cp_j >= 0; hence cp >= 0. QED

The fresh evaluator computes o by counting '1' letters of the parity
word and cp by the subtraction cp = 2^k x_k - 3^o x_0; the lemma
says this subtraction is the accumulated remainder, so it is >= 0
when o is counted correctly. The sign alone does not certify o (an
undercount by one leaves cp + 2 * 3^{o-1} x_0 > 0), but with cp fixed
the identity 2^k x_k = 3^{o'} x_0 + cp holds for exactly one o' —
which is why asserting the identity per window with an independently
counted o ties the parity-word route to a direct odd-count. The
canonical evaluator counts odd steps directly and carries no
remainder; the evidence asserts the identity using the CANONICAL
side's o, so a discrepancy in either the word or the count on any
compared window would surface as a sign violation or a mismatch.

## 2. Schedule exactness

s1 with rate c = p'/q' is defined as k(x) = floor(c log2 x). For
x >= 1, floor(c log2 x) is the largest K >= 0 with K <= c log2 x,
i.e. with Kq' <= p' log2 x, i.e. with 2^{Kq'} <= x^{p'} — a pure
integer comparison. The evaluator computes K by starting from the
bit-length guess floor(p' floor(log2 x) / q') and adjusting until
the two defining inequalities 2^{Kq'} <= x^{p'} < 2^{(K+1)q'} both
hold; the adjustment terminates because the guess is within a
bounded distance of the answer, and the final assertion of both
inequalities makes the result unconditionally correct. The evidence
additionally confirms agreement with brute-force search at four
rates over a deterministic sweep. s2 (k = c nu2(x+1)) and s2a
(k = a + c nu2(x+1)) are schedules here only when a and c are
nonnegative integers, which makes every window length a nonnegative
integer. They are single nu2 reads; their degeneracy behavior (k = 0
on every even x for s2; window pinned to a on nu2(x+1) = 0 members
for s2a) is spot-asserted because the door's bar verdicts consume
exactly those facts. The committed checks use c in {1, 7} for s2 and
(a,c) in {(3,1),(6,2)} for s2a.

## 3. Symbolic L3 arithmetic

Quantities a + b L3 (a, b rational, L3 = log2 3) are ordered
exactly: for b != 0, sign(a + b L3) reduces to comparing L3 with the
rational -a/b, and L3 > p/q <=> 3^q > 2^p — an integer comparison,
guarded by a fail-loud size cap so no comparison silently
overflows. The enclosure 84/53 < L3 < 485/306 is re-proved from
2^84 < 3^53 and 3^306 < 2^485 at every run; in particular L3 > 1.
No float participates in any sign decision. Likewise, no float
participates in a window-data or schedule calculation. This
exact-calculus assertion does not cover corpus selection: the random
leg below reproducibly uses one MT19937 binary-float comparison to
choose each start's parity.

## 4. The cross-check

With the outputs well-defined, the claim is instantiated by
exhaustive comparison. The canonical evaluator is L167's, imported
at run time from its evidence home — never copied, so the two code
paths remain independent artifacts whose agreement is informative.
The battery:

- **Random leg.** 400 window draws from MT19937 with seed 20260713
  (members at six scales: a random value of 8, 16, 30, 60, 120 or 200
  bits with the next bit and the low bit set, so bit lengths 9 to
  201, then optionally bumped even by the binary-float comparison
  `rng.random() < 0.5`; lengths 1..64; m drawn from {0, 2, 4}). Thus
  corpus membership, including the asserted count, is float-selected
  but seed-pinned and reproducible. The guard `1 in orbit(x0,k)`
  skips 29 draws whose orbit touches 1: 16 end at 1, where the
  endpoint read u = x - 1 vanishes and nu2(0) is undefined, while 13
  end at 2 with every endpoint read defined but are conservatively
  excluded by the same guard. A skipped window is excluded from the
  comparison, never asserted (371 windows remain and are all
  compared). On every compared window the four fields (o, D per
  U_PRIMARY, h0, h1) agree exactly, and the endpoint identity of
  section 1 holds with the canonical o.
- **Family leg.** The four kill families of L167's certificate at
  t in {40, 90, 185}, w in {0, 1, 5, 2^40 + 3}, window lengths
  {1, 7, floor(t/2), t - 3} — 192 windows, lengths to 182, members
  to 2^230: the windows the door's bar verdicts actually read. All
  match exactly. The jump-x member is built at one wt per t,
  independent of w, so its 12 windows recur at each w: the 192
  comparisons cover 156 distinct windows.

Both counts (371, 192) and both reach maxima are asserted, so the
battery cannot silently shrink. Since both evaluators are
deterministic total functions of (x_0, k, m), the agreement is a
reproducible fact of the two code artifacts, re-established on every
run — which is the mechanical-gate duty discharged: the door's
verdict rows consume this instrument's compared data as provenance,
and the instrument is pinned to the kill's own evaluator on the
operative finite battery. This proves no universal correctness claim
for untested windows. QED
