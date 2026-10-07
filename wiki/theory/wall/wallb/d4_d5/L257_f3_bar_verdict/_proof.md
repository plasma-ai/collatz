---
name: theory/wall/wallb/d4_d5/L257_f3_bar_verdict/_proof
desc: |
  Proof of L257: the exact lemmas F3-P (last-letter parity bit),
  F3-M (membership IS realization; strict-sense blocked empty),
  F3-T (one invariant system — the shift identity has no c-slot),
  F3-W (the shift pairing never co-locates), and the eight
  named-class kills — the C2'b shift identity cannot be consumed as
  a pole read at fixed integers.
tags: []
sources: []
created: 2026-07-24T04:20:00Z
updated: 2026-10-07T20:40:54Z
---

# theory/wall/wallb/d4_d5/L257_f3_bar_verdict/_proof

[[theory/wall/wallb/d4_d5/L257_f3_bar_verdict/_index|..]]

***

Conventions as in the statement (charter family, Syracuse at q = 3,
INTO-1 chains, ORBIT words). The five-leg admission bar and the
leg-(iii) T1/T2/T3 protocol are the program's, stated on
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]]. The
C2'b shift identity mu_c(r, E) = mu_{-c}(r, E + 3^{r-1}) is cited
throughout as a theorem for r <= 6, uncapped E, both directions
(L245, L224); nothing below re-proves it.

## 1. Lemma F3-P (the last letter is a parity bit)

Realization of a word w = (e_0, ..., e_{r-1}) at c ends with the
step v_{r-1} -> 1, i.e. 3 v_{r-1} + c = 2^{e_{r-1}}, so
3 | 2^{e_{r-1}} - c. Since 2 == -1 (mod 3), this says
c = (-1)^{e_{r-1}}: the pole is determined by the parity of the last
letter. Moreover rho == 3^0 2^{E_{r-2}} == 2^{E_{r-2}} (mod 3) and
2^E = 2^{E_{r-2}} 2^{e_{r-1}}, so the mod-3 layer of the C2'a
membership congruence rho == c 2^E (mod 3^r) is exactly the same
parity condition. Two consequences: no word is realized at both
signs, and every realization or attainment flip between c and -c is
forced by one bit of word skeleton — simultaneously OLA-1 genre
(forced one-bit skeleton) and C2'a genre (congruence bookkeeping),
both automatic-FAIL genres of the admission bar. QED.

## 2. Lemma F3-M (membership IS realization)

Claim: w of shape (r, E) is realized at c iff 3^r | 2^E - c rho(w).

Only if: the margin identity 2^E - 3^r v_0 = c rho gives
2^E - c rho = 3^r v_0 with v_0 an integer.

If: run the backward walk from v_r = 1. Suppose it first breaks at
step j (i.e. 2^{e_j} v_{j+1} - c is not divisible by 3 at some
descent). From that point down each backward step divides by 3 while
the numerator's 3-adic valuation cannot recover, so the 3-adic
valuation of 2^E - c rho = 3^r v_0 computed through the walk is
strictly less than r — contradicting the assumed congruence. So
margin-integrality forces every intermediate value integral.
Positivity is automatic by downward induction from v_r = 1: 3 v_j =
2^{e_j} v_{j+1} - c >= 2 - 1 = 1; oddness likewise (2^{e_j} v_{j+1}
even minus odd c is odd times 3). Hence the walk completes and w is
realized.

Consequence: the realization read adds nothing beyond the C2'a
congruence at full depth, and the strict-sense blocked set (member
and not realized) is EMPTY. QED.

## 3. Lemma F3-T (one invariant system; the row's center)

For odd v, nu_2(3(-v) + 1) = nu_2(-(3v - 1)) = nu_2(3v - 1): the
negation v -> -v conjugates the (3, -1) map on positive odds into
the (3, +1) map on negative odds letterwise, with the same word and
(rho being word-only) the same rho. Therefore every labeled object
of the two-pole presentation reconstructs inside ONE signed
(3, +1)-system over all nonzero odd integers, with the c-slot
naming only WHICH of the two fixed points +-1 the chain targets:

- DEF_c(r, E) = [some signed (3, +1)-chain of shape (r, E) ends at
  the fixed point c];
- mu_c(r, E) = M~(r, E; c), the minimum rho over signed chains of
  shape (r, E) into c.

In this presentation the shift identity reads: the fibers of the ONE
map into its two fixed points are E-phase-aligned at offset
delta_3(r) = 3^{r-1}. That offset is c-free and is pure pole
geometry: ord(2 mod 3^r) = 2*3^{r-1} and 2^{3^{r-1}} == -1
(mod 3^r), so delta_3(r) = ord(2 mod 3^r)/2 is the half-period of 2
in (Z/3^r)*. The identity therefore carries NO c-slot at all. QED.

## 4. Lemma F3-W (the shift pairing never co-locates)

Let 2 <= r <= 6 (the cited identity's range; the step rho' = rho
below consumes it) and suppose the (r, E, c) mu-witness and the
(r, E + delta, -c) mu-witness (delta = 3^{r-1}) shared the same
v_0. Their margin identities read 2^E - 3^r v_0 = c rho and
2^{E+delta} - 3^r v_0 = -c rho', with rho' = rho by the cited
identity (equal minima). Subtracting: 2^E (2^delta - 1) = -2 c rho,
so in absolute value 2^E (2^delta - 1) = 2 rho. The left side is
divisible by 4 (E >= 2
since E >= r >= 2), while rho is odd — its i = 0 summand 3^{r-1} is
the unique odd term of rho — so the right side is exactly divisible
by 2. Contradiction; the witnesses are different integers. Their
words differ always (letter sums E vs E + delta). At r = 1 the
degenerate pairing is the two self-loops at v = 1 with loop letters
v_2(3 + c) in {2, 1} — pole geometry, no shared word. QED.

## 5. Theorem F3 (shape verdict; named-class NO)

(1) By F3-T the shift identity, in the invariant presentation, has
no c-slot; a statement with no pole slot cannot be consumed as a
pole read.

(2) Factorization of the labeled observables. Every f3 class reads
some combination of: mu/definedness tables (by F3-T these are
invariant fibers of one system read at a located target point);
witness values (by the margin identity their selector bit
sign(2^E - 3^r W_c) = c is the F2-D margin sign of the chain the
label SELECTED — data-determined on the selected object, L255);
membership/realization predicates (by F3-M these are the C2'a
congruence at full depth, whose mod-3 layer is F3-P's parity bit);
and word/order skeleton (c-free by inspection: letter sums,
down-shift comparisons e_last <= delta_3(r), append coefficients).

(3) Transport. By the cited identity, the shift-paired attainment
read SPA(c; w) = [w realized at c and rho(w) = mu_{-c}(r, E + delta)]
coincides with the plain attainment read MA(c; w) pointwise on the
theorem range — the machine leg witnesses SPA == MA on all 10154
in-window (word, sign) evaluations with zero mismatches. The shift
transports every fixed-integer statement across the c-swap; it is
never consumed.

## 6. The eight class kills

- **f3-a MA (min-attainment).** Every MA flip between the two signs
  is forced by F3-P's parity bit — one bit of word skeleton that is
  simultaneously the mod-3 congruence layer: leg (iv) (and OLA-1).
  Secondary: on realized data c is the F2-D coordinate (L255), leg
  (iii) T2. In-window minimizers are unique per realized cell-sign
  (230 attaining reads, every one a flip — machine).
- **f3-b SPA (shift-paired attainment).** The shift-marginal read
  SPA XOR MA is identically empty (Section 5(3)): no flip exhibit
  can exist on the theorem range — leg (ii). What flips in SPA
  itself is f3-a's parity flip, leg (iv).
- **f3-c PH (labeled table reads).** Cross-cell: mu_c(r, E) =
  M~(r, E; c) exactly (F3-T) — the c-label is target-point location,
  leg (iii) T3. Same-cell comparisons [mu_+ vs mu_-]: the two minima
  lie in the forced distinct C2'a residue classes +-2^E (mod 3^r)
  (2*2^E is never == 0 mod 3^r), so the comparison is congruence
  bookkeeping — leg (iv).
- **f3-d WP (witness reads).** Value reads: the selector bit equals
  c on every realized witness (Section 5(2)) — the read is
  (unordered pair of per-cell minimal chains) + (ownership bit =
  F2-D margin sign of the selected member): leg (iii) T2/T3. The
  pairing read at fixed integers has NO common domain (F3-W): legs
  (i)/(ii), definition-level.
- **f3-e RB (realization/blocked).** By F3-M the realization read IS
  the C2'a congruence at full depth — leg (iv), the walled genre;
  its mod-3 layer is F3-P (OLA-1). The down-shift blockedness bit on
  top of realization is the c-free skeleton comparison
  [e_last <= 3^{r-1}] — it adds no pole content; the strict-sense
  blocked refinement has empty domain (F3-M).
- **f3-f AP (append/pacing).** The pacing read P(c) = v_2(3 + c) is
  a function of (q, c) alone — it reads NO fixed integer data; the
  flip [P = 2] is the pole label itself: leg (i) (T1 chart choice).
  The append law rho' = 3 rho + 2^E (appending the c-side loop
  letter preserves realization into 1) has c-free coefficients — its
  only c-content is WHICH letter self-loops (v_2(3 + c), pole
  geometry) and the 2-vs-1 E-pacing (L253's E-shifts 2 and 1),
  discharged at leg (iv) as C2'a-genre transport.
- **f3-g LAD (ladder bracket).** The bracket
  [mu_c(r+1, E+1) = 3 mu_c(r, E) + 2^E] is evaluated exactly at
  fixed labels; the underlying ladder law is observed-grade on L224
  and its truth is irrelevant to the consumption verdict. Every mu
  term reconstructs through M~ fibers (F3-T), so the bracket is a
  Boolean of invariant-fiber reads at c-selected target points —
  location content only: leg (iii) T3. The observed flip pattern
  (all in-window both-defined flips have L(+1) = FALSE, L(-1) =
  TRUE) reads the phase alignment of the r and r+1 tables — offsets
  3^{r-1} vs 3^r, c-free constants — not the pole.
- **f3-h DEF (definedness read).** The labeled definedness tables
  are NOT mutual E-translates (machine exhibit in the statement), so
  a translation-based kill would be dishonest. The honest
  reconstruction is F3-T's: DEF_c(r, E) = [the one signed system
  reaches fixed point c in shape (r, E)] — target-point LOCATION,
  the exact analog of L256's BSD(c; n) = BSD(+1; c*n): leg (iii)
  T3. By F3-M the same read is the solvability of the C2'a
  congruence over the (r, E) word population: also leg (iv). Doubly
  dead.

## 7. Why this cannot work (the dead-end summary)

Any f3-shaped consumer must read the shift identity's conclusion
differently at the two poles on the same fixed data. But the
identity itself, presented invariantly, mentions no pole (F3-T); the
data it ranges over decomposes into invariant fibers, selector bits
that are determined by the selected data (F2-D), congruence layers
(F3-M, F3-P), and c-free skeleton; and the identity transports every
labeled read across the swap exactly (SPA == MA). There is no slot
left for a pole read to occupy: the eight named classes exhaust the
registered read shapes, and each dies at a named leg. What survives
is only the residual OUTSIDE the named classes — the open face
priced on
[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|L258]].
