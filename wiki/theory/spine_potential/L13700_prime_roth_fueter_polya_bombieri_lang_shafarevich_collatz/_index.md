---
name: theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz
desc: |
  Conditional on provisional Alpoge statements L13651, L13650, L13658,
  L13657, L13641-L13643, L13652, L13664, L13640, and L13662 (compared
  against L13653, L13637, L13649, L13656, and L13669), proves effective
  Archimedean lower bounds on |2^n - 3^K| via quadratic L13650 and
  prime-degree-p L13651 (yielding log_2 log_2 N_Roth(7) = 74.000..., the
  sharpest conditional constant in the archive on |2^n - 3^K|), proves
  shift-uniform odd-power uniqueness via L13658/L13657 across all d in Q,
  constructs general-type Collatz surfaces S_(a, b; N) filling N in {5, 6, 8}
  via L13641-L13643, and establishes Shafarevich moduli bounds (with exact
  4 r^(2|S|) even-r Kummer cosets and honest BMY stable-model scope) plus
  L13662 zero-density slices.
tags: []
sources: []
id: L13700
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13651, L13650, L13658,
  L13657, L13641, L13642, L13643, L13652, L13664, L13640, L13662, L13653,
  L13637, L13649, L13656, L13669).
  (a) PRIME-DEGREE L13651 AND QUADRATIC L13650 EFFECTIVE ARCHIMEDEAN BOUNDS
  ON |2^n - 3^K| (from L13651, L13650, compared with L13653, L13637, L328):
  (a1) By L13650 at d = 2 on alpha in {sqrt(3), sqrt(2), sqrt(6)} and
  S = {2, 3} with dyadic factorization 2^n - 3^K = (2^(n_0) - 3^(K_0)) *
  prod_(j=0)^(e-1) (2^(2^j n_0) + 3^(2^j K_0)), for every t >= 0,
  eta = 1 / (2 (t + 1)), and
  N_Rid(t) := ceil((2 / ln 2) * C_Rid(2, t) * (1 + ln 42) + log_2 6)
  (where C_Rid(2, t) is L13650's ridoutExplicit(2, t)), all (n, K) in
  Z_(>=1)^2 satisfy
  |2^n - 3^K| > (1/2) * 2^(min((1 - eta) n, n - N_Rid(t))) >=
  2^(-N_Rid(t) - 1) * 2^((1 - eta) n).
  (a2) For any prime p >= 5, put C_Roth(p) := 2^(2^64 * (floor(log_2 p) + 2)^5)
  and N_Roth(p) := ceil((p / ln 2) * C_Roth(p) * (1 + ln(2^(p - 1) + 3^(p - 1)))
  + 1 + (p - 1) log_2 3). Stripping p^e || gcd(n, K) via exact base-p
  cyclotomic factorization and applying L13651 at n_Roth = 0 (eps = 1) to
  the Capelli-irreducible polynomial 2^(r_1) X^p - 3^(r_2) proves for all
  (n, K) in Z_(>=1)^2:
  |2^n - 3^K| > (1/2) * 2^(min((1 - 3/p) n, n - N_Roth(p))) >=
  2^(-N_Roth(p) - 1) * 2^((1 - 3/p) n).
  At p = 7 (exponent 4/7 = 0.5714... > 1/2), log_2 log_2 N_Roth(7) = 74.000...,
  strictly beating L13637 (90 at n_abc = 0 for exponent 1/2, 102 at n_abc = 1
  for exponent 2/3 > 4/7), L13653 (514.457... at n = 0, 524.552... at n = 1),
  and L13650 (7.8125 * 2^90 at t = 0). As eta -> 0^+, log_2 log_2 N_Roth(p)
  grows doubly-logarithmically in 1/eta, versus logarithmically for L13653,
  linearly (12 n_abc + 90) for L13637 (so L13637 beats L13653 for modest
  precision n_abc <= 39 while L13653 overtakes L13637 for n_abc >= 40), and
  super-exponentially (asymp 8^(24(t+1)^2) log_2(t + 4)) for L13650. (These bounds are strictly
  Archimedean on pure powers |2^n - 3^K| and do not prove or discharge 2-adic
  L4770/L4771 on arbitrary wild-prime integers.)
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
  (L13642/L13643, where g is the defining-equation complexity parameter of
  S_(a, b; N) in L13642/L13643).
  (d) SHAFAREVICH, BMY SCOPE, AND POLYNOMIAL-VALUES COLLATZ BOUNDS AND
  OBSTRUCTIONS (from L13652, L13664, L13640, L13662, L13653, L13637,
  L13649, L13669):
  (d1) For every integer r >= 4, word w of length n with o_n >= 1, and
  nonzero integer shift d in Z \ {0}, the smooth projective plane curve
  C_(r; w) : 2^n V^r - 3^(o_n) U^r = d rho(w) Z^r in P^2_Q (genus
  (r - 1)(r - 2)/2 >= 3) has good reduction outside S_1 := {p | 6 r d rho(w)}
  and obeys L13652 plane-model bounds and L13664 Part I (Hypersurfaces)
  PGL_3-finiteness. For any 0 <= t_0 < ... < t_4 <= n with
  o_(t_0) < ... < o_(t_4), set S_2 := {p | 6 d prod_(0 <= i < j <= 4)
  rho(w[t_i : t_j))}; the genus-2 hyperelliptic curve H_(w; t) : s^2 =
  prod_(i=0)^4 L_(t_i)(x) is the 2^(sum t_i mod 2)-quadratic twist over Q of
  H_tilde_(w; t) : s^2 = prod_(i=0)^4 (3^(o_(t_i)) x + d rho_(t_i)(w))
  (Q-isomorphic when sum t_i is even; non-isomorphic on odd-sum examples such
  as sum t_i = 15, witnessed at the good prime p = 13 by #H_tilde(F_13) = 10
  != #H(F_13) = 18), both sharing good reduction outside S_2 and
  obeying L13652 and L13664 Part II (Varieties) canonically polarized
  finiteness. (Instantiating L13640's Arakelov (kappa, delta) inequalities on
  C_(r; w) or H_(w; t) additionally requires specifying a stable nodal model
  over a semistable-reduction extension E/Q and pluricanonical section frames,
  not constructed here.) Unconditionally, C_(r; w) with S-smooth carry
  already has at most 4 r^(2|S|) Kummer cosets for even r (r^(2|S|) on the
  positive cone), and Ptolemy cross-ratios of H_(w; t) satisfy 2-term
  S_2-unit equations u + (1 - u) = 1 strictly dominated by L13653/L13637.
  (d2) By L13662.FewIfBelow, for every bivariate f in Q[X, Y] bounded below
  on Z^2, every fixed k >= 0, and every integer N >= 2,
  #{n in [1, N] : T^k(n) in f(Z^2)} <= C_(f, k) N / sqrt(log N) (natural
  density 0), using only T^k(n) + 1 <= (3/2)^k (n + 1) and |T^(-k)(m)| <=
  2^k, with zero dynamic leverage on L526-L529.
status: proved
tier: 0
depends_on: [L328, L13637, L13640, L13641, L13642, L13643, L13649, L13650, L13651, L13652, L13653, L13656, L13657, L13658, L13662, L13664, L13669, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_proof|_proof]]: Proof of L13700: quadratic L13650 and prime-degree-p L13651 Archimedean
bounds on |2^n - 3^K|, shift-uniform L13658/L13657 odd-power uniqueness,
general-type Bombieri-Lang surfaces S_(a, b; N) with zero Q-rational
lines, Shafarevich moduli bounds and BMY stable-model scope (4 r^(2|S|)
Kummer cosets and Ptolemy cross-ratios), and L13662 zero-density slices.

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/evidence/_index|evidence/]]: Exact integer and Fraction verification suite (10 checks) for L13700:
L13650 dyadic factorization and 3 parity subcases, prime-degree-p L13651
cyclotomic factorization with rothExplicitThreshold(7, 0) = 2^(2^74),
L13658/L13657 odd-power sign reduction and fixed-point controls, zero
Q-rational Fermat lines on S_(a, b; N), Shafarevich discriminant factors,
Ptolemy cross-ratios, 2-twist smooth F_13 point-count distinction (10 != 18),
4 r^(2|S|) even-r Kummer cosets, and L13662 growth/preimage bounds.

***

**Conditional on provisional Alpöge statements `L13651`, `L13650`, `L13658`, `L13657`, `L13641`–`L13643`, `L13652`, `L13664`, `L13640`, and `L13662`, this card proves effective Archimedean lower bounds on $|2^n - 3^K|$ from both `EffectiveRidout` and prime-degree-`p` `EffectiveRoth` (achieving the sharpest conditional constant in the archive on $|2^n - 3^K|$), establishes shift-uniform odd-power uniqueness from `FueterPolyaExplicit`, fills the $N \in \{5, 6, 8\}$ gap of `L13656` with general-type `BombieriLang` surfaces, and audits the exact reach and obstructions of `Shafarevich`, `BMY`, and `PolynomialValues`.**

## Significance and scope

Clause (a) overturns the naive dismissal of `L13650` (`EffectiveRidout`) and
`L13651` (`EffectiveRoth`) on Archimedean pure-power separations $|2^n - 3^K|$.
Stripping common powers $2^e$ (for quadratic `L13650`) or $p^e$ (for
prime-degree-$p$ `L13651` via Capelli-irreducible $2^{r_1} X^p - 3^{r_2}$)
yields self-contained effective Baker/Rhin-type Archimedean lower bounds on
$|2^n - 3^K|$ (strictly Archimedean: they do not control arbitrary wild-prime
$2$-adic valuations as in `L4770`/`L4771`). Remarkably, at $p = 7$ (exponent
$4/7 = 0.5714... > 1/2$), `L13651` gives $\log_2 \log_2 N_{\mathrm{Roth}}(7) = 74.000...$,
strictly beating `L13637` ($90$ at $n_{\mathrm{abc}} = 0$, $102$ at
$n_{\mathrm{abc}} = 1$), `L13653` ($514.457\dots$ at $n = 0$, $524.552\dots$ at
$n = 1$), and `L13650` ($7.8125 \cdot 2^{90}$), with $\log_2 \log_2 N_{\mathrm{Roth}}(p)$
growing doubly-logarithmically in $1/\eta$ (versus logarithmically in $1/\eta$
for `L13653`, linearly for `L13637`, and super-exponentially for `L13650`).

Clauses (b)–(d) complete the coverage of the remaining statements in the
archive: `L13658`/`L13657` supply shift-uniform uniqueness of $3 y^n + d = v^n$
across all $d \in \mathbb{Q}$ of unbounded height (and zero nonzero solutions
for $3x \pm 1$); `L13641`–`L13643` act on smooth general-type Collatz
surfaces $S_{a, b; N}$ ($N \ge 5$, filling $N \in \{5, 6, 8\}$ missed by
`L13656`) with zero $\mathbb{Q}$-rational lines; `L13652` and `L13664`
yield moduli height and finiteness bounds (while `L13640` additionally
requires explicit stable models and section frames not constructed here, and
the moduli bounds are strictly dominated by unconditional $4 r^{2|S|}$ Kummer
cosets for even $r$ and `L13653`/`L13637` on Ptolemy cross-ratios); and
`L13662` yields density-$0$ fixed-lag bivariate-polynomial target slices.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|L13651]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|L13650]],
  and [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]:
  supply the Roth/Ridout approximations and unconditional Rhin baseline on
  Archimedean $|2^n - 3^K|$ in Clause (a).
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
cross-ratio identities, $2$-twist smooth $\mathbb{F}_{13}$ point-count distinctions,
and preimage/growth bounds hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for the provisional
      imports are publicly released and audited.
- [ ] Integrate `L13696`–`L13700` into the consolidated 41-of-41 coverage
      synthesis card.
