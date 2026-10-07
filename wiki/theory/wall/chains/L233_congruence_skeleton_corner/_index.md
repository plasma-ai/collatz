---
name: theory/wall/chains/L233_congruence_skeleton_corner
desc: |
  L233 (the blocked corner is congruence-skeleton-forced): the
  completion-congruence cascade (backward letter parities forced
  by the v mod 3^k trajectory) kills every strictly-undercutting
  word in the corner class, t-free; the unique survivor is the
  fixed tail (1, 8, 26) at cost frontier R* = 527 2^{2t} + 27.
  Pairing law: the residue match is the negated twin pairing at
  depth exactly 2t (pole reflection +-3^{-1} mod 2^{2t}).
  Addendum: the margin-Collatz lemma. Proved; map: Syracuse q = 3.
tags: []
sources: []
id: L233
statement: |
  CONVENTIONS (fixed for the whole statement). Work at q = 3, sign
  c in {+1, -1}, under the full-extraction odd map x ->
  (3x + c)/2^{v_2(3x+c)} (c = +1 is the Syracuse block map; the
  shared tools package fixes the definitions). Chains are INTO-1:
  v_0 -> ... -> v_r = 1 on odd positive integers; words are
  ORBIT-ordered (e_0 applies to v_0), E = sum e_i; rho =
  sum_i 3^{r-1-i} 2^{E_{i-1}} (prefix sums E_{i-1}, E_{-1} = 0)
  never reads the last letter; the margin identity is 2^E -
  3^r v_0 = c rho. THE CORNER FAMILY (t >= 1): the source class
  (4, 2t + 8, -1) carries the 1-loop-riding word (2t+5, 1, 1, 1)
  with rho = 608 2^{2t} + 27, minimal in its source residue class
  (per-residue minimality is known for t <= 3 only -- a loud
  fence, cf. L214); the +1 partner word (2t, 1, 8, 26) at
  (4, 2t + 35, +1) has R* = 527 2^{2t} + 27; the undercut gap is
  608 - 527 = 81 = 3^4, one step of the offset lattice 3^4 2^{2t}.
  Both chains are realized for EVERY t >= 1 with 81 v =
  2^{2t+8} + 608 2^{2t} + 27 and 81 v_0 = 2^{2t+35} -
  527 2^{2t} - 27. THEOREM 1 (the skeleton derives the tail,
  t-FREE). Backward from the root 1 at c = +1, each step v' =
  (2^e v - 1)/3 forces the letter's PARITY from v mod 3 (v == 1:
  e even; v == 2: e odd; v == 0: leaf, no odd preimage), so the
  depth-k parities are determined by the v mod 3^k trajectory: a
  pure congruence cascade. The class restriction pins e_0 >= 2t
  only (y_0 == v_0 mod 2^{2t} iff the first letter is >= 2t, by
  the coordinate identity); writing e_0 = 2t + d, strict undercut
  of R* requires 2^d (2^{e_1+e_2} + 3 2^{e_1} + 9) < 527, hence
  d <= 4 (minimum tail cost 19): the undercut region is FINITE
  and t-free. Over every d in 0..4 and every tail of sum 35 - d
  in the undercut region, the cascade plus the terminal parity
  demand on e_0 (parity d mod 2, t-free) kills ALL words: no
  strictly-R*-undercutting word in the class survives, at any t.
  At the cost frontier itself, enumerating all 561 tails of sum
  35 in exact cost order under the cascade plus the terminal
  demand e_0 EVEN, the FIRST SURVIVOR is exactly (1, 8, 26) at
  cost 527 -- and its terminal demand is e_0 even, matching e_0 =
  2t for all t simultaneously, which is why the family's tail is
  t-independent. Independent full enumeration at t <= 3 confirms:
  no realizable INTO-1 word at (4, 2t + 35, +1) has rho below R*
  within the partner's y_0 residue class mod 2^{2t}. THEOREM 2
  (pairing law: the residue match is the pole reflection). For
  every t >= 1: v_2(v + v_0) = 2t EXACTLY and v_2(v_0 - v) = 1
  (81(v + v_0) = 2^{2t}(337 + 2^{35}) with 337 odd; 81(v_0 - v) =
  2^{2t}(2^{35} - 1391) - 54 with v_2(54) = 1). Equivalently
  81 v == +27 and 81 v_0 == -27 mod 2^{2t}, i.e. v == +3^{-1} and
  v_0 == -3^{-1} mod 2^{2t}: the matched residues are REFLECTIONS
  through 0 -- the negated twin pairing read at finite 2-adic
  depth, which pole's inverse-of-3 the value approximates, to
  depth exactly 2t. The support is this statement's own algebra
  and its machine check; no coding-data involution stronger than
  stated is consumed. ADDENDUM (margin-Collatz lemma; general
  odd q >= 3). A trailing single-letter self-loop at the anchor 1
  exists iff q + c is a 2-power, and its letter is v_2(q + c)
  ((2^e - c)/q = 1 iff 2^e = q + c): the c = +1 admitting set is
  {q odd : q + 1 a 2-power} = {3, 7, 15, 31, ...} (the composite
  q = 15 included), the c = -1 set is {q : q - 1 a 2-power} =
  {3, 5, 9, 17, ...}; note |1 - p_{q,c}|_2 = |q + c|_2 -- the
  loop letter is the 2-adic distance from the anchor to the pole
  read as an exponent. GENERAL APPEND LAW: at a loop-admitting
  (q, c), appending the self-loop letter v_2(q + c) to any INTO-1
  word gives rho' = q rho + 2^E with v_0' = v_0 (the rho transform
  alone holds for any trailing letter); the margin s = c
  transforms by s' = (q s + 1)/2^{v_2(q+c)} and is a fixed point
  at every loop-admitting (q, c) precisely because 2^{v_2(q+c)} =
  q + c there. At q = 3 -- and only at q = 3 -- the margin map is
  the Collatz step itself ((3s+1)/2 at c = -1, E-shift 1; (3s+1)/4
  at c = +1, E-shift 2); interpretive fence: on INTO-1 chains
  s = c identically, so the margin map is only ever evaluated AT
  its fixed point -- the naming is structural, not dynamical.
  LADDER DATA AT THE FENCE (q = 3,
  r <= 5, E <= 16, letters <= 16): the <= direction mu_-(r+1,
  E+1) <= 3 mu_-(r, E) + 2^E (and mu_+ with E-shift 2) is PROVED
  on every pair by the append injection; equality (minima
  preservation) FAILS at every inexact census pair and its locus
  is OPEN (cf. L243's EQ-CHAR), with the two-sided census c = -1:
  21 of 41 pairs exact, c = +1: 9 of 34 exact as its first data.
  FENCES: both theorems quantify over this corner family only --
  the full cokernel characterization (all blocked classes) is
  open; source-side per-residue minimality is known only at
  t <= 3; the ladder counts are fence-bounded data, never a limit
  claim [map: Syracuse q = 3, full extraction, both signs;
  addendum at general odd q]
status: proved
tier: 0
depends_on: [L234]
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T22:50:27Z
---

# theory/wall/chains/L233_congruence_skeleton_corner

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L233_congruence_skeleton_corner/_proof|_proof]]: Proof of L233: the corner family's exact chain formulas and
all-t realizability; the backward parity cascade; finiteness of
the undercut region (d <= 4) and its t-free closure; the
cost-ordered frontier derivation of the tail (1, 8, 26); the
pairing law by direct valuation algebra with its pole-reflection
reading; and the margin-Collatz addendum (loop iff q + c is a
2-power, the general append law, the q = 3 margin map).

[[theory/wall/chains/L233_congruence_skeleton_corner/evidence/_index|evidence/]]: Machine evidence for L233: the corner family reproduced at
t = 1..10, the backward parity law, the t-free class closure
(zero survivors below R*), the cost-ordered frontier derivation
of (1, 8, 26), the pairing law to t = 12, the t <= 3 enumeration
cross-check, the margin-Collatz iff census, the walked append
law with the general-q witness, and the ladder census
reproducing the 41/21 and 34/9 counts.

***

**Significance.** The blocked corner is the sharpest known
sign-asymmetric object in the value-reading theory: a -1 source class
whose residue-restricted minimum is undercut by a +1 partner word at a
fixed gap. This claim identifies exactly what that corner IS: the
undercut region is closed by a pure congruence cascade — backward
letter parities forced by the mod-3^k trajectory, no value data — and
the unique surviving tail (1, 8, 26) sits at the exact cost frontier
the cascade leaves standing, t-independently. The residue structure on
top is then identified as localization data: the source/partner match
is the negated twin pairing at depth exactly 2t — which pole's
inverse-of-3 the value approximates — not a new sign channel. This is
the corner read in the point coordinates of
[[theory/wall/chains/L234_wall_datum_point/_index|L234]]: the pairing depth 2t is
the offset-lattice depth, and the gap is one lattice step. The
addendum's margin-Collatz lemma prices the anchor's own self-loop in
the same coordinates (the loop letter is the 2-adic distance from the
anchor to the pole) and yields the general append law behind the
trailing-letter ladder of [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]'s
frontier door.

**Conventions.** All chains are INTO-1, odd positive domain, full
extraction, ORBIT letter order. rho is sign-free (it reads only the
word, never c, and never the last letter); the margin identity
2^E - 3^r v_0 = c rho ties (r, E, rho, c) to v_0 exactly. The
skeleton's two backward parity tables: at c = +1 the demand is
2^e v == 1 (mod 3) (v == 1: e even, v == 2: e odd, v == 0: leaf); at
c = -1 it is 2^e v == -1 (mod 3) (parities swapped) — the source
word's 1-loop riding uses the latter. The e_0 >= 2t pin is the
coordinate identity of [[theory/wall/chains/L234_wall_datum_point/_index|L234]]
read at the source: y_0 == v_0 (mod 2^{2t}) iff the first letter is
at least 2t. The corner family itself is the certified
blocked-corner data of the r = 4 Direction-B theory (cf. L214's kill
frame and [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]'s Lemma
Q/Theorem V lattice mechanics, whose reads are ends-complementary to
the cascade's: Lemma R reads the anchor-adjacent letter through
2^{e_last} mod 3^r — a target-anchored 3-adic read — while the e_0
pin reads the orbit-first letter through the source residue mod
2^{2t} — a source-anchored 2-adic read; no derivation between them is
exhibited in either direction).

**Scope.** Both theorems quantify over the corner family: source
(4, 2t + 8, -1), partner (4, 2t + 35, +1), all t >= 1 for the algebra
and the cascade (which is t-free), enumeration legs at their stated
caps. The full cokernel characterization — ALL blocked classes, not
one family — is the lane's open program (doors). Source-side
per-residue minimality (that 608 2^{2t} + 27 is minimal in its
residue class) is known only at t <= 3, by enumeration; nothing here
consumes it beyond that fence. The addendum's iff law is proved at
every odd q; its census leg walks q <= 31 and the ladder counts are
data at the fence (r <= 5, E <= 16, letters <= 16), never a limit
claim. Minima preservation (ladder equality) is open (doors); its
equality locus is the subject of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]], and the
canonical standalone page for the margin-Collatz lemma and append law
— restated here as this claim's addendum — is
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]],
which extends it with the three-way comparison at general q.

**How to verify.** Re-run [evidence/main.py](evidence/main.py): the
family reproduced from scratch (both chains realized at t = 1..10,
exact rho values and the 3^4 2^{2t} gap), the backward parity law
verified against brute-force integrality, the finite undercut region
(d <= 4) with the full cascade class closure (zero survivors below
R*, t-free), the cost-ordered frontier derivation (first survivor of
the 561 tails = (1, 8, 26)), the pairing law to t = 12 with the
+-3^{-1} congruences, the independent t <= 3 enumeration, the
margin-Collatz iff census with the append law (including the general-q
witness rho' = 69 at (5, -1)), and the ladder census reproducing the
41/21 and 34/9 counts with the <= direction asserted on every pair.
Every load-bearing numeral in the statement is recomputed, never
pinned. The proof is on [_proof.md](_proof.md).

**Area frame.** [[theory/wall/_index|The wall chapter frames the
congruence-skeleton corner as the wr2 family's sharpest
sign-asymmetric object priced: the blocked corner is
cascade-forced localization data, not a new sign channel]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author, tier 0. Machine evidence green in quick and full modes. The
pairing-law reading rests on this claim's own algebra and machine
check; the pole/point framing it reads in is
[[theory/wall/chains/L234_wall_datum_point/_index|L234]]'s (depends_on). Three
doors: the full cokernel characterization (open), minima preservation
on the ladder (equality fails at the census pairs that are not exact --
20 of 41 at c = -1, 25 of 34 at c = +1 -- so what is open is its locus,
which L243's EQ-CHAR characterizes, the subfamily/frontier question
staying open), and source-side minimality beyond t <= 3 (open, not
consumed).
On 2026-10-07 the statement's general append law was corrected from
v_0' = v_0 for any trailing letter to v_0' = v_0 for the self-loop
letter v_2(q + c) at a loop-admitting (q, c), the rho transform alone
holding for any letter (a weakening to what the proof's section 5
argues; [[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]]
statement (i) records the witness: at (3, +1) the word (2) appended
with e = 8 starts from v_0' = 113).
On 2026-10-07 the statement's ladder clause was corrected from
"equality (minima preservation) is OPEN" to "equality FAILS at every
inexact census pair and its locus is OPEN (cf. L243's EQ-CHAR)": the
ladder census of [evidence/main.py](evidence/main.py) (check 9)
computes exact minima and finds strict inequality at 20 of 41 pairs
(c = -1) and 25 of 34 (c = +1), so equality as a ladder law is false
and only its locus is open.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)): the t-free cascade closure of
  the undercut region, the frontier derivation of the tail (1, 8, 26),
  the pairing law, and the margin-Collatz addendum; machine evidence
  green in both modes with every load-bearing numeral recomputed.
- [ ] The full cokernel characterization — the cascade extended from the corner
  family to all blocked classes —
  [[research/wall/chains/congruence_skeleton_corner_l233/doors/cokernel_characterization/_index|cokernel_characterization]].
- [ ] Minima preservation on the trailing-loop ladder —
  [[research/wall/chains/congruence_skeleton_corner_l233/doors/minima_preservation/_index|minima_preservation]]
  (locus characterized by L243; the subfamily/frontier question stays open).
- [ ] Source-side per-residue minimality beyond t <= 3 —
  [[research/wall/chains/congruence_skeleton_corner_l233/doors/source_minimality/_index|source_minimality]]
  (loud fence; not consumed here).
- [ ] Tier 0 — author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

**Next:**

1. Push the cokernel door: the cascade mechanism is class-agnostic —
   map which blocked classes it closes and what survives at each cost
   frontier.
2. Push minima preservation through L243's EQ-CHAR: settle the
   subfamily/frontier question beyond the r = 1 case it closes.
3. Find a mechanism for source-side minimality at general t, or
   extend the enumeration fence past t = 3.

## Research

Approaches and exploratory work concerning L233 are collected in
[[research/wall/chains/congruence_skeleton_corner_l233/_index|its research collection]].
