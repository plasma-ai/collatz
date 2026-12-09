---
name: theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples
desc: |
  Conditional on provisional Alpoge statements L13673, L13672, L13649,
  L13648, L13661, L13665, L13646, and L13656, proves word-length- and
  shift-independent uniform Mordell point counts on smooth genus-5 4-square
  Collatz curves (with exact plateau-parity word-sum), genus-2 5-square-product
  curves, and superelliptic (r, s)-power Collatz transitions alongside
  linear-in-n effective height bounds, and proves simultaneous N-independent
  exponent-and-height ceilings on 2-step Syracuse N-th power triples for all
  N >= 7, N != 8 (including exact degree-D number-field scaling and
  ramification exclusions).
tags: []
sources: []
id: L13699
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13673, L13672, L13649,
  L13648, L13661, L13665, L13646, L13656).
  Let F be any number field of degree D = [F : Q], d in F^x any nonzero
  shift, and w in {0, 1}^n any Collatz parity word of arbitrary length
  n >= 1 with odd-step prefix counts o_t and affine iterates
  L_t(x) = (3^(o_t) / 2^t) x + d * rho_t(w) / 2^t.
  (a) 4-SQUARE (GENUS 5) AND 5-SQUARE-PRODUCT (GENUS 2) COLLATZ CURVES
  (from L13673, L13649, L13648, L13661, L13665, L13646):
  (a1) For any 0 <= t_0 < t_1 < t_2 < t_3 <= n with
  o_(t_0) < o_(t_1) < o_(t_2) < o_(t_3), the 4-square locus
  C_(w; t) : Y_i^2 - lambda_i Y_0^2 - mu_i Z^2 = 0 (i = 1, 2, 3) in P^4_F
  is a smooth, proper, geometrically integral complete intersection of
  degree 8 and exact genus g = 5. By L13673.Count,
  16 |S_4^(!=0)(w; t; F)| + 8 |S_4(w; t; F) cap {r_(t_i)}| <= |C_(w; t)(F)|
  <= ack(11, D + 10) (giving |S_4^(!=0)(w; t; Q)| <= floor(ack(11, 11)/16)
  independently of n, w, t, and d). Summing over all odd-count plateaus
  P_j = {t : o_t = j} (0 <= j <= K, m_j = |P_j|) and their min(2, m_j)
  square-parity classes over Q yields at most
  (sum_(0 <= j_0 < j_1 < j_2 < j_3 <= K) prod_(r=0)^3 min(2, m_(j_r))) *
  floor(ack(11, 11) / 16) <= min(binom(n + 1, 4), 16 binom(K + 1, 4)) *
  floor(ack(11, 11) / 16) <= binom(K + 1, 4) * ack(11, 11) rational seeds
  hitting 4 odd-step-separated nonzero squares along w. Over Q (for d in Q^x),
  an explicit Qbar-irreducible degree-8 plane model G_tilde(y_0, u) in Z[y_0, u]
  with L^1 norm <= 9921 (e^(h(d)) 3^(t_3 - t_0))^4 yields via L13649 + L13648
  the linear-in-(n + h(d)) bound
  h(y_0) <= 8^(2^420) (log 9921 + 4 h(d) + 4 (t_3 - t_0) log 3 + fieldTerm(F)).
  (a2) For any 0 <= t_0 < ... < t_4 <= n with o_(t_0) < ... < o_(t_4), the
  genus-2 hyperelliptic curve H_(w; t) : s^2 = prod_(i=0)^4 L_(t_i)(x) has
  at most floor(ack(11, D + 7) / 2) seeds x in F with nonzero square product,
  and by L13649.Special.Superelliptic every seed with square product obeys
  h(x) <= (90 D)^(2 * 10^8 D) (1 + h_U(f) + log |discr(F)|) +
  (90 D)^(4 * 10^15 D).
  (b) SUPERELLIPTIC (r, s)-POWER COLLATZ TRANSITIONS AND CURVE HIERARCHY
  (from L13673, L13672, L13649, L13648, L13661, L13665, L13646):
  For every (r, s) in Z_(>=2)^2 outside {(2,2), (2,3), (3,2), (2,4), (4,2),
  (3,3)}, g(r, s) := ((r - 1)(s - 1) - (gcd(r, s) - 1)) / 2 >= 2, and every
  word w of length n with o_n >= 1, the normalization C_tilde_(r, s; w) of
  2^n v^s - 3^(o_n) u^r = d * rho(w) is geometrically integral of genus
  g(r, s) >= 2 with at most ack(11, g(r, s) + D + 5) F-rational seeds
  x = u^r (independent of n, w, d), linear-in-(n + h(d)) heights via
  L13649 (where L13649.Special strictly beats L13648.Plane and L13661 on the
  SmoothPlane r = s >= 4 and SuperellipticCondition subfamilies, while on
  non-Special pairs such as (3, 7), (4, 6), (5, 7) L13649.AllDegrees.Mordell
  beats L13648.Plane/L13661 asymptotically as D -> infinity whereas
  L13648.Plane/L13661 are sharper at fixed small D), (1 + 1/(s_0 + 1))-conductor
  discriminant heights via L13665, and Jacobian/Abel-Jacobi height bounds via
  L13646 (operating on Jacobian heights rather than affine coordinate heights
  h(u), h(v) directly, so not ranked against L13649 without a chart-to-affine
  height comparison); L13673 strictly dominates L13672.
  (c) SIMULTANEOUS EXPONENT-AND-HEIGHT CEILING ON 2-STEP SYRACUSE N-TH
  POWER TRIPLES (from L13656, complementing L13695):
  For arbitrary integers a, b >= 1 and ALL N >= 7, N != 8 simultaneously,
  every rational triple x_j = u_j^N (u_j in Q^x) satisfying
  2^a x_1 = 3 x_0 + 1 and 2^b x_2 = 3 x_1 + 1 obeys an N-independent bound:
  for a = 1 (purely {2, 3}-smooth relation -9 u_0^N + 3 u_1^N + 2^b u_2^N -
  4 = 0), max_j h(x_j) <= M_1(b) := max(log 18, b log 2 + log 3) +
  ack(13, 28) log 6 + ack(13, 30), and apart from (-1, -1, -1) at (1, 1),
  N <= M_1(b) / log 2; for a >= 2 (-3 u_0^N + (2^a - 3) u_1^N + 2^b u_2^N -
  2 = 0), max_j h(x_j) <= M_2(a, b) := (a + b) log 2 + log 3 +
  ack(13, 28)(log 6 + log rad(2^a - 3)) + ack(13, 30), and apart from
  (1, 1, 1) at (2, 2), N <= M_2(a, b) / log 2. Over any degree-D number
  field F avoiding the rational pair-cancellation lines (guaranteed whenever
  N does not divide e(p | 2), e(p | 3), or 2 e(p | 2)), logHeight_F(c^-1)
  scales by D and count_F(c) scales by at most D (with equality when
  unramified), yielding the absolute-height bound
  max_j h_abs(x_j) <= logHeight_Q(c^-1) + ack(13, 28) count_Q(c) +
  (ack(13, D + 29) / D)(1 + log |discr(F)|).
status: proved
tier: 0
depends_on: [L13646, L13648, L13649, L13656, L13661, L13665, L13672, L13673, L13695]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_proof|_proof]]: Proof of L13699: affine root separation, genus-5 4-square complete
intersection and degree-8 plane model, plateau-parity word-sum, genus-2
5-square-product curves, superelliptic (r, s)-power classification, and
L13656 simultaneous exponent-and-height ceiling on 2-step Syracuse triples.

[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence/_index|evidence/]]: Exact integer and Fraction verification suite (10 checks) for L13699:
carry ceiling 3^m - 2^m and affine root separation, 4-square genus-5
Jacobian smoothness and 3-way genus agreement, degree-8 plane model
G_tilde with L^1 norm <= 9921 M_0^4 on x = 1 and nontrivial hit
x = 4489 = 67^2, K = 3 plateau-parity sum and x = 2 odd-offset witness,
superelliptic genus g(r, s) >= 2 classification, and L13656 Syracuse
OffLines kills, exact heights, height-0 controls, and degree-D scaling
with Q(3^(1/7)) ramification witness.

***

**Conditional on provisional Alpöge statements `L13673`, `L13672`, `L13649`, `L13648`, `L13661`, `L13665`, `L13646`, and `L13656`, this card proves word-length- and shift-independent uniform Mordell point counts on genus-$5$ 4-square, genus-$2$ 5-square-product, and superelliptic $(r, s)$-power Collatz curves alongside linear-in-$n$ effective heights, and proves a simultaneous $N$-independent exponent-and-height ceiling on 2-step Syracuse $N$-th power triples for all $N \ge 7, N \neq 8$.**

## Significance and scope

Fixed-word effective height bounds inevitably grow with word length $n$ and
shift height $h(d)$. By contrast, `L13673` (`UniformMordellCountSharp`)
supplies bounds that are **100% independent of word length $n$, parity word
$w$, and nonzero shift $d$** whenever a Collatz trajectory pattern cuts out
a smooth projective curve of fixed genus $g \ge 2$. Clauses (a) and (b)
construct three canonical families of such curves — the smooth genus-$5$
complete intersection $C_{w; \mathbf{t}} \subset \mathbb{P}^4$ of 4
odd-step-separated squares (verified on the nontrivial positive integer hit
$x = 4489 = 67^2$ and the $K = 3$ odd-offset plateau witness $x = 2$), the
genus-$2$ 5-square-product curve $H_{w; \mathbf{t}}$, and the full
superelliptic $(r, s)$-power transition family $\widetilde{C}_{r, s; w}$ —
pairing uniform `L13673` counts with elementary linear-in-$(n + h(d))$
effective heights from `L13649`.

Clause (c) complements `L13695` by applying `L13656` (`FourTermEquation`) to
2-step Syracuse $N$-th power triples $2^a x_1 = 3 x_0 + 1$,
$2^b x_2 = 3 x_1 + 1$: all six `OffLines` pair cancellations are killed
unconditionally by $2$- and $3$-adic valuations, bounding **both** height
and exponent $N \ge 7, N \neq 8$ simultaneously (with exact degree-$D$
number-field scaling and ramification exclusions verified on
$\mathbb{Q}(\sqrt{5})$, $\mathbb{Q}(\sqrt{73})$, and the ramified collision
witness $\mathbb{Q}(3^{1/7})$).

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/_index|L13673]]
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/_index|L13672]]:
  supply word-length- and shift-independent uniform point counts in Clauses (a)–(b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/_index|L13648]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/_index|L13661]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/_index|L13665]],
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/_index|L13646]]:
  supply linear-in-$n$ effective heights, conductor discriminant heights,
  and Jacobian bounds in Clauses (a)–(b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|L13656]]
  and [[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_index|L13695]]:
  supply the 4-term $N$-th power engine and single-step perfect-power
  classification extended to 2-step Syracuse triples in Clause (c).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/evidence/main.py
```

Both the default run and `--quick` execute all 10 checks in under one second.

## Current standing

Proved conditionally, tier 0. This card carries **provisional conditional
standing** on the statements-only imports `L13673`, `L13672`, `L13649`,
`L13648`, `L13661`, `L13665`, `L13646`, and `L13656`, while all smoothness,
genus, plane-model irreducibility, `OffLines` valuation kills, and height-$0$
classifications hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for the provisional
      imports are publicly released and audited.
- [ ] Combine Clause (c) with the general-type surfaces of `L13700` to cover
      the small exponents $N \in \{5, 6, 8\}$ excluded by `L13656`.
