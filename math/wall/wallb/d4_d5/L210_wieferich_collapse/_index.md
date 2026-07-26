---
name: wall/wallb/d4_d5/L210_wieferich_collapse
desc: |
  L210 (Wieferich moduli): at any Wieferich prime p the INTO-1
  inventory is EMPTY at every depth r >= 2 (Theorem W); depth 1 is
  nonempty (c = +1 always; c = -1 iff -1 in <2> mod p) and
  trivially attained. Corollary P: no gap cell at any odd prime;
  the gap terrain is confined to p^k, k >= 2, p Wieferich. The W4
  level-2 sweep decides the first confined cells: three attain,
  one is empty -- no gap cell exhibited anywhere. Proved; map:
  charter family per L206.
tags: []
sources: []
id: L210
statement: |
  Charter family at odd prime power q, sign c in {+1, -1}, under
  the conventions of L206 (the shared `tools` package fixes the
  definitions). FENCE (loud): p in {1093, 3511} are the only KNOWN
  Wieferich primes (p^2 | 2^{p-1} - 1; none other below 2^64 -- an
  external search bound, consumed as a fence only); the
  prime-indexed statements are proved for ALL Wieferich primes,
  the cell decisions are computed at the two known ones. LEMMA W1
  (order stall): d = ord_p(2) has ord_{p^2}(2) = d and
  p^2 | 2^d - 1 (d = 364 at 1093, 1755 at 3511). LEMMA W2
  (c = +1): every INTO-1 final step has p v_last + 1 = 2^{kd} and
  v_last = (2^{kd} - 1)/p == 0 mod p. LEMMA W3 (c = -1, when -1 in
  <2> mod p): d is even, p^2 | 2^{d/2} + 1, and v_last == 0 mod p
  for every admissible e = d/2 + kd. At 1093: -1 in <2>
  (2^182 == -1 mod 1093 and mod 1093^2). At 3511: the order is odd
  at every level (1755, 1755, 1755 * 3511^2 at level 4), so -1 is
  not in <2> and the c = -1 inventory is EMPTY at every r >= 1
  outright. THEOREM W (depth collapse): a depth-2 step needs
  2^e v_last == c mod p, impossible at v_last == 0 mod p -- the
  INTO-1 inventory at every r >= 2 is EMPTY (c = +1 always; c = -1
  whenever -1 in <2>, else empty at every r >= 1); depth r = 1 is
  nonempty (c = +1 always; c = -1 iff -1 in <2> mod p) and
  trivially ATTAINED (every depth-1 chain has rho = 1 = bar_p(1)).
  COROLLARY P (odd primes are gap-free): a GAP CELL is a (q, r, c)
  with inventory NONEMPTY and bar NOT attained (only there is
  g_q(r; c) > 0 defined); at every odd PRIME q there is no gap
  cell at any (r, c) -- non-Wieferich primes by L206's Theorem D,
  Wieferich primes by Theorem W. Combined with Theorem D at
  non-Wieferich prime powers, the gap terrain among odd prime
  powers is confined to q = p^k, k >= 2, p Wieferich. LEMMA W4
  (level-2 sweep; declared hypothesis: p is NOT super-Wieferich,
  nu_p(2^{p-1} - 1) = 2 exactly, i.e. the level-2 Fermat quotient
  b with 2^d == 1 + b p^2 mod p^4 is a unit mod p --
  machine-checked at both primes): exactly, by the binomial
  expansion (every higher term carries p^4),
  2^{e_0 + kd} == 2^{e_0}(1 + k b p^2) mod p^4, so v_last(k) mod
  p^2 is an arithmetic progression with INVERTIBLE common
  difference 2^{e_0} b -- it SWEEPS Z/p^2; the target for
  predecessor letter 1 is realized, giving a depth-2 chain with
  rho = q + 2 = bar_{p^2}(2). VERDICTS (every candidate directly
  verified by modular exponentiation, no linearity trusted in the
  decision): (1093^2, 2, +1), (1093^2, 2, -1), (3511^2, 2, +1)
  NONEMPTY ATTAINED, minimal witnesses e_1 = 200246592, 417672710,
  19148594400 (FENCE: congruence-certified past any literal replay
  cap); (3511^2, 2, -1) EMPTY. Consistency leg: the inventory
  verdict equals L206's criterion verdict (u* in <2> mod p^4,
  computed independently) at all three nonempty cells. INVENTORY
  DISCIPLINE: at empty cells g_q(r; c) is UNDEFINED (an infimum
  over an empty inventory), never "positive" [map: charter family,
  INTO-1 odd domain, ORBIT words, per L206]
status: proved
tier: 0
depends_on: [L206]
created: 2026-07-24T03:35:00Z
updated: 2026-07-24T03:23:10Z
---

# wall/wallb/d4_d5/L210_wieferich_collapse

[[wall/wallb/d4_d5/_index|..]]

[[wall/wallb/d4_d5/L210_wieferich_collapse/_proof|_proof]]: Proof of L210: Lemma
W1 (order stall), W2/W3 (one p too few in every last value), Theorem W with the
r = 1 sign conditional, Corollary P's complete case split, the W4 binomial sweep
with the cell verdicts and the Lemma B consistency leg, and the terrain verdict
-- the collapse does not open a gap.

[[wall/wallb/d4_d5/L210_wieferich_collapse/doors/_index|doors/]]: Doors of L210:
wieferich_power_remainder (open) -- the confined gap terrain above the decided
cells, q = p^k at r >= 3 and k >= 3, closed by L251's stabilization theorem
under the standing known-primes fence.

[[wall/wallb/d4_d5/L210_wieferich_collapse/evidence/_index|evidence/]]: Machine
evidence for L210: Wieferich property and order stalls by divisor descent, W2/W3
integer legs, -1 membership decided twice (cyclic test + full-period scan), the
r = 1 sign conditional at all four faces including the empty (3511, 1, -1),
Theorem W direct depth-2 scans, the full W4 sweep with every letter target
verified by pow, the three committed witnesses congruence-certified, and the
Lemma B consistency leg.

***

**Significance.** The completion-failure chart of
[[wall/wallb/d4_d5/L206_completion_criterion/_index|L206]] proves
its dichotomy away from Wieferich bases; this row walks into the
excluded bases and finds the hunted object -- a genuine gap
g_q(r; c) in (0, infinity) -- has no home there either. The
structure is a precise irony: the Wieferich stall (one p too few in
every last value) KILLS all depth >= 2 structure at q = p, and the
same freed Fermat quotient RESTORES full attainment at q = p^2 by
sweeping the predecessor residues. Corollary P then closes every
odd prime outright, and after the W4 verdicts no gap cell has been
exhibited anywhere on the door's charted terrain. This is the
door-verdict row: the candidate ledger's completion-reader hope
(the s1 frame that [[wall/wallb/d4_d5/L209_word_only_kill/_index|L209]]
routes its residue to) prices against exactly this terrain -- the
gap object it would read is confined to Wieferich prime powers and
absent from every decided cell.

**Conventions.** The pair-protocol block and ORDER-COUPLING LINE on
[[wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]'s page
bind every tuple here. Order-coupling compliance for this row: all
statements are realizability/attainment facts about INTO-1
inventories; the power-residue conditions DECIDE realizability; no
congruence coordinate enters any certificate, and no certificate is
emitted. Fragment control (mandatory bracket): everything on this
page is group theory about <2> mod p^k plus Fermat-quotient
divisibility -- port-depth-zero decidable; its value is TERRAIN
(where the door's gap object can and cannot live), and no
sign-consumption is claimed.

**The r = 1 sign conditional.** Depth-1 nonemptiness is NOT
sign-free: it requires the final congruence 2^e == c mod p to be
solvable, which at c = -1 holds iff -1 in <2> mod p. At 3511 the
order 1755 is odd, so (3511, 1, -1) is EMPTY -- the conditional has
a failing instance at a known cell, which is why the statement
carries it explicitly (an unconditional "depth 1 nonempty" reading
is false there; the repair is instructive: emptiness is stronger
than the collapse, and Corollary P needs only attained-or-empty, so
nothing downstream moves).

**The terrain verdict (door datum, stated plainly).** The Wieferich collapse
does NOT open a gap. The mechanism killing depth >= 2 at q = p -- v_last == 0
mod p, one p short of a predecessor -- is exactly the mechanism restoring
attainment at q = p^2: the level-2 Fermat quotient, freed by the stall, sweeps
every predecessor residue class. After this row no gap cell g_q(r; c) in (0,
infinity) has been exhibited anywhere: the 144-cell chart has none, odd primes
have none (Corollary P), and the first confined cells at the Wieferich squares
attain. A fence-bounded "no gap found" is a fence datum, never a non-existence
theorem: the unfenced statement is the business of the
[[wall/wallb/d4_d5/L210_wieferich_collapse/doors/wieferich_power_remainder/_index|remainder
door]], whose lift (q = p^k, k >= 2, at r >= 3 and higher k; ord_{p^4}(2) = d
p^2 resumes the lift with base level p^2) is closed by
[[wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|L251]]'s
stabilization theorem -- attain-or-empty at all (p^k, r) at both known primes,
the known-primes fence staying in force.

**Scope and fences.** W1-W3 and Theorem W assume only the Wieferich
property and are proved for every Wieferich prime; W4 additionally
assumes NOT super-Wieferich -- a declared hypothesis of W4 alone,
machine-checked at both known primes (keep the split: the collapse
needs no such hypothesis). The three attaining witnesses are
congruence-certified, not literally replayed -- e_1 up to
19148594400 bits exceeds any replay cap; the certificates are exact
(integrality and letter-target congruences by modular
exponentiation), and the fence is loud. The (3511^2, 2, -1) and
(3511, r, -1) emptiness verdicts carry NO fence: the final-step
congruence is unsolvable, a complete proof.

**Area frame.** [[wall/_index|The wall chapter's terrain verdict for
the confined region: the Wieferich stall that kills all depth >= 2
structure at q = p is the same freed Fermat quotient that restores
full attainment at q = p^2, so after this row no gap cell is
exhibited anywhere decided — with the two fences that outlive the
closure (known primes, W4's super-Wieferich exclusion) kept loud]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The claim survived an independent adversarial
verification under the full audit contract (the source record's
frozen verification report; a parallel grading record files the
same lot under another letter), which re-derived the order stalls and -1
memberships and verified the ~19-gigabit-exponent modular
certificate at (3511^2, 2, +1) exactly. A later from-scratch
adversarial pass re-derived W1-W4 by hand, verified the binomial
linearity on the integers, REPRODUCED all three witness minimality
values from scratch (computing k_min from the progression
independently), confirmed the (3511, 1, -1) emptiness by
full-period scan, and graded every mathematical statement confirmed
-- its one finding was against a summary restatement of this claim
that had dropped the r = 1 sign conditional, repaired
to the form this page states; the page-level statement
always carried the conditional. Neither verdict transfers tier. The
machine evidence rebuilds all legs self-contained (divisor-descent
orders, both membership routes, direct depth-2 scans, the full
sweep with every letter target verified by pow, the committed
witnesses asserted exactly, and the Lemma B consistency leg against
[[wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]'s
criterion).

## Roadmap

- [x] Proved: Theorem W (depth collapse at every Wieferich prime,
  with the r = 1 sign conditional stated explicitly) and
  Corollary P -- no gap cell at any odd prime; the gap terrain is
  confined to p^k, k >= 2, p Wieferich.
- [x] The W4 level-2 sweep decided the first confined cells: three
  attain (witnesses congruence-certified past any replay cap), one
  empty with no fence -- no gap cell exhibited anywhere on the
  charted terrain.
- [x] Evidence leg green: all legs rebuilt self-contained, both -1
  membership routes, direct depth-2 scans, the full sweep, the
  Lemma B consistency leg against L206.
- [x] Adversarially hardened: all three witness minimality values
  carry independent reproduction, and the one finding ever raised
  was against a summary restatement, not this page; no prior
  scrutiny transfers as tier.
- [ ]
  [[wall/wallb/d4_d5/L210_wieferich_collapse/doors/wieferich_power_remainder/_index|wieferich_power_remainder]]
  -- the lift above the decided cells is closed by L251's stabilization theorem,
  but two fences outlive the closure: the known-primes bound and W4's
  super-Wieferich exclusion.
- [ ] Tier re-grade: filed tier 0; the door's candidate ledger
  prices the completion-reader hope against this terrain.

**Next:**

1. Area verification ceremony, after the root row L206 -- the
   ~19-gigabit congruence certificate and the witness minimality
   reproductions are the re-attack surface the frozen reports
   already script.
2. The unfenced remainder statement -- no gap cell at any Wieferich
   prime power, ever -- needs either a proof independent of which
   primes are Wieferich or a theorem handling the super-Wieferich
   case W4 excludes; both live on the remainder door.
