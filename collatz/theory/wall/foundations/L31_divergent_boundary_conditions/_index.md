---
name: theory/wall/foundations/L31_divergent_boundary_conditions
desc: |
  L31 (divergent boundary conditions): exact orbit algebra
  2^e n_k = 3^a n_0 + rho_k; odd-density trichotomy (universal
  floor 1/3, convergent value exactly 1/3, divergence window
  [log2/log6, 1/2], hypothetical cycles strictly below); growth
  envelope sqrt(3/2) per step; T-side threshold log2/log3;
  empirical-limit measures with mu[1] in [log2/log6, 1/2] and the
  rigidity room > 1/20 over the natural odd frequency 1/3 (exact:
  2^60 > 6^23). All pointwise. Proved; map: C, T-side recoding.
tags: []
sources: []
id: L31
statement: |
  C is the charter map and T the shortcut map (the shared tools
  package fixes the definitions). Fix a positive integer n_0 with
  orbit n_k = C^k(n_0) and parity itinerary s = pi(n_0) (L30);
  write a(k) = #{j < k : s_j = 1} for the odd steps before C-time
  k, e(k) = k - a(k), alpha_k = a(k)/k. "Divergent" means
  n_k -> infinity (equivalently unbounded, L29). All logarithm
  comparisons below are exact inequalities between integer powers;
  nothing is asserted through floating point. (i) EXACT ORBIT
  ALGEBRA: for all k, 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, where
  rho_0 = 0, rho_{k+1} = 3 rho_k + 2^{e(k)} at an odd step and
  rho_{k+1} = rho_k at an even step; in closed form rho_k = sum
  over odd steps j < k of 3^{a(k)-a(j)-1} 2^{e(j)}. Hence
  rho_k >= 0, with rho_k > 0 once an odd step has occurred, and
  n_k >= 3^{a(k)} n_0 / 2^{e(k)}. (ii) LOG ACCOUNTING:
  log n_k - log n_0 = a(k) log 3 - e(k) log 2 + E_k with
  E_k = sum over odd steps j < k of log(1 + 1/(3 n_j)); always
  0 <= E_k <= a(k) log(4/3) and E_k <= sum over those j of
  1/(3 n_j); on a divergent orbit E_k = o(k). (iii) ODD-DENSITY
  TRICHOTOMY: (a) golden-mean ceiling: a(k) <= ceil(k/2) for all
  k >= 1, so limsup alpha_k <= 1/2; (b) universal floor: every
  positive orbit has liminf alpha_k >= 1/3; an orbit that reaches
  1 has alpha_k -> 1/3 exactly, and on the trivial cycle (1, 4, 2)
  every inequality in the chain is tight; (c) divergence window:
  a divergent orbit has liminf alpha_k >= log 2 / log 6, so its
  prefix densities are asymptotically confined to
  [log2/log6, 1/2]; graded refinement: liminf alpha_k >=
  (log 2 + c)/log 6 where c := liminf (log n_k)/k >= 0; growth
  envelope: every positive orbit has n_k <= n_0 2^{(k+3)/2}, and
  every divergent orbit has limsup (log n_k)/k <= (1/2) log(3/2)
  — no positive orbit outruns sqrt(3/2) per step asymptotically;
  (d) hypothetical cycle densities (calibration only; NO cycle
  exclusion is claimed): a periodic positive orbit with period p
  and a odd steps per period has delta = a/p in [1/3, log2/log6)
  strictly below the divergence window, with delta = 1/3 iff the
  cycle is trivial; a nontrivial cycle has the sharper
  unconditional floor delta >= log 2 / log(20/3); conditional on
  the computational floor "every element of a nontrivial cycle
  exceeds 2^71" (an external verification input, used only inside
  this conditional), delta lies within 2^{-72} of log2/log6 from
  below; an eventually periodic orbit has alpha_k -> delta of its
  terminal cycle; (e) T-side recoding: with t = Q(n_0), b(m) the
  count of ones among t_0..t_{m-1}, beta_m = b(m)/m: a divergent
  orbit has liminf beta_m >= log 2 / log 3, and the C- and T-side
  windows correspond exactly under alpha = beta/(1 + beta).
  (iv) EMPIRICAL-MEASURE PACKAGING: for a divergent orbit let
  delta^{(k)} := (1/k) sum_{j<k} (point mass at sigma^j s) and let
  V(s) be the set of weak-* limit points of (delta^{(k)}) in the
  probability measures on Sigma_GM. Then V(s) is nonempty, compact,
  and connected; every mu in V(s) is sigma-invariant and supported
  on X_s := pi(K), the symbolic mirror of L29's working object; and
  every mu in V(s) has mu[1] in [log2/log6, 1/2] ([1] the cylinder
  {s_0 = 1}). For comparison every sigma-invariant probability on
  Sigma_GM has mu[1] <= 1/2, while the natural measure mu_M of L30
  has mu_M[1] = 1/3 < log2/log6 (exact: 6 < 8). RIGIDITY ROOM:
  divergence forces every empirical-limit statistic to overshoot
  the natural odd frequency 1/3 by more than 1/20 on the single
  clopen cylinder [1]: log2/log6 - 1/3 > 23/60 - 1/3 = 1/20, with
  the exact certificate 2^60 = 1152921504606846976 >
  789730223053602816 = 6^23. The derivation is pointwise; no
  measure-theoretic input is used. (v) CAVEATS (load-bearing for
  every consumer): (a) NO PER-WINDOW BOUND: (iii)(c) constrains
  prefix densities only; a divergent orbit may contain 0-runs of
  length up to log_2(current value) — 0-run lengths equal the
  2-adic valuations v_2(n_k) — so low-density windows of any fixed
  length recur freely as far as (iii)(c) knows, and no potential or
  monovariant design may cite it as a per-window floor; (b) V(s)
  NOT X_s: the forced statistics attach to the empirical-limit set
  V(s), not to every invariant measure on the orbit-closure
  subshift X_s, which may a priori contain low-density points
  (0^infinity lies in X_s iff 0 lies in Lambda, by L29's
  criterion); rigidity statements must be phrased against V(s).
  (vi) COUSIN DISPLAYS (discrimination in the known directions):
  for 5n+1 charter-style maps the same accounting gives the
  divergence floor liminf alpha_k >= log 2 / log 10, and
  log2/log10 < 1/3 (exact: 8 < 10), so the forced window CONTAINS
  the heuristically typical statistics — this accounting can never
  obstruct 5n+1 divergence; for 3n-1 the error terms are negative
  and the cycle inequality REVERSES to delta > log2/log6, and the
  two known positive 3n-1 cycles comply exactly (period 5 through
  5 with 2 odd values: 6^2 = 36 > 32 = 2^5; period 18 through 17
  with 7 odd values: 6^7 = 279936 > 262144 = 2^18) [map: C;
  shortcut T named in the (iii)(e) recoding]
status: proved
tier: 1
depends_on: [L29, L30]
created: 2026-07-23T21:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/foundations/L31_divergent_boundary_conditions

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]]: Proof of L31 (divergent boundary conditions): (i) by induction on
the step type, (ii) by telescoping with elementary error bounds,
(iii) by de-logarithmed integer chains from (i)/(ii) plus the
no-11 ceiling, the cycle equation, and the block recoding,
(iv) by weak-* compactness with a vanishing-step connectedness
lemma, (v) by the valuation/0-run identity, (vi) by re-running
the same accounting on the cousin maps.

[[theory/wall/foundations/L31_divergent_boundary_conditions/evidence/_index|evidence/]]: Machine evidence for L31: the exact orbit algebra, golden-mean
ceiling, de-logarithmed floor chain, and growth envelope at every
C-step of exhaustive and large-starter sweeps with the rho closed
form; tightness witnesses; the convergent 1/3 tail; the exact C/T
recoding ledger with the interpolation gap; the 0-run/valuation
identity; the cycle facts with the reversed 3n-1 comparisons; and
the integer power certificates behind every constant, including
the rigidity room 2^60 > 6^23.

***

**Significance.** The boundary conditions that any divergent positive
orbit must satisfy, extracted with exact constants and packaged in the
form the rigidity program measures against. The engine is elementary —
one exact algebraic identity (i) and its logarithm (ii) — but the
consequences are the family's coordinate system: the odd-density
trichotomy (iii) separates the three dynamical fates by prefix density
(convergent at exactly 1/3, hypothetical cycles strictly inside
[1/3, log2/log6), divergent confined to [log2/log6, 1/2]), and the
empirical-measure packaging (iv) turns the divergent window into a
statement about invariant measures, where it meets
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s natural frequency
1/3 head-on. The **rigidity room** — divergence forces an overshoot of the
natural odd frequency by more than 1/20 on one clopen cylinder,
certified by 2^60 > 6^23 — is the definite quantitative wedge the
divergence-boundary family drives at. The caveats (v) are as
load-bearing as the theorems: they say exactly what the window does
not give, and mark the two illicit strengthenings consumers reach for.

**Conventions.** C and T are the charter and shortcut maps; the shared
`tools` package fixes the definitions (`collatz_c`, `collatz_t`). The
itinerary map pi, the golden-mean subshift Sigma_GM, the T-parity map
Q, and the natural measure mu_M are
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]'s objects; the working
object K and the omega core Lambda are
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]]'s. Every logarithmic
comparison in the statement reduces to an inequality between integer
powers (log2/log6 >= 23/60 iff 2^60 >= 6^23, and so on); the proofs
carry these exact forms inline, and no floating-point claim is made
anywhere.

**Scope.** Everything is pointwise over a single orbit (or over all
cycles); no measure-theoretic input enters — (iv) uses empirical
measures rigorously (weak-* compactness on a compact metrizable
space), not as a stochastic model, and mu_M enters only as the
comparison point, never as a source of pointwise conclusions, per
L30's wall discipline. The one conditional clause, (iii)(d)'s 2^{-72}
refinement, names its external computational input explicitly and
claims only the implication. The cousin displays (vi) are the
discipline that keeps the mechanism honest: an accounting that cannot
distinguish 3n+1 from 5n+1 or 3n-1 could not carry rigidity weight;
this one discriminates in the known directions — the 5n+1 floor sits
below that map's typical statistics (so nothing is falsely
obstructed), and the 3n-1 cycle inequality reverses sign with both
known positive cycles complying.

**Area frame.** [[theory/wall/_index|The wall chapter carries this claim on
its shift-side face at the instance-supported grade, never
theorem-backed: the trichotomy's cycle window and divergence edge
are sign-sensitive only through the sign of rho — the cousin
displays (vi) are that grade stated honestly, with the 3n-1 cycle
inequality reversing and both known positive twin cycles
complying]].

**Standing.** Proved (see
[[theory/wall/foundations/L31_divergent_boundary_conditions/_proof|_proof]]); depends
on [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] (divergence gives
distinct values and n_k -> infinity, used in (ii) and (iii)(c); the
degenerate-point criterion, used in the (v)(b) caveat) and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] (no-11 in (iii)(a),
the block recoding in (iii)(e), pi a homeomorphism and mu_M in (iv)).
Machine evidence green in quick and full modes: the exact algebra,
golden-mean ceiling, de-logarithmed floor chain, and growth envelope
at every C-step of exhaustive and large-starter sweeps; the rho closed
form; the convergent 1/3 tail; the C/T recoding ledger with the
interpolation gap; the 0-run/valuation identity; cycle facts and the
reversed 3n-1 comparisons; and the full battery of integer power
certificates behind every constant, including the rigidity room.
Holding at tier 1: an independent fresh-context refutation review
re-derived (i)-(vi) against the proof (the constant collapses exact —
3 · 2 · (4/3) = 8 and 3 · 2 · (10/9) = 20/3 — and the upper-edge
argument of (iv) sound, with the statement matching the proof's
strength), re-ran the evidence green with both planted evidence
mutants caught (a corrupted 6^23 digit and a weakened ceiling), and
pressed three attack legs without refutation — a chain fuzzer
checking the algebra, ceiling, floor chain, and envelope at every
C-step exhaustively to 6000 plus the path records, twenty-five
128-bit giants run 600 steps, and extremal shapes; a
certificate-and-cousins leg recomputing every power certificate
digit-for-digit (including 2^60 > 6^23) with four
10^5-denominator truncations and the 3n-1 cycles through 1, 5, 17
under the reversed comparison 3^a > 2^e with rho_p < 0; and an
original drought-orbit mutation leg building backward orbits that
reach a 2^m window late with every prefix statement intact —
vindicating the (v)(a) caveat that no per-window floor exists —
while zero-slack mutations of the constants (8 to 7, k + 3 to
k + 2, k + 1 to k) all break on explicit witnesses. No record of that
verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.

## Roadmap

- [x] Proved: the exact orbit algebra, log accounting, odd-density
  trichotomy, empirical-measure packaging with the rigidity room
  2^60 > 6^23, the load-bearing caveats, and the discriminating
  cousin displays, every constant behind an exact integer
  certificate.
- [x] Holding at tier 1 — an independent fresh-context refutation
  review re-derived (i)-(vi), re-ran the evidence green with both
  planted mutants caught, and pressed three attack legs without
  refutation.
- [x] Machine evidence green in quick and full modes.

Closed — nothing open; the boundary-condition package is complete,
and the caveats (v) are fences on consumers, not gaps here.
