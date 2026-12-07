---
name: theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges
desc: |
  Two effective conditional bridges extending L13584 past L980's
  occupation exponent eta*: (a)-(b) a phase-free two-copy Geom(log_2 3)
  collision excess E_K(U) with exact double-Parseval identity and
  diagonal U (theta/(2 - theta))^K whose exponential decay implies L13584
  condition (L2_(a,beta)) and A(V) <= D_eps V^(1 - (1 + eps) eta*) with
  explicit constants; and (c) an exceptional-set Fourier bridge
  tolerating up to C_E 2^(gamma l) undecayed odd frequencies.
tags: []
sources: []
id: L13585
statement: |
  Retain the shortcut map T and the notation of L980 and L13584:
  alpha = log_2 3, theta = 1/alpha = log_3 2, h = H_2(theta),
  eta* = 1 - h, A(V) = #{t >= 0 : x_t <= V} for a divergent positive
  T-orbit (x_t)_(t>=0), level-l Fourier coefficients m_l(u) of mu_theta,
  i.i.d. Geom(theta) gaps b_1, ..., b_K >= 1 with B_j = b_1 + ... + b_j,
  X_K = sum_(j=1)^K 3^(j-1) 2^(-B_j) (mod 3^K), and L^2-energy
  E_K^(theta)(u). For each integer U >= 1 let
  F_U(xi) = sum_(|u| < U) (1 - |u|/U) e(u xi) be the nonnegative Fejer
  kernel on R/Z. Let (b'_1, ..., b'_K) be an independent copy of
  (b_1, ..., b_K) with (B'_K, X'_K), and define the two-copy
  Geom(log_2 3) collision excess
  E_K(U) = E_theta[1_(B_K = B'_K) F_U((X_K - X'_K) / 3^K)] -
  Pr_theta(B_K = B'_K).
  (a) DOUBLE-PARSEVAL IDENTITY, MONOTONICITY, AND DIAGONAL MASS: for all
  integers K >= 1 and U >= 1,
  E_K(U) = 2 sum_(u=1)^(U-1) (1 - u/U) E_K^(theta)(u) >= 0. In
  particular E_K(U) is nondecreasing in U >= 1 with E_K(1) = 0, and the
  diagonal event {b = b'} contributes exactly U (theta / (2 - theta))^K
  to E_theta[1_(B_K = B'_K) F_U((X_K - X'_K) / 3^K)].
  (b) PHASE-FREE TWO-COPY COLLISION BRIDGE: if reals a' > 0, delta > 0,
  C > 0, and an integer K_* >= 1 satisfy
  E_K(floor(2^(a' K))) <= C 2^(-delta K) for all K >= K_*, then setting
  a = min(1/4, theta a' / 4), beta = min(1/3, delta theta / 4), and
  eps_0 = min(a/(1 - a), beta/(1 - beta)) > 0, condition (L2_(a,beta))
  of L13584 holds for all l >= l_0 = max(ceil(2 K_* / theta),
  ceil(alpha / a)) with an explicit constant C_2 = C_2(delta, C). Hence
  for every eps in (0, eps_0] there is an explicit constant
  D_eps < infinity such that every divergent positive T-orbit satisfies
  A(V) <= D_eps V^(1 - (1 + eps) eta*) for all V >= 1.
  (c) EXCEPTIONAL-SET FOURIER BRIDGE: if reals a, c in (0, 1),
  gamma >= 0, C_0 > 0, C_E >= 0, and an integer l_0 >= 1 satisfy that
  for every integer l >= l_0 there is a subset
  E_l subset {u odd : 0 < u < 2^(a l)} with |E_l| <= C_E 2^(gamma l)
  and |m_l(u)| <= C_0 2^(-c l) for all odd u in (0, 2^(a l)) \ E_l,
  then setting eps_1 = min(a/(1 - a), c, 1/2) > 0, whenever
  gamma < (eps_1 / (1 + eps_1)) eta* = min(a, c/(1 + c), 1/3) eta*,
  put Delta = eps_1 eta* - gamma (1 + eps_1) > 0; for every
  delta' in (0, Delta) there is an explicit constant D_(delta') < infinity
  such that every divergent positive T-orbit satisfies
  A(V) <= D_(delta') V^(1 - (eta* + delta')) for all V >= 1.
  Clauses (b) and (c) use L980 and L13584. Neither conditional input is
  proved here. [map: shortcut T]
status: proved
tier: 0
depends_on: [L980, L13584]
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T09:02:03Z
---

# theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_proof|_proof]]: Proof of L13585: exact double-Parseval identity, monotonicity, and
diagonal mass U (theta/(2 - theta))^K for the two-copy Geom(log_2 3)
collision excess E_K(U); deduction of L13584 condition (L2_(a,beta))
from exponential decay of E_K(floor(2^(a' K))); physical-space top-bit
Parseval remark; and proof of the exceptional-set Fourier bridge
(EX_(a,c,gamma)) via L13584 and L980.

[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence/_index|evidence/]]: 256-bit flint.arb constant enclosures and finite verification checks
for L13585: double-Parseval identity, monotonicity, and diagonal mass
at K = 4 and U in {1, 2, 4, 8}, physical-space top-bit Parseval
identity on Z/2^l Z at l = 8 and l = 10, and threshold/index
inequalities of clauses (b) and (c).

***

**Either phase-free exponential decay of the two-copy `Geom(log_2 3)`
collision excess `E_K(U)` or Fourier decay of `m_l(u)` outside a small
exceptional set of odd frequencies gives an effective divergent
occupation exponent strictly exceeding `L980`'s `eta*`.**

## Statement

Retain the shortcut map `T`, `alpha = log_2 3`, `theta = log_3 2`,
`h = H_2(theta) = 0.9499555...`, `eta* = 1 - h = 0.0500444...`, the
divergent occupation count `A(V)` of `L980`, and the `mu_theta` Fourier
coefficients `m_l(u)` and i.i.d. `Geom(theta)` reversed-Syracuse walk
`(B_K, X_K)` with `L^2`-energy `E_K^(theta)(u)` of `L13584`. For each
integer `U >= 1`, let `F_U(xi) = sum_(|u| < U) (1 - |u|/U) e(u xi)` be
the nonnegative Fejer kernel on `R/Z`, let `(B'_K, X'_K)` be an
independent copy of `(B_K, X_K)`, and define the two-copy collision
excess

    E_K(U) = E_theta[1_(B_K = B'_K) F_U((X_K - X'_K) / 3^K)] - Pr_theta(B_K = B'_K).

- **(a) Double-Parseval identity, monotonicity, and diagonal mass.** For
  all integers `K >= 1` and `U >= 1`,
  `E_K(U) = 2 sum_(u=1)^(U-1) (1 - u/U) E_K^(theta)(u) >= 0`. In
  particular `E_K(U)` is nondecreasing in `U >= 1` with `E_K(1) = 0`,
  and the diagonal event `{b = b'}` contributes exactly
  `U (theta / (2 - theta))^K` to
  `E_theta[1_(B_K = B'_K) F_U((X_K - X'_K) / 3^K)]`, where
  `theta / (2 - theta) = 0.4608454206... = 2^(-1.1176451800...)`.
- **(b) Phase-free two-copy collision bridge.** Suppose reals `a' > 0`,
  `delta > 0`, `C > 0`, and an integer `K_* >= 1` satisfy
  `E_K(floor(2^(a' K))) <= C 2^(-delta K)` for every `K >= K_*`. Put
  `a = min(1/4, theta a' / 4)`, `beta = min(1/3, delta theta / 4)`, and
  `eps_0 = min(a/(1 - a), beta/(1 - beta)) > 0`. Then condition
  `(L2_(a,beta))` of `L13584` holds for all
  `l >= l_0 = max(ceil(2 K_* / theta), ceil(alpha / a))` with an
  explicit constant `C_2 = C_2(delta, C)`. Consequently, for every
  `eps in (0, eps_0]` there is an explicit constant `D_eps < infinity`
  such that every divergent positive `T`-orbit satisfies
  `A(V) <= D_eps V^(1 - (1 + eps) eta*)` for all `V >= 1`.
- **(c) Exceptional-set Fourier bridge (`EX`).** Suppose reals
  `a, c in (0, 1)`, `gamma >= 0`, `C_0 > 0`, `C_E >= 0`, and an integer
  `l_0 >= 1` satisfy that for every `l >= l_0` there is a subset
  `E_l subset {u odd : 0 < u < 2^(a l)}` with `|E_l| <= C_E 2^(gamma l)`
  and `|m_l(u)| <= C_0 2^(-c l)` for all odd `u in (0, 2^(a l)) \ E_l`.
  Put `eps_1 = min(a/(1 - a), c, 1/2) > 0`. If
  `gamma < (eps_1 / (1 + eps_1)) eta* = min(a, c/(1 + c), 1/3) eta*`,
  then with `Delta = eps_1 eta* - gamma (1 + eps_1) > 0`, for every
  `delta' in (0, Delta)` there is an explicit constant
  `D_(delta') < infinity` such that every divergent positive `T`-orbit
  satisfies `A(V) <= D_(delta') V^(1 - (eta* + delta'))` for all
  `V >= 1`.

The complete proof is on [the proof page](_proof.md).

## What it says

[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
breaks `L980`'s exponent `eta*` unconditionally down to `beta = 9273/10000`,
but its constant `C` is non-effective because it consumes `L13533`
clause (c) and the Subspace theorem. Obtaining an **effective** exponent
strictly above `eta*` (with explicit constants valid at every `V >= 1`)
therefore runs through the Fourier and `Geom(log_2 3)` framework of
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]].
This claim removes two structural obstacles from that effective route:

1. **No phases, no `3 not dividing u`, no pointwise-in-`u` bound.**
   Unfolding `L13584` via double Parseval turns `(L2_(a,beta))` into
   purely real, nonnegative two-copy collision statistics `E_K(U)` of
   two independent `Geom(log_2 3)` walks landing at the same total
   height `B_K = B'_K` and within `~ 3^K / U` of each other modulo
   `3^K`, with an exponentially negligible diagonal
   `U * 2^(-1.117645... K)`.
2. **Tolerance for undecayed exceptional frequencies.** Clause (c)
   shows that even without `L^2` control, up to `C_E 2^(gamma l)`
   completely undecayed odd frequencies (`|m_l(u)| = 1`, not even
   requiring `|m_l(1)| -> 0`) can be left unestimated whenever
   `gamma < min(a, c/(1 + c), 1/3) eta*`.

## What it does not give

- **No unconditional effective exponent past `eta*`.** Neither
  `E_K(floor(2^(a' K))) <= C 2^(-delta K)` nor `(EX_(a,c,gamma))` is
  proved here.
- **No non-effective strengthening of `L13583`.** The purpose of this
  claim is an effective route with explicit constants; for the best
  unconditional (non-effective) exponent, see `L13583`.

## What was on file and what is new

`L13584` established the self-contained Fejer majorant, the
small-frequency `L^2`-energy bridge `(L2_(a,beta))`, and the pointwise
tilt-free `Geom(log_2 3)` bridge `(E_theta(nu, delta))` requiring a
bound for every odd `u` prime to `3`. This claim removes the pointwise
frequency and coprimality requirements by passing to the phase-free
two-copy collision excess `E_K(U)` (clauses (a)-(b)), and adds the
exceptional-set bridge `(EX_(a,c,gamma))` tolerating exponentially many
undecayed odd frequencies (clause (c)).

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames effective and non-effective occupation exponents past L980]].

**Dependency roles.**

- [[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584 (tier 0) supplies the exact Fejer majorant (clause (a1)), the small-frequency `L^2`-energy bridge (clause (a2)), the affine and Chernoff steps and `V/3` charging (Steps A-C of clause (a2)), and the tilt-free duality and remainder bounds (Steps 1-2 of clause (b))]],
  consumed in clauses (b) and (c).
- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0) supplies the divergent occupation framework `A(V)`, the `V < 3` vanishing on divergent orbits, and the affine cap and one-step charging recursion]],
  consumed in clauses (b) and (c) alongside `L13584`.

**Comparison-only references.** `L13583` and `L13533` are cited for
context on the non-effective unconditional benchmark; no proof step
consumes them.

## How to verify

Read [the proof page](_proof.md), then run the finite check suite from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/evidence/main.py
```

The default run takes a few seconds (`--quick` takes under one second)
and checks 256-bit `flint.arb` constant enclosures, the double-Parseval
identity, monotonicity, and diagonal mass at `K = 4, U in {1, 2, 4, 8}`,
the physical-space top-bit Parseval identity on `Z/2^l Z` at `l = 8, 10`,
and the threshold inequalities of clauses (b) and (c).

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Prove exponential decay of the two-copy collision excess
      `E_K(floor(2^(a' K))) <= C 2^(-delta K)` or the exceptional-set
      Fourier bound `(EX_(a,c,gamma))` to establish the first effective
      occupation exponent strictly above `eta*` (see
      [[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]])
