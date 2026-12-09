---
name: theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds
desc: |
  Unconditional cycle counts via paired two-path transfer operators (zero
  L13533/L13632): all-alphabet subcubic odd-spread counting through R = 78.9
  and subquadratic through R = 8.87; binary spread-256 dual-wall crossing at
  0.446498; binary N_bin(H) <<_eps H^(1.89524771751495 + eps) and periods
  D_bin(H) <<_eps H^(37904954350299/67113444350299 + eps); CRT S(k,k) <<
  3^(0.498447 k) and spread 3^(k/36) < 3^(12k/25); ternary caps; four
  obstructions; L13505(b) companions.
tags: []
sources: []
id: L13712
statement: |
  Set l := ln 2, L := ln 3, theta := L / l, p := theta - 1,
  A := 41163051 / 10^7, and mu := 1 + A. All headline counting bounds in
  Clauses (a)-(e) depend only on published peer-reviewed Corvaja-Zannier (2005,
  JTNB 17, 737-748, p. 741; ineffective) and/or Wu-Wang (2014, Thm 1), with
  zero L13533/L13632 imports; optional companion rows using L13505(b) are
  explicitly segregated; Clause (f) is 100% zero-import.
  (a) ALL-ALPHABET SUBCUBIC AND SUBQUADRATIC SPREAD BOUNDS (arbitrary valuation
  alphabets, arbitrary runs, arbitrary gcd(n, K)): Counting positive odd
  integer periodic points <= Y and primitive integral cycles of odd length
  K <= H with odd spread max x_i / min x_i <= R:
  (a1) Subcubic through R = 78.9: F_(78.9)(Y) << Y^(0.781801) (Corvaja-Zannier
  2005) and N_(78.9)(H) <<_eps H^(2.9999324434851 + eps) (Wu-Wang 2014; choosing
  eps < 0.0000675565149 gives o(H^3)). Segregated L13505(b) companion:
  F_67(Y) << Y^(0.774047) and N_67(H) = o(H^3).
  (a2) Subquadratic through R = 8.87: F_(8.87)(Y) << Y^(0.586321) (Corvaja-Zannier
  2005) and N_(8.87)(H) <<_eps H^(1.9997971225371 + eps) (Wu-Wang 2014; choosing
  eps < 0.0002028774629 gives o(H^2)). Segregated L13505(b) companion:
  F_(8.5)(Y) << Y^(0.580044) and N_(8.5)(H) = o(H^2).
  (b) BINARY SPREAD-256 DUAL-WALL CROSSING (Corvaja-Zannier 2005):
  (b1) Uniformly over all odd reduced denominators q >= 1, positive rational
  binary ({1, 2}) periodic points with odd spread <= 256 satisfy
  F_(q, 256)^bin(Y) << q Y^(0.446498) (crossing 0.446889479201...).
  (b2) Raw canonical CRT binary survivors x in [1, 2 * 3^k) whose 2 k + 1 odd
  states (k backward through k forward) stay in one odd-spread-256 interval
  satisfy S_256(k, k) << 3^(0.446498 k) (crossing both 0.483190385843... and
  12/25 = 0.48).
  (c) UNRESTRICTED BINARY CYCLES BELOW H^(1.90): Set s := 920849 / 2000000
  = 0.4604245. Uniformly over all odd reduced q >= 1, F_q^bin(Y) << q Y^s
  (Corvaja-Zannier 2005). Primitive binary cycles of odd period K <= H and
  q <= Q (arbitrary spread, arbitrary gcd(n, K)) satisfy
    sum_(K <= H) N_(K, Q)^bin <<_eps Q^2 H^(189524771751495 / 10^14 + eps)   (Wu-Wang 2014),
  and distinct unrestricted integer binary periods satisfy
    D_bin(H) <<_eps H^(37904954350299 / 67113444350299 + eps)   (0.564789286516...).
  Segregated L13505(b) companion: sum_(K <= H) N_(K, Q)^bin << Q^2 H^(920849 / 480000).
  (d) SUB-1/2 RAW CANONICAL CRT AND EXPONENTIAL-SPREAD CROSSING (Corvaja-Zannier 2005):
  (d1) Unrestricted raw canonical binary survivors in [1, 2 * 3^k) satisfy
  S(k, k) << 3^(0.498447 k) = o(3^(k / 2)).
  (d2) Raw canonical binary survivors whose 2 k + 1 odd states stay in one
  interval of exponentially growing odd spread <= 3^(k / 36) satisfy
  S_(3^(k / 36))(k, k) << 3^(0.479162 k) < 3^(12 k / 25).
  (e) DIRECT FORWARD SHORTCUT TERNARY CAPS (Corvaja-Zannier 2005, zero L13533):
  Positive odd integer periodic points with valuation caps 3, 4, 5, and
  unrestricted alphabet satisfy
    F_(<= 3)(Y) << Y^(0.81971),  F_(<= 4)(Y) << Y^(0.90635),
    F_(<= 5)(Y) << Y^(0.93091),  F_all(Y) << Y^(0.941647).
  (f) FOUR STRUCTURAL OBSTRUCTIONS (100% zero-import):
  (f1) Multi-list Young inequality on m >= 2 equal homogeneous lists has floor
  d (m - 1) / (m - d) (0.446889479201..., 0.518600299659..., 0.547907230384...,
  0.563838949914... for m = 2, 3, 4, 5) on binary words and
  (l / L) (m - 1) / (m - ln(phi) / l) (0.483190385843..., 0.547264483035...,
  0.572573434371..., 0.586126522591...) on raw CRT.
  (f2) Scalar fractional strip continuation fails at h = 3/2: on Z / 3 Z,
  f = (4, 1, 1) and g = (0, 3, 3) have identical self-correlations (18, 9, 9)
  yet cross-correlation (6, 15, 15) gives 6 sqrt(6) + 30 sqrt(15) > 18 sqrt(18) + 54,
  violating scalar continuation for F(1 + 3 t) = f(t), F(2 + 3 t) = g(t),
  F(3 t) = 0 on Z / 9 Z.
  (f3) Depth-independent binary two-tilt floor: the two-tilt test cannot
  certify any s <= 901191 / 2000000 = 0.4505955 at any depth.
  (f4) Cap-3 homogeneous floor: with r > 0 solving (2 - p) r^2 + (1 - p) r - p = 0
  and d_3 := (ln(1 + r + r^2) - p ln r) / L, we have
  d_3 / (2 - d_3) = 0.783005081433... > 4 / mu.
  [map: shortcut T and Syracuse S]
status: proved
tier: 0
depends_on:
  - L13505
created: 2026-12-08T14:54:12Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof|_proof]]: Proof of L13712: fixed-dimensional Corvaja-Zannier (2005) separation,
fractional-order pinned subspace inequality via two-list Cauchy-Schwarz and
weighted geometric-mean Holder, paired two-path dyadic and ternary transfer
operators, Wu-Wang (2014) / L13505(b) cycle conversion, return-tile Kac
frequencies for binary spread-256, depth-8 unrestricted binary and raw CRT
spectral rows, direct forward ternary caps, and four zero-import structural
obstructions.

[[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/evidence/_index|evidence/]]: Exact integer, Fraction, and 150-dps mpmath.iv verification suite for L13712:
exponent conversions, Kac return-tile identity, dyadic and ternary paired
recurrences, all four Clause (f) obstructions, live depth-4 and depth-6 exact
integer Collatz-Wielandt spectral certificates (Clauses (d1) and (e)), plus
full replay mode (--all-heavy) covering all depth-8, Q = 3^9, and D = 14..17
certificates in Clauses (a)-(d).

***

**This card breaks `H^(1.90)` for unrestricted binary cycles
(`N_bin(H) <<_eps H^(1.89524771751495 + eps)`), breaks `3^(k/2)` for
unrestricted raw canonical CRT (`S(k, k) << 3^(0.498447 k)`), extends
all-alphabet subcubic odd-spread counting to `R = 78.9` and subquadratic to
`R = 8.87`, crosses both binary walls at spread `256` (`0.446498`), and proves
direct forward ternary caps `3/4/5/infty` with zero `L13533`/`L13632` imports.**

## Statement

With $l = \ln 2$, $L = \ln 3$, $\theta = L/l$, $p = \theta - 1$,
$A = 41163051/10^7$, and $\mu = 1 + A$:

- **(a) All-alphabet subcubic & subquadratic spread bounds.** Uniformly over
  all valuation alphabets, arbitrary runs, and arbitrary $\gcd(n, K)$:
  1. $F_{78.9}(Y) \ll Y^{0.781801}$ and
     $N_{78.9}(H) \ll_\varepsilon H^{2.9999324434851 + \varepsilon}$
     (choosing $\varepsilon < 0.0000675565149$ gives $o(H^3)$; segregated
     `L13505(b)` companion: $R = 67$, $F_{67} \ll Y^{0.774047}$).
  2. $F_{8.87}(Y) \ll Y^{0.586321}$ and
     $N_{8.87}(H) \ll_\varepsilon H^{1.9997971225371 + \varepsilon}$
     (choosing $\varepsilon < 0.0002028774629$ gives $o(H^2)$; segregated
     `L13505(b)` companion: $R = 8.5$, $F_{8.5} \ll Y^{0.580044}$).
- **(b) Binary spread-256 dual-wall crossing.** Uniformly in odd reduced $q$,
  $F_{q, 256}^{\mathrm{bin}}(Y) \ll q Y^{0.446498}$ and
  $S_{256}(k, k) \ll 3^{0.446498 k}$, crossing `0.446889479201...`,
  `0.483190385843...`, and `12/25 = 0.48`.
- **(c) Unrestricted binary cycles below $H^{1.90}$.** With
  $s = 920849/2000000 = 0.4604245$: $F_q^{\mathrm{bin}}(Y) \ll q Y^s$,
  $\sum_{K \le H} N_{K, Q}^{\mathrm{bin}} \ll_\varepsilon Q^2 H^{1.89524771751495 + \varepsilon}$
  (segregated `L13505(b)` companion: $Q^2 H^{920849/480000}$), and
  $D_{\mathrm{bin}}(H) \ll_\varepsilon H^{37904954350299/67113444350299 + \varepsilon}$
  (`0.564789286516...`).
- **(d) Sub-$1/2$ raw canonical CRT & exponential-spread crossing.**
  Unrestricted $S(k, k) \ll 3^{0.498447 k} = o(3^{k/2})$, and for spread
  $\le 3^{k/36}$, $S_{3^{k/36}}(k, k) \ll 3^{0.479162 k} < 3^{12 k / 25}$.
- **(e) Direct forward shortcut ternary caps (zero `L13533`).**
  $F_{\le 3}(Y) \ll Y^{0.81971}$, $F_{\le 4}(Y) \ll Y^{0.90635}$,
  $F_{\le 5}(Y) \ll Y^{0.93091}$, $F_{\mathrm{all}}(Y) \ll Y^{0.941647}$.
- **(f) Four zero-import structural obstructions.** Multi-list Young floors
  $d(m - 1)/(m - d)$ worsen for $m \ge 3$; scalar fractional strip
  continuation fails at $h = 3/2$ via $f = (4, 1, 1), g = (0, 3, 3)$ on
  $\mathbb{Z}/3 \to \mathbb{Z}/9$; the binary two-tilt test cannot certify
  $s \le 0.4505955$ at any depth; and the cap-3 homogeneous floor is
  $d_3/(2 - d_3) = 0.783005081433... > 4/\mu$.

The complete proof is on [the proof page](_proof.md).

## Dependency roles and literature disclosure

- Published peer-reviewed literature (both *claims checked* in `library/`,
  zero corpus tier-0 needed for headline bounds):
  - [[../library/corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005)]]
    (*JTNB* 17, 737–748, printed p. 741; finite-place rational Subspace
    Theorem; **ineffective**): supplies separation/pinning for Clauses (a)–(e).
  - [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
    (*J. Number Theory* 142, 264–273; effective in principle, unstated
    $H_0(\varepsilon)$): supplies $n \ln 2 - K \ln 3 \gg_\varepsilon K^{-A - \varepsilon}$
    converting point counts to cycle counts in Clauses (a) and (c).
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]: used
  strictly in the segregated companion rows (`L13505(b)` giving $R = 67$,
  $R = 8.5$, and $H^{920849/480000}$); all headline rows are independent of
  `L13505`, `L13533`, and `L13632`.

## What it does not give

- **Ineffective implied constants.** Because Corvaja–Zannier (2005) is
  ineffective, the implied constants in Clauses (a)–(e) are ineffective.
- **Unrestricted wall crossings remain open.** Crossing `0.44688947...`
  without a spread cap, crossing `0.48319038...` or `12/25 = 0.48` without a
  spread cap, and unrestricted cap-3 subcubic counting remain open, with exact
  structural reasons isolated in Clause (f).

## Standing

Proved, tier 0: author-recorded by Plasma AI. Clause (f) is 100% zero-import;
Clauses (a)–(e) headline rows use only carded published Corvaja–Zannier (2005)
and Wu–Wang (2014); segregated companion rows use `L13505(b)`. No
tier-granting review record is filed under the verification contract, and no
Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (subject to the published Corvaja–Zannier 2005 and Wu–Wang 2014 imports in Clauses (a)–(e)).
- [ ] Cross the unrestricted binary and raw-CRT occupation walls without a spread cap and extend cap-3 ternary cycle counting past the cubic threshold.
