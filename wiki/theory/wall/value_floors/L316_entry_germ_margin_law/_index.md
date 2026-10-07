---
name: theory/wall/value_floors/L316_entry_germ_margin_law
desc: |
  L316 (entry-germ margin law): for signed Syracuse chains of r odd
  steps from odd v_0, with germ d = v_2(v_0 + c), the chain quantity
  rho equals the blind bar 3^r - 2^r iff d >= r; at 1 <= d <= r-1 it
  pays the exact premium floor 2^d(3^(r-d) - 2^(r-d)) with
  v_2(rho - bar) = d exactly. Spectrum gap 2^(r-1); INTO-1 attainers
  at every (c, r, d) in a truncated residue class of E mod 2*3^(r-1).
  Sign-covariant pair, both signs verbatim. Proved; map: Syracuse
  form of C and its 3n-1 twin.
tags: []
sources: []
id: L316
statement: |
  Work with full-extraction odd chains under the signed Syracuse
  step v -> (3v + c)/2^{v_2(3v + c)} with sign c in {+1, -1}
  (c = +1 is the Syracuse form of the charter map C; c = -1 its
  3n-1 twin; the shared tools package fixes the definitions). From
  odd v_0 >= 1 a chain of r >= 2 odd steps has letters
  e_j = v_2(3 v_{j-1} + c) >= 1, partial sums
  E_j = e_1 + ... + e_j (E_0 = 0), E = E_r, and chain quantity
  rho = sum_{j=0}^{r-1} 3^{r-1-j} 2^{E_j} (rho never reads e_r),
  satisfying the any-root identity 2^E v_r = 3^r v_0 + c rho with
  v_r free. Write bar_3(k) = 3^k - 2^k (the blind bar; the rho of
  the all-ones prefix), and let the entry germ be
  d = v_2(v_0 + c), with d = infinity at (c, v_0) = (-1, 1).
  INTO-1 means v_r = 1. Then, for every sign, every odd v_0 >= 1,
  and every r >= 2 (any root: no INTO-1 hypothesis):
  (i) MARGIN LAW: if d >= r (including d = infinity) then
  rho = bar_3(r) exactly; if 1 <= d <= r - 1 then
  rho >= bar_3(r) + 2^d bar_3(r - d), and moreover
  v_2(rho - bar_3(r)) = d exactly (first-slack law); consequently
  rho = bar_3(r) if and only if d >= r.
  (ii) SPECTRUM GAP: rho lies in
  {bar_3(r)} union [bar_3(r) + 2^{r-1}, infinity), since
  2^d bar_3(r - d) is strictly decreasing in d with minimum
  2^{r-1} at d = r - 1.
  (iii) SHARPNESS (INTO-1 attainment, scoped): for every cell
  (c, r, d) with 1 <= d <= r - 1 there are infinitely many E whose
  INTO-1 chain has germ exactly d and rho = bar_3(r) +
  2^d bar_3(r - d) exactly, realized by the word
  (1^{d-1}, 2, 1^{r-1-d}, e_r); these E form the residue class of
  the completion congruence 2^E == c rho_d (mod 3^r) modulo
  2 * 3^{r-1} (2 is a primitive root mod 3^r, so the solutions are
  one class of that modulus), TRUNCATED below by E >= r + 1 and,
  for c = +1, by 2^E > rho_d, where rho_d denotes the floor value.
  The truncated-class description is exact: every attainer's first
  r - 1 letters are forced, so E = r + e_r >= r + 1, and every
  class member above the truncation is inhabited -- the spacing
  2 * 3^{r-1} and the infinitude are unconditional, and
  sub-threshold class solutions carry no chain of germ d. Two
  algebraic families realize the truncation: on the plus sign the
  cell d = r - 2 has rho_d = 3^r + 2^{r-2}, so E = r - 2 solves
  the congruence with root v_0 = -1 (no chain); on the minus sign
  the cell d = r - 1 has rho_d = 3^r - 2^{r-1}, so E = r - 1
  solves with root v_0 = 1, the pole, whose germ is infinite,
  not r - 1.
  (iv) SIGN COVARIANCE: the law is a covariant pair -- clauses
  (i)-(iii) hold verbatim on both signs with d = v_2(v_0 + c)
  (that is, d = v_2(v_0 - 1) on the 3n-1 side). L316 by itself is
  not one-sided and certifies no convergence, no decrease, and no
  kill of any divergence hypothesis; the sign separation begins
  only at the oriented positivity cap consumed by
  [[theory/wall/value_floors/L317_band_window_floor/_index|L317]].
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:25:00Z
updated: 2026-10-07T19:52:57Z
---

# theory/wall/value_floors/L316_entry_germ_margin_law

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L316_entry_germ_margin_law/_proof|_proof]]: Proof of L316 (entry-germ margin law): the slack decomposition
(Lemma S), the germ ladder via the pole shift (Lemma G), and the
backward integrality construction (Lemma B); the margin law by
walking the germ down one letter at a time, the spectrum gap by
the premium's monotonicity, and the scoped attainment by solving
the completion congruence above its truncation.

[[theory/wall/value_floors/L316_entry_germ_margin_law/evidence/_index|evidence/]]: Machine evidence for L316: the exhaustive 147,456-chain census
with the any-root identity and a perturbed-floor control, the
spectrum-gap arithmetic, the scoped attainer construction at all
30 cells with truncation and spacing checks, the sub-threshold
family structure, the bar-rider and funded-arrival families, and
the corner values. Quick ~1 s, full ~5 s; exit 0 = green.

***

**Significance.** The exact price of entry depth. The chain quantity
rho is the accumulated affine constant of a signed Syracuse chain --
the whole non-linear content of r odd steps -- and the blind bar
bar_3(r) = 3^r - 2^r is its universal minimum. This page shows the
gap above the bar is governed by a single 2-adic datum of the
starting value, the entry germ d = v_2(v_0 + c): the bar is attained
exactly on germs at least as deep as the window, and every shallower
germ pays the premium 2^d bar_3(r - d), exactly located in the
2-adic metric (the first-slack law v_2(rho - bar_3(r)) = d). The
floor is the exact lower envelope of entry-read floors: the
attainers of (iii) falsify any pointwise-stronger bound in (d, r),
and the bar-riders v_0 = 2^m - 1 (c = +1; germ m, zero premium for
every r <= m) falsify any germ-blind bound above the bar. Value floors
that want to bite harder than this must read something other than
entry data -- that boundary is the subject of the doors and of the
band composition in
[[theory/wall/value_floors/L317_band_window_floor/_index|L317]].

**Conventions.** Chains are full-extraction: every step divides out
the entire power of 2, so values stay odd. The letters are the
extracted valuations in orbit order; rho depends on e_1, ..., e_{r-1}
only (Lemma S of [_proof.md](_proof.md)), never on the last letter.
"Any root" means v_r is free -- no INTO-1 hypothesis anywhere in
(i)-(ii); INTO-1 enters only in the attainment clause (iii).
Cell_c(r, E) denotes the set of v_0 whose INTO-1 c-chain has profile
(r, E); mu_c(r, E) is the minimum rho over the cell. The germ reads
v_0 at unbounded 2-adic modulus: d = v_2(v_0 + c) does not factor
through any bounded residue data of v_0, and the theorem is
correspondingly not a residue-class statement -- at fixed (r, E) the
congruence rho == c 2^E (mod 3^r) (the chain-side residue
bookkeeping, immediate from the any-root identity at v_r = 1 read
modulo 3^r)
localizes rho to one class but yields no above-bar floor.

**Scope.** The premium is entry-scale content only. On the climb class
v_0 = 2^m - 1 (c = +1) the germ is m, so every window of length r <= m rides
the bar at zero premium: the entry premium vanishes exactly where a divergence
candidate would spend it, and no entry-read functional can charge a divergent
orbit's ledger. What survives for the wall is (a) the composition with an
oriented cap on v_0, which is [[theory/wall/value_floors/L317_band_window_floor/_index|L317]], and
(b) the transport of the premium to anchor sequences along a window, which is
the open program recorded on L317's doors. Sharpness is machine-realized at
every cell with r <= 6 and proved for all r by the Lemma B construction; the
truncation in (iii) is exact for all r on both signs (the attainer word's arity
forces E >= r + 1, and every class member above the truncation is inhabited).
What is verified in range rather than proved is only decorative: whether the two
algebraic families named in the statement are the ONLY class solutions landing
below the truncation (known for r <= 20; the
[[research/wall/value_floors/entry_germ_margin_law_l316/doors/truncation_bite/_index|truncation_bite]]
door holds the question).

**Area frame.** [[theory/wall/_index|The wall chapter prices sign-blind
value floors at exactly the bar 3^r - 2^r; this claim is the
entry-scale refinement of that price — the premium above the bar
is governed by one 2-adic entry datum, exactly attained, and the
law is deliberately sign-covariant: it certifies nothing one-sided,
and its own walled door proves entry-read floors can never be
strengthened past the envelope]].

**Standing.** Proved (see [_proof.md](_proof.md)); self-contained
chain algebra -- the three lemmas are derived on the proof page, and
the one classical input (2 is a primitive root modulo 3^r) is
reduced there to ord(2 mod 9) = 6 and the classical lifting of a
primitive root from p^2 to every p^k, and machine-checked in
evidence for r <= 12. Machine evidence green in quick and full modes:
the exhaustive census (147,456 prefix-chains: all odd v_0 < 2^14,
r = 2..10, both signs) checks
(i)-(ii) with the any-root identity on every chain and a perturbed
floor refuted by the corner witness; the attainer constructor
realizes all 30 cells (c, r <= 6, d) exactly as scoped; the
truncation, the two sub-threshold edge instances, the bar-rider and
funded-arrival families, and the tight corner
113 -> 85 -> 1 (word (2, 8), germ 1, rho = 7 = mu_+(2, 10)) are all
checked in exact integer arithmetic.

## Roadmap

- [x] Proved: the margin law with the first-slack law, the spectrum
  gap, scoped INTO-1 attainment, and sign covariance,
  self-contained on [_proof.md](_proof.md); tier 0,
  author-recorded.
- [x] Machine evidence green in quick and full modes (the
  147,456-chain census, all 30 attainer cells, truncation and
  spacing, exact integers).
- [x] Entry scale is exhausted -- every strengthening past the envelope is
  falsified by an attainer or a bar-rider:
  [[research/wall/value_floors/entry_germ_margin_law_l316/doors/sharper_entry_floors/_index|sharper_entry_floors]]
  is walled.
- [ ] The sub-threshold classification (are the two algebraic families the only
  class solutions below the truncation? known to r = 20):
  [[research/wall/value_floors/entry_germ_margin_law_l316/doors/truncation_bite/_index|truncation_bite]]
  (dormant; nothing downstream consumes it).

**Next:**
1. Spend past entry scale, not on it: the surviving floor channels
   are the band composition
   ([[theory/wall/value_floors/L317_band_window_floor/_index|L317]]) and
   arrival-depth sequences along windows (the open program on
   L317's doors).

## Research

Approaches and exploratory work concerning L316 are collected in
[[research/wall/value_floors/entry_germ_margin_law_l316/_index|its research collection]].
