---
name: wall/foundations/L289_exact_mahler_data
desc: |
  L289 (exact Mahler data): binomial-coefficient data of C-orbit
  observables on Z_2 -- parity indicator and the C-step at decay
  slope exactly 1; cylinder indicators with exact rational
  generating function and level-m tail slope 1/2^(m-1); the
  one-step composition operator U on Mahler coefficients,
  row-finite with band 3k+1 (no finite U-stable window); the
  slope dictionary making residue level a
  coefficient-TAIL invariant. Proved infrastructure consumed by
  L290. Map: C on Z_2.
tags: []
sources: []
id: L289
statement: |
  C is the charter map, C(x) = x/2 on 2Z_2 and 3x + 1 on 1 + 2Z_2,
  continuous on Z_2 (each branch is affine on its clopen residue
  class). By Mahler's theorem every continuous f : Z_2 -> Q_2 has a
  unique uniformly convergent expansion f(x) = sum_{k>=0} c_k(f)
  binom(x,k) with c_k(f) -> 0 2-adically and c_k(f) = (Delta^k f)(0)
  = sum_{j<=k} (-1)^(k-j) binom(k,j) f(j). (1) PARITY INDICATOR:
  pi_1 := 1_{1+2Z_2} has c_0 = 0 and c_k(pi_1) = (-1)^(k-1) 2^(k-1)
  for k >= 1, with v_2(c_k) = k - 1 exactly: decay slope exactly 1.
  (2) THE C-STEP: C(x) = x/2 + (5x/2 + 1) pi_1(x) pointwise on Z_2,
  with c_0(C) = 0, c_1(C) = 4, and c_k(C) = (-1)^(k-1) 2^(k-3)
  (5k + 4) for k >= 2; hence v_2(c_k(C)) = k - 3 + v_2(5k + 4), and
  since 5k + 4 is odd for odd k the decay slope of C is exactly 1.
  (3) CYLINDER INDICATORS AND THE SLOPE DICTIONARY: for m >= 1 and
  0 <= r < 2^m, f = 1_{r + 2^m Z_2} has integer Mahler coefficients
  with exact rational generating function sum_k c_k(f) T^k =
  T^r (1+T)^(2^m - r - 1) / ((1+T)^(2^m) - T^(2^m)), and the
  valuation lower bound v_2(c_k(f)) >= ceil((k - 2^m + 1)/2^(m-1))
  for all k with c_k != 0: the tail decays 2-adically at slope at
  least 1/2^(m-1). The level of a locally constant function is
  therefore an invariant of the coefficient TAIL; no finite set of
  Mahler coefficients constrains it. (The lower bound is the proved,
  load-bearing content; that the slope is EXACTLY 1/2^(m-1) is
  exact for m = 1 by (1) and machine-attested for m <= 4 -- the
  bound is attained with equality at >= 140 of the first 200
  coefficients of the r = 0 cylinder -- with the general
  Newton-polygon argument sketched in the proof and load-bearing
  nowhere.) (4) THE ONE-STEP COMPOSITION OPERATOR: (Uf)(x) :=
  f(C(x)) acts on Mahler coefficients as the explicit integer
  matrix c_k(Uf) = sum_{m<=3k+1} U_{k,m} c_m(f) with U_{k,m} =
  sum_{j<=k} (-1)^(k-j) binom(k,j) binom(C(j), m), and: (4a) BAND:
  U_{k,m} = 0 for m > 3k + 1, so the first K+1 coefficients of
  f o C depend only on the first 3K+2 coefficients of f; (4b)
  ITERATES: the first K+1 coefficients of f o C^n depend only on
  the first g^n(K)+1 coefficients of f, g(K) = 3K + 1, g^n(K) =
  3^n K + (3^n - 1)/2 -- one C-step triples the coefficient window
  and no finite window is U-stable; (4c) COLUMNS DECAY: for fixed
  m, U_{k,m} -> 0 2-adically as k -> infinity; (4d) TWO-BRANCH
  BOOKKEEPING: f o C = (1 - pi_1)(f o h) + pi_1 (f o g) with
  h(x) = x/2, g(x) = 3x + 1, governed by the exact finite binomial
  transforms binom(2y, m) = sum_{j=ceil(m/2)}^{m} binom(j, m-j)
  2^(2j-m) binom(y, j) and binom(3y+1, m) = sum_j binom(y, j)
  (t_j(m-j) + t_j(m-1-j)) with t_j(n) := [T^n](3 + 3T + T^2)^j
  [map: C on Z_2; the shared tools package fixes the map
  definitions]
status: proved
tier: 0
depends_on: [L30]
created: 2026-07-23T21:30:00Z
updated: 2026-07-23T21:16:52Z
---

# wall/foundations/L289_exact_mahler_data

[[wall/foundations/_index|..]]

[[wall/foundations/L289_exact_mahler_data/_proof|_proof]]: Proof of L289 (exact
Mahler data): (1) via the continuous extension of u^x and u = -1; (2) from (1)
by the multiplication rule for x binom(x,k); (3) by summing the
finite-difference formula into a rational generating function, then strong
induction through Kummer's theorem for the valuation bound; (4) by exchanging
the finite-difference sum with the Mahler series and reading the band off
binom(C(j), m) = 0 for m > C(j).

[[wall/foundations/L289_exact_mahler_data/doors/_index|doors/]]: Doors of L289:
the dormant transfer-operator variant -- the predecessor-sum operator admits the
same exact Mahler treatment via the (4d) transforms, undeveloped for lack of a
consumer. The sharpness of the level-m slope is deliberately not a door: the
proved lower bound is the only load-bearing content.

[[wall/foundations/L289_exact_mahler_data/evidence/_index|evidence/]]: Machine
evidence for L289: the parity and C-step closed forms with exact valuations
against finite differences, the cylinder generating functions with the level-m
valuation bound and exact attainment counts (199/148/145/140 for m = 1..4), the
operator band and composition identity on parity and level-2 data, the
two-branch binomial transforms, and the window-growth formula.

***

**Significance.** The exact-data infrastructure of the Mahler/Fourier
lens on the charter map: what one C-step does to binomial
coefficients, exactly. The three closed forms (1)-(3) and the
operator (4) turn "analyze C through coefficient expansions" from a
hope into bookkeeping -- and the bookkeeping is what
[[wall/foundations/L290_mahler_windows_level_blind/_index|L290]]
consumes to prove that every finite Mahler/Fourier window is level-
and size-blind. Two structural facts carry all the downstream
weight. First, the slope dictionary of (3): residue level m
manifests in Mahler data as tail-decay slope 1/2^(m-1), so the level
of a locally constant observable is pure TAIL data -- any functional
of finitely many coefficients is blind to it. Second, the band of
(4): U is row-finite with window growth K -> 3K + 1 per step (the
coefficient-side shadow of the odd branch's multiplication by 3), so
no finite coefficient window is stable under composition with C --
matching the fact that C is not locally constant at any finite
level.

**Conventions.** C is the charter map on Z_2, C(x) = x/2 on 2Z_2 and
3x + 1 on 1 + 2Z_2; the shared `tools` package fixes the map
definitions (the package's `collatz_c` is the Z+ restriction; the
2-adic extension applies the same residue-branch formula and is
continuous, per
[[wall/foundations/L30_golden_mean_conjugacy/_index|L30]], the one
consumed dependency). Everything on this page is a statement about
functions on Z_2; integers appear only as dense evaluation points
for finite differences. Cited background, not re-derived: Mahler's
theorem (the expansion and the finite-difference coefficient
formula) and Kummer's theorem (v_2(binom(2^m, i)) = m - v_2(i) for
0 < i < 2^m). Everything else stated as proved is proved on
[_proof.md](_proof.md) from those two citations by exact algebra.

**Scope.** The load-bearing content of (3) is the valuation LOWER
bound (level m forces tail slope >= 1/2^(m-1)) together with the
realization that natural level-m observables attain it; downstream
consumers (the level-blindness kill of L290) use only the lower
bound. Sharpness -- that the slope is not better than 1/2^(m-1) --
is exact for m = 1 by (1), machine-attested with exact valuations
for m <= 4 (equality at >= 140 of the first 200 coefficients of the
r = 0 cylinder), and sketched in general on [_proof.md](_proof.md) via
the Newton polygon of the denominator's roots (v_2(zeta - 1) =
1/2^(j-1) for zeta of exact order 2^j); it is load-bearing nowhere
on this page or downstream. This page makes no claim across the
shift/integer wall: no statement here constrains which integers an
orbit visits -- that boundary is the subject of L290.

**Area frame.** [[wall/_index|The wall chapter carries this claim
inside its Mahler-grading wall as the exact-data infrastructure
behind the brick: the slope dictionary and the row-finite band are
what the level-blindness kill consumes, proved bookkeeping rather
than an impossibility of its own]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence
green in quick and full modes -- the closed forms (1)-(2) against
finite differences, the generating function and valuation bound of
(3) for m <= 4 at every residue with the attainment counts, the band
and the composition identity of (4) on parity and level-2 cylinder
data, the two binomial transforms of (4d), and the window-growth
formula of (4b). Recorded at tier 0 by its author. The one door is
the undeveloped transfer-operator variant; the sharpness of (3) is
deliberately not a door -- nothing anywhere needs it.

## Roadmap

- [x] Proved: the closed forms (1)-(3) and the operator (4), by exact
  algebra from the two cited classical inputs (Mahler, Kummer)
  ([_proof.md](_proof.md)).
- [x] Machine evidence green in quick and full modes; slope attainment
  machine-attested for m <= 4 and load-bearing nowhere -- consumers
  use only the valuation lower bound.
- [ ] Independent adversarial verification of the estate (this page together
  with its consumer L290) -- the standing demand recorded on L290's
  [[wall/foundations/L290_mahler_windows_level_blind/doors/estate_verification/_index|estate_verification]]
  door.
- [ ]
  [[wall/foundations/L289_exact_mahler_data/doors/transfer_operator_variant/_index|transfer_operator_variant]]
  (dormant): the predecessor-sum operator's exact Mahler matrix, undeveloped for
  lack of a consumer.

**Next:**

1. Discharge the estate-verification demand: a fresh-context refutation
   pass over this page and L290 together warrants tier 1 for the pair.
2. Open the transfer-operator variant only if a tail-functional
   consumer appears that genuinely needs backward (spectral) data.
