---
name: theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz
desc: |
  Conditional on provisional Alpoge statements L13651, L13650, L13658,
  L13657, L13641-L13643, L13652, L13664, L13640, and L13662 (compared
  against L13653, L13637, L13649, L13656, and L13669), proves effective
  L4770/L4771 via quadratic L13650 and prime-degree-p L13651 (yielding
  log_2 log_2 N_Roth(7) = 74.000..., the sharpest conditional constant in
  the archive on |2^n - 3^K|), proves shift-uniform odd-power uniqueness
  via L13658/L13657 across all d in Q, constructs general-type Collatz
  surfaces S_(a, b; N) filling N in {5, 6, 8} via L13641-L13643, and
  establishes Shafarevich/BMY moduli bounds (with exact 4 r^(2|S|) even-r
  Kummer cosets) and L13662 zero-density slices.
tags: []
sources: []
id: L13700
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13651, L13650, L13658,
  L13657, L13641, L13642, L13643, L13652, L13664, L13640, L13662, L13653,
  L13637, L13649, L13656, L13669).
  (a) PRIME-DEGREE L13651 AND QUADRATIC L13650 PROOFS OF EFFECTIVE
  L4770/L4771 (from L13651, L13650, L13653, L13637, L328, L4770, L4771):
  (a1) By L13650 at d = 2 on alpha in {sqrt(3), sqrt(2), sqrt(6)} and
  S = {2, 3} with dyadic factorization 2^n - 3^K = (2^(n_0) - 3^(K_0)) *
  prod_(j=0)^(e-1) (2^(2^j n_0) + 3^(2^j K_0)), for every t >= 0,
  eta = 1 / (2 (t + 1)), and all (n, K) in Z_(>=1)^2,
  |2^n - 3^K| > (1/2) * 2^(min((1 - eta) n, n - N_Rid(t))) >=
  2^(-N_Rid(t) - 1) * 2^((1 - eta) n), discharging L4770 and L4771.
  (a2) For any prime p >= 5, stripping p^e || gcd(n, K) via exact base-p
  cyclotomic factorization and applying L13651 at n_Roth = 0 (eps = 1) to
  the Capelli-irreducible polynomial 2^(r_1) X^p - 3^(r_2) proves for all
  (n, K) in Z_(>=1)^2:
  |2^n - 3^K| > (1/2) * 2^(min((1 - 3/p) n, n - N_Roth(p))) >=
  2^(-N_Roth(p) - 1) * 2^((1 - 3/p) n), where
  C_Roth(p) = 2^(2^64 * (floor(log_2 p) + 2)^5). At p = 7 (exponent
  4/7 = 0.5714... > 1/2), log_2 log_2 N_Roth(7) = 74.000..., strictly
  beating L13653 (514.457...), L13637 (2^90), and L13650 (7.8125 * 2^90),
  with log_2 log_2 C_Roth(p) scaling doubly-logarithmically in 1/eta
  (versus logarithmically in 1/eta for L13653 and exponentially for
  L13637/L13650).
  (b) SHIFT-UNIFORM ODD-POWER COLLATZ UNIQUENESS (from L13658, L13657):
  For every odd integer n >= tower(6, 421) (under L13658) or
  n > 24 + 2 * termsConst (under L13657.RationalCase), and EVERY rational
  shift d in Q (uniformly in unbounded h(d)), 3 y^n + d = v^n has at most
  one solution (y, v) in Q^2; equivalently, across all k in Z
  simultaneously, at most one rational n-th power x = y^n satisfies
  3 x + d = 2^(k n) w^n. When d = m^n (in particular 3x + 1 and 3x - 1),
  (y, v) = (0, m) is unique, ruling out all nonzero rational solutions to
  2^(k n) w^n = 3 y^n +/- 1.
  (c) GENERAL-TYPE COLLATZ SURFACES FILLING N IN {5, 6, 8} (from
  L13641, L13642, L13643, L13656):
  For integers a, b >= 1 and every degree N >= 5 (including N in {5, 6, 8}
  excluded by L13656), the smooth diagonal projective surface S_(a, b; N)
  in P^3_Q (-9 U_0^N + 3 U_1^N + 2^b U_2^N - 4 U_3^N = 0 for a = 1;
  -3 U_0^N + (2^a - 3) U_1^N + 2^b U_2^N - 2 U_3^N = 0 for a >= 2) is of
  general type (omega_S = O_S(N - 4)) and carries zero Q-rational lines
  (all 3 N^2 geometric Fermat lines fail v_3 = 1 != 0 mod N, and by
  Segre/Boissiere-Sarti smooth diagonal surfaces of degree N >= 5 contain
  no other lines). Hence S_(a, b; N)(F) is not Zariski-dense (L13641), is
  confined to a single explicit hypersurface section S_(a, b; N) cap V(Psi)
  uniformly over bounded [F : Q] and |discr(F)| (L13643), and every point
  satisfies the 3-way disjunction: U_3 = 0 (x b = 0), bounded exceptional
  curve, or explicit ack(19, g + D + 6)(1 + log |discr(F)|) height bound
  (L13642/L13643).
  (d) SHAFAREVICH, BMY, AND POLYNOMIAL-VALUES COLLATZ BOUNDS AND
  OBSTRUCTIONS (from L13652, L13664, L13640, L13662, L13653, L13637,
  L13649, L13669):
  (d1) Smooth diagonal curves C_(r; w) (good reduction outside S_1 =
  {p | 6 r d rho(w)}) and 5-square genus-2 hyperelliptic curves H_(w; t)
  and H_tilde_(w; t) (non-isomorphic 2^(sum t_i mod 2)-quadratic twists
  over Q sharing good reduction outside S_2) obey the L13652 plane-model,
  L13664 PGL_3-finiteness, and L13640 Arakelov (kappa, delta) bounds;
  unconditionally, C_(r; w) already has at most 4 r^(2|S|) Kummer cosets
  for even r (r^(2|S|) on the positive cone), and Ptolemy cross-ratios of
  H_(w; t) satisfy 2-term S_2-unit equations u + (1 - u) = 1 strictly
  dominated by L13653/L13637.
  (d2) By L13662.FewIfBelow, for every bivariate f in Q[X, Y] bounded below
  on Z^2 and every fixed k >= 0,
  #{n in [1, N] : T^k(n) in f(Z^2)} <= C_(f, k) N / sqrt(log N) (natural
  density 0), using only T^k(n) + 1 <= (3/2)^k (n + 1) and |T^(-k)(m)| <=
  2^k, with zero dynamic leverage on L526-L529.
status: proved
tier: 0
depends_on: [L328, L4770, L4771, L13637, L13640, L13641, L13642, L13643, L13649, L13650, L13651, L13652, L13653, L13656, L13657, L13658, L13662, L13664, L13669, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_proof|_proof]]: Proof of L13700: quadratic L13650 and prime-degree-p L13651 proofs of
effective L4770/L4771, shift-uniform L13658/L13657 odd-power uniqueness,
general-type Bombieri-Lang surfaces S_(a, b; N) with zero Q-rational
lines, Shafarevich/BMY moduli bounds (4 r^(2|S|) Kummer cosets and
Ptolemy cross-ratios), and L13662 zero-density slices.

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence/_index|evidence/]]: Exact integer and Fraction verification suite (10 checks) for L13700:
L13650 dyadic factorization and 3 parity subcases, prime-degree-p L13651
cyclotomic factorization with rothExplicitThreshold(7, 0) = 2^(2^74),
L13658/L13657 odd-power sign reduction and fixed-point controls, zero
Q-rational Fermat lines on S_(a, b; N), Shafarevich discriminant factors,
Ptolemy cross-ratios, 2-twist F_5 point-count distinction (5 != 7),
4 r^(2|S|) even-r Kummer cosets, and L13662 growth/preimage bounds.

***

**Conditional on provisional Alpöge statements `L13651`, `L13650`, `L13658`, `L13657`, `L13641`–`L13643`, `L13652`, `L13664`, `L13640`, and `L13662`, this card proves effective `L4770`/`L4771` from both `EffectiveRidout` and prime-degree-`p` `EffectiveRoth` (achieving the sharpest conditional constant in the archive on $|2^n - 3^K|$), establishes shift-uniform odd-power uniqueness from `FueterPolyaExplicit`, fills the $N \in \{5, 6, 8\}$ gap of `L13656` with general-type `BombieriLang` surfaces, and audits the exact reach and obstructions of `Shafarevich`, `BMY`, and `PolynomialValues`.**

## Significance and scope

Clause (a) overturns the naive dismissal of `L13650` (`EffectiveRidout`) and
`L13651` (`EffectiveRoth`) on Collatz denominators $|2^n - 3^K|$. Stripping
common powers $2^e$ (for quadratic `L13650`) or $p^e$ (for prime-degree-$p$
`L13651` via Capelli-irreducible $2^{r_1} X^p - 3^{r_2}$) yields self-contained
effective proofs of `L4770` and `L4771`. Remarkably, at $p = 7$ (exponent
$4/7 = 0.5714... > 1/2$), `L13651` gives $\log_2 \log_2 N_{\mathrm{Roth}}(7) = 74.000...$,
strictly beating `L13653` ($514.457\dots$), `L13637` ($2^{90}$), and
`L13650` ($7.8125 \cdot 2^{90}$), with $\log_2 \log_2 C_{\mathrm{Roth}}(p)$
growing doubly-logarithmically in $1/\eta$ (versus logarithmically in
$1/\eta$ for `L13653` and exponentially for `L13637`/`L13650`).

Clauses (b)–(d) complete the coverage of the remaining statements in the
archive: `L13658`/`L13657` supply shift-uniform uniqueness of $3 y^n + d = v^n$
across all $d \in \mathbb{Q}$ of unbounded height (and zero nonzero solutions
for $3x \pm 1$); `L13641`–`L13643` act on smooth general-type Collatz
surfaces $S_{a, b; N}$ ($N \ge 5$, filling $N \in \{5, 6, 8\}$ missed by
`L13656`) with zero $\mathbb{Q}$-rational lines; `L13652`, `L13664`, and
`L13640` yield moduli height and curvature bounds (strictly dominated by
unconditional $4 r^{2|S|}$ Kummer cosets for even $r$ and `L13653`/`L13637`
on Ptolemy cross-ratios); and `L13662` yields density-$0$ fixed-lag
bivariate-polynomial target slices.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|L13651]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|L13650]],
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  [[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770]],
  and [[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|L4771]]:
  supply the Roth/Ridout approximations and target valuation bounds in Clause (a).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/_index|L13658]]
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/_index|L13657]]:
  supply shift-uniform odd-power injectivity in Clause (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/_index|L13641]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/_index|L13642]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/_index|L13643]],
  and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|L13656]]:
  supply the general-type surface confinement in Clause (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/_index|L13652]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/_index|L13664]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/_index|L13640]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/_index|L13662]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|L13669]],
  and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supply the moduli, density, and dominance comparisons in Clauses (a) and (d).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence/main.py
```

Both the default run and `--quick` execute all 10 checks in under one second.

## Current standing

Proved conditionally, tier 0. This card carries **provisional conditional
standing** on its statements-only imports, while all dyadic/cyclotomic
factorizations, Capelli irreducibility, zero-rational-line proofs, Ptolemy
cross-ratio identities, $2$-twist $\mathbb{F}_5$ point-count distinctions,
and preimage/growth bounds hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for the provisional
      imports are publicly released and audited.
- [ ] Integrate `L13696`–`L13700` into the consolidated 41-of-41 coverage
      synthesis card.
