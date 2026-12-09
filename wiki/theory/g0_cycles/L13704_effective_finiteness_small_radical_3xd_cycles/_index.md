---
name: theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles
desc: |
  Effective finiteness of primitive m-circuit 3x + d cycles across all odd
  shifts d with rad(d) <= d^theta (theta in [0, 1), unbounded primes, covering
  all prime powers p^e with e >= 2 and all powerful shifts), with an
  L13637+L328-only m = 1 theorem and exact sharpness at theta = 1 via d = 2^n - 3.
tags: []
sources: []
id: L13704
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13637, L13653).
  For odd d >= 1, put T_d(y) = y/2 (y even) and (3*y + d)/2 (y odd). A positive
  T_d-cycle C is primitive if gcd(y, d) = 1 for some (equivalently every)
  y in C. Fix any real theta in [0, 1), and put K_abc(n_abc) :=
  tower(3, 12*n_abc + 90). Every primitive positive m-circuit T_d-cycle with K
  odd elements and period n satisfies gcd(d, 6) = 1 and d | (2^n - 3^K).
  (a) PRIMITIVE 1-CIRCUIT CYCLES (FROM L13637 + L328 ALONE, ZERO L13653):
  Put n_1(theta) := ceil(7/(1 - theta)) (at theta = 1/2, covering all prime
  powers d = p^e with e >= 2 and all powerful odd shifts, n_1(1/2) = 14 and
  K_abc(14) = tower(3, 258)). Every primitive positive 1-circuit T_d-cycle with
  odd d >= 1 and rad(d) <= d^theta satisfies
  log_2 d < (2/(1 - theta)) * (269 + log_2(6*K_abc(n_1(theta)))),
  n < 3.45*log_2 d + 269, and K < (4/3)*log_2 d + 104.
  (b) GENERAL FIXED-m PRIMITIVE CYCLES (FROM L13693 + L13637 + L328):
  Set b := log_2(3/2), Q := 1 + 2*b = 2*log_2 3 - 1, A_0 := 143*Q/(10*b*ln 2),
  Gamma_m := ((2*m + 2*(1 + (2*m + 1)*b))/(2*m + 1 + (2*m + 1)*b)) * (2/ln 2) *
  singleBound(2*m, 2*m + 1, 1, ceil(2*m + 2 + 2*(2*m + 1)*b)),
  alpha_m := (1 + 15*m)*(2*Q^(3/2)/b) + m,
  beta_m := (1 + 15*m)*(Q^(3/2)*ln 2/b)*Gamma_m,
  gamma_m := (1 + 15*m)*(8*A_0^2*Q + (2*Q^(3/2)/b)*(7.45 + ((1 + ln 6)/2)*Gamma_m)) +
  7.45*m, and n_m(theta) := ceil(2*(alpha_m + theta*beta_m)/(1 - theta)).
  Across all odd shifts d >= 1 obeying rad(d) <= d^theta simultaneously
  (arbitrary unbounded primes), every primitive positive m-circuit T_d-cycle
  satisfies
  log_2 d < (2/(1 - theta)) * (gamma_m + log_2(6*K_abc(n_m(theta)))) and
  n < (alpha_m + theta*beta_m)*log_2 d + gamma_m,
  yielding effective finiteness of all primitive m-circuit pairs (d, C) with
  rad(d) <= d^theta (including all prime powers d = p^e with e >= 2, all
  powerful shifts at theta = 1/2, and all S-smooth shifts with rad(d) <= R_0).
  (c) EXACT SHARPNESS AT theta = 1 (CONSTRUCTION UNCONDITIONAL; RADICAL
  FINITENESS CONDITIONAL ON L13637): For every integer n >= 3, d = 2^n - 3 is
  odd, coprime to 6, and unconditionally admits the primitive 1-circuit
  T_d-cycle 1 -> 2^(n - 1) -> 2^(n - 2) -> ... -> 1 (K = 1, period n,
  gcd(1, d) = 1). Assuming L13637 (via Clause (a)), for every theta in [0, 1),
  rad(2^n - 3) <= (2^n - 3)^theta holds for only finitely many n. [map: shortcut T_d]
status: proved
tier: 0
depends_on: [L13637, L13653, L13693, L328]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_proof|_proof]]: Complete proof of L13704: primitivity divisibility d | (2^n - 3^K), L13637
lower bound on n from rad(d) <= d^theta, L328-only m = 1 upper bound,
general fixed-m finiteness via L13693, and exact sharpness at theta = 1.

[[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence/_index|evidence/]]: Verification suite for L13704 checking primitivity divisibility d | (2^n - 3^K)
on infinite families (d = 2^n - 3, d = 2^(2K) - 3^K, and T_5 cycles), the
m = 1 L328-only slope 3.45 and constant 269, n_1(theta) clearance, and general
fixed-m slope and epsilon_{2m, 2} identities.

***

## Significance and scope

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|L13693]] proved effective $m$-circuit $T_d$-cycle ceilings for a *fixed* odd shift $d$ (or bounded $d \le Q_{\mathrm{den}}$) with $K = O_{m, \operatorname{rad}(d)}(\log_2 d)$, leaving prime-power shifts $d = p^e$ ($e \to \infty$) and unbounded-prime powerful shifts open. `L13704` pairs `L13693`'s linear-in-$(\log_2 d, \log_2 \operatorname{rad}(d))$ ceiling with `L13637` on the cycle divisibility $d \mid (2^n - 3^K)$ to close the entire sub-unit radical regime $\operatorname{rad}(d) \le d^\theta$ ($\theta < 1$) across arbitrary unbounded primes:

- **$m = 1$ without `L13653` (Clause (a)):** For $1$-circuit primitive cycles, `L328` alone gives $n < 3.45 \log_2 d + 269$, so `L13637` at $n_1(\theta) = \lceil 7/(1 - \theta) \rceil$ ($n_1(1/2) = 14$, $K_{\mathrm{abc}}(14) = \operatorname{tower}(3, 258)$) immediately proves effective finiteness over all prime powers $p^e$ ($e \ge 2$) and all powerful odd shifts.
- **Arbitrary fixed $m \ge 1$ (Clause (b)):** Combining `L13693` at $r = 2 m$ with `L13637` at $n_m(\theta)$ gives effective finiteness of all primitive $m$-circuit pairs $(d, C)$ with $\operatorname{rad}(d) \le d^\theta$, covering all prime powers $p^e$ ($e \ge 2$), all powerful shifts, and all $S$-smooth shifts $\operatorname{rad}(d) \le R_0$.
- **Exact sharpness at $\theta = 1$ (Clause (c)):** The infinite primitive $1$-circuit family $d = 2^n - 3$ ($n \ge 3$, $y_0 = 1$) shows that $\theta < 1$ cannot be relaxed to $\theta = 1$, illustrating the squarefree-shift boundary toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] are the provisional statements-only imports (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased); Clause (a) uses `L13637` alone, while Clause (b) also consumes `L13653` through [[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_index|L13693]].
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies the unconditional effective irrationality measure $(143/10, 360, 1)$ bounding $y_{\min} < (120/\ln 2) d K^{143/10}$ for all $K \ge 1$.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem** (Clause (c)'s sharpness construction $d = 2^n - 3$ is unconditional). Clauses (a)–(b) depend on the unreleased statements-only imports `L13637` and `L13653` (`https://alpo.ge/statements_only.tar.gz`, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs unreleased), treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13637` and `L13653` are released and independently verified.
