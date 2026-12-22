---
name: theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling
desc: |
  Uniform covering c > 0.04824224714425 and its fixed-start transfer,
  L13506 game bound A < 3.155816165081, cubic-log transform decay B >
  0.004179872198 and pinned B_pin > 0.005573162931 (A^2 B_pin <= (ln 2)^3/3),
  finite-k coupling -ln phi(M_k) <= (1/2) sum ln ln M_i - (1/4) k ln k + O(k),
  exact b = 1/2 endpoint renewal, quadratic bands with triangular cost c < 4933/100000,
  sigma_*(phi) in (281723/62212, 225/49] (width < 0.064), and exact M_11 =
  3,118,956,667,413,107,126,283.
tags: []
sources: []
id: L13719
statement: |
  For the paid-move game of L13506 (maxima M_k, A = limsup_k (ln ln M_k)/sqrt(k))
  and random transform phi(xi) = E prod_(i >= 0) g(z_i) (g(z) = (3 + cos(2 pi z))/4,
  z_0 = xi, z_(i+1) = 8 z_i / 3^(b_(i+1)), i.i.d. b_i in {2, 3, 4} with weights
  1/4, 1/2, 1/4, B = liminf_(|xi| -> infinity) (-ln phi(xi))/(log_2 ln |xi|)^3):
  (a) UNIFORM COVERING RECORD, L13506 BOUND, AND QUADRATIC-BAND WALL:
  wholly zero-import, for v >= 2 let K = floor(log_(3/2) v),
  a_j = round(v (2/3)^(K - j)), A(v) = {0 <= j < K : 2 a_(j+1) != 3 a_j},
  and let C_Delta(A(v)) be the minimum number of intervals of diameter Delta
  covering A(v). As K / (1 + Delta) -> infinity, uniformly over v >= 2 and Delta >= 0,
    C_Delta(A(v)) >= (c - o(1)) (log_2(K / (1 + Delta)))^2,
    c > 4824224714425 / 10^14 = 0.04824224714425.
  For each fixed positive rational start with odd denominator, the same
  bound with N in place of K holds for the even shortcut input dates
  before N, uniformly as N / (1 + Delta) -> infinity. Parity is that
  of the numerator over the fixed odd denominator.
  The rounded bound gives A <= (ln 2)/sqrt(c) < 3155816165081 / 10^12 = 3.155816165081 and
  B >= c ln 2 / 8 > 4179872198 / 10^12 = 0.004179872198. Conversely, in the
  continuum termwise budget model with triangular cost ln(2 alpha/b(y)),
  every admissible shifted or shortened quadratic band obeys
  c < 4933/100000 < 1/20, and positive-definite box
  capacities T(E) = sup { int f / f(0) : f >= 0 pos. def., supp f subset E }
  factor as T(E x D) = T(E) T(D).
  (b) EXACT ENDPOINT LOCAL RENEWAL (b = 1/2, LINEAR HORIZON) AND
  GAME-TRANSFORM COUPLING: wholly zero-import,
  (i) for Phi_n(x) = E prod_(j=0)^(n-1) g(z_j), uniformly over 3 nmid a,
  1 <= d <= 4, n >= 1, and intervals I subset Z_(>= 0),
    sum_(j in I) Phi_n(8^j a / 3^d) << 1 + |I| / n
  with an absolute implied constant (giving crossing cost O((1 + s)^(-1/2))
  on linear horizon ceil(sqrt(1 + s)));
  (ii) for all k >= 1, -ln phi(M_k) <= (1/2) sum_(i=1)^k ln ln M_i -
  (1/4) k ln k + O(k), recovering A^2 B <= (ln 2)^3 / 3;
  (iii) setting H_1 = ceil(1 + ln |xi| / ln(9/8)), L = log_2 H_1, and
  phi_pin(xi) = E[1_P prod_(i >= 0) g(z_i)] where P requires |S_l - 3 l| <= L^3
  on every completed free run l = J - 1 prior to the first crossing below phase 16,
  B_pin := liminf_(|xi| -> infinity) (-ln phi_pin(xi)) / L^3 satisfies
  B_pin >= c ln 2 / 6 > 0.005573162931 (with c from (a)) while retaining
  A^2 B_pin <= (ln 2)^3 / 3 (so B_pin > (ln 2)^3 / 27 = 0.012334246369...
  suffices for A < 3), and the sharp gap-log infimum over (c - o(1))-covered
  sets in [0, H] (0 < c < (ln 2)^2 / 2) is (c ln 2 / 3) (log_2 H)^3 +
  o((log_2 H)^3) (sharpening to - O_c((log H)^2 log log H) when the covering
  lower bound holds with exact constant c without - o(1)).
  (c) EXCEPTIONAL-MOMENT BRACKET WIDTH < 0.064: let sigma_*(phi) =
  inf { sigma > 0 : sup_(b in Z) sum_(|m - b| <= X) phi(m)^sigma <<_eps X^eps }.
  Then
    281723 / 62212 = 4.528435028611... < sigma_*(phi) <= 225 / 49 = 4.591836734693...,
  of exact width 193273 / 3048388 = 0.063401706082... < 0.064. (The
  lower floor is wholly zero-import; the upper bound invokes published
  Shmerkin (2019, Ann. Math. 189, Prop. 6.8, pp. 372-374), journal-only
  and unextracted in the local Shmerkin library card.)
  (d) EXACT 22-DIGIT ELEVEN-MOVE MAXIMUM M_11: wholly zero-import, the
  exact 11-move maximum of the L13506 paid-move game starting from 1 is
    M_11 = 3,118,956,667,413,107,126,283,
  attained by b = 4 and the 11-move sequence (-25, 0), (41, 0), (-12, 2),
  (20, 3), (41, 1), (3, 3), (30, 1), (-13, 4), (15, 1), (-23, 1), (-24, 4).
  The target A < 3 and super-cubic decay of -ln phi(xi) remain open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13506]
created: 2026-12-08T15:10:00Z
updated: 2026-12-17T07:51:18Z
---

# theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_proof|_proof]]: Proof of L13719 using a Padé profile and grid kernels constructed from
polynomials of degree at most 79 for c > 0.04824224714425, the
quadratic-band dual wall for triangular cost c < 4933/100000, exact b = 1/2 endpoint local
renewal with linear horizon, finite-k coupling (-1/4 k ln k) and
pinned-bridge B_pin, exceptional-moment bracket (281723/62212, 225/49]
of width < 0.064, and exhaustive exact M_11 = 3,118,956,667,413,107,126,283.

[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/_index|evidence/]]: L13719 checks with exact rationals, flint.arb, mpmath.iv and integer C.
Covering with 33,405 grid kernels from polynomials of degree at most 79
(c > 0.04824224714425, A < 3.155816165081, B > 0.004179872198,
B_pin > 0.005573162931), triangular cost c < 4933/100000, b = 1/2
renewal and CRT checks, Perron, Frostman and ternary decoder
certificates for (281723/62212, 225/49], and the 438,710,165-node
M_11 search.

***

**Delivers the zero-import uniform covering record `c > 0.04824224714425`
(`19.297x` the `L13534` count coefficient), giving `L13506` the bound `A < 3.155816165081` and lifting
transform decay to `B > 0.004179872198` and pinned-bridge decay to
`B_pin > 0.005573162931`, proves exact `b = 1/2` endpoint local renewal
with linear horizon and the finite-`k` coupling
`-ln phi(M_k) <= (1/2) sum ln ln M_i - (1/4) k ln k + O(k)`, collapses the
exceptional-moment bracket `sigma_*(phi)` below width `0.064` to
`(281723/62212, 225/49]`, and certifies the exact 22-digit 11-move maximum
`M_11 = 3,118,956,667,413,107,126,283`.**

## Statement

- **(a) Uniform covering record, `L13506` bound, and quadratic-band
  wall.** Wholly zero-import, uniformly over `v >= 2` and `Delta >= 0` as
  `K / (1 + Delta) -> infinity`, the bound
  `C_Delta(A(v)) >= (c - o(1)) (log_2(K / (1 + Delta)))^2`
  holds with `c > 0.04824224714425`, giving `L13506` bound
  `A < 3.155816165081` and cubic-log transform decay `B > 0.004179872198`.
  For each fixed positive rational start with odd denominator, the same
  covering bound holds for even shortcut input dates before `N` with
  `N` in place of `K`. This includes each positive integer start.
  Conversely, every admissible shifted or shortened quadratic band in the
  continuum termwise budget model with triangular cost
  $\ln(2\alpha/b(y))$ obeys `c < 4933/100000 < 1/20`, and
  positive-definite box capacities factor as `T(E x D) = T(E) T(D)`.
- **(b) Exact endpoint local renewal (`b = 1/2`, linear horizon) and
  game–transform coupling.** Wholly zero-import:
  `sum_(j in I) Phi_n(8^j a / 3^d) << 1 + |I| / n` with an absolute
  implied constant (linear horizon `ceil(sqrt(1 + s))`);
  `-ln phi(M_k) <= (1/2) sum_(i=1)^k ln ln M_i - (1/4) k ln k + O(k)`
  for all `k >= 1`; on pinned central bridges `P` (`|S_l - 3 l| <= L^3`
  on completed free runs), `B_pin >= c ln 2 / 6 > 0.005573162931` while
  preserving `A^2 B_pin <= (ln 2)^3 / 3`; and the sharp gap-log infimum
  over `(c - o(1))`-covered sets is `(c ln 2 / 3) (log_2 H)^3 + o((log_2 H)^3)`
  (or `- O_c((log H)^2 log log H)` under an exact `c` covering floor).
- **(c) Exceptional-moment bracket `(281723/62212, 225/49]` (width
  `< 0.064`).** `281723/62212 = 4.528435028611... < sigma_*(phi) <= 225/49 = 4.591836734693...`,
  width `193273/3048388 = 0.063401706082... < 0.064`.
- **(d) Exact 22-digit `M_11`.** Wholly zero-import, the exact 11-move
  maximum of the `L13506` paid-move game starting from `1` is
  `M_11 = 3,118,956,667,413,107,126,283`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) jointly retunes the column-shortened derivative-contact
quadratic Padé profile with positive-Fourier grid kernels constructed
from polynomials of degree at most 79 to reach `c > 0.04824224714425` (`19.297x` `L13534`'s `1/400`), while
proving via Jensen variational duality that the shifted/shortened
quadratic-band model with triangular cost has coefficient below
`4933/100000`. That ceiling concerns the triangular cost alone.

Clause (b) upgrades local renewal to the exact sharp endpoint `b = 1/2`
with linear horizon and zero `M^eps` loss, sharpens the
finite-`k` game–transform coupling by `-(1/4) k ln k`, and introduces pinned
central bridges `P` that eliminate drift blur (`1/8 -> 1/6`, giving
`B_pin > 0.005573162931`) while keeping `A^2 B_pin <= (ln 2)^3 / 3`.

Clause (c) collapses the exceptional-moment bracket for `phi` to width
`< 0.064` by combining a zero-import 284,842-state nonzero-carry Perron
lower bound and Frostman first-moment bound (`beta = 28/125`) with a
4-place ternary backward decoder (strict contraction factors `r_4, r_5`
over `s >= 2 n` places) and period-49 mixing (`225/49`).

Clause (d) certifies the exact 22-digit 11-move `L13506` maximum `M_11`
via exact two-move backward pruning (`326,629,611,646`) and an
exhaustive `438,710,165`-node zero-float branch-and-bound search.

## What it does not give

- **`L13506` `A < 3` or `c > 1/20`.** Pushing
  `B_pin > (ln 2)^3 / 27 = 0.012334246369...` suffices to prove `A < 3`
  via `A^2 B_pin <= (ln 2)^3 / 3` (though breaking the leading coupling
  constant `(ln 2)^3 / 3` itself could also reach `A < 3` at smaller
  `B_pin`). The shifted or shortened quadratic bands with triangular
  cost cannot give `c > 1/20`.

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
give squared-log counts of even dates with coefficient `1/400 = 0.0025`.

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]]
formulated the paid-move game. This card gives a uniform interval
covering bound with `c > 0.04824224714425`, proves `A < 3.155816165081`,
establishes exact `b = 1/2` renewal and `B_pin > 0.005573162931`,
collapses `sigma_*(phi)` to `(281723/62212, 225/49]`, and certifies
exact `M_11`.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames uniform covering, paid-move game bounds, and random-transform decay]].

**Dependency roles.**

- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]]
  supplies the paid-move game. The earlier bounds in
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]],
  and
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
  provide comparisons for counts of even dates. The covering proof
  derives its transfer to fixed rational starts directly.
- **Explicit journal-only disclosure (Clause (c) upper endpoint):**
  The upper exceptional-moment bound `sigma_*(phi) <= 225/49` invokes
  published **Shmerkin (2019, *Ann. of Math.* 189, Proposition 6.8,
  pp. 372–374)**; while
  [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|the local Shmerkin (2019) library card]]
  covers Theorems 1.2, 1.11, 2.1, 5.1, and 7.2, Section 6 (Proposition
  6.8) is unread and unextracted in that card and is cited directly
  from the peer-reviewed journal publication.
- Clauses (a), (b), (c) lower endpoint, and (d) are wholly zero-import
  elementary.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/evidence/main.py
```

The default run compiles and replays every finite certificate live
(including 33,405 grid kernels constructed from polynomials of degree
at most 79, 192-bit `flint.arb` quadrature with 65,536 cells per varying
piece, the exact-integer `c < 4933/100000` box search for triangular cost, 284,842-state Perron expansion, 10,240-cell Frostman contraction,
4-place ternary C decoder, and 438,710,165-node `M_11` exhaustion).
Allow roughly half a minute for the full run and a few seconds for
`--quick`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extract Section 6 (Proposition 6.8) into the local Shmerkin
      (2019) library card
- [ ] Break `A < 3` by coupling terminal cofactors along the same
      itinerary
