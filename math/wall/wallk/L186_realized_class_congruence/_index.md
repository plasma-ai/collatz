---
name: wall/wallk/L186_realized_class_congruence
desc: |
  L186 (realized class congruence): on every realized INTO-1 odd
  chain at q = 3, sign c, the identity rho == c 2^E (mod 3^r)
  holds. At fixed (r, E) the two signs' realized rho values
  therefore occupy disjoint residue
  classes mod 3^r, so per-class minima differ wherever both signs
  realize a class: that sign-variance is congruence-forced
  bookkeeping, not discovered sign content. Census r <= 4, E <= 20:
  43/43 shared classes differ. Proved; map: charter M_{3,c},
  Syracuse block form.
tags: []
sources: []
id: L186
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin -- the minus-sign member of the family pair), in
  Syracuse block form on odd v: v -> (3v + c)/2^e with
  e = v_2(3v + c) >= 1. For an INTO-1 odd chain
  v_0 -> ... -> v_r = 1 with word V = (e_0, ..., e_{r-1}) in orbit
  order, E = e_0 + ... + e_{r-1} and
  rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}} (E_{-1} = 0),
  realized chains satisfy the margin identity
  2^E - 3^r v_0 = c rho(V). Then: (I) CONGRUENCE: every realized
  INTO-1 odd chain of length r at sign c satisfies
  rho(V) == c 2^E (mod 3^r). (II) DISJOINTNESS: at fixed (r, E)
  with r >= 1, the residue classes 2^E and -2^E are distinct mod
  3^r (their difference 2^(E+1) is prime to 3), so the rho values
  realized at the two signs in a common (r, E) class lie in
  disjoint residue classes mod 3^r; in particular the per-class
  minima mu_c(r, E) = min {rho : realized at sign c in class
  (r, E)} satisfy mu_+(r, E) != mu_-(r, E) wherever both signs
  realize the class. (III) GRADE: the sign-variance of per-class
  minima visible from (r, E) alone is therefore mod-3^r-forced
  bookkeeping -- determined by which residue class each sign is
  confined to, not by any discovered sign content. Machine census
  under caps r <= 4, E <= 20: 43 classes realized by both signs,
  minima differing in 43/43, alongside 27 one-sign-only classes
  [map: charter family M_{3,c}, Syracuse block form; the shared
  tools package fixes the definitions].
status: proved
tier: 0
depends_on: [L185]
created: 2026-07-23T21:00:00Z
updated: 2026-07-23T22:20:41Z
---

# wall/wallk/L186_realized_class_congruence

[[wall/wallk/_index|..]]

[[wall/wallk/L186_realized_class_congruence/_proof|_proof]]: Proof of L186
(realized class congruence): the margin identity by downward induction on the
chain, reduction mod 3^r to the congruence rho == c 2^E, disjointness of the two
signs' residue classes from 3 not dividing 2^(E+1), and the forced separation of
per-class minima -- with a closing remark on exactly what the congruence does
not decide (the class-shift question).

[[wall/wallk/L186_realized_class_congruence/doors/_index|doors/]]: Doors of
L186: the class-shift question -- whether the sign flip acts on per-class minima
as the pure exponent relabeling E -> E + 3^(r-1) that the congruence makes
well-posed -- with its table evidence, its r <= 3 effectiveness fence, and the
pointer to its resolution at r <= 6 in successor rows.

[[wall/wallk/L186_realized_class_congruence/evidence/_index|evidence/]]: Machine
evidence for L186: the congruence rho == c 2^E mod 3^r, the margin identity, and
the two-way rho computation on every chain of a both-sign INTO-1 census;
residue-class disjointness; the forced-apart per-class minima (43 shared
classes, 43/43 differ, 27 one-sign-only at full caps); the headline minima; the
shift-compatibility fact 2^(3^(r-1)) == -1 mod 3^r; and the door's 60/60
shift-table exhibit with its explicit r = 4 fence.

***

**Significance.** This is the bookkeeping theorem that keeps the
wall program honest about "sign-dependence" found in class data. The
per-class minima of rho are sign-variant -- mu_+(2, 4) = 7 against
mu_-(2, 4) = 11, mu_+(3, 10) = 79 against mu_-(3, 10) = 29 -- and
absent this page that variance could be mistaken for genuine sign
content extracted from word-class data. The congruence says
otherwise: the margin identity confines each sign's realized rho
values to a single residue class mod 3^r, the two classes are
disjoint, and the minima are forced apart by arithmetic that reads
nothing but (r, E, c). Any claim of sign content in class-level
statistics must first quotient out this congruence; what would
remain, if anything, is the class-shift question recorded at this
page's door. The bar-attainment theorem
[[wall/wallk/L185_blind_bar_attainment/_index|L185]] supplies the frame
(realized classes, the bar, the witness family) and the surviving
above-bar floors whose sign-variance this page explains.

**Conventions.** Charter family M_{q,c} at q = 3: odd step
x -> 3x + c, even step x -> x/2; c = +1 is the Collatz map, c = -1
the 3n-1 cousin, the minus-sign member of the +/- family pair, and
the pair convention is part of the statement. Syracuse block form on
odds: v -> (3v + c)/2^e, e = v_2(3v + c) (full extraction; e >= 1 on
odds by parity). Words in orbit order; the shared tools package
fixes these definitions.

**Scope.** The congruence is about realized chains only -- it says
nothing about which residues in the permitted class are actually
attained, and nothing about value data along chains. The census caps
(r <= 4, E <= 20) bound only the machine exhibit in (III); parts (I)
and (II) are proved for all r and E. The one question deliberately
not settled here is whether the sign flip acts on per-class minima
as a pure exponent relabeling; that is the door below, resolved at
r <= 6 by successor rows
([[wall/chains/L224_c2b_theorem_r6/_index|L224]], in the closure
arc around
[[wall/chains/L245_direction_b_closure_r5/_index|L245]]) with
the r >= 7 residual open.

**Area frame.** [[wall/_index|The wall chapter's tier-honesty about
sign findings runs through this claim: per-class minima are
sign-variant, and this bookkeeping theorem proves that variance is
congruence-forced — mod-3^r arithmetic reading nothing but
(r, E, c) — so any claimed sign content in class statistics must
first quotient out this congruence before the chapter counts it as
a wall crossing]].

**Standing.** Proved. Evidence green in both modes
(`evidence/main.py`): the congruence and the two-way rho computation
on every census chain, the disjointness-forced minima census, the
headline minima, and the door's shift-table exhibit with its fence.
The grade is the author's (tier 0).

## Roadmap

- [x] Proved: the congruence (I) and disjointness (II) for all r
  and E, the forced separation of per-class minima (III) with the
  43/43 census exhibit (see [_proof.md](_proof.md)). Tier 0
  (author-recorded).
- [x] Evidence green in both modes, including the door's 60/60
  shift-table exhibit with its explicit r = 4 fence.
- [ ]
  [[wall/wallk/L186_realized_class_congruence/doors/mu_shift_question/_index|mu_shift_question]]
  (open): the r >= 7 residual of the class-shift question -- whether the sign
  flip is the pure exponent relabeling mu_c(r, E) = mu_{-c}(r, E + 3^(r-1));
  r <= 6 is resolved by successor rows (L224, in the closure arc around L245).

**Next:** 1. Push the mu-shift residual at r = 7, where the door
warns value-fenced enumeration cannot reach the classes that matter
(bar-attaining witnesses grow doubly exponentially) -- any advance
needs word-side enumeration rather than value sweeps. 2. A failure
anywhere would be a genuine value-free sign datum in class minima,
exactly the object the wall program hunts; keep the shift question
first in line among this stratum's opens.
