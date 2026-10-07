---
name: theory/wall/wallb/excursion/L297_excursion_ledger
desc: |
  L297 (the excursion ledger): the excursion reduction made exact
  and modular. EX0 -- every INTO-1 chain factors uniquely as
  excursion then anchor ride, B_1(r) = min_l [X_c(l) + s(r-l)],
  the reduction an iff; EX1 minus entry bank X_-(l) >= l + 2; VF1
  value-floor reduction (sufficient only); VF2 finite window
  dichotomy, B_cert(l) ~ 2.152 l. Census L <= 12, E <= 26: all
  twelve windows empty, B_1^+(r) = 2r certified r <= 12 -- a
  second, modular route. Proved; map: Syracuse-type U_c, q = 3.
tags: []
sources: []
id: L297
statement: |
  Setting (the odd full-extraction map, both signs; the shared
  tools package fixes charter C, shortcut T, and Syracuse, and
  step counts are never compared across maps): U_c, INTO-1 chains,
  letters, letter sum E, B_1^c(r), and the loop letter
  s = v_2(3 + c) as on L288. An EXCURSION of length l >= 1 is a
  backward chain segment u_l -> ... -> u_1 -> 1 with all states
  u_i != 1 (proper entry: it enters 1 exactly at its last step);
  its deep end is u_l. X_c(l) is the minimum letter sum over
  length-l excursions, X_c(0) = 0.

  THEOREM EX0 (excursion decomposition). U_c(1) = 1 at both signs
  (loop letter s), forward orbits absorb at 1, and no backward
  step from x != 1 lands on 1. Hence the 1-set of every INTO-1
  chain is a suffix in orbit order, and the chain factors UNIQUELY
  as (excursion of length l) then (anchor ride of length r - l,
  letters all s). Excursions of length l are bijective with odd
  u != 1 of U_c-forward-depth exactly l (deep end u). Corollary:
  B_1^c(r) = min over realized l <= r of [X_c(l) + s (r - l)]
  (l = 0 the pure ride), and the excursion reduction of L288 is an
  IFF: B_1^+(r) = 2r for ALL r <=> X_+(l) >= 2l for ALL realized
  l.

  LEMMA EX1 (minus entry bank). At c = -1 a proper entry into 1
  has 3 u_1 - 1 = 2^e with u_1 != 1, forcing e odd >= 3; interior
  letters are >= 1 = s; so X_-(l) >= l + 2 for every l >= 1. The
  same statement shape at c = +1 (entry letter even >= 4 = s + 2)
  does NOT close, because interior letters can dip below s = 2:
  interior deficit capacity exists only against the +1 budget --
  the ledger's sign-facing headline. (In-window censuses: the
  minus surpluses X_-(l) - l grow 2, 5, 7, 8, ..., 13 across
  l <= 12 while the plus surpluses X_+(l) - 2l stay flat in
  {1, 2, 3} -- the +1 hardness is that excursions barely
  out-price rides.)

  THEOREM VF1 (value-floor reduction; SUFFICIENT direction only).
  The port identity (L288 RX1) on a length-l excursion reads
  2^E = 3^l u_l prod_{i=1}^{l} (1 + c/(3 u_i)); at c = +1 the
  product exceeds 1, so an undercut E <= 2l - 1 forces
  u_l < t(l) := 4^l / (2 * 3^l). Hence if
  m(l) := min deep end over length-l excursions >= t(l) for every
  l >= 1, then B_1^+(r) = 2r for all r. The converse is NOT
  claimed: the port product can rescue a small deep end. Trivial
  range, exact: deep ends are odd and != 1, hence >= 3, and
  4^l < 6 * 3^l iff l <= 6 -- the floor m(l) >= t(l) is automatic
  for l <= 6 and needs evidence exactly from l = 7.

  THEOREM VF2 (finite certifiability + window dichotomy).
  Excursion states are >= 3, so every port factor at c = +1 is
  <= 10/9 and 2^E <= u_l (10/3)^l. Hence any length-l excursion
  with u_l < t(l) has 2^{E+1} 9^l < 40^l, i.e.
  E <= B_cert(l) := max{ E : 2^{E+1} 9^l < 40^l } (~ 2.152 l); and
  B_cert(l) >= 2l - 1 ALWAYS (36^l < 40^l). The finite window
  W(l) = { length-l excursions with E <= B_cert(l) } therefore
  decides BOTH floors: (i) W(l) EMPTY implies X_+(l) >= 2l and
  m(l) >= t(l) vacuously; (ii) W(l) populated with all deep ends
  >= t(l) implies m(l) >= t(l) unconditionally (an out-of-window
  violator is impossible by the budget bound) and X_+(l) >= 2l (an
  undercut would put a violator in-window). Either branch
  certifies both floors; each l is ONE finite check, independent
  of all smaller l.

  RUN AT THE COMMITTED CENSUS (both signs, lengths l <= 12, letter
  budget E <= 26, exhaustive under budget; 1,186 excursions at +1,
  1,033 at -1): B_cert(1..12) = 1, 3, 5, 7, 9, 11, 14, 16, 18, 20,
  22, 24, every certificate window inside the census budget, and
  ALL TWELVE windows land in branch (i) EMPTY -- so X_+(l) >= 2l
  AND m(l) >= t(l) are certified for l <= 12, hence
  B_1^+(r) = 2r is CERTIFIED for r <= 12: a second, modular
  certification route, independent of the direct
  breadth-first-search route (which certifies r <= 10; the cells
  r = 11, 12 are new to this route), extensible per-l at one
  finite window each. Value-floor data: m_obs(l) = 5, 3, 17, 11,
  7, 9, 25, 33, 43, 57, 39, 105 (l = 1..12), exact in-window for
  l <= 11 and an UPPER BOUND at l = 12 (the census budget does not
  decide exactness there; the conservative flag is deliberate),
  margins m_obs/t between 6561/2048 (~3.20, at l = 6) and 459/32
  (~14.34, at l = 3) with no decay trend.

  CONSUMED PREMISE (bare cite L284): at c = -1 the diagonal
  (r, E = r) cell is exactly the pure ride -- unique word,
  all-ones, realized only by the constant chain, with
  mu_-(r, r) = 3^r - 2^r for ALL r; at c = +1 the diagonal cell is
  EMPTY (entry letters are even). The pair is the ledger's
  baseline: the in-window legs (r <= 12) close into a law only
  through the cited all-r premise, and swapping the premise's sign
  flips the conclusion -- the sensitivity pair.

  FENCES: census claims are L <= 12, E <= 26 as stated per leg;
  VF1 is one-directional; the r <= 12 certification is
  unconditional but finite -- nothing beyond l = 12 is claimed by
  this row; the only all-r inputs are the cited premise L284 and
  the proved lemmas EX0/EX1/VF1/VF2; m_obs(12) = 105 is an upper
  bound; the -1 tower mirror probe on the evidence suite is data
  only (L288's sign fence stands unclaimed). [map: Syracuse-type
  U_c at q = 3, INTO-1 anchoring, orbit-order letters, both signs
  enumerated backward from 1]
status: proved
tier: 0
depends_on: [L288]
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T20:03:52Z
---

# theory/wall/wallb/excursion/L297_excursion_ledger

[[theory/wall/wallb/excursion/_index|..]]

[[theory/wall/wallb/excursion/L297_excursion_ledger/_proof|_proof]]: Proof of L297: EX0 by three one-line facts (anchor fixed point,
forward absorption, no backward landing on 1) plus the suffix
argument; EX1 by entry-letter parity mod 3; VF1 by the port
identity with product > 1; VF2 by the factor cap 10/9 and the
integer certificate 36^l < 40^l; the census assembly, the m_obs
exactness flags, and the consumed-premise legs close the page.

[[theory/wall/wallb/excursion/L297_excursion_ledger/evidence/_index|evidence/]]: Machine evidence for L297: the census both signs (1,186 + 1,033
excursions, L <= 12, E <= 26), EX0 decomposition-vs-direct
regression, corruption controls BOTH directions (the undercut
binds; the shallow corruption is ride-dominated), exact surplus
and B_cert tables, twelve empty windows with the
inflated-threshold control, the diagonal premise legs with a
planted-duplicate control, the l = 12 upper-bound margin flag,
and the data-only -1 mirror probe. Exact; ~0.1 s; exit 0.

***

**Significance.** The ledger is where the excursion reduction stops being a
slogan and becomes a certification machine. EX0 factors every backward chain at
the anchor exactly once, so the diagonal question B_1^+(r) = 2r reduces to
per-length floors X_+(l) >= 2l — an iff, not a bound. VF1 converts each floor
into a VALUE statement (a cheap excursion must carry a small deep end), and VF2
makes each value statement finitely checkable: one window of letter budget
~2.152 l per length, deciding both the letter floor and the value floor at once,
each length independent of all smaller ones. Run at the committed census the
machine certifies twelve lengths in branch (i), extending the certified diagonal
from r <= 10 to r <= 12 by a route disjoint from the direct search. EX1 is the
sign-facing content: the minus side banks its entry letter (X_-(l) >= l + 2 with
growing surplus), while the plus side's identical entry bank is spent by
interior letters dipping below the ride rate — the +1 hardness is that
excursions barely out-price rides. The window certificates are executed at
greater lengths by the window extension row (l = 13..20, certifying r <= 20) and
the l = 21 row, where the plus floor law BREAKS from l = 22 — the certified
range of this route ends at r <= 21, and the break is a theorem of this stratum
(rows [[theory/wall/wallb/excursion/L306_window_extension/_index|L306]] and
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]]).

**Conventions.** The map is the odd full-extraction (Syracuse-type)
step U_c at q = 3, both signs, as fixed on
[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_index|L288]] (the
shared tools package pins the definitions; step counts are never
compared across maps). Excursions are enumerated BACKWARD from 1
with a proper first edge, so there is no forward-nontermination
risk at either sign; minus-side backward words that ride cycles are
finite under the letter budget. Words are read in orbit order (deep
to shallow); the deep end of an excursion is its farthest state.

**Scope.** EX0, EX1, VF1, VF2 are proved for all lengths at the stated signs
([_proof.md](_proof.md)); the census and the twelve certified windows are finite
machine facts at the stated caps. VF1 is deliberately one-directional. The m(l)
floors for l <= 6 are trivially true (deep ends >= 3 > t(l)); the certificates
carry content exactly from l = 7. m_obs(12) = 105 is filed as an upper bound:
the in-budget census cannot exclude a smaller deep end riding a letter sum above
26, and the row keeps the conservative flag rather than adopting a stronger
unbounded-budget claim without a committed leg — the
[[research/wall/wallb/excursion/excursion_ledger_l297/doors/m12_exactness/_index|m12_exactness]]
door records the strengthening path.

**Area frame.** [[theory/wall/_index|The wall chapter's sign asymmetry run as a
ledger: the minus side banks its entry letter with growing surplus while
the plus side spends the identical bank on interior dips below the ride
rate — the +1 hardness is that excursions barely out-price rides, and
the reduction being an iff transmits any break exactly]].

**Standing.** Proved; recorded by the author (tier 0). The four lemmas are
rewritten in full on [_proof.md](_proof.md); machine evidence re-runs the census
at both signs, the decomposition regression against direct search, the surplus
floors, the window dichotomy with its negative controls, and the
consumed-premise legs in exact integer arithmetic. The certification story
continues in this stratum: the windows execute at l = 13..20 and l = 21, and the
plus floor law breaks from l = 22 (rows
[[theory/wall/wallb/excursion/L306_window_extension/_index|L306]],
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]]) — the iff of EX0
transmits the break to the walk diagonal exactly.

## Roadmap

- [x] Proved for all lengths: EX0 (unique excursion/ride
  factorization, the reduction an iff), EX1 (minus entry bank
  X_-(l) >= l + 2), VF1 (value-floor reduction, sufficient
  direction only), VF2 (one finite window per length decides both
  floors).
- [x] Census run and certified: all twelve windows empty at the
  committed budget (L <= 12, E <= 26), so B_1^+(r) = 2r is
  certified for r <= 12 — a second, modular route, independent of
  the direct BFS route.
- [x] Evidence green: both-sign census, decomposition regression,
  corruption controls both directions, twelve empty windows with
  the inflated-threshold control, and the consumed-premise legs
  (L284 diagonal pair).
- [ ]
  [[research/wall/wallb/excursion/excursion_ledger_l297/doors/m12_exactness/_index|m12_exactness]]
  dormant: m_obs(12) = 105 is an upper bound; one committed unbounded-budget
  forward sweep over odd u < 105 would decide exactness — nothing downstream
  needs it.
- [ ] Tier 0: author-recorded; tier 1 needs a retained record of an
  independent fresh-context verification (L306 and L314 already
  consume this row as a tier-0 premise).

**Next:**

1. Independent fresh-context verification to earn tier 1; the
   attack surfaces are the four lemmas and the census assembly
   (the sensitivity pair on the L284 premise is the recorded
   pressure point).
2. The certification frontier is elsewhere: the windows execute at
   l = 13..21 and the floor law breaks from l = 22 (L306, L314) —
   pushes on the diagonal belong to those rows, not here.
3. Close m12_exactness only if a consumer of exact m(12) appears;
   the closing leg is specified on the door.

## Research

Approaches and exploratory work concerning L297 are collected in
[[research/wall/wallb/excursion/excursion_ledger_l297/_index|its research collection]].
