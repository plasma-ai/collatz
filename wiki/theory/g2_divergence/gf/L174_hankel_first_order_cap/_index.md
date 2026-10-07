---
name: theory/g2_divergence/gf/L174_hankel_first_order_cap
desc: |
  L174 (Hankel first-order cap; the H1 dead end): the 2-adic
  Hankel-determinant route to a below-radius-1 rationality
  criterion is dead as stated. The archimedean gate needs
  v_2(D_m^(N)) >= c m^2 with c > log2(lambda); the only general
  first-order bound (Smith over Z_2) reduces mod 2 to a PARITY-WORD
  functional capped at m -- an order short. The missing theorem is
  named, conjecturally false, and insufficient even if true.
  Proved; map: 3x+1 / 3x-1 / 5x+1, C-norm and T-norm as stated.
tags: []
sources: []
id: L174
statement: |
  Map convention: C-norm, odd x -> a x + k, even x -> x/2 (no two
  consecutive odd steps); T-norm, odd x -> (a x + k)/2, even
  x -> x/2; maps (a, k) in {(3, 1), (3, -1), (5, 1)}. For an orbit
  value sequence (a_j) let D_m^(N) = det(a_{N+i+j})_{0 <= i, j < m}
  (exact integer). The H1 contradiction shape is: for a putative D2
  orbit (lambda = limsup a_j^{1/j} > 1), prove
  v_2(D_m^(N)) > log_2|D_m^(N)| for all large m unless
  D_m^(N) = 0 (eventual vanishing giving finite Kronecker rank,
  hence a rational generating function, hence eventual periodicity,
  contradiction).
  (i) GATE (permutation bound). If |a_j| <= C lambda^j then
  |D_m^(N)| <= m! C^m lambda^{m(m-1) + Nm}: every permutation term
  has total index sum m(m-1) + Nm, so the m^2-coefficient of
  log_2|D_m^(N)| is log_2 lambda. Hence H1 requires an unconditional
  v_2(D_m^(N)) >= c m^2 with c > log_2 lambda.
  (ii) SMITH CERTIFICATE (first order). For any integer m x m
  matrix M, v_2(det M) >= m - rank_{F_2}(M mod 2).
  (iii) PARITY REDUCTION. The column operation
  d_j = 2 c_{j+1} - c_j (keeping c_{m-1}) is unimodular (det factor
  (-1)^{m-1}); on orbit Hankel windows its surviving entries are odd
  exactly at odd steps and zero at even steps, and mod 2 the
  transformed matrix EQUALS the Hankel window of the PARITY word.
  Consequently every first-order 2-adic certificate for orbit
  Hankel windows is a parity-word functional (its F_2
  linear-complexity rank), capped at m; determinant 2-divisibility
  can arise only from permutation-sum cancellation or from the kept
  column c_{m-1} (raw orbit values), never from entry divisibility
  in d_0..d_{m-2}, and the operation has no constant-coefficient
  iterate (the second-difference relation depends on orbit values).
  COROLLARY (H1 is dead at first order). The certificate of (ii) +
  (iii) is linear in m against the quadratic requirement of (i).
  The missing theorem H1 would need -- an F_2 linear-complexity
  DEFICIT for divergent-orbit parity words,
  LC(window of length 2m-1) <= (1 - c) m -- is conjecturally false
  (bounded F_2 linear complexity already means eventually periodic;
  probed transient windows sit at corank <= 3) and insufficient even
  if true (it certifies only linear v_2 growth).
  (iv) CLIMB WINDOWS. Inside one T-norm climb, a_s + 1 =
  c (3/2)^s exactly for 3x+1 (a_s - 1 = c (3/2)^s for 3x-1,
  3 a_s + 1 = c (5/2)^s for 5x+1), so the Hankel window has rank
  <= 2 and every m >= 3 minor vanishes: long climbs create
  rank-collapse windows (rationality-direction structure), unusable
  alone since Kronecker needs vanishing on all large windows and
  infinite climbs are impossible off the 3x-1 fixed point 1 (climb
  length = v_2(a + 1), v_2(a - 1), v_2(3a + 1) exactly for 3x+1,
  3x-1, 5x+1).
status: proved
tier: 0
depends_on: [L172]
created: 2026-07-24T07:00:00Z
updated: 2026-10-07T20:43:16Z
---

# theory/g2_divergence/gf/L174_hankel_first_order_cap

[[theory/g2_divergence/gf/_index|..]]

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/_proof|_proof]]: Proof of L174 (Hankel first-order cap): the archimedean gate by
the permutation expansion; the Smith certificate over Z_2; the
unimodular sparsification and the mod-2 identification of the
transformed window with the parity-word Hankel window; the order
gap corollary with the missing theorem named; the climb-window
rank collapse from the exact T-norm climb recurrence.

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/evidence/_index|evidence/]]: Machine evidence for L174: the exact Hankel-determinant probe
battery — Kronecker rank collapse on periodic controls of all
three maps, exact v_2 vs log_2|D| on the K1 control (5x+1 orbit
of 7) and the 27-transient with bounded valuations and F_2
coranks <= 3, the climb-window rank-<= 2 vanishing, and the
sparsification-op mechanics. Exact integer determinants
(fraction-free Bareiss); ~1 s; exit 0 = green.

***

**Significance.** The sharp post-mortem of the determinant attack on the
below-radius-1 wall: the named theorem target of
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|L180's
mt1 door]] (a Polya-Carlson/Szego analog below radius 1) was attacked at its
determinant core through the adelic product formula at p = 2, and this page is
the exact record of why that route cannot work: the requirement is quadratic in
m, the entire first-order 2-adic toolbox delivers a parity-word functional that
is linear in m, and the parity reduction (iii) shows there is no 2-adic source
beyond first order in the orbit recurrences. This is why the door's residual
route (d) asks for valuation growth at an ODD prime — the p = 2 side is closed
here. The rationality engine the shape would have fed is
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]] (rational
generating function forces eventual periodicity), which is untouched: what dies
is the 2-adic determinant mechanism, not the engine.

**Conventions.** Norms and maps as in the statement; D2 is the
divergence hypothesis for the stated map (lambda > 1 along the
orbit); the K1 control is the 5x+1 orbit of 7 (believed divergent —
any mechanism that would falsely kill it proves too much, the
5x+1 kill-test discipline also attached to L180's route (d)).
Hankel windows and all committed inequalities are exact integer
statements; Kronecker's theorem (rationality iff all large Hankel
windows vanish) is a classical import, as is Smith normal form
over Z_2.

**Scope.** A death certificate for one named mechanism, at first
order, plus the exact bookkeeping that survives: nothing here
excludes a genuinely new mechanism certifying valuations via
mod-2^j structure with j growing in m — the page's content is that
nothing in the orbit recurrences supplies one (the sparsification
road ends after one step) and that the natural missing theorem is
both conjecturally false and insufficient. The empirical tables
(valuations bounded with isolated spikes on the K1 control and
3x+1 transients, coranks <= 3) are refutation DATA for the shape's
conclusion, not part of the proved statement; the honest wrinkle —
the single m = 19 spike on the 27-transient crossing its weak local
gate at exactly one m, with zero persistence — is recorded by the
evidence.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter lists
L174 among the surviving instruments of its generating-function lane:
the record that the first-order 2-adic route to divergence certificates
is capped below the quadratic gate]].

**Standing.** Proved (see [_proof.md](_proof.md)): the gate by the
permutation expansion (correcting a lax column-Hadamard constant to
log_2 lambda), the Smith certificate classically, the parity
reduction by direct computation of the column operation's entries
and determinant factor, the corollary by the order gap, the climb
identity by the exact return-map recurrence. Filed at tier 0 from
the generating-function program's frozen
post-mortem; the old record's author-side hygiene check is not an
independent verification in this tree's sense, so no higher tier is
asserted. Machine evidence green (~1 s, exact integers in every
verdict path): the probe battery re-verifies the rank collapse on
periodic controls, the bounded valuations and coranks on the K1
control and the 27-transient, the climb-window vanishing, and the
sparsification mechanics. On 2026-10-07 the statement's (iii) clause
on determinant 2-divisibility was corrected, with the matching
sentence of (iii) in [_proof.md](_proof.md), from "only from
permutation-sum cancellation, never from entry divisibility" to
"only from permutation-sum cancellation or from the kept column
c_{m-1} (raw orbit values), never from entry divisibility in
d_0..d_{m-2}", since the kept column holds unreduced orbit values
(the 3x+1 T-norm window 85, 128, 64 at m = 2 has v_2(D) = 6 from
its kept-column entry alone; _proof.md (iii)). On 2026-10-07 the
statement's (iv) climb identity and climb length were corrected, with
the proof's (iv) repaired to match, from the 3x+1 forms
"a_s + 1 = c (3/2)^s" and "v_2(a + 1)" stated for every map to the
per-map forms "a_s + 1 = c (3/2)^s, a_s - 1 = c (3/2)^s,
3 a_s + 1 = c (5/2)^s" and "v_2(a + 1), v_2(a - 1), v_2(3a + 1)"
for 3x+1, 3x-1, 5x+1, with infinite climbs excluded off the 3x-1
fixed point 1, recomputed from the map convention (_proof.md (iv));
the rank-<= 2 conclusion is unchanged.

## Roadmap

Closed as a mechanism death certificate -- nothing open on this card; the
surviving residual route (valuation growth at an odd prime) lives on
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|L180's
mt1 door]].
