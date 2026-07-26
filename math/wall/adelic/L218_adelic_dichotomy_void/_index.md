---
name: wall/adelic/L218_adelic_dichotomy_void
desc: |
  L218 (adelic dichotomy + certified void): for the shortcut map on
  Z \ {0}, both twins at once, the canonical residue rhat_w of a
  pointed word at (K, N) is word-computable by modular arithmetic
  alone and either |rhat_w| <= B (then rhat_w IS an exact cycle
  value, sign = sign(Delta), and every cycle arises so) or the miss
  overshoots: |rhat_w| > (2^K - 1) B. The interval (B, (2^K - 1)B)
  holds no residue of any word: no near-cycles, at any cell, on
  either twin. Proved; map: shortcut T.
tags: []
sources: []
id: L218
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even),
  (3x + 1)/2 (x odd) — collatz_t of the shared tools package —
  acting on Z, on Z_2, and on rationals with odd denominator. The
  3n - 1 twin appears as the negative integer points of the same
  landscape via the negation conjugacy n -> -n. A pointed word at
  the cell (K, N), K >= 1, K <= N, is a strictly increasing tuple
  s_0 = 0 < s_1 < ... < s_{K-1} <= N - 1 of odd-step positions.
  Define S_w = sum_{i<K} 3^{K-1-i} 2^{s_i}, Delta = 2^N - 3^K
  (odd, coprime to 3, assumed nonzero), xi_w = S_w / Delta,
  M = 2^N 3^K, the canonical residue r_w = CRT(S_w Delta^{-1} mod
  2^N, S_w 2^{-N} mod 3^K) in [0, M), its balanced representative
  rhat_w in (-M/2, M/2], and the window radius
  B = 2^{N-K} 3^K / |Delta|. CLAIM. (i) DICHOTOMY: r_w is
  computable from the word by modular arithmetic alone (O(N)
  multiplications mod M), and exactly one of the following holds.
  (cycle) |rhat_w| <= B: then S_w - rhat_w Delta = 0 EXACTLY,
  xi_w = rhat_w is a nonzero integer with sign(rhat_w) =
  sign(Delta), and the T-orbit of rhat_w follows w and closes in N
  steps — a genuine cycle (positive: Collatz cycle; negative: 3n-1
  cycle under negation). Every T-cycle on Z \ {0} with K odd steps
  among N arises this way from each of its odd elements. (miss)
  |rhat_w| > B: then no cycle has word w, and quantitatively
  |xi_w - rhat_w| >= M/|Delta| and |rhat_w| >= (M - S_w)/|Delta| >
  (2^K - 1) B. (ii) CERTIFIED VOID: consequently the open interval
  (B, (2^K - 1) B) contains |rhat_w| for no word whatsoever — a
  void of relative width 2^K - 1 separates "is a cycle" from
  "misses"; there are no near-cycles, at any cell, on either twin.
  (At K = 1 the interval is empty and the void statement is
  vacuous.) (iii) PLACES: the 2-adic and 3-adic data enter as exact
  identities — xi_w == S_w Delta^{-1} (mod 2^N) with parity word
  w^infinity, and xi_w == S_w 2^{-N} (mod 3^K) — realizing the full
  modulus M = 2^N 3^K; the archimedean place is consumed exactly
  once, through the term-size bound S_w < 2^{N-K} 3^K; no
  linear-forms-in-logarithms bound of any strength appears
  anywhere. [map: shortcut T on Z \ {0}, both twins via sign]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-07-23T22:02:23Z
---

# wall/adelic/L218_adelic_dichotomy_void

[[wall/adelic/_index|..]]

[[wall/adelic/L218_adelic_dichotomy_void/_proof|_proof]]: Proof of L218 (adelic
dichotomy + certified void): the cycle equation with sign anchor, the exact
2-adic pinning (word class and parity word of xi_w), the 3-adic endpoint
pinning, then Theorem-level dichotomy by the divisibility M | S_w - rhat_w Delta
and one term-size split; the LTE ruler closes the local layer in closed form.

[[wall/adelic/L218_adelic_dichotomy_void/doors/_index|doors/]]: Doors of L218:
the walled mu-improvement / linear-forms road (the frame consumes no lower bound
on Lambda — the measure exponent is absent, improvements buy nothing per word)
and the walled 2/3-adic leverage road (the local identities realize the full
modulus per word; the spent-places wall, with the Yu-vs-LTE calibration and the
ensemble scope fence).

[[wall/adelic/L218_adelic_dichotomy_void/evidence/_index|evidence/]]: Machine
evidence for L218: the exhaustive both-twins census (dichotomy, both local
congruences, all three void inequalities, per-hit orbit closure, the exact
37-point catalogue at K <= 10), the adelic ledger balance of every realized
cycle class, the void-width witnesses at (2,4) and (8,13), the LTE ruler, the A3
word-repulsion leg on the 17-class, the (7,11) worked void example, and seeded
random large-cell spot checks. Quick ~0.3 s, full ~16 s (the K <= 10 census).

***

**Significance.** The cycle equation in residue coordinates. A formal N-cycle
with pointed word w exists at x_0 iff x_0 (2^N - 3^K) = S_w, so candidate cycle
values are the rationals xi_w = S_w/Delta — and this page converts integrality
of xi_w into a window test on a word-computable residue: rhat_w lands in [-B, B]
exactly when it IS the cycle value, and otherwise overshoots by the factor
2^K - 1. Three consequences organize the family. First, the dichotomy is
loss-free: no information is discarded in passing to residues, and the exclusion
target becomes exactly "rhat_w avoids (0, B] at every wedge cell" (positive
side; the twin's realized cycles occupy [-B, 0)). Second, the void is the
no-near-cycles theorem: a candidate that passes the full 2,3-adic pinning either
is a cycle or misses integrality by at least the factor 2^K - 1 in |rhat| — any
claimed marginal integrality failure at the places 2 and 3 is an arithmetic
error by at least that factor. Third, the places are spent: the local identities
realize the entire modulus M = 2^N 3^K, the largest the two S-unit primes can
furnish at exponents (K, N), so no further per-word congruence or valuation
refinement at 2 or 3 can add exclusion power beyond the window test (the walled
doors record what this kills). The remaining difficulty is a distribution
problem at the wild places — the primes p >= 5 dividing Delta — and the
archimedean window; the honest frontier is catalogued on
[[wall/adelic/L221_deep_agreement_rigidity/_index|L221]]'s open
[[wall/adelic/L221_deep_agreement_rigidity/doors/wild_places_obstruction/_index|wild-places
door]].

**Conventions.** T is the shortcut map; step counts are shortcut
steps, never comparable across maps. Words are pointed (s_0 = 0):
every cycle is read from an odd element, and rotations of a cycle
word appear as their own pointed words at the same cell. The balanced
representative rhat_w is the unique lift of r_w to (-M/2, M/2]; B <=
M/2 always, so an integer cycle value and its residue coincide. The
place-by-place ledger of the S-unit ratio u = 2^N 3^{-K} and the
relation quantity R = u - 1 = Delta/3^K (equal to S_w/(x 3^K) when a
cycle x exists) reads: at infinity, log|u| = Lambda = N ln 2 - K ln 3
(the only analytic quantity in the frame); at 2, v2(R) = 0 exactly;
at 3, v3(R) = -K exactly; at wild p >= 5, |R|_p = p^{-v_p(Delta)}
with the factorization of Delta unknown. The product over all places
equals 1 — the definition of Lambda is the adelic balance of the
unit — and the wild part of Delta therefore has size K ln 3 +
ln Lambda + O(Lambda): at a wedge point, essentially all of the
modulus beyond the spent places sits in unknown primes >= 5. A cycle
at word w requires v_p(S_w) >= v_p(Delta) at every one of them.

**Word repulsion (free corollary).** Two distinct cycles at the same
(K, N), min-pointed with minima x != x', satisfy v2(x - x') =
(agreement length of their min-pointed words) <= log2 |x - x'| <=
log2(2 max(|x|, |x'|)) — the 2-adic isometry (the halo law of
[[wall/adelic/L219_halo_law/_index|L219]], read at integer cycle
points) plus integer size. Instantiated at the m = 92 wedge corner
with the literature ceiling on cycle minima (Simons–de Weger-type
bound, minima below 2^99.9;
[[library/diophantine/linear_forms/simons_de_weger_2010_mcycles_bounds.pdf|the
linear-forms shelf's held Simons–de Weger card supplies this imported
ceiling]] — an instantiation input, not a proof dependency), any
two coexisting corner cycles' words
must split within their first ~101 letters of N ~ 3.26e20 steps:
word-level rigidity CAN say coexisting cycles separate early, even
though it cannot exclude a first cycle.

**Soundness-harness duty.** The realized 3n-1 cycles at 1, 5, and 17
sit inside this frame as the negative integer points xi_w in {-1} at
(K, K), {-5, -7} at (2K', 3K'), and the seven 17-class rotations at
(7K'', 11K''), each inside the permissible window [-B, 0) with exact
ledger balance. Any future claimed cycle-exclusion bound, at any
cell, must therefore: (1) FIND, never exclude, the realized twin
cycles — a sign-blind argument that would exclude them transports by
the negation conjugacy and is wrong; (2) pass the place-by-place
ledger — any claimed integer cycle point satisfies v_p(S_w) =
v_p(Delta) + v_p(x) at every prime and product over all places = 1
on R, exactly, with no tolerance; (3) respect the void — no claim
may assert a near-cycle or marginal integrality failure at the
places 2 and 3, which this page proves overshoot by the factor
2^K - 1; (4) consume sign(Delta) for any exclusion at Delta > 0
cells — the residue window is one-sided, and window-blind
divisibility arguments are refuted by the realized twin points.
Checking any candidate word costs O(N) modular multiplications: the
per-word decision is polynomial in the cell's bit size.

**Scope.** The theorem is proved for every cell (K, N) with K >= 1 and
Delta != 0; the machine evidence is calibration at small cells plus random
large-cell spot checks, never evidence toward the infinite statement. The void
width 2^K - 1 is near-tight: at (8, 13) a word attains |rhat| / ((2^K - 1)
B) = 1.00365... < 2^K/(2^K - 1) = 256/255, and at (2, 4) the word s = (0, 3)
lands strictly below 2^K B — the constant 2^K - 1, not 2^K, is the theorem.
Nothing here excludes any wedge cell: the value of the frame is soundness (the
duty above), loss-free reduction, and the exact language for the remaining
integrality statement. Ensemble and cross-word statistics at the places 2, 3 are
NOT covered by the spent-places reading — what is proved about those is the
pairwise counting no-go on
[[wall/adelic/L220_anti_collision_place_two/_index|L220]]'s walled
[[wall/adelic/L220_anti_collision_place_two/doors/counting_from_pairwise_data/_index|counting-from-pairwise-data
door]].

**Area frame.** [[wall/_index|The wall chapter frames this claim as the
adelic family's base brick: the loss-free residue dichotomy whose
spent places and certified void grade the linear-forms and
2/3-adic-leverage roads as walled]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the exhaustive census over all cells
1 <= K <= 10, K <= N <= 2K + 1 (478,191 pointed words, 75 cells,
both twins) verifies the dichotomy and all three void inequalities
in exact integers on every word, finds EXACTLY the 37-point known
catalogue of integer points — x = +1 at (K, 2K), x = -1 at (K, K),
{-5, -7} at (2K', 3K'), the seven 17-class rotations at (7, 11) —
with each hit closing its actual T-orbit in N steps and matching
sign(Delta), and verifies the exact adelic ledger balance of every
realized cycle class, the void-width witnesses, the LTE ruler, the
word-repulsion corollary at (7, 11), and random large-cell words.
The twins are FOUND, not excluded.

## Roadmap

- [x] Proved for every cell (K, N) with K >= 1 and Delta != 0
  ([_proof.md](_proof.md)); the census evidence is green in both
  modes, finds exactly the 37-point catalogue, and the twins are
  found, not excluded.
- [x] The linear-forms / measure-improvement road is walled — the measure
  exponent mu is absent from the frame
  ([[wall/adelic/L218_adelic_dichotomy_void/doors/mu_improvement/_index|mu_improvement]]).
- [x] Per-word leverage at the places 2 and 3 is walled — the local identities
  realize the full modulus per word
  ([[wall/adelic/L218_adelic_dichotomy_void/doors/two_three_adic_leverage/_index|two_three_adic_leverage]]).
- [ ] Tier 0 — author-recorded only; independent fresh-context
  adversarial verification is what a tier-1 assertion would need.

**Next:**

1. Commission the independent fresh-context verification campaign the
   tier ladder requires; the soundness-harness duty gives a verifier
   its exact checklist.
2. Push the remaining integrality question where this page points: the
   distribution problem at the wild places and the archimedean window,
   catalogued on L221's open
   [[wall/adelic/L221_deep_agreement_rigidity/doors/wild_places_obstruction/_index|wild-places
   door]].
