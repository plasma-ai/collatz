---
name: models_computation/L274_per_r_buchi_definability
desc: |
  L274 (per-r Buchi definability): over the committed INTO-1
  odd-chain domain at q = 3 (full extraction, orbit words), the
  realized register set Real_r^c is defined, for every FIXED
  r >= 1 and both signs c = +-1, by one existential FO(N, +, V_2)
  formula — hence 2-automatic, with every per-class floor question
  decidable. With tower collapse (R-a), positivity automaticity
  (R-b), TWIN-DISJ, and the cycle-face reduction CYC-A. No
  uniform-in-r claim. Proved.
tags: []
sources: []
id: L274
statement: |
  Fix r >= 1 and a sign c in {+1, -1}. Domain (the committed
  INTO-1 odd-chain convention at q = 3, full extraction): orbit
  words w = (e_0, ..., e_{r-1}) with letters e_i >= 1, prefix sums
  E_i = e_0 + ... + e_{i-1} (E_0 = 0), total E = sum_i e_i,
  x_i := 2^(E_i) (so x_0 = 1), X := 2^E, and register
  rho(w) = sum_{i=0}^{r-1} 3^(r-1-i) 2^(E_i); w is REALIZED iff
  the backward walk v_j = (2^(e_j) v_{j+1} - c)/3 from v_r = 1
  stays in the odd positive integers (v = 1 mid-chain allowed; no
  properness clause; oddness and positivity are automatic given
  integrality of every step — the binding requirement is the
  3-divisibility). THEOREM (Lemma REG): w is realized iff
  (i) 2 x_i <= x_{i+1} for all i and 2 x_{r-1} <= X (the
  power-of-2 chain), (ii) for every j = 0..r-1:
  X - c sum_{i=j}^{r-1} 3^(r-1-i) x_i == 0 (mod 3^(r-j)) (the
  unit-cleared suffix tower, fixed moduli and coefficients), and
  (iii) X - c rho > 0. Hence Real_r^c = {(X, rho)} is defined by
  an existential FO(N, +, V_2) formula Phi_r^c whose register-
  equality conjunct rho = sum_i 3^(r-1-i) x_i is load-bearing, so
  Real_r^c is 2-automatic per fixed r and every per-class floor
  question is decidable; the r-dependence of the template is
  constants only. Further: (R-a) level 0 of the tower implies
  every level — one congruence X == c rho (mod 3^r) suffices;
  (R-b) given (i)+(ii), positivity (iii) is automatic; (TWIN-DISJ)
  at fixed (r, E) the realized word sets of the two signs are
  disjoint; (CYC-A) the anchored cycle sentence per (m, A) is
  decidable via a finite A-range at c = -1 and an A-free anchor
  bound at c = +1. No uniform-in-r sentence is claimed. [map:
  FO(N, +, V_2) / synchronized two-track lsd-first 2-automata over
  the committed INTO-1 odd-chain domain at q = 3, fixed r]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T17:54:11Z
updated: 2026-07-26T23:57:44Z
---

# models_computation/L274_per_r_buchi_definability

[[models_computation/_index|..]]

[[models_computation/L274_per_r_buchi_definability/_proof|_proof]]: Proof of
L274 (per-r Buchi definability): the telescoping identity (T_j), unit-clearing
of the variable divisions into a fixed-modulus suffix tower, backward positivity
(R-b), the tower collapse (R-a), TWIN-DISJ, the cycle-face reduction CYC-A, and
the sign-consumption localization. Domain facts of the committed INTO-1
convention re-derived on-page.

[[models_computation/L274_per_r_buchi_definability/doors/_index|doors/]]: Doors
of L274: the uniform-in-r sentence closed as posed (two named kill routes —
Reading A modulo the unminted Gap A, Reading B by FACT B; not an impossibility
theorem); PREPEND(r) at general r, a named conjecture owned elsewhere with
r <= 4 machine-proved here; two untaken roads (parameterized / regular-cost
automata, base-3-side logics); and the walled refutation door carrying the
register-equality and positivity-convention incidents as mutation legs.

[[models_computation/L274_per_r_buchi_definability/evidence/_index|evidence/]]:
Machine evidence for L274: encoding-vs-simulation sweep (12390 pairs, r <= 4,
E <= 20), R-a/R-b, TWIN-DISJ, register-equality and positivity-convention
mutations, CYC-A at m <= 7, diagonal cells; full mode builds the R-a-licensed
two-track deciders from scratch (minimized 5/13/46/158 and 5/13/45/156) and
proves the 8/8 prepend language equalities uncapped. ~0.2 s quick, ~30 s full;
exact integers.

[[models_computation/L274_per_r_buchi_definability/leads/_index|leads/]]: Leads of L274: the Buchi undefinability complement -- a 2026
preprint proving the arbitrary-step transition relation of
generalized Collatz maps not definable in Buchi arithmetic, the
external negative complement of the per-r positive result and a
prior-art fence for the per-r/uniform boundary.

***

**Statement.** Fix r >= 1 and a sign c in {+1, -1}. The domain is
the committed INTO-1 odd-chain convention at q = 3 with FULL
EXTRACTION and ORBIT words: w = (e_0, ..., e_{r-1}), letters
e_i >= 1, prefix sums E_i = e_0 + ... + e_{i-1} (E_0 = 0), total
E = sum_i e_i, x_i := 2^(E_i) (so x_0 = 1), X := 2^E, register
rho(w) = sum_{i=0}^{r-1} 3^(r-1-i) 2^(E_i), and margin identity
2^E - 3^r v_0 = c rho. The word w is REALIZED iff the backward
walk v_j = (2^(e_j) v_{j+1} - c)/3 from v_r = 1 stays in the odd
positive integers. Two convention pins are part of the statement:
v_j = 1 mid-chain is ALLOWED (the committed engine carries no
properness clause), and positivity is X - c rho > 0 — not
c (X - c rho) > 0, which kills every minus chain.

**Lemma REG.** w is realized if and only if

- (i) x_1, ..., x_{r-1}, X are powers of 2 with 2 x_i <= x_{i+1}
  and 2 x_{r-1} <= X (letters e_i >= 1);
- (ii) for every j = 0..r-1:
  X - c sum_{i=j}^{r-1} 3^(r-1-i) x_i == 0 (mod 3^(r-j)) — the
  unit-cleared suffix tower, with FIXED moduli 3^(r-j) and FIXED
  coefficients 3^(r-1-i);
- (iii) X - c rho > 0, where rho = sum_{i=0}^{r-1} 3^(r-1-i) x_i.

Consequently Real_r^c := {(X, rho) : some realized w has these
values} is defined by the existential FO(N, +, V_2) formula
Phi_r^c(X, rho) = EXISTS x_1 ... x_{r-1} [pow2 atoms + the chain
of (i) + the register equality rho = sum_i 3^(r-1-i) x_i + the r
congruences of (ii) + X - c rho > 0], where pow2(y) := (V_2(y) =
y). The REGISTER-EQUALITY conjunct is LOAD-BEARING: without it the
formula is extensionally wrong — (X, rho) = (16, 1) at r = 2,
c = -1 satisfies the remaining conjuncts via x_1 = 8 while
Real_2^- at X = 16 is exactly {(16, 11)}. By
Buchi-Bruyere-Hansel-Michaux-Villemaire, Real_r^c is 2-automatic
for every fixed r, and every per-class floor question ("exists
realized (X, rho) with X == t (mod 3^r) and rho < B") is
decidable. The template is uniform in r — its only r-dependence is
the constants 3^(r-1-i), 3^(r-j) and the variable count — but no
uniform-in-r SENTENCE is claimed at any tier (see the doors).

**Companion lemmas on this row.**

- **R-a (tower collapse).** Levels j >= 1 of (ii) are implied by
  level 0: one congruence X == c rho (mod 3^r) suffices. This
  licenses the decider architecture — a word-shape automaton
  crossed with ONE mod-3^r congruence tracker.
- **R-b (positivity automaticity).** Given (i)+(ii), the backward
  chain is automatically positive: (iii) holds on the INTO-1 face
  with no extra clause.
- **TWIN-DISJ.** At fixed (r, E) the realized word sets of the
  two signs are disjoint: level 0 reads rho == c 2^E (mod 3) and
  2^E != -2^E (mod 3). The twin split is a theorem of the
  encoding.
- **CYC-A (cycle face).** The per-m cycle sentence at sign c is
  the same encoding anchored at v_m = x; it is decided per (m, A)
  via the cycle equation x (2^A - 3^m) = c rho, a finite A-range
  when c = -1, and an A-free anchor bound when c = +1.

**Significance.** This is the definability floor of the register
calculus: it turns the per-r floor procedure into a DECIDER — one
existential sentence and one synchronized two-track automaton per
fixed r, with complete (uncapped) decision procedures on top — and
it localizes exactly where sign arithmetic is consumed (the tower
congruences and the ray selection). The load-bearing register
equality and the two convention pins are the statement's fidelity
core: dropping any of them changes the defined language. The
uniform-in-r question is deliberately NOT part of the claim — the
uniform object survives at the template/functor level only, and
the doors record why the object-level uniform sentence is dead as
posed. The prepend transport PREPEND(r) is a named conjecture
owned elsewhere; its r <= 4 instances are machine-proved here.

**Area frame.** [[models_computation/_index|The models_computation
chapter frames the definability lane this claim opens: the per-r
automatic layer over the odd-chain domain, with every per-class
floor question decidable]].

**How to verify.** Read [_proof.md](_proof.md) — the telescoping
identity (T_j), unit-clearing, and backward positivity are
self-contained; the domain facts consumed from the committed
INTO-1 convention are re-derived on-page. Then run the evidence:
`python3 evidence/main.py --quick` (~0.2 s: encoding-vs-simulation
sweep, tower collapse, positivity automaticity, twin disjointness,
register-equality mutation, positivity-convention mutation, cycle
face at small m, diagonal cells) and `python3 evidence/main.py`
(full, ~30 s: adds the r <= 4 automaton membership sweep and
the r -> r+1 prepend language-equality instances up to the
r = 4 -> 5 probe). Exit 0 = green; exact integers only.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is
self-contained given the committed INTO-1 domain convention, whose
consumed facts (backward-walk realization, margin identity,
convention pins) are stated and re-derived on-page — the domain
commitment itself is a cross-area artifact and is consumed as an
interface, not re-proved. Machine evidence green in quick and full
modes. The realized-set characterization, the four companion
lemmas, and all machine instances (r <= 4, both signs) are this
claim; the uniform-in-r sentence is excluded by construction, and
PREPEND(r) at general r is a named conjecture routed to the area
that owns the r >= 7 residual. Holding at tier 1: an independent
fresh-context verification campaign, frozen before author contact,
verified Lemma REG against backward-walk simulation on 23,872
word/sign pairs at r <= 5 and E <= 22 — beyond the committed grid
— with zero mismatches, re-derived R-a, R-b, TWIN-DISJ, the
load-bearing (16, 1)-versus-(16, 11) witness and the positivity
pin, rebuilt the deciders in a different architecture (shape-NFA x
congruence-DFA product with its own subset construction and Moore
minimization) reproducing the minimized counts exactly including
sign assignment (5/13/46/158 at c = -1, 5/13/45/156 at c = +1,
547/544 at r = 5), confirmed all eight prepend language equalities
uncapped on its own automata and the unminimized-product-artifact
diagnosis, established structural independence (deciders consume
only Lemma REG constants; the evidence reads no external input),
decided CYC-A completely at m <= 7 with the three known 3n - 1
cycles as exactly the witnesses, re-derived every _proof.md section-9
figure, and caught all four planted mutations. Its census also
established that the walk clause's oddness check is dead code —
the fact now recorded in the statement parenthetical. No Lean
declaration is planned for this claim.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): Lemma REG with the
  load-bearing register equality and both convention pins, plus the
  companion lemmas R-a, R-b, TWIN-DISJ, and CYC-A.
- [x] Tier 1: an independent frozen fresh-context campaign verified
  Lemma REG on 23,872 pairs beyond the committed grid, rebuilt the
  deciders in a different architecture reproducing the minimized
  counts exactly, confirmed all eight prepend equalities uncapped,
  and caught all four planted mutations.
- [x] Machine evidence green in both modes; the two historical near-misses
  preserved as mutation legs and the refutation program walled at
  [[models_computation/L274_per_r_buchi_definability/doors/refute_the_definability/_index|refute_the_definability]].
- [x] The uniform-in-r sentence closed as posed (priced judgment, two named kill
  routes, not an impossibility theorem) at
  [[models_computation/L274_per_r_buchi_definability/doors/the_uniform_sentence/_index|the_uniform_sentence]].
- [ ] GAP A unminted: the min-DFA growth lower bound
  (min-DFA(Real_r^c)/log r -> infinity) that would turn Reading A's
  judgment wall into a theorem.
- [ ] PREPEND(r) at general r, a named conjecture owned elsewhere with r <= 4
  machine-proved here:
  [[models_computation/L274_per_r_buchi_definability/doors/prepend_at_general_r/_index|prepend_at_general_r]].
- [ ] Two roads never taken against the uniform wall, recorded not planned:
  [[models_computation/L274_per_r_buchi_definability/doors/untaken_roads/_index|untaken_roads]].

**Next:**
1. Mint GAP A — the measured minimized sizes (5/13/46/158/547, a
   Theta(3^r) pattern) are the calibration data, and finite instance
   data can never close Reading A without it.
2. Prove PREPEND(r) at general r: the derivation sketch on
   [_proof.md](_proof.md) is essentially a complete proof; the
   conjecture status is scope conservatism, so the work belongs with
   the area holding the r >= 7 residual.
3. Any reopening of the uniform wall goes through the untaken roads:
   a mechanism the section bound does not see, or base-3-side /
   mixed-base logics for the tower moduli.
