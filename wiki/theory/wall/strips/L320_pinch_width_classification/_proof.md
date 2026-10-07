---
name: theory/wall/strips/L320_pinch_width_classification/_proof
desc: |
  Proof of L320: the gamma-reduction by direct computation of step
  increments; branching collapsed to 3^q <= 2^{2p}; below-L3
  finiteness by unique representatives against Kronecker density;
  the width-L3 stratum identified with the slope-1/L3 mechanical
  words at window length 1; positive entropy above by continuation
  and the Weyl choice-arc count, on the load-bearing (L3/2, 1]
  scope.
tags: []
sources: []
created: 2026-07-24T06:50:00Z
updated: 2026-10-07T20:11:46Z
---

# theory/wall/strips/L320_pinch_width_classification/_proof

[[theory/wall/strips/L320_pinch_width_classification/_index|..]]

***

Notation as on the claim card: parity words w_k of T_s-orbits,
O_k ones among w_0..w_{k-1}, L3 = log2 3, delta_k = O_k L3 - k,
strip at phase c and half-width B the condition
delta_k in [c - B, c + B] for all k, width = 2B, beta = L3 - 1 in
(0, 1). Irrationality of beta: 3^a = 2^b is impossible for positive
integers (left side odd), so L3 and beta are irrational.

## 1. Gamma-reduction (the setting lemma)

Let W be an infinite word with delta_k in [c - B, c + B] for all k.
If W had finitely many 1s or finitely many 0s then delta_k -> -inf
or +inf respectively (each 0 adds -1, each 1 adds +beta > 0 net of
its step), leaving every strip: W has infinitely many of both. Let
t_i = (position of the i-th 1) + 1 and gamma_i = delta_{t_i}. Then:

(a) gamma_{i+1} = gamma_i + beta - e_i, where e_i in Z_{>=0} is the
length of the 0-run between the i-th and (i+1)-th 1s — direct from
the step increments (+beta net at a 1, -1 at each 0).

(b) gamma_i in I := [c - B + beta, c + B] for all i: the upper end
is the strip constraint at time t_i; the lower end because the
pre-odd value gamma_i - beta >= c - B is also a delta value.
Conversely ANY sequence (gamma_i) in I with
gamma_{i+1} = gamma_i + beta - e_i, e_i in Z_{>=0}, yields an
in-strip word: the interior even-run values descend from gamma_i to
gamma_{i+1} - beta >= c - B, so they stay in the strip
automatically.

(c) gamma_i mod 1 = gamma_1 + (i - 1) beta (mod 1) —
path-independent, since e_i is an integer.

So the strip language at phase c is exactly the symbolic dynamics
of choosing, at each step of the rotation by beta, a representative
of one fixed rotation orbit inside a window I of length
|I| = 2B - beta: an Ostrowski-odometer picture. QED.

## 2. Clause (a): the branch certificate

A state (k, O) admits both letters iff both children satisfy the
strip test at time k + 1. For rational B = p/q at phase 0 the two
integer tests intersect in a nonempty O-range iff
3^q <= 2^{2p} — a single integer comparison, equivalent to
B >= L3/2, i.e. width >= L3.

For a general phase c the test in real form: a state of value
d = delta_k has the child 0 iff d - 1 >= c - B and the child 1 iff
d + beta <= c + B, so it has two children iff d lies in
J = [c - B + 1, c + B - beta], of length 2B - L3, and at least one
child whenever J is nonempty. Below L3, J is empty: no state
branches at any phase. At width L3 (B irrational), J is the one
point c - B + 1 and the state values O L3 - k form a countable set,
so a branch occurs at only countably many phases (none at c = 0,
where it would need 3^{2O+1} = 2^{2k+2}). Above L3, a branch is
reached at every phase with |c| <= B (those whose strip holds
delta_0 = 0): follow any path, which never dies. If it met no
branch, each 1 would be taken at a value p in [c - B, c - B + 1)
(a value in J branches), and the next run starts at p + beta,
which lies in J whenever p lies in [c - B + 1 - beta,
c + B - 2 beta], an interval meeting [c - B, c - B + 1) in positive
length. The value p after a ones is the representative in
[c - B, c - B + 1) of a beta mod 1, dense by KRONECKER, so some p
lands there: contradiction.

The evidence checks the certificate on both sides of the threshold
(B in {3/4, 25/32} below; {51/64, 13/16, 1} above) and the
equivalence of the collapse. QED.

## 3. Clause (b): width < L3 forces a finite language

Suppose W is an infinite in-strip word at phase c with
2B - beta < 1. By the reduction, gamma_i is a representative in I
(|I| < 1) of the rotation value gamma_1 + (i - 1) beta mod 1. A
representative in an interval of length < 1 is unique WHEN IT
EXISTS, and it exists only when the rotation value falls in the
mod-1 image of I, a set of measure |I| < 1. Since beta is
irrational, by KRONECKER the rotation orbit is dense mod 1 and
enters the open complement of that image: at that index no valid
gamma_i exists — the word has already left the strip,
contradicting infiniteness. Width < L3 means 2B - beta < 1, so the
language is finite for every phase; in particular the sub-L3 shell
is closed at the word level for integers, 2-adics, and both signs
(emptiness of all realizations at once). QED.

## 4. Clause (c): the width-L3 boundary stratum

At width exactly L3, |I| = 1: a representative of each rotation
value always exists and is unique except where it hits an endpoint;
the two endpoints agree mod 1 and the orbit is injective mod 1
(beta irrational), so at most one index per phase is ambiguous, and
only at countably many phases. Per phase this yields a unique
infinite word at all but countably many phases and two at the
others — precisely the mechanical (Sturmian) words of slope 1/L3 at
that intercept: the choice sequence e_i is the return-word coding
of the rotation by beta with a window of length exactly 1, which is
the standard mechanical-word presentation. The two words of an
exceptional phase part at the one state of value c - B + 1
(section 2) as u10v and u01v, both continuations reaching the value
c + B - 1 two steps later: the lower and upper mechanical words.
The boundary stratum equals the slope-1/L3 mechanical family. QED.

## 5. Clause (d): positive entropy above L3

Let B be rational in (L3/2, 1], so |I| = 2B - beta > 1.

(Continuation from everywhere.) For any gamma in I the real
interval [gamma + beta - B, gamma + B] has length |I| > 1 and upper
end >= beta > 0, so it contains a nonnegative integer e: every
finite gamma-path extends to an infinite one. (This part is
scope-free: it needs only |I| > 1, i.e. width > L3.)

(Choice arc.) For B <= 1, exactly two nonnegative-e representatives
exist iff v := gamma + beta lies in A = [beta + 1 - B, B], an
interval of length 2B - L3 > 0; for B < 1 membership of the real v
in A equals membership of v mod 1 in the arc A (the shifted copy
A + 1 is out of v's range). This is where the scope is
load-bearing: for B > 1 the identification of the real test with a
single mod-1 arc fails, and the formula below is FALSE at B = 2
(it gives 1.524, above the trivial ceiling h <= 1 and the exact DP
value h(2) = 0.750).

(Counting.) By reduction-(c) the choice TIMES are path-independent,
and by WEYL equidistribution they have density 2B - L3 among odd
steps; each choice doubles the word count and both branches extend
forever by continuation; in-strip words with i odd steps have
length within +-B of i L3. Hence

    h(B) >= (2B - L3)/L3 > 0   for rational B in (L3/2, 1].

The exact DP counts measure h(51/64) = 0.00550 against bound
0.00554 and h(1) = 0.26200 against bound 0.26186 — the bound is
empirically exact on the scope; only >= is claimed. QED.

## Classical imports and controls

Kronecker (density of an irrational rotation orbit, clause (b)) and
Weyl (equidistribution, clause (d)) are consumed as classical
theorems; irrationality of beta is certified by parity above;
mechanical/Sturmian words enter by definition in clause (c). The
machine evidence exercises all four clauses with exact integer
arithmetic in every verdict path — forced-run and DP-census deaths
below threshold, the branch certificates, exact word counts and
entropy slopes on the scope with the out-of-scope failure exhibited
at B = 2, the mechanical boundary word realized and its
strict-strip escape, plus negative controls poisoning each checker.
The 3n-1 cycle words are outside every strip (the C5 word (110)^inf
drifts +2 L3 - 3 per period, positive by 3^2 > 2^3), so the
classification meets no twin witness.
