---
name: theory/wall/wallk/L263_ola3_termwise_identification
desc: |
  L263 (OLA-3 closed; identification/bookkeeping genre): the
  faces-only inventory increment IS the channel generation term --
  appending letter e at generation i sends rho -> 2^e rho + 3^(i-1),
  so the mass factor 3^theta 2^(-theta e) is the counting shadow of
  the rho placement ladder; kill-smallest = termwise minimum, exact;
  the critical bracket theta* in (407/1024, 408/1024) certified at
  2^-160; the inventory never reads c. Proved; formal-word algebra, no
  realizability claimed.
tags: []
sources: []
id: L263
statement: |
  Formal-word algebra over the even-letter alphabet: a depth-r
  FORMAL WORD is (e_1, ..., e_r) with letters from the menu
  {2, 4, 6, ...} filtered by the 2-of-3 sterility rule (L40, quoted
  as the menu's definition): in each consecutive triple
  {6t + 2, 6t + 4, 6t + 6} exactly one member is removed, and the
  PLACEMENT POLICY names which -- kill-smallest (survivors 6t + 4,
  6t + 6), kill-middle (6t + 2, 6t + 6), kill-largest (6t + 2,
  6t + 4). Placements are the running sums S_i = e_1 + ... + e_i
  (S_0 = 0, E = S_r); the CHANNEL OBJECT of a word is the integer
  rho built by the append recursion R -> 2^(e) R + 3^(i-1) (letter
  e appended at generation i). The FACES-ONLY INVENTORY weighs a
  word 3^(theta r) 2^(-theta E), i.e. each appended letter
  multiplies the weight by the per-generation mass factor
  3^theta 2^(-theta e). Then: (1) IDENTIFICATION (the genre of this
  claim is identification/bookkeeping, not new realizable content):
  the inventory increment IS the channel generation term --
  appending letter e at generation i sends rho -> 2^e rho + 3^(i-1),
  and in the finished word the generation-i term is
  3^(i-1) 2^(e_(i+1) + ... + e_r), so the inventory weight is the
  theta-shadow of the rho placement ladder; the closed forms in
  both orientations, suffix-placement
  rho = sum_i 3^(i-1) 2^(e_(i+1) + ... + e_r) and reversed-word
  prefix-placement rho = sum_(j=1..r) 3^(r-j) 2^(S'_(j-1)), S' the
  prefix sums of the reversed word, both equal the append recursion
  (one-line inductions; machine-exhibited on
  all 1554 formal words of depth <= 4 over letters {2, ..., 12});
  the menu <-> placement-gap bijection is exact: depth-r menu words
  of total E correspond to increasing placement sequences
  0 = S_0 < S_1 < ... < S_r = E with every gap in the menu (counted
  exhaustively at depth <= 4, E <= 40, by independent methods).
  (2) KILL-SMALLEST = TERMWISE MINIMUM, exact: the n-th smallest
  surviving letter under kill-smallest dominates the n-th under
  both alternatives at every n <= 66 (menus enumerated to letter
  <= 200), hence f_ks(z) <= min(f_k4(z), f_k6(z)) termwise on
  (0, 1), where f is the menu's generating function; all three
  closed forms are exact polynomial identities to degree 195:
  (1 - z^6) f_ks = z^4 + z^6, (1 - z^6) f_k4 = z^2 + z^6,
  (1 - z^6) f_k6 = z^2 + z^4. Consequently the generation factor
  M_menu(theta) = 3^theta f_menu(2^(-theta)) satisfies
  M_ks <= min(M_k4, M_k6) at every theta > 0. (3) CERTIFIED
  BRACKET, reproducing the bracket of L173 (quoted provenance) by
  independent certified arithmetic -- integer-interval brackets at
  precision 2^-160 via integer q-th roots, no floats:
  M_ks(407/1024) > 1 and M_ks(51/128) < 1 are both certified, so
  the critical exponent sits in theta* in (407/1024, 408/1024),
  one 1/1024-step wide; both alternative placements are
  SUPERCRITICAL at the bracket top and at 27/64
  (M_k4, M_k6 > 1 certified at both points) -- kill-smallest is
  the binding pessimal placement. (4) WALL-PROGRAM READING: the
  counting engine measures the placement inventory of exactly the
  channel object rho whose sign face c rho is the signed additive
  term of INTO-1 chains (the face identification
  3^m v_t + c rho_t = 2^(S_t) of L223); the inventory never reads
  c -- the sign face enters only through c rho residues, which the
  weight 3^(theta r) 2^(-theta E) integrates out. FENCES, part of
  the claim: the identification legs are formal-word algebra --
  the faces-only inventory is an upper-bound object by
  construction and NO realizability is claimed; machine exhibits
  hold at their stated caps; the bracket certificates hold at the
  stated precision, and nothing is claimed about theta* beyond the
  one-step bracket. FORWARD FENCE: this row identifies the
  faces-only inventory of L150 as its subject and never consumes
  L150's truth; any chain consuming THIS row to assert L150's own
  truth still requires L150 raised independently [map: wall
  program, formal-word algebra plus certified integer arithmetic;
  the shared tools package fixes the map definitions consumed via
  L223].
status: proved
tier: 0
depends_on: [L223]
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:45:14Z
---

# theory/wall/wallk/L263_ola3_termwise_identification

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L263_ola3_termwise_identification/_proof|_proof]]: Proof of L263: one-line inductions for both channel closed forms,
the increment-equals-generation-term identification with the
placement-gap bijection, the termwise-minimum argument via the
per-triple survivor table, the reduction of the three mass-factor
comparisons to certified integer-interval inequalities at 2^-160,
and the wall-program reading through the face identification of
L223.

[[theory/wall/wallk/L263_ola3_termwise_identification/evidence/_index|evidence/]]: Machine evidence for L263: the three menu closed forms as exact
polynomial identities to degree 195, the termwise-minimum letter
table to n = 66 with the per-triple survivor table, the
both-orientation channel closed forms on all 1554 formal words of
depth <= 4, the menu/placement-gap bijection counts by
independent methods, and the six certified bracket comparisons
at precision 2^-160.

***

**Significance.** This is a bookkeeping theorem, and saying so is
part of its content: it identifies two apparatuses rather than
proving new realizable mathematics. On one side sits a counting
engine -- the faces-only inventory that weighs a formal word
3^(theta r) 2^(-theta E) and prices its growth by the
per-generation mass factor. On the other side sits the wall
program's channel object rho, the c-free additive magnitude of
INTO-1 chains whose sign face c rho is the signed additive term
(the face identification of
[[theory/wall/wallk/L223_ola1_face_identification/_index|L223]]). The claim is
that the engine's increment is the channel's generation term,
letter for letter: the inventory is the theta-shadow of the rho
placement ladder, its menu words are exactly the placement-gap
sequences, and its worst-case placement policy (kill-smallest) is
the exact termwise minimum of the three. The payoff for the wall
program is the reading in clause (4): the critical-exponent
arithmetic around theta* -- including the certified one-step
bracket -- is a statement about sign-blind placement data, because
the inventory never reads c. A consumer wanting sign content
cannot get it from this engine; the sign face enters only through
c rho residues, which the inventory weight integrates out. The
identification also calibrates: any level-based delta claim priced
against the faces-only engine inherits the bracket and the
pessimal-placement fact from here. The forward fence is strict:
the faces-only inventory's own soundness as a bound (its id is
L150, another area's row) is quoted as the identification TARGET,
never consumed -- a chain that needs L150's truth must raise L150
independently.

**Conventions.** Everything here is formal-word algebra: words are
finite tuples of even letters from the sterility-filtered menu
(2-of-3 rule, L40 quoted as the menu's definition), and no chain
realizability -- no odd values, no map orbits -- is asserted
anywhere. The channel object rho is defined by the append
recursion R -> 2^(e) R + 3^(i-1); its two closed forms correspond
to reading the word in walk order versus orbit order, matching the
orientation conventions named on
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]] and
[[theory/wall/wallk/L223_ola1_face_identification/_index|L223]] -- on realized
INTO-1 chains this rho is the same object as L223's suffix rho_t.
Generating functions are formal power series with integer
coefficients; f_menu(z) = sum of z^e over menu letters; the
generation factor is M_menu(theta) = 3^theta f_menu(2^(-theta)),
strictly decreasing in theta, so M crosses 1 exactly once
(theta*). Certified arithmetic means integer-interval brackets:
3^(p/q) and 2^(p/q) are bracketed to width 2^-160 by integer q-th
roots, and an inequality is CERTIFIED only when the two intervals
separate.

**Scope.** Clauses (1) and (2) are exact at their stated caps
(1554 words at depth <= 4 for the exhibit; the inductions and
polynomial identities are unbounded -- degree 195 is the machine
truncation of an exact rational-function identity, and the
termwise domination at n <= 66 covers the menus to letter 200).
Clause (3) is a certified two-point comparison: it brackets theta*
one 1/1024-step wide and says nothing else about it. Clause (4) is
a reading of clauses (1)-(3) through the face identification of
L223, which this claim consumes as premise; it asserts
sign-blindness of the INVENTORY only -- not of any object that
reads c rho residues directly. The claim never asserts the
faces-only bound itself (L150), the bracket's original derivation
(L173), or the sterility rule's proof (L40); the latter two are
quoted provenance and menu definition, cited in prose only.

**Area frame.** [[theory/wall/_index|The wall chapter's one-port doctrine
gains a counting-side face here: the faces-only inventory's
increment is identified letter-for-letter with the channel object
rho's generation term, and the inventory never reads c — so the
critical-exponent arithmetic is sign-blind placement data, and a
consumer wanting sign content cannot get it from this engine]].

**Standing.** Proved (see
[[theory/wall/wallk/L263_ola3_termwise_identification/_proof|_proof]]); as
an identification the claim carries no open residual of its own --
its forward fence is a fence, not a door. Machine evidence green
in quick and full modes: the three polynomial identities to degree
195, the termwise-minimum table to n = 66, the both-orientation
closed forms on all 1554 words of depth <= 4, the placement-gap
bijection counts at depth <= 4 and E <= 40, and the six
certified bracket comparisons at precision 2^-160 (both endpoints
for kill-smallest; both alternatives supercritical at the bracket
top and at 27/64) -- exact integer and rational arithmetic
throughout. The grade is the author's (tier 0). On 2026-10-07 the
statement's clause (1) was corrected in two index slips, against its
own append recursion, `_proof.md` section 1 and the evidence's
`rho_recursion`, `rho_suffix_form` and `rho_prefix_form_reversed`:
the generation term, from "appends 3^(i-1) 2^(S_(i-1)) to rho" to
"sends rho -> 2^e rho + 3^(i-1)", the generation-i term carrying
2^(e_(i+1) + ... + e_r) in the finished word (word (2, 4) gives 19,
not 13); and the reversed-word prefix form, from
sum_j 3^(r-1-j) 2^(S_(j-1)) to sum_(j=1..r) 3^(r-j) 2^(S'_(j-1)),
S' the prefix sums of the reversed word.

## Roadmap

Closed -- nothing open; an identification/bookkeeping claim with no
residual of its own, whose forward fence is a fence, not a door.

- [x] Proved: both channel closed forms, the increment =
  generation-term identification, and the menu <-> placement-gap
  bijection, exact; kill-smallest is the exact termwise minimum of
  the three placement policies.
- [x] The critical bracket theta* in (407/1024, 408/1024) certified
  at precision 2^-160 by integer-interval arithmetic, both
  alternatives supercritical at the bracket top and at 27/64.
- [x] Machine evidence green in quick and full modes; the grade is
  the author's (tier 0).
