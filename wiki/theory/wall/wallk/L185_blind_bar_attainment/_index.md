---
name: theory/wall/wallk/L185_blind_bar_attainment
desc: |
  L185 (blind bar attainment): at q = 3, c = +1, on INTO-1 odd
  chains, the sign-blind bound rho(V) >= 3^r - 2^r is attained at
  every length r by an explicit witness family (2 is a primitive
  root mod 3^r, so the completion congruence is always solvable).
  Known minima 1, 3, 151, 26512143 reproduced. The gap object
  g(r; c) = min rho - bar is identically zero at both signs;
  above-bar floors die per r and on every bar-attaining (r, E)
  class. Proved; map: charter M_{3,c}, Syracuse block form.
tags: []
sources: []
id: L185
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin -- the minus-sign member of the family pair), in
  Syracuse block form on odd v: v -> (3v + c)/2^e with
  e = v_2(3v + c) >= 1 (full extraction). An INTO-1 odd chain of
  length r is v_0 -> v_1 -> ... -> v_r = 1 with all v_i odd; its
  word V = (e_0, ..., e_{r-1}) in orbit order, partial sums
  E_i = e_0 + ... + e_i, E = E_{r-1}, and
  rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}} (E_{-1} = 0), so
  that realized chains satisfy the margin identity
  2^E - 3^r v_0 = c rho(V). Then: (I) BLIND BAR (word arithmetic,
  c-free): every letter has e_i >= 1, so
  rho(V) >= 3^r - 2^r = (q^r - 2^r)/(q - 2) at q = 3, with equality
  iff e_0 = ... = e_{r-2} = 1 (all-ones prefix; rho does not read
  the last letter). (II) ATTAINMENT AT EVERY r (q = 3, c = +1): put
  j = (3^(r-1) + 1)/2 and t + 1 = (2^(3^(r-1)) + 1)/3^r; then
  v_0 = 2^r (t + 1) - 1 realizes the word (1, ..., 1, 2j) (r - 1
  ones), its chain ends at 1, and rho = 3^r - 2^r exactly. The
  ingredients: the all-ones-prefix class at length r - 1 is exactly
  v_0 == -1 mod 2^r; completion into 1 with last letter 2j holds
  iff 2^(2j - 1) == -1 mod 3^r; 2 is a primitive root mod 3^r
  (order 2*3^(r-1)), so the solutions are exactly
  2j - 1 == 3^(r-1) mod 2*3^(r-1) and the congruence is solvable at
  every r; LTE gives nu_3(2^(3^(r-1)) + 1) = r exactly, so t + 1 is
  a positive integer prime to 3. The minimal witnesses reproduce
  the known minima v_0 = 1, 3, 151, 26512143 at r = 1, 2, 3, 4.
  (III) GAP OBJECT DIES: g(r; c) = min_{realized} rho - (3^r - 2^r)
  satisfies g(r; +1) = 0 for all r (by (II)) and g(r; -1) = 0 for
  all r (the c = -1 all-ones fixed chain at 1: 3*1 - 1 = 2, e = 1
  at every step); g is identically zero at q = 3. (IV) FLOOR KILL,
  SCOPED: any uniform floor f(r) > 3^r - 2^r at some r is refuted
  by that r's witness; bar-attaining chains realize unboundedly
  many E at fixed r (the last letter ranges over the arithmetic
  progression 2j - 1 == 3^(r-1) mod 2*3^(r-1)), so floors above the
  bar die on every bar-attaining (r, E) class as well. On realized
  classes that are NOT bar-attaining, above-bar floors survive:
  at (r, E) = (2, 10), c = +1, bar-attainment needs
  9v = 2^10 - 5 = 1019, insolvable mod 9, and the class minimum is
  mu_+(2, 10) = 7 > 5 = bar, attained by 113 -> 85 -> 1, word
  (2, 8); the cousin has mu_-(2, 10) = 11 via 115 -> 43 -> 1, word
  (3, 7). Per-class minima are sign-variant from (r, E) alone, and
  that variance is congruence-forced bookkeeping
  ([[theory/wall/wallk/L186_realized_class_congruence/_index|L186]]).
  (V) NOT q = 3-SPECIAL WHERE 2'S POWER RESIDUES ALLOW: the same
  mechanism attains the general-q bar (q^r - 2^r)/(q - 2) at
  q = 9, r = 2 (witness 101 -> 455 -> 1, word (1, 12),
  rho = 11 = (81 - 4)/7) and q = 17, r = 2 (rho = 19 = (289-4)/15;
  2^32 == 154 mod 289 supplies the completion); at general (q, r)
  attainment reduces to an explicit power-residue condition on 2
  at q-power moduli [map: charter family M_{q,c}, Syracuse block
  form; the shared tools package fixes the definitions].
status: proved
tier: 0
lean: Collatz.L185.claim
depends_on: []
created: 2026-07-23T20:50:00Z
updated: 2026-12-04T03:27:45Z
---

# theory/wall/wallk/L185_blind_bar_attainment

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L185_blind_bar_attainment/_proof|_proof]]: Proof of L185 (blind bar attainment): the blind bar with its
equality case, the explicit witness family built from the
completion congruence 2^(2j-1) == -1 mod 3^r (2 a primitive root
mod 3^r, LTE for exactness), death of the gap object at both
signs, the scoped floor kill with the (2, 10) surviving-floor
example, and the general-q power-residue reduction.

[[theory/wall/wallk/L185_blind_bar_attainment/evidence/_index|evidence/]]: Machine evidence for L185: LTE exactness at r = 1..6, the witness
family replayed through the 2^249-scale r = 6 witness (bar and
margin identity exact), the known minima 1, 3, 151, 26512143, the
r = 4 chain peak above 10^7, an exhaustive both-sign INTO-1 census
for the bar and its equality case, two distinct-E bar-attaining
chains at fixed r, the (2, 10) obstruction with its class minima,
the q = 9 and q = 17 instances, and the c = -1 all-ones loop.

***

**Significance.** The bar rho >= 3^r - 2^r is the strongest lower
bound on the cycle/chain functional rho that pure word arithmetic --
sign-blind data in the sense of
[[theory/wall/wallk/L157_consumption_necessity_cells/_index|L157]] -- can see: it
reads only "every letter is at least 1". This page proves the bar is
sharp at every length, on the c = +1 side, by an explicit witness
family. The consequence is a dead end made theorem: no gap opens
between the blind bar and realized chains, so no floor argument
working from (r) alone -- nor from any bar-attaining (r, E) class --
can separate the Collatz side from its 3n-1 cousin. Whatever
separates the signs must be read elsewhere: in per-class residue
bookkeeping (L186) or in realized value data.

**Conventions.** Charter family M_{q,c} at q = 3: odd step
x -> 3x + c, even step x -> x/2; c = +1 is the Collatz map, c = -1
the 3n-1 cousin, the minus-sign member of the +/- family pair, and
the pair convention is part of every statement here. Syracuse block
form on odds: v -> (3v + c)/2^e, e = v_2(3v + c) (full extraction;
e >= 1 on odds by parity). Words are in orbit order (v_0's letter
first). The shared tools package fixes these definitions. The bar at
general q is (q^r - 2^r)/(q - 2), specializing to 3^r - 2^r.

**Scope.** The theorem is about realization of the minimizing word
class: witnesses are built backward from 1, and no
Collatz-equivalent statement (about forward orbits of arbitrary
starting values) is made or implied. Witness sizes grow doubly
exponentially -- v_0 is asymptotically 2^(3^(r-1)+r)/3^r, and
already the r = 4 chain passes through 89478485 > 10^7 -- so any
enumeration fenced by value systematically misreads attainment as
failure. The floor kill in (IV) is scoped exactly: r-only floors are
fully killed; (r, E)-floors die on bar-attaining classes; on
non-bar-attaining realized classes above-bar floors survive, and a
survivor carrying sign-variant content beyond the mod-3^r
bookkeeping of L186 must either resolve the class-shift question
recorded there or read realized value data. Higher-level resolution
of that shift question (at r <= 6) belongs to successor rows: the
closure pair
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] and
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] in the wider wall
program.

**Area frame.** [[theory/wall/_index|The wall chapter carries this claim
as one of its three headline theorems — an exact price, not a mere
impossibility: the sign-blind bar 3^r - 2^r is attained at every r
by an explicit witness family, so blind floors are exactly priced
and the gap object a sign-blind floor argument would need is
identically zero at both signs]].

**Standing.** Proved. Evidence green in both modes
(`evidence/main.py`): full replays the witness family through
r = 6 (numbers at the 2^249 scale) and an exhaustive both-sign
INTO-1 census; `--quick` stops the family at r = 5 and shrinks the
census. The declaration named in the `lean:` field,
`Collatz.L185.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded: the grade is the author's (tier 0).

## Roadmap

- [x] Proved: the blind bar with its equality case, attainment at
  every r by the explicit witness family, death of the gap object
  at both signs, the scoped floor kill, and the general-q
  power-residue reduction (see [_proof.md](_proof.md)). Tier 0
  (author-recorded).
- [x] Evidence green in both modes: the witness family replayed
  through r = 6, the known minima 1, 3, 151, 26512143, the (2, 10)
  obstruction, and the q = 9 and q = 17 instances.
- [ ]
  [[research/wall/wallk/blind_bar_attainment_l185/doors/general_q_attainment/_index|general_q_attainment]]
  (open): classify the (q, r) where the power-residue condition fails;
  there the bar is unattained, so g(q, r) > 0 wherever length-r INTO-1
  chains are realized. The condition fails at (q, r) = (21, 2) for
  both signs, by a hand computation on the door. No INTO-1 chain of
  length 2 exists at q = 21, by a second argument on the door, so no
  gap follows there. No second reader has read either argument. What
  is still wanted is a pair that fails the condition and carries a
  realized chain of length r.
- [ ] [[research/wall/wallk/blind_bar_attainment_l185/doors/c2b_shift/_index|c2b_shift]]
  (dormant pointer): the class-shift question lives at L186's
  mu-shift door; resolved at r <= 6 by successor rows, the r >= 7
  residual owned there.

**Next:** 1. The general-q door's constructive half: transfer the
q = 3 proof template to q with 2 of small index in the unit group,
proving attainment at every r where the needed residue lies in the
subgroup generated by 2. 2. The obstructive half -- one (q, r)
where the condition provably fails and a length-r INTO-1 chain is
realized. The door has the failure at (21, 2), where no chain of
length 2 is realized. No other word class needs
ruling out: by (I)'s equality case only all-ones-prefix words reach
the bar, so failure of the condition leaves the bar unattained, and
g(q, r) > 0 follows once some length-r INTO-1 chain is realized.

## Research

Approaches and exploratory work concerning L185 are collected in
[[research/wall/wallk/blind_bar_attainment_l185/_index|its research collection]].
