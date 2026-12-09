---
name: theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves
desc: |
  Unconditional {110, 10} and Route 33 cycle bounds: zero-import Holder
  obstruction d/(2-d) = 0.446889479201..., ternary floor 3d/4, and spread <= 4
  occupation q V^(213/500); six-copy {110, 10} transfer F_q^(AB)(V) << q
  V^(5461/25000) giving N^(AB)(H) <<_eps H^(224791421511/250000000000 + eps)
  (< H^(9/10)) via Schlickewei + Wu-Wang (and H^(5461/6000) via L13505(b));
  superlog Route 33 log_2 q = n^(1-o(1)) and O(n^eps)-run Omega(n);
  332/347-bit Route 33 and 138-bit {110, 10} valleys.
tags: []
sources: []
id: L13716
statement: |
  Set alpha := log_2 3 = 1.584962500721..., t := alpha - 1, and
  d := H_2(t) / alpha = 0.617724415894... . Then:
  (a) SINGLE-CONGRUENCE HOLDER OBSTRUCTION AND SPREAD <= 4 VALUATION OCCUPATION
  (100% zero-import):
  (a1) For any f_1, ..., f_r : Z / M Z -> Z_(>= 0) of masses N_i >= 1 with
  N := prod N_i and any Holder tuple p_i >= 2 with sum 1/p_i = 1,
  prod ||hat_f_i||_(p_i) >= max(sqrt(N), N / M). For critical valuation words
  (N = V^(d R - o(1)), M = V^(R - 1)), every single-congruence Holder scheme
  with p_i >= 2 has exponent >= d / (2 - d) = 0.446889479201... (sharp for
  mass-only bounds). Six-piece ternary separation forces exponent >= 3 d / 4
  = 0.463293311920... .
  (a2) Counting positive periodic valuation phases of reduced denominator q
  ((q, 6) = 1) in [1, V] whose reverse-window valuations (along the reverse
  window of length ceil(log_3(2 V)) + 1) all lie in {1, 2} and whose odd phases
  along that window have max/min <= 4 gives uniformly
    F_(q, spread <= 4)^val(V) << q V^(213 / 500)
  (213/500 = 0.426 < 0.446889479201...).
  (b) SIX-COPY {110, 10} OCCUPATION AND ARBITRARY-SPREAD CYCLE COUNTS:
  Let F_q^(AB)(V) count positive periodic shortcut phases in [1, V] of reduced
  denominator q ((q, 6) = 1) in the cyclic language {110, 10}*, and N^(AB)(H)
  count primitive integral cycles in {110, 10}* of odd length K <= H (arbitrary
  spread).
  (b1) Via published Schlickewei (1977, Arch. Math. 29, 267-270) only:
    F_q^(AB)(V) << q V^(5461 / 25000)   (5461/25000 = 0.21844 < 22/100).
  (b2) Adding published Wu-Wang (2014) Thm 1 (zero corpus tier-0): for every
  eps > 0,
    N^(AB)(H) <<_eps H^(224791421511 / 250000000000 + eps)   (0.899165686044 < 9/10).
  (b3) Segregated consequence via L13505(b):
    N^(AB)(H) << H^(5461 / 6000)   (0.910166666666... < 92/100).
  (c) SUPERLOGARITHMIC AND BALANCED-RUN COMPARABLE-FLANK ROUTE 33:
  For a positive rational single-switched Route 33 cycle of reduced denominator
  q ((q, 6) = 1), s climb steps, t descent steps, r constant climb runs,
  arbitrary descent orientations, lambda = 3^K / 2^n < 1, and Q_0 := q / (1 - lambda):
  (c1) In the comparable-flank regime s asymp n, if r = o(log n log log n / log log log n),
  then log_2 Q_0 = n^(1 - o(1)) via published Evertse-Ferretti (2013) Thm 3.1
  (zero corpus tier-0), and log_2 q = n^(1 - o(1)) with L328.
  (c2) For balanced two-orientation climbs (arbitrary descent orientations) and
  L := floor(s / 3), log_2 Q_0 >= (14 - 2 log_2(19683/16384)) L - 2 = Omega(s)
  (zero-import), and log_2 q = Omega(s) with L328 (including Sturmian schedules
  with r asymp n^eps climb runs and log_2 q = Omega(n)).
  (d) EXACT ROUTE 33 VALLEY CRT SIEVES AND RUN LOWER BOUNDS:
  (d1) Zero-import: every positive integral single-switched Route 33 valley
  satisfies h = (x_valley - 1) / 6 >= 2^332 and odd period
    K >= 911103872450681792581904018794276516086007868645731660155183922765510884785143299405304437390578757.
  For rational valleys with (q, 6) = 1, h = 51/13 is the unique solution in
  both (q h < 2^176, q <= 2500) and (q h < 2^224, q <= 25). With L328, every
  integral cycle has >= 11,650 climb runs and >= 4,342 descent runs (excluding
  <= 15,989 internal switches at every length).
  (d2) Zero-import: if an integral single-switched Route 33 valley has at most
  8 internal switches in its first 28 climb slots, then h > 5363 * 2^335 > 2^347.
  (e) COPRIMALITY-FREE {110, 10} MINIMUM, PERIOD, HAMMING, AND 247T SWAPS:
  For every nontrivial primitive positive integral cycle C in {110, 10}* (no
  assumption on gcd(n, K)):
  (e1) Zero-import: x_min >= 2^138, eta = n - alpha K < 41 / 10^30, and
    K >= 11322003431549588082278945047.
  (e2) With L328: every nonidentity cyclic rotation of the bit word of C has
  Hamming distance > 2,518, and if it differs by disjoint adjacent 01/10 swaps,
  strictly more than 247,000,000,000,000 swaps.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L13505
created: 2026-12-08T14:34:51Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_proof|_proof]]: Proof of L13716: single-congruence Holder obstruction and Sturmian-strip
spread <= 4 valuation bound, six-copy {110, 10} transfer certificate via
Schlickewei (1977) + Wu-Wang (2014) / L13505(b), superlogarithmic Route 33
simplex covering via Evertse-Ferretti (2013) Thm 3.1, balanced two-orientation
climbs, exact 332/347-bit valley CRT, and 138-bit {110, 10} minimum/swap/Hamming
exclusions.

[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/evidence/_index|evidence/]]: Exact integer, Fraction, and 400-dps mpmath.iv verification suite for L13716:
single-congruence Holder and six-piece floors, exact spread <= 4 integer gate,
six-copy exponent arithmetic (< 5461/25000 and 0.899165686044 < 9/10), Route 33
digits, v_3 <= 6, simplex-covering bound, s = 30, t = 60 balanced Sturmian
rational cycle, exact h = 51/13 rational valley, and live Farey certifications
of the 99-digit and 29-digit period floors.

***

**This card breaks `0.90` for arbitrary-spread primitive integral `{110, 10}`
cycles (`N^(AB)(H) <<_eps H^(0.899165686044 + eps)`) via a six-copy transfer
certificate (`F_q^(AB)(V) << q V^(0.21844)`), establishes the universal
`0.446889...` single-congruence Hölder floor and beats it at spread `<= 4`
(`0.426`), proves superlogarithmic comparable-flank Route 33 denominator
growth `log_2 q = n^(1 - o(1))`, and certifies exact `332`/`347`-bit Route 33
valleys and `> 247` trillion coprimality-free `{110, 10}` swaps.**

## Statement

With $\alpha = \log_2 3 = 1.584962500721...$, $t = \alpha - 1$, and
$d = H_2(t)/\alpha = 0.617724415894...$:

- **(a) Single-congruence Hölder floor & spread-$\le 4$ valuation occupation
  (zero-import).** Every single-congruence $p_i \ge 2$ Hölder scheme on
  critical valuation words has exponent $\ge d/(2 - d) = 0.446889479201...$
  (sharp for mass-only bounds), and six-piece ternary separation has floor
  $\ge 3 d / 4 = 0.463293311920\dots$. At spread $\le 4$ among phases whose
  reverse-window valuations all lie in $\{1, 2\}$,
  $F_{q, \mathrm{spread}\le 4}^{\mathrm{val}}(V) \ll q V^{213/500}$ (`0.426`).
- **(b) Six-copy `{110, 10}` occupation & arbitrary-spread cycle counts.**
  1. Via published Schlickewei (1977): $F_q^{AB}(V) \ll q V^{5461/25000}$
     (`0.21844 < 22/100`).
  2. Adding carded Wu–Wang (2014) Theorem 1 (zero corpus tier-0):
     $N^{AB}(H) \ll_\varepsilon H^{224791421511/250000000000 + \varepsilon}$
     (`0.899165686044 < 9/10`).
  3. Segregated consequence via `L13505(b)`:
     $N^{AB}(H) \ll H^{5461/6000}$ (`0.910166666666...`).
- **(c) Superlogarithmic & balanced-run comparable-flank Route 33.**
  1. For $s \asymp n$ and $r = o(\log n \log\log n / \log\log\log n)$ climb
     runs (arbitrary descent orientations), $\log_2 Q_0 = n^{1 - o(1)}$ via
     carded Evertse–Ferretti (2013) Theorem 3.1, and $\log_2 q = n^{1 - o(1)}$
     with `L328`.
  2. For balanced two-orientation climbs, $\log_2 Q_0 = \Omega(s)$
     (zero-import) and $\log_2 q = \Omega(s)$ with `L328` (including Sturmian
     schedules with $r \asymp n^\varepsilon$ runs).
- **(d) Exact Route 33 valley CRT sieves.** Integral single-switched valleys
  obey $h \ge 2^{332}$ and 99-digit $K \ge 9.11 \times 10^{98}$ (and
  $h > 5363 \cdot 2^{335} > 2^{347}$ for $\le 8$ switches in the first 28
  climb slots); $h = 51/13$ is the unique rational valley in
  $(q h < 2^{176}, q \le 2500)$ and $(q h < 2^{224}, q \le 25)$; with `L328`,
  every integral cycle has $\ge 11{,}650$ climb runs and $\ge 4{,}342$ descent
  runs (excluding $\le 15{,}989$ internal switches).
- **(e) Coprimality-free `{110, 10}` minimum, period, Hamming, and swaps.**
  Every nontrivial primitive integral `{110, 10}` cycle obeys $x_{\min} \ge 2^{138}$,
  $\eta < 41/10^{30}$, and $K \ge 11{,}322{,}003{,}431{,}549{,}588{,}082{,}278{,}945{,}047$;
  with `L328`, every nonidentity rotation has Hamming distance $> 2{,}518$, and
  if it differs by disjoint adjacent `01`/`10` swaps, strictly more than
  $247 \times 10^{12}$ swaps.

The complete proof is on [the proof page](_proof.md).

## Dependency roles and literature disclosure

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]: supplies the
  effective Rhin (1987) measure $n - \alpha K > 1/(360 K^{133/10})$ for
  Clauses (c1)–(c2) (`log_2 q`), (d1) (run counts), and (e2) (Hamming/swap
  floors).
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]: used
  strictly in the segregated Clause (b3) (`L13505(b)` giving $H^{5461/6000}$);
  all other clauses are completely independent of `L13505`.
- Published peer-reviewed literature (claims-checked in `library/`):
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
  (Clause (b2)) and
  [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse–Ferretti (2013) Theorem 3.1]]
  (Clause (c1), claims-checked on journal pp. 523–524).
- Published peer-reviewed journal-only citation (no local `library/` card yet):
  Schlickewei (1977, *Arch. Math.* 29, 267–270, *The $p$-adic
  Thue–Siegel–Roth–Schmidt theorem*, subsumed by carded
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei 2002]])
  is used in Clause (b1) for $S = \{\infty, 2, 3\}$ separation.

## What it does not give

- **No general `L526` exclusion.** Arbitrary-spread valuation occupation below
  $d/(2 - d) = 0.446889...$ and unrestricted $n^\varepsilon$-run pointwise
  Route 33 exclusions remain open.
- **Ineffective implied constant in Clause (b).** Schlickewei (1977) is
  qualitative, so the implied constants in Clauses (b1)–(b3) are ineffective.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Zero-import in Clauses (a),
(c2) part 1, (d1) part 1, (d2), and (e1); published peer-reviewed literature
only in Clauses (b1)–(b2) and (c1) part 1; `L328` in Clauses (c)–(e) upgrades;
segregated `L13505(b)` in Clause (b3). No tier-granting review record is filed
under the verification contract, and no Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (and reconciliation of the published Schlickewei 1977 import in Clause (b1)).
- [ ] Break the single-congruence Hölder floor $d/(2 - d)$ without a spread cap and extend pointwise Route 33 denominator bounds to unrestricted $n^\varepsilon$-run words toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
