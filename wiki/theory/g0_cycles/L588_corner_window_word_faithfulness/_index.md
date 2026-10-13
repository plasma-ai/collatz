---
name: theory/g0_cycles/L588_corner_window_word_faithfulness
desc: |
  Open claim (candidate proof; its adversarial audits refuted the
  dossier as stated on scope surfaces only, repairs pending): below the
  convergent horizon 137528045312, word descent and integer descent agree at
  every index of every Syracuse orbit prefix that stays above 8.32e21; word
  ascent is faithful unconditionally from the positive +1 carry. A certified
  one-sided continued-fraction envelope keeps every proper-prefix descent
  threshold below that floor, strictly below the explicit odd corner window;
  on j <= 122 the frame is deleted outright.
tags: []
sources: []
id: L588
statement: |
  Let x_0 = x be odd and positive and define the odd Syracuse orbit by
  a_{i+1} = v_2(3x_i + 1), x_{i+1} = (3x_i + 1)/2^{a_{i+1}}, c_0 = 0,
  c_j = a_1 + ... + a_j, and rho_j = SUM_{i<j} 3^{j-1-i} 2^{c_i}
  (equivalently rho_0 = 0, rho_{i+1} = 3 rho_i + 2^{c_i}), so that
  2^{c_j} x_j = 3^j x + rho_j exactly. Call j >= 1 a word-descent index
  when 2^{c_j} > 3^j and a word-ascent index when 2^{c_j} < 3^j
  (equality is impossible); call it an integer-descent index when
  x_j < x. Put X_w = 8320000000000000000000 and J = 137528045312.
  Then: (i) for every odd x >= 1 and every j >= 1, word ascent implies
  x_j > x; (ii) for every odd x >= 1 and every 1 <= j < J, if
  x_i > X_w for every 0 <= i < j, then x_j < x if and only if
  2^{c_j} > 3^j -- quantitatively, at such a j that is a word-descent
  index the exact threshold obeys rho_j/(2^{c_j} - 3^j) <= (x/mu) Theta* with
  mu = min_{0<=i<j} x_i and a certified Theta* < 8.3185621513e21 < X_w,
  so the threshold falls strictly below x. The pre-descent frame
  (x > X_w together with x_i >= x for i < j -- the minimum-orbit frame a
  cycle minimum satisfies identically) is the special case mu >= x, and the
  frame itself is implied by the word-level condition x 3^i > X_w 2^{c_i}
  for every 0 <= i < j (equivalently x > X_w 2^{E_j} with
  E_j = max_{0<=i<j}(c_i - i log_2 3)), which requires no orbit iteration.
  The floor X_w may be lowered to X_s = 4400000000000000000000 by the
  refined lattice lemma, which sharpens Theta* to
  Theta** < 4.3585e21 (certified improvement factor 1.9085893...); the
  statement is recorded at X_w, the constant the census map names, and
  X_s < X_w gives it a fortiori.
  Consequently, for every odd x > X_w, the first integer-descent index
  equals the first word-descent index whenever either is below J, and
  the two predicates agree at every index through that first descent:
  by (i) every index before the first word-descent is word-ascent,
  hence x_i > x > X_w there, so the frame of (ii) holds at that first
  index. The qualifier is not removable: x = 1 has word descent at
  j = 1 (c_1 = 2) but x_j = 1 = x for every j, so no integer-descent
  index exists. For odd x <= X_w, (i) alone still gives the one-way
  fact: no integer-descent index precedes the first word-descent index.
  (iii) For the corner
  exponents (K, A) = (205632218873398596256, 325919355854421968365) --
  the index-43 convergent pair (q_43, p_43) of log_2 3, 0-indexed -- and
  T' = (3^K - 2^K)/(2^A - 3^K), one has
  floor(T') = 11235001691093021257301; hence the odd integers of the
  corner window (T', 17233559145553948757361] are exactly the odd x with
  11235001691093021257303 <= x <= 17233559145553948757361, every one of
  which exceeds 1.35 X_w, so (ii) covers every such x and permits its
  orbit prefix to dip by a factor up to 1.35 without losing
  faithfulness. (iv) On the initial sub-horizon 1 <= j <= 122 the frame
  of (ii) may be deleted outright: for every odd x of the corner window
  in (iii) and every 1 <= j <= 122, x_j < x if and only if
  2^{c_j} > 3^j, with no condition on the prefix. The certificate is
  the realizable-word envelope RHO(j, c) = 3^{j-1} +
  SUM_{i=1}^{j-1} 3^{j-1-i} min(2^{c-(j-i)}, 4^i X*), with
  X* = 17233559145553948757361 the window ceiling:
  RHO(j, c) < 11235001691093021257303 (2^c - 3^j) holds at every
  1 <= j <= 122 and every c with 3^j < 2^c <= 4^j X*, and first fails
  at (j, c) = (123, 195) -- the method's ceiling, not the relaxation's:
  the extremal cap-feasible weight assignment (c-j+1, 1, ..., 1) there
  already carries
  3^122 (1 + 2^73) - 2^195 >= 11235001691093021257303 (2^195 - 3^123),
  so every envelope derived from the chain and realizability caps fails
  at j = 123, and no bound built from those caps alone deletes the
  frame past 122 ((3/2)^125 < 11235001691093021257303 <= (3/2)^126
  exactly). Not claimed: any index j >= J (at j = J the envelope
  jumps to about 5.1013e22, above T', and every larger horizon inherits
  that rung), and, at indices j >= 123, no statement about prefixes
  that fall to or below X_w (clause (iv) covers 1 <= j <= 122 with no
  frame).
  [map: Syr]
status: open
depends_on: []
created: 2026-07-29T22:10:33Z
updated: 2026-10-07T20:37:28Z
---

# theory/g0_cycles/L588_corner_window_word_faithfulness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L588_corner_window_word_faithfulness/_proof|_proof]]: Expansion, the positive-carry sign branch, the above-floor carry bound, the
complete upper one-sided continued-fraction envelope, the exact
corner-window floor, and the frame-free sub-horizon envelope.

[[theory/g0_cycles/L588_corner_window_word_faithfulness/evidence/_index|evidence/]]: Machine evidence for L588, single-driver shape: one standard-library
main.py in exact integer/Fraction arithmetic certifying the log and
continued-fraction enclosures, the complete 44-stretch upper one-sided
ladder with its partition property, the threshold envelope maximum and
margin, the exact corner floor and window endpoints, the above-floor
frame bounds, the frame-free sub-horizon envelope through j = 122, and
the orbit anchors. Exit 0 = every printed assertion passed.

[[theory/g0_cycles/L588_corner_window_word_faithfulness/verification_record|verification_record]]: Non-author adversarial disposition for the repaired L588 dossier
(batch subject 3, frozen on 2026-07-31) — refuted-as-stated narrowly
on three licensed scope surfaces (stale keeper README, absent
current-statement first-descent leg, overstated j = 123 sentence),
with the word-faithfulness mathematics and the four-control repair
surviving by name; repair shapes recorded, NOT executed here. No
tier is asserted.

***

**Open; the dossier is a candidate proof whose independent adversarial
audits refuted it as stated on scope surfaces only (see Standing); the
recorded repairs and a further audit are owed. No tier is asserted.**

## Proposed statement

For an odd positive integer \(x = x_0\), define its odd Syracuse orbit and its
letter-prefix weights by

\[
 a_{i+1}=v_2(3x_i+1),\qquad
 x_{i+1}=\frac{3x_i+1}{2^{a_{i+1}}},\qquad
 c_0=0,\quad c_j=\sum_{h=1}^j a_h,
\]

and put

\[
 \rho_j=\sum_{i=0}^{j-1}3^{j-1-i}2^{c_i},\qquad
 X_w=8320000000000000000000,\qquad
 J=137528045312 .
\]

At \(j\ge1\), **word descent** means \(2^{c_j}>3^j\), **word ascent** means
\(2^{c_j}<3^j\), and **integer descent** means \(x_j<x\). (Equality of the two
word weights is impossible.)

1. **Unconditional ascent faithfulness.** For every odd \(x\ge1\) and every
   \(j\ge1\), word ascent implies \(x_j>x\).
2. **Descent faithfulness in the above-floor frame.** For every odd \(x\ge1\)
   and every \(1\le j<J\), if \(x_i>X_w\) for all \(0\le i<j\), then

   \[
   x_j<x\quad\Longleftrightarrow\quad 2^{c_j}>3^j .
   \]

   Quantitatively, with \(\mu=\min_{0\le i<j}x_i\) the exact descent threshold
   obeys

   \[
   \frac{\rho_j}{2^{c_j}-3^j}\ \le\ \frac{x}{\mu}\,\Theta^{*},
   \qquad
   \Theta^{*}<8.3185621513\cdot10^{21}<X_w ,
   \]

   so \(\mu>X_w\) puts it strictly below \(x\). The **pre-descent frame** —
   \(x>X_w\) with \(x_i\ge x\) for \(i<j\), the minimum-orbit frame that a cycle
   minimum satisfies identically — is the special case \(\mu\ge x\).

   **Headroom, and a sharper envelope.** The bound \(\Theta^{*}<X_w\) is thin:
   \(X_w/\Theta^{*}=1.00017\ldots\), so the deciding comparison clears its cutoff
   by \(0.017\%\). The refined lattice lemma of `_proof.md` §3 gives
   \(\Theta^{**}<4.3585\cdot10^{21}\) (a certified improvement by
   \(1.9085893\ldots\)), which clears the same floor by
   \(X_w/\Theta^{**}=1.9089\ldots\) — better than \(90\%\). The floor may also be
   lowered: item 2 holds verbatim with \(X_w\) replaced by the self-consistent
   floor \(X_s=4400000000000000000000\), and a corner-window prefix may then dip
   by a factor up to \(T'/X_s>2.55\). The statement is recorded at \(X_w\)
   because that is the constant the census map and its door name; \(X_s<X_w\)
   gives it a fortiori.

   **Word-level form of the frame.** Because \(\rho_i\ge0\) gives
   \(x_i\ge x\,2^{-\varepsilon_i}\) with \(\varepsilon_i=c_i-i\log_23\), the
   frame is implied by a condition on the word alone: if

   \[
   x\,3^i>X_w\,2^{c_i}\qquad\text{for every }0\le i<j
   \]

   — equivalently \(x>X_w\,2^{E_j}\) with \(E_j=\max_{0\le i<j}\varepsilon_i\)
   — then the conclusion of item 2 holds at \(j\). This needs no orbit
   iteration and no per-index threshold check: it is an exact integer
   comparison between \(x\) and the prefix weights \(c_0,\dots,c_{j-1}\).

   **First descent.** Consequently, for every odd \(x>X_w\), the first
   integer-descent index equals the first word-descent index whenever either
   is \(<J\), and the two predicates agree at every index through that first
   descent (by item 1 every earlier index is word-ascent, so \(x_i>x>X_w\)
   and item 2's frame holds there). The frame is not removable: \(x=1\) has
   word descent at \(j=1\) yet no integer-descent index at all; for odd
   \(x\le X_w\), item 1 alone still gives the one-way fact — no
   integer-descent index precedes the first word-descent index.
3. **Explicit corner window.** For

   \[
   K=205632218873398596256,\qquad
   A=325919355854421968365,\qquad
   T'=\frac{3^K-2^K}{2^A-3^K},
   \]

   one has

   \[
   \lfloor T'\rfloor=11235001691093021257301 .
   \]

   Hence the odd integers of the corner window \((T',\,17233559145553948757361]\)
   are exactly those of the explicit integer interval

   \[
   11235001691093021257303\ \le\ x\ \le\ 17233559145553948757361,
   \qquad x\ \text{odd},
   \]

   and \(T'>1.35\,X_w\), so item 2 covers every such \(x\) and, for it,
   tolerates a prefix dip by a factor up to \(1.35\) (a prefix minimum
   \(\mu_j\ge x/1.35\) still exceeds \(X_w\)).
4. **Frame-free descent faithfulness on the initial sub-horizon.** For every
   odd \(x\) of item 3's corner window and every \(1\le j\le122\),

   \[
   x_j<x\quad\Longleftrightarrow\quad 2^{c_j}>3^j ,
   \]

   with no condition on the prefix at all. The certificate is the
   realizable-word envelope: every length-\(j\) word of total weight \(c\)
   realized by an odd \(x\le X^{*}=17233559145553948757361\) has

   \[
   \rho_j\ \le\ \mathrm{RHO}(j,c)\ :=\ 3^{\,j-1}
   +\sum_{i=1}^{j-1}3^{\,j-1-i}\min\!\left(2^{\,c-(j-i)},\,4^iX^{*}\right),
   \]

   and \(\mathrm{RHO}(j,c)<11235001691093021257303\,(2^c-3^j)\) holds at
   every \(1\le j\le122\) and every \(c\) with \(3^j<2^c\le4^jX^{*}\),
   first failing at \((j,c)=(123,195)\). The failure at \(123\) is the
   method's ceiling, not the relaxation's: the extremal cap-feasible weight
   assignment \((c-j+1,1,\dots,1)\) at \((123,195)\) already carries
   \(3^{122}(1+2^{73})-2^{195}\ge11235001691093021257303\,(2^{195}-3^{123})\),
   so every envelope derived from the chain and realizability caps alone fails
   there, whatever its constants; that every route past \(j=122\) needs
   residue-class information is not claimed. (For scale, the chain carry
   runs as \((3/2)^{\,j-1}\), and exactly
   \((3/2)^{125}<11235001691093021257303\le(3/2)^{126}\).) Proof:
   `_proof.md` §8.

## Scope

The frame is part of the claim, not hidden context. What is **not** asserted:

- Any index \(j\ge J\). At \(j=J=q_{23}\) the new upper convergent's error
  \(1.296484925663\cdot10^{-12}\) sends this envelope to about
  \(5.1013\cdot10^{22}\), above the corner floor, and \(J\) is the largest
  horizon the envelope can carry — every larger horizon inherits that rung.
  Extension needs a different carry or Diophantine mechanism.
- At indices \(j\ge123\), anything about a prefix that reaches down to or
  below \(X_w\) — item 4 deletes the frame outright for \(1\le j\le122\).
  Agreement with no frame at all is false over all odd \(x\ge1\): \(x=165\) has
  \(x_1=31<165\) yet \(x_{17}=167>165\) with \(c_{17}=27\) and
  \(2^{27}>3^{17}\). That witness lives strictly below the floor — its exact
  threshold is \(\rho_{17}/(2^{27}-3^{17})=1106233681/5077565=217.86...\), so
  every \(x\equiv165\pmod{2^{28}}\) above \(218\) descends at \(j=17\) — and no
  witness below the floor bears on item 2. Whether item 2 survives deleting its
  frame at the remaining indices \(123\le j<J\) is **open**. What is proved
  is that the carry bound of the proof's section 2 has no frame-free analog
  and that no envelope built from item 4's caps alone passes \(j=123\); a
  heuristic estimate (recorded
  in `_proof.md` §7, not claimed) puts any witness at an orbit that dips to
  order \(10^{10}\) and climbs back above \(10^{22}\).
- Sharpness of \(X_w\) or of \(\Theta^{*}\). At \(x=1,j=1\) the threshold is
  attained exactly (\(\rho_1=1\), \(2^{c_1}-3=1\), \(x_1=x\)), which shows the
  threshold comparison must be strict; it does not show this floor is needed.

## Sign-site and mechanism

The transfer identity is \(2^{c_j}x_j=3^jx+\rho_j\). The \(+1\) enters exactly
in the sign of \(\rho_j\): every summand is positive. That alone proves ascent
faithfulness. For descent it turns the only possible failure into the positive
threshold \(x\le\rho_j/(2^{c_j}-3^j)\). Holding the prefix above a floor makes
the normalized carry \(r_j=\rho_j/3^j\) grow only linearly in \(j\); the upper
one-sided continued-fraction ladder of \(\log_23\) then keeps
\(2^{c_j}-3^j\) from being small enough to overwhelm that linear numerator
before the horizon.

The sign-site is genuine rather than sign-blind. For the \(3x-1\) twin the carry
is negative; already \(x=1\) is fixed with letter \(1\), so \(2<3\) is word
ascent while \(x_1=x\) contradicts item 1's strict conclusion.

## Context and dependencies

The cycle/odd-map conventions agree with
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] and
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] (both tier 1,
both with retained kernel declarations); L2's minimum rotation is what makes
the pre-descent frame automatic at a cycle minimum. The crossing-time
identity is also part of
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]], and the corner-threshold
formulas agree with [[theory/g0_cycles/L371_t_equals_f/_index|L371]] (both
author-recorded, tier 0). The corner window's certified integer floor and its
odd population are already on the record in
[[theory/g0_cycles/L370_duty_atlas_descent/_index|L370]] (tier 0,
author-recorded); item 3 re-derives both independently and agrees to the last
digit (floor 11235001691093021257301, population 2999278727230463750030),
which is a cross-check rather than a new constant. These are all contextual
reads, not premises: the proof re-derives the expansion and the threshold
formula, and the evidence re-certifies every explicit constant.

\(X_\ast\) is restated as an explicit integer rather than imported from the
conditional m = 92 window chain L227–L230, so none of that chain's hypotheses
enters here. Nothing uses L573, L574, or L575 (each proved, tier 0, in its
repaired form). The statement therefore carries `depends_on: []`.

## Standing

Open; candidate proof, author-recorded, no tier. Independent verification
(the first cycle, whose harness and report are retained at
`evidence/verify/`) refuted one statement surface — the unqualified
first-descent sentence, witness \(x=1\) — since repaired in place with the
explicit \(x>X_w\) frame its own proof derives; the framed theorem and its
certificates survived every other attack. The repaired statement's
batch re-verification has run (most recently a third cycle, judged
against the second cycle's repair license; see
[[theory/g0_cycles/L588_corner_window_word_faithfulness/verification_record|verification_record]],
whose harness is retained at `evidence/verify/repaired_dossier_regrade/`
and reruns green) — refuted-as-stated narrowly on three licensed scope
surfaces (stale keeper README, absent current-statement first-descent
leg, overstated j = 123 sentence), with the word-faithfulness mathematics
and its certificates surviving by name; the open debt is executing the
three recorded repair shapes at the owner's pen (roadmap). Since the third
cycle, the statement's j = 123 sentence has been corrected from "frame
deletion past 122 needs residue-class information" to "no bound built from
those caps alone deletes the frame past 122", the third repair shape
(verification record, "The j = 123 sentence"; `_proof.md` §8, which proves
only the cap-family wall); item 4's body sentence has been narrowed the
same way.
Proof: `_proof.md`. Exact evidence: `evidence/main.py`; its default run
certifies the log enclosures, the continued fraction through the corner
convergent, the complete 44-stretch ladder with its partition property, the
envelope maximum and margin, the sharpened envelope and its floor, the refined
lemma on every index below \(10^6\), a 10^6-denominator running-minimum anchor, the
exact corner floor, the above-floor frame bounds, the word-level frame
criterion, the frame-free sub-horizon envelope through \(j=122\) with its
exact cap-ceiling at \((123,195)\), and the orbit anchors (transfer identity, first-descent threshold
semantics for every odd \(x\le20000\), the \(x=1\) boundary, the \(3x-1\) sign
control, and the non-lifting frame witness). Its `--deep-anchor` option pushes
the running-minimum anchor further under a strict abort-on-ambiguity margin
discipline — to ladder rung 43 of 44 in about ten core-minutes, or to the full
horizon (`--deep-anchor 137528045311`, a few core-hours split across
`--anchor-workers` processes with an exact merge), at which reach all 44
stretches carry a finite anchor and the stretch inequality
\(\delta(j)\ge d_t\) is verified for every \(j<J\) independently of the lattice
lemma. It is off by default.

## Roadmap

- [x] Expansion identity, sign branch, threshold characterization, and the
  above-floor carry bound (which subsumes the pre-descent bound).
- [x] Complete upper one-sided ladder through every proper prefix of
  \(J=137528045312\), with a self-contained unimodular lemma in its refined
  form \(\delta(n)\ge\lceil n/q\rceil d\), the partition property asserted, and
  an exact certificate.
- [x] The sharpened envelope \(\Theta^{**}<4.3585\cdot10^{21}\) and its
  self-consistent floor \(X_s\), with the refined lemma exhausted on every index
  below \(10^6\).
- [x] Explicit corner-window floor and integer endpoints certified.
- [x] The frame deleted outright on the initial sub-horizon \(1\le j\le122\)
  by the realizable-word envelope, with the exact method ceiling certified at
  \((j,c)=(123,195)\): every envelope built from the chain and realizability
  caps alone fails there, so no such envelope extends past \(122\).
- [x] Independent adversarial audit of the dossier (the first cycle,
  whose harness and report are retained at `evidence/verify/`):
  **refuted-as-stated on one statement
  surface** — the unqualified first-descent sentence, exact witness
  \(x=1\) (word descent at \(j=1\), no integer-descent index) — with the
  principal framed theorem and its numerical certificates surviving every
  other attack. The sentence is repaired in place with the explicit
  \(x>X_w\) frame the proof derives (the corner window sits entirely above
  \(X_w\), so every in-tree consumer is unaffected), and the one-way
  \(x\le X_w\) fact is recorded from clause (i) alone. Keeper harness:
  `evidence/verify/`.
- [x] Second batch adversarial cycle run: verdict refuted-as-stated on
  two dossier surfaces — the frozen keeper index counting three flipping
  controls against the runner/README/fresh-execution count of four, and
  the adopted `frame_scope.py` prose still calling the pinned claim
  unqualified while the card carries the x > X_w frame qualifier — with
  NO counterexample to the repaired mathematical statement (the 44
  half-open stretches, the unimodular lemma, and the (123,195) envelope
  failure all reproduced). Both surfaces repaired in place.
- [x] Regrade of the repaired dossier ran as a third independent cycle
  (frozen on 2026-07-31, judged against the second cycle's repair
  license; see the verification record): refuted-as-stated
  narrowly on three licensed scope surfaces — the stale keeper README
  calling \(x=1\) a current counterexample, the current-statement
  first-descent leg the second cycle required absent, and the j = 123
  sentence overstated as universal residue-class necessity — with the
  word-faithfulness mathematics, the four-control repair, and the whole
  population by a disjoint word-first route surviving by name (not a
  survival as stated, so not a candidate for kernel formalization).
- [ ] Execute the recorded repair shapes at the owner's pen: relabel
  the \(x=1\) leg as historical boundary regression and add a
  page-coupled current qualifier/first-descent leg (the j = 123 sentence
  has since been narrowed to the proved chain/realizability-cap
  family).
- [ ] Residual audit surfaces for any tier motion (any tier move
  is the auditor's). Highest-risk surfaces, named by the author chain: the
  headroom of the unrefined bound, which clears its cutoff by only \(0.017\%\),
  so every ingredient of \(\Theta^{*}\) must be right to four significant figures
  for item 2 to survive at \(\Theta^{*}\) (the refined form clears it by
  \(90\%\), and is the form worth auditing);
  completeness of the upper semiconvergent ladder at continued-fraction block
  changes — auditable two ways: the lemma's case analysis, or a re-run of the
  full-horizon `--deep-anchor` scan, which finitely verifies
  \(\delta(j)\ge d_t\) for every \(j<J\) without the lemma, at the price of a
  few core-hours and of trusting the scan's own margin discipline (the scan
  aborts on any comparison inside its certified error margin, so a completed
  run is itself the certificate); the refined lemma
  \(\delta(n)\ge\lceil n/q\rceil d\), which is new
  here and may be a known statement in the Diophantine literature (no novelty is
  claimed for it); strict endpoint bookkeeping at \(j<J\); and the directed
  log/exponential bounds behind \(\lfloor T'\rfloor\).
- [ ] Sharpness of \(X_w\), \(\Theta^{*}\), and the frame (NOT claimed).

**Next** (ranked by what each buys toward L526, not by ease)

1. The audit above remains owed: this claim is the soundness plank of the
   return-time census map, so its tier gates that map's r1.
2. Extension to \(j\ge J\) needs a different mechanism; the envelope provably
   cannot reach it. Only worth posing if the census turns out to need indices at
   or beyond the horizon.
