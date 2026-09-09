---
name: theory/g0_cycles/L411_theorem_tp_christoffel_exclusion
desc: |
  L411 (Theorem TP, beyond-pair Christoffel exclusion): for every
  same-sign Farey-adjacent pair of lower Christoffel words u, v with
  |D(u) D(v)| >= 2 and all m, n >= 1, gcd(rho(u^m v^n),
  D(u^m v^n)) <= |D|/2 -- no rotation of u^m v^n is an integer
  cycle word, both maps 3x +- 1, floor-free; known cycles escape
  exactly through the |D| = 1 Catalan fence. Adopted row of record;
  the gcd bound re-verified in-tree on a small-slope grid; two
  source caveats travel, recorded in the body. Map: T, both signs.
tags: []
sources: []
id: L411
statement: |
  Conventions: T_c(x) = (3x + c)/2 for odd x, x/2 for even x,
  c in {+1, -1}; the parity word of an orbit stretch writes 1 at
  odd values, 0 at even; for a finite word w of length n with b
  ones, D(w) = 2^n - 3^b and rho_c(w) = c sum over the positions
  k with w_k = 1 of 3^{(number of ones after k)} 2^k, so that a
  periodic orbit of T_c with word w has value
  x_0 = rho_c(w)/D(w), and w is an INTEGER CYCLE WORD iff
  D(w) divides rho_c(w) (integrality at one rotation forces it at
  all, since T_c preserves integrality). The lower Christoffel
  word of slope p/q (gcd(p,q) = 1) is the length-(p+q) word with
  w_i = floor((i+1)p/(p+q)) - floor(ip/(p+q)). THEOREM TP: for
  every Farey-adjacent pair u, v of lower Christoffel words
  (|p_1 q_2 - p_2 q_1| = 1) with D(u) and D(v) of the SAME SIGN
  and |D(u) D(v)| >= 2, and for ALL m, n >= 1 and both signs c:
  gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D(u^m v^n)|/2. Hence no
  rotation of any u^m v^n is an integer cycle word -- the known
  cycles escape exactly through the |D| = 1 Catalan fence, and the
  exclusion is floor-free (no value bound enters). ENGINE (split
  rigidity): gcd(rho_c(w), D(w)) divides the splitting form
  X(u, v) at EVERY factorization w = u v. COMPLEMENTARY COVERAGE,
  recorded not warranted: UK-1 (all tree pairs including
  mixed-sign at every distance >= 2), UK-2 (the complete a^m b^k
  classification; its Rhin import is unverified against the French
  original, 22x slack declared), the support law and all-alphabet
  theorems (54 classes, every tree T_e), exact equality
  gcd = gcd(Psi_a, Psi_b) on rigid pairs, and 88 replayable Pillai
  certificates. SOURCE-DECLARED CAVEATS, binding on consumption: a
  literature pass is owed before mint-grade consumption
  (Halbeisen-Hungerbuhler 1997 Lemma 9 / the Knight neighborhood);
  UK-2's Rhin import is unverified against the French original
  (22x slack, declared). [map: T_c, both signs, named
  in-statement]
status: proved
tier: 0
depends_on:
  - L1
created: 2026-07-24T12:25:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L411_theorem_tp_christoffel_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/evidence/_index|evidence/]]: Machine evidence for L411: the TP gcd bound
gcd(rho_c(u^m v^n), D) <= |D|/2 re-verified over the exhaustive
small-slope Farey grid (p <= 13, q <= 8, m, n <= 3 quick; p <= 21,
q <= 13, m, n <= 4 full), both signs, exact integers.

***

**Significance.** The cycle side of the corpus prices periodic
words: the cycle equation of
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]] and
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] makes a
word an integer cycle word iff D(w) | rho_c(w), and the
divergence-side kill of
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] closes the
Sturmian stratum for divergent orbits. Theorem TP is the CYCLES
analog one level above the periodic stratum: it excludes, in one
uniform floor-free statement, every two-block Christoffel
concatenation u^m v^n (all rotations, both signs) from integer
cyclehood, with the known cycles escaping exactly at the |D| = 1
fence -- so any hypothetical new cycle word must be
word-combinatorially FAR from the balanced/Christoffel family,
not a perturbation of it.

**Statement notes (fidelity).** The source row of record is the
unified-killer row of the source program's cross-face armada (its
registry id L411, alias night3_theorem_tp), which carries an
independent fresh-context adversarial verification THERE (its
Tier 1; the split-rigidity engine was rediscovered four times) --
standing this tree records but cannot warrant. The
complementary-coverage clause (UK-1/UK-2, support law, 54 classes, Pillai
certificates) is recorded as the source estate's coverage
inventory; its certificates live in the source estate and are not
re-run here. Two caveats declared by the source row travel with
the adoption and bind consumption: (a) a literature pass is owed
before mint-grade consumption -- the Halbeisen-Hungerbuhler 1997
Lemma 9 / Knight neighborhood has not been searched against this
statement; (b) UK-2's Rhin import is unverified against the French
original (22x slack, declared by the source), so UK-2 is a
declared-unverified literature import, not coverage of record.
The companion beyond-pair flank of the same lane
(source id L412, author-grade, REPAIRED SCOPE) is deliberately NOT
adopted as a clause: U4-C proves every single
ADJACENT-TRANSPOSITION defect of s^N integer-cycle-free -- not the entire
area-1 shell -- plus the gap-2 alphabet program ({1,4} closed
completely; per-alphabet exclusion a terminating procedure) and
the executed P13 overflow repair with its exact 1,086-scale
all-empty census; consult that row before extending TP beyond
the pair family. Its board-status shadow rows (source ids L421,
L422 in part) carry no operative content beyond this adjudication.

**How to verify.** `evidence/main.py` regenerates the small-slope
grid deterministically: all lower Christoffel words with slopes
p/q, p <= 13, q <= 8; every Farey-adjacent same-sign pair with
|D(u) D(v)| >= 2; every m, n <= 3 (`--full`: p <= 21, q <= 13,
m, n <= 4); both signs c; and checks
gcd(rho_c(u^m v^n), D(u^m v^n)) <= |D|/2 with exact integer
arithmetic (thousands of cases; exit 0 = green; seconds quick,
under a minute full). The full theorem quantifies over ALL m, n --
the grid is a spot check of the adopted statement, not a proof.

**Standing.** Adopted from the source row of record at its
recorded standing; the gcd bound re-verified in-tree on the
exhaustive small grid above with zero violations. Recorded by the
filing author (tier 0); never promoted by its own filer.

**Literature.** The owed pass's two legs are shelf-held, awaiting
execution rather than consumed:
the cycles shelf holds [[library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|Halbeisen-Hungerbuhler 1997 (the Lemma 9 neighborhood)]] and [[library/knight_2026_high_cycles/_index|Knight 2026]] -- the declared prior art this claim's binding literature pass must search before any mint-grade consumption; the hook is
prospective until that pass runs.
[[library/rhin_1987_pade_effective_measures/_index|The Rhin 1987 card (claims checked on L328's direct read; proof not verified) documents the source chain behind UK-2's declared-unverified Rhin import (22x slack)]] -- a recorded
import, not coverage of record.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the night-armada exclusion front: the one uniform floor-free
statement pushing cycle exclusion a level above the periodic stratum,
onto the two-block Christoffel concatenations]].

## Roadmap

- [x] Adopted row of record with the TP gcd bound re-verified
  in-tree on the exhaustive small-slope Farey grid, both signs,
  exact integers, zero violations.
- [x] Fidelity fences drawn: the L412 flank deliberately not
  adopted; UK-1/UK-2 and the coverage inventory recorded, not
  warranted.
- [ ] The owed literature pass (Halbeisen-Hungerbuhler 1997 Lemma 9
  / the Knight neighborhood) -- binding before any mint-grade
  consumption.
- [ ] Verify UK-2's Rhin import against the French original (22x
  slack declared) if UK-2 is ever to become coverage of record.
- [ ] Independent in-tree adversarial verification (tier 0 -> 1;
  the source's own verification is standing this tree records but
  cannot warrant).

**Next:**

1. The literature pass -- it gates every mint-grade consumer and is
   the cheapest of the open items.
2. A fresh-context adversarial pass in-tree, including the full
   theorem's proof (the grid is a spot check, not a proof).
3. Consult the source's L412 row before any extension of TP beyond
   the pair family, per the statement notes.
