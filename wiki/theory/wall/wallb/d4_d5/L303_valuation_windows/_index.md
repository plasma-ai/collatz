---
name: theory/wall/wallb/d4_d5/L303_valuation_windows
desc: |
  STALE VERIFICATION — the marking rule keeps this fragment-survival
  dependent of refuted L204 stale. The sanctioned note records
  three enumerated clauses but does not lift the mark; only an
  independent re-verification of the dependent whole does.
  Valuation-growth windows bar-fail: v_p(c_w) cannot be a
  measure-relaxed decrease shape -- pairing caps validity density
  at 1/2 at every depth, so the exceptional set never tends to 0.
  Sigma-blind: v_p erases sign(c_w). Proved; map: shortcut T_{q,c}.
tags: []
sources: []
id: L303
statement: |
  Map convention: the shortcut map T_{q,c}(n) = n/2 for n even,
  (q n + c)/2 for n odd, q odd, c = +-1; committed instance
  (q, c) = (3, +1), twin (3, -1). A length-m parity word w has
  window affine data (o, c_w) with x_m 2^m = q^o x_0 + c_w on the
  word's residue class mod 2^m (odd letter at index i maps
  c_w -> q c_w + c 2^i, even letter fixes it). NOTATION: the
  valuation prime is written p; q stays the family multiplier
  (the source shape's own letter for the valuation prime collides
  with q).

  The candidate killed: decrease read through v_p(c_w), with
  per-depth validity domain V_theta(m) = {x : v_p(c_w(word_m(x)))
  >= theta m}, theta > 0 fixed, decrease asserted on V_theta(m)
  above a threshold, exceptional set E the complement. A
  measure-relaxed decrease shape must exhibit d(E) -> 0 along some
  schedule of (p, theta, m).

  (i) ANCHOR EXCLUSION (free). On the all-ones word,
  (q - 2) c_w(1^m) = q^m - 2^m; for p odd, p not dividing 2q, with
  d = ord_p(q 2^(-1) mod p) and C = v_p(q^d - 2^d), LTE gives
  v_p(q^m - 2^m) = C + v_p(m) if d divides m, else 0. So
  v_p(c_w(1^m)) is logarithmically bounded and the anchor family
  fails the validity hypothesis at every depth m >= K_0(p, q,
  theta), with K_0 exact (direct scan below p^(s*+1), induction
  certificate theta p^s (p - 1) > 1 above; 33-row table over the
  11 LTE-valid (p, q) pairs, p in {5, 7, 11, 13}, times theta in
  {1/10, 1/4, 1/2}; K_0(5, 3, 1/4) = 5). Jump words: 0^m has
  c_w = 0 (v_p = +infinity by convention), 0^(m-1)1 has
  v_p(c_w) = 0.

  (ii) THE KILL (unconditional, all depths). Pair each word u.[0]
  with u.[1]: their coefficients are c_u and q c_u + c 2^(m-1); an
  odd prime p dividing both would divide c 2^(m-1), impossible.
  Hence #{w : |w| = m, p | c_w} <= 2^(m-1), so (validity at depth
  m demands v_p >= theta m > 0, an integer, hence p | c_w)
  d(V_theta(m)) <= 1/2 and d(E at depth m) >= 1/2 at EVERY depth
  m >= 1, ATTAINED at m = 1 (V(1) = the even numbers). No schedule
  of (p, theta, m) makes the exceptional set density 0, so the
  candidate never reaches the density-0 coordinate where
  L204(ii)-(iii) speak; no exclusion-ledger figure enters the kill.
  The kill needs no census and no asymptotics: one pairing, all
  depths. Machine coverage: the frozen legs this verdict was first
  audited under exercised 8 of the 18 configs
  (p, q, c) in {5, 7, 11} x {3, 5, 9} x {+-1} -- p = 5 against all
  six (q, c) plus (7, 3, +1) and (11, 3, +1); the full 18-config
  grid was verified independently, and the evidence
  here enforces the full grid directly. The bound itself is
  structural for every odd p.

  (iii) LIMINF RECAST (the orbit-level form; what is and is not
  decided). The source shape's liminf form has validity set
  O_theta = union over M of onset layers O_{theta,M} =
  {x : v_p(c_w(word_m(x))) >= theta m for all m >= M}. PROVEN:
  every layer sits inside V_theta(m) for each m >= M, so upper
  density(O_{theta,M}) <= 1/2 uniformly in M; the exact census
  sharpens the layer bound at computed depths -- for theta >= 1/22
  every layer with M <= 44 has upper density <=
  703693093818/2^44 (the (p, j) = (5, 2), q = 3 zero-column total
  at depth 44; the exact share sits at the p^-j heuristic). NOT
  decided: the natural density of the full union O_theta --
  per-layer upper bounds c < 1 do not transfer to an increasing
  union. The bar verdict stands anyway: the burden is the
  candidate's exhibit d(E) -> 0, no such exhibit exists, and every
  provable bound points the other way; the missing limit exchange
  is the candidate's obligation, not the kill's.

  (iv) DECREASE FALSE ON V ITSELF (independent second kill,
  fenced). Exact census DP N_{p^j}(m, k) = #{w : |w| = m, k odd
  letters, p^j | c_w} at (p, j) in {(5,2), (5,3), (5,4), (7,2),
  (11,2)}, committed to depth 44 (48 for the (5, 4) configs -- the
  "m <= 48" figure is that envelope). FLAGSHIP WITNESS word 110011
  (m = 6, o = 4): c_w = 125 = 5^3 exactly, class 19 mod 64, and
  T^6(x) = (81 x + 125)/64 > x for ALL x > 0 -- an entire
  density-1/64 residue class inside the 5-adically-deep domain
  (v_5 = 3) that CLIMBS in one full window; twin mirror class
  45 == -19 mod 64 with c_w = -125. FENCE: finite-depth witnesses
  only (m <= 48, j <= 4); existence of climb-heavy words with
  v_p >= theta m for fixed theta at ALL large m is NOT claimed.
  The bar verdict does not rest on this leg -- (ii) alone kills.

  Two-leg verdict. SIGMA LEG: the recursion scales the coefficient
  by the global sign -- c_w^(q,-1) = -c_w^(q,+1) EXACTLY, every
  word -- and v_p(-y) = v_p(y), so every valuation-window datum is
  twin-identical (census tables mirror under r -> -r with identical
  zero columns): SIGMA-BLIND PROVEN. This answers the
  magnitude-vs-sign question for valuation windows: v_p consumes
  MAGNITUDE ONLY -- the sign of the additive term is precisely the
  one bit valuation data erase. FAMILY LEG: every leg runs verbatim
  at q in {5, 9} (LTE constants, K_0, pairing, censuses; q = 5
  climb witness 11011011 at (p, j) = (7, 2)) -- the mechanism is
  family-blind, family content entering only through the constants
  d = ord_p(q 2^(-1)), C: a multiplier port, not a sign port.

  BOUNDARY. This kills valuation-growth windows as a
  measure-relaxed decrease shape (decrease off a small exceptional
  set) ONLY. The source shape's conditional use -- a hypothesis on
  every putative divergent orbit, with no density claim (gf1's
  bench, L174/L180) -- is untouched.
status: proved
standing: stale
tier: 0
depends_on:
  - L204
created: 2026-07-24T03:35:00Z
updated: 2026-10-07T22:12:09Z
---

# theory/wall/wallb/d4_d5/L303_valuation_windows

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L303_valuation_windows/_proof|_proof]]: Proof of L303: the LTE anchor exclusion with exact K_0 depths,
the last-letter pairing bound killing the shape at every depth,
the liminf-recast analysis with the full union honestly left
undecided, the fenced census/witness second kill, both verdict
legs (v_p erases sign(c_w); family content is a multiplier
port), and the design rule any successor must satisfy.

[[theory/wall/wallb/d4_d5/L303_valuation_windows/evidence/_index|evidence/]]: Machine evidence for L303: window calculus at members ~2^186, the
LTE identity at all 11 valid pairs, the exact 33-row K_0 table,
the pairing kill on the FULL 18-config grid with m = 1
attainment, the census DP with the committed depth-44 total
703693093818, the climb witnesses, and the sigma mirror.

***

**Significance.** The third shape tried at door 4 and the cleanest
of its deaths: one pairing argument, valid at every depth, no
asymptotics. The candidate recast a divergence-side bench shape
(gf1's valuation-growth window, L174/L180 lineage) as a
measure-relaxed decrease datum, and the door's duty-1 arithmetic
inverts on it -- the validity domain can never exceed density 1/2,
so the exceptional set never approaches density 0, and the candidate
never reaches the density-0 coordinate where the exclusion ledger
([[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]], refuted
as stated at its clause (i)) speaks. The sigma leg is the door's sharpest
magnitude-vs-sign datum: sign(c_w) = c is literally the one
sign-variant bit the coefficient carries, and v_p erases exactly
that bit. The post-mortem design rule -- any replacement must read
sign(c_w) COUPLED to orbit-value/order data, outside the
cylinder + v_2 + |n| grammar -- is what the door's terminal shape
specification demanded. The general affine collapse
([[theory/wall/wallb/d4_d5/L249_affine_collapse/_index|L249]]) that
filed the kill of that shape (s4/s4b) is refuted as stated (its bar
verdict consumed L204); the surviving kill is its successor, through
the refuted L560,
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]],
which proves the consumed exclusion rows itself; its kill of s4/s4b
at q = 3 and on the twin off upper-density-0 sets, on its witnessed
closure inventory, is its clause (v), open there.

**Conventions.** "Density" unqualified is natural density; every
verdict quantity is decided in integer or Fraction arithmetic
(display decimals never enter a verdict; the depth-44 share is
written as the exact fraction 703693093818/2^44). The valuation
prime is p throughout; q is always the family multiplier. The
all-zeros word has c_w = 0 with v_p = +infinity by convention (it
is the descent-side word and sits harmlessly inside V).

**Scope and what is NOT claimed.** The full union O_theta's natural
density is undecided in both directions -- the per-layer bound 1/2
does not transfer to the increasing union, and no lower-bound
exhibit exists either; clause (iii) states exactly what is proved
(uniform per-layer bounds, exact census shares) and why the bar
verdict does not need the limit exchange. The witness leg is
fenced to finite depth: no fixed-theta all-large-m climb existence
is claimed. The kill is of the door-4 shape only; the conditional
divergence-side use of the same window (hypothesis on putative
divergent orbits, no density claim) is explicitly out of scope.
Machine coverage is stated honestly in clause (ii): the originally
audited legs ran 8 of 18 pairing configs, the full grid is enforced
by the evidence here, and the bound is structural for every odd p.

**How to verify.** [_proof.md](_proof.md) carries the LTE anchor
computation, the pairing bound, the liminf-recast analysis, the
census/witness leg, and both verdict legs.
[evidence/main.py](evidence/main.py) checks every load-bearing
numeric: the window calculus at members ~2^186, the LTE identity
against direct valuations at all 11 pairs, the exact 33-row K_0
table with K_0(5, 3, 1/4) = 5 pinned, the pairing bound with pair
fact and m = 1 attainment on the FULL 18-config grid, the census DP
tied to brute-force enumeration with the committed depth-44 total,
the flagship and q = 5 witnesses with exact one-window increase,
and the sigma mirror at full DP-state level.

**Area frame.** [[theory/wall/_index|The wall chapter's cleanest death at
door 4: one pairing argument valid at every depth caps the validity
domain at density 1/2, so the exceptional set never approaches 0 —
and the sigma leg is the door's sharpest magnitude-vs-sign datum:
sign(c_w) is literally the one sign-variant bit the window
coefficient carries, and v_p erases exactly that bit]].

**Standing.** Proved (see [_proof.md](_proof.md)); a dead-end record: the shape
is killed, and the boundary paragraph keeps the kill from leaking onto the
conditional divergence-side use of the same window. The two-leg verdict pair
(family leg + sigma leg, both kill-only) is the door's standing verdict
discipline, applied here as statement structure. Provenance: verified by an
independent adversarial audit, which also identified the coverage overstatement
corrected in clause (ii) -- the corrected coverage sentence and the full-grid
evidence here retire that defect by construction. No verifier dispute was ever
raised against this row. The open face -- the full union's density, both
directions -- is held at the
[[research/wall/wallb/d4_d5/valuation_windows_l303/doors/full_union_density/_index|full_union_density]]
door. On 2026-10-07 the proof's clause (i) gained the derivation of the
K_0 induction certificate, which it had sketched: on p^s <= m < p^(s+1)
a valid depth needs C' + s >= theta p^s, and the margin
theta p^s - (C' + s), positive at s*, grows by theta p^s (p - 1) - 1 > 0
per step, so no depth m >= p^(s*) is valid.

**STALE VERIFICATION — sanctioned fragment-survival note.**
The marking rule keeps a fragment-survival dependent stale: survival evidence
rides the card as this sanctioned note, and only an independent
re-verification of the dependent whole lifts the mark. The note records why
the L204 defect does not refute this row; it neither lifts the stale mark nor
licenses reliance on L303.

The declared premise
[[theory/wall/wallb/d4_d5/L204_exclusion_ledger/_index|L204]] is refuted as stated at
one locus: clause (i)'s compound K = 1 EVEN3X1 parenthetical prices the member
set {2z : 3z + 1 = 2^(t+1) w, w odd} at its z-parameter figures (one class mod
2^(t+2) per depth, union density 2^-(t_min+1)) where the member figures are one
class mod 2^(t+3) and 2^-(t_min+2). This row reads the three L204 clauses
enumerated in the stability argument below — (ii), (iii), and (iv) — and none
is the defective clause (i). Clause (ii)'s qualitative density-zero/AP-tail
context appears in the statement and is restated in the proof prose; the
sigma leg proves its own sign-transport identity and does not
need an L204 sign premise.

Two facts fence the exposure. First, the kill is complete before any L204
fragment is invoked -- the last-letter pairing gives d(V_theta(m)) <= 1/2,
hence d(E) >= 1/2, at every depth, from the pair identity c_w(u.1) -
q c_w(u.0) = c 2^(m-1) alone, and this row proves its own transport identity
c_w^(q,-1) = -c_w^(q,+1) with v_p(-y) = v_p(y) in its sigma leg. Second, the
three enumerated clauses are stable under the defect's own correction:
L204(ii) names no layer density (its hypothesis class is "contains no AP-tail"
and x -> 2x carries an AP to an AP), (iii) reads only that an AP has positive
density and never its value, and (iv)'s necessity floor
2 * 2^-(K+T0(E)) is exactly the two JUMP unions -- a lower bound that further
families can only raise. The stale mark therefore records the fragment-survival
dependence even though the sanctioned note isolates surviving fragments; the
survival finding is not an exemption. This row's verification remains held
until an independent verification re-proves the dependent whole; only that
whole-row verification lifts the mark. The row is not to be relied on as
support before then, and it is not itself refuted.
Author-recorded, tier 0.

**Recorded defect in the L204 context sentence (independent of the
premise's refutation).** Two sites -- the statement's clause (ii) closing
sentence and the corresponding proof paragraph -- say the exclusion-ledger
robustness "reasserts on the complement" and, in the proof, "applies
verbatim"; the significance paragraph said the same until its 2026-10-07
correction. L204(ii) is a no-AP-tail theorem: its hypothesis is that the
exceptional set contains no AP-tail, and this row's complement has
density at least 1/2 at every depth -- at m = 1 it is exactly the odd
numbers, an AP-tail. The theorem therefore does not apply
to that set, and the accurate relation is the reverse one: this candidate
never reaches the density-0 coordinate where L204(ii)-(iii) speak, so the
L167 kill of record is never displaced and no exclusion-ledger figure
enters this row's kill. The sentence is not load-bearing -- the proof
states "This is the whole kill" before it -- so the row's verdict is
unchanged and the correction is a strict narrowing of displayed prose. It
was first recorded here rather than applied: the sentence sits in the row's
statement span, narrowing it is a statement-surface repair, and a citation
to an id always denotes one fixed statement. On 2026-10-07 the statement's
clause (ii) closing sentence was corrected from "the exclusion-ledger
robustness then reasserts on the complement" to "the candidate never
reaches the density-0 coordinate where L204(ii)-(iii) speak; no
exclusion-ledger figure enters the kill", per the L204 statement's clause
(ii) no-AP-tail hypothesis, and the proof paragraph's "applies verbatim"
sentence was corrected the same way. The significance paragraph, which
sits outside the statement span, carries the accurate relation, and since
2026-10-07 its citation of L249 names that row's refutation and the
surviving successor L571.

## Roadmap

- [x] Proved: the LTE anchor exclusion with exact K_0 depths, the
  last-letter pairing kill (density of E >= 1/2 at every depth,
  attained at m = 1), the fenced census/witness second kill, and
  both verdict legs -- v_p erases sign(c_w), family content is a
  multiplier port.
- [x] Evidence green: full 18-config pairing grid enforced directly,
  the 33-row K_0 table, the depth-44 census total 703693093818,
  the climb witnesses, and the sigma mirror at DP-state level.
- [x] Disclosed repair retired by construction: the original 8-of-18
  coverage overstatement is corrected in clause (ii) and the full
  grid is machine-enforced here.
- [ ]
  [[research/wall/wallb/d4_d5/valuation_windows_l303/doors/full_union_density/_index|full_union_density]]
  open: the natural density of the liminf validity set O_theta, undecided in
  both directions; the bar verdict does not need it.
- [ ] Tier 0: author-recorded on this tree; the prior adversarial
  audit is recorded as provenance but confers no tier here.

**Next:**

1. Close the full-union question -- a proof d(O_theta) = 0 would
   make the liminf recast a literal duty-1 fail as well; even
   undecided, the shape stays dead.
2. Independent fresh-context verification on this tree to re-earn
   the tier; the recorded soft spot was machine coverage, now
   full-grid by construction.
3. Any successor shape must read sign(c_w) coupled to
   orbit-value/order data outside the cylinder + v_2 + |n| grammar
   -- the post-mortem design rule, priced against the affine
   collapse in its surviving form (L571; L249 is refuted as stated).

## Research

Approaches and exploratory work concerning L303 are collected in
[[research/wall/wallb/d4_d5/valuation_windows_l303/_index|its research collection]].
