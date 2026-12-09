---
name: theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors
desc: |
  Unconditional cycle-denominator floors: zero-import pointwise multi-cut
  block floor q(w) g_* W > Q^(max(L, floor(log_b(h-1)))) across unbounded
  block periods (killing mixed 01 <-> 10 tapes and A V B substitutions with
  3^(s-1) <= 2^l); zero-import moving-modulus almost-all floor log_2 q(w) >=
  log_2 Delta - eps n via Pr(rho(w) = b mod d) <= (ell + 1)(16/21)^ell; and
  global exception counts for fixed-r finite-dictionary motif runs via
  Evertse-Schlickewei (2002), ESS (2002), and L328.
tags: []
sources: []
id: L13715
statement: |
  For a nonempty binary shortcut parity word w of length n and odd-step weight
  K with Delta := 2^n - 3^K > 0, let rho(w) := sum_(j: w_j = 1) 3^(K - 1 - o_j) 2^j
  be its cycle numerator (where o_j is the number of 1s before position j) and
  q(w) := Delta / gcd(Delta, rho(w)) the reduced denominator of its periodic
  rational point x_0(w) = rho(w) / Delta. Then:
  (a) POINTWISE MULTI-CUT EQUAL-WEIGHT BLOCK FLOOR (100% zero-import):
  Consider any periodic tape w of shortcut blocks all of common length l and
  weight j with 1 < P = 3^j < Q = 2^l, least block period h >= 2, using b >= 2
  distinct blocks. Put c := min_B rho(B), g := gcd_B(rho(B) - c),
  W := (max_B rho(B) - c) / g, g_* := g / (2^(v_2(g)) 3^(v_3(g))), and let L
  be the greatest cyclic run length of the minimum block or maximum block. Then
    q(w) * g_* * W > Q^(max(L, floor(log_b(h - 1)))).
  In particular:
  (a1) If the tape uses exactly two distinct blocks (b = 2) differing by a
  single adjacent swap 01 <-> 10, then g_* = W = 1, forcing q(w) > 2^l for
  every mixed cyclic tape of arbitrary block period h >= 2.
  (a2) If every block has the form A V B with fixed A, B and V varying over
  words of common length s >= 2 and weight k in [1, s - 1], then
  g_* W <= (2^(s - k) - 1)(3^k - 2^k) < 3^(s - 1), forcing q(w) > 2^l / 3^(s - 1)
  (excluding integer cycles q(w) = 1 whenever 3^(s - 1) <= 2^l).
  (b) MOVING-MODULUS ALMOST-ALL DENOMINATOR FLOOR (100% zero-import):
  Let w be uniform on length-n, weight-K binary words with n / 3 <= K <= 2 n / 3
  and Delta = 2^n - 3^K > 0. For every divisor d > 1 of Delta (including
  divisors exponential in n), put ell := min(floor(log_3 d), floor(n / 8)).
  Then for every residue b mod d,
    Pr(rho(w) == b mod d) <= (sum_(j = 0)^ell binom(n - ell, K - j)) / binom(n, K) <= (ell + 1) (16 / 21)^ell.
  Consequently, for every fixed eps > 0 and all n >= n_0(eps), outside an
  exp(-Omega_eps(n)) fraction of primitive words in the cell (n, K),
    log_2 q(w) >= log_2 Delta - eps n.
  (c) EXPLICIT GLOBAL EXCEPTION COUNT FOR FIXED-r MOTIF RUNS (via published
  Evertse-Schlickewei 2002 Thm 3.1, Evertse-Schlickewei-Schmidt 2002 Thm 1.1,
  and L328): Fix a finite dictionary D of nonempty binary words (max length b,
  common fixed-point denominator D_0, A := max(1, D_0, max |D_0 beta_i|)), a
  run bound r >= 1, and 0 < eps <= 1. Choose dyadic e in (eps / 4, eps / 2],
  set D := r + 1,
    N_* := ceil((2^(r + 4) (b + 50 + ceil(log_2(2 A)) + ceil(log_2(2 D_0)) + 1/e))^2),
  and define recursively J(0, R) := 1 and, for d >= 1 and R >= 1,
    B := 10^6 (D + R + ceil(log_2(2 A)) + 3)^12,
    m := ceil(10^5 (B + 1)^6 / e),
    k := binom(m + d, d),
    T := ceil(1000 m / e),
    N := ceil((1000 (B + k + 1) / e)^2),
    W := 1000 k^4 (B + d + 1)^2,
    delta := e / (100 (B + 1) (m + 1)),
    C := ceil(1000 (W + B + k) (m + 1) (B + 1) / (delta e)),
    R' := (10 D (R + 1) (m + 1))^((D + 2)^2),
    L := (2 + ceil(log_2 C)) (5 B T + 4)^(2 d),
    G := 2 (k!)^3 (3 k)^(6 k) 2^(3 (k + 9)^2) ceil(1 / delta)^(4 k + 4),
    J(d, R) := 1 + N^2 + (L + G) 2^k 2^((4 d + 4) (6 k)^(3 k)) J(d - 1, R').
  Then the total number of distinct positive coprime cells (n, K) admitting a
  word of at most r motif runs from D with log_2 q(w) < (1 - eps) n across all
  lengths n >= 1 is at most
    N_*^2 + (sum_(i = 1)^r |D|^i) J(D, 1).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
created: 2026-12-08T14:34:51Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_proof|_proof]]: Proof of L13715: normalized block-state recurrence and multi-cut divisibility
for equal-weight block tapes, prefix-split binomial tail for moving-modulus
divisors of Delta, and inductive torus-translate elimination via Cauchy-Binet
box elimination, Evertse-Schlickewei (2002) Thm 3.1, ESS (2002) Thm 1.1, and L328.

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/evidence/_index|evidence/]]: Exact integer and Fraction verification suite for L13715: tightest binary ratio
73/64 (001/100 on 0011), mixed 01 <-> 10 (plus 3-block 173/169 boundary check)
and A V B window-substitution tests (g_* W < 3^(s-1) for s = 2..12), exact
moving-modulus distributions across cells n = 8..13 plus non-tautological
ell = 2 (16, 8, 58975) and ell = 9 (72, 36) checks, and the 3-run motif
obstruction 0^4 (10)^3 (110)^2 (Delta = 63349, rho(w) = 134992, g = 143).

***

**This card proves three complementary unconditional cycle-denominator floors:
a zero-import pointwise multi-cut bound across arbitrary unbounded equal-weight
block periods, a zero-import moving-modulus almost-all floor
`log_2 q(w) >= log_2 Delta - eps n`, and an explicit global bound across all
lengths on the number of exceptional coprime cells `(n, K)` for fixed-$r$
finite-dictionary motif runs.**

## Statement

For a nonempty binary shortcut parity word $w$ of length $n$ and weight $K$
with $\Delta := 2^n - 3^K > 0$, let $\rho(w)$ be its cycle numerator and
$q(w) := \Delta / \gcd(\Delta, \rho(w))$ its reduced cycle denominator.

- **(a) Pointwise multi-cut equal-weight block floor (zero-import).** For any
  periodic tape $w$ of shortcut blocks of common length $l$ and weight $j$
  with $1 < P = 3^j < Q = 2^l$, least block period $h \ge 2$, and $b \ge 2$
  distinct blocks,
  $q(w)\, g_*\, W > Q^{\max\{L,\, \lfloor\log_b(h - 1)\rfloor\}}$, where
  $c = \min_B \rho(B)$, $g = \gcd_B(\rho(B) - c)$,
  $W = (\max_B \rho(B) - c)/g$, $g_* = g / (2^{v_2(g)} 3^{v_3(g)})$, and $L$
  is the greatest cyclic run length of the min or max block. In particular,
  any tape using **exactly two distinct blocks** differing by a single adjacent
  swap `01 <-> 10` satisfies $g_* = W = 1$ and $q(w) > 2^l$ for arbitrary
  $h \ge 2$ (with $b \ge 3$ blocks, a swap gives only $g_* = 1$ and the bound
  retains $W$), and any window substitution $A V B$ ($|V| = s \ge 2$, weight
  $k \in [1, s - 1]$) satisfies $g_* W < 3^{s - 1}$ and $q(w) > 2^l / 3^{s - 1}$.
- **(b) Moving-modulus almost-all denominator floor (zero-import).** For
  uniform length-$n$, weight-$K$ words with $n/3 \le K \le 2n/3$,
  $\Delta = 2^n - 3^K > 0$, every divisor $d > 1$ of $\Delta$, and
  $\ell := \min(\lfloor\log_3 d\rfloor, \lfloor n/8\rfloor)$,
  $\Pr(\rho(w) \equiv b \pmod d) \le (\ell + 1)(16/21)^\ell$ for every residue
  $b \bmod d$. Hence for every fixed $\varepsilon > 0$ and all
  $n \ge n_0(\varepsilon)$, $\log_2 q(w) \ge \log_2 \Delta - \varepsilon n$
  holds outside an $\exp(-\Omega_\varepsilon(n))$ fraction of primitive words
  in the cell $(n, K)$.
- **(c) Explicit global exception count for fixed-$r$ motif runs.** Fix a
  finite dictionary $\mathcal{D}$ of nonempty binary words, a run bound
  $r \ge 1$, and $0 < \varepsilon \le 1$. With $N_*$ and $J(D, 1)$ defined
  recursively in the frontmatter statement, the total number of distinct
  positive coprime cells $(n, K)$ admitting a word of at most $r$ motif runs
  from $\mathcal{D}$ violating $\log_2 q(w) \ge (1 - \varepsilon) n$ across
  all lengths $n \ge 1$ is at most
  $N_*^2 + \bigl(\sum_{i = 1}^r |\mathcal{D}|^i\bigr) J(D, 1)$.

The complete proof is on [the proof page](_proof.md).

## What it says and why it matters

Clause (a) is completely pointwise and requires no Diophantine approximation or
period bound: even when a tape of equal-weight blocks has arbitrarily large
block period $h \to \infty$ and arbitrarily many odd runs, the normalized
block states $0 < z_i < W$ share a common denominator dividing $g_* q(w)$,
giving immediate integer-cycle exclusions (such as all mixed `01 <-> 10`
block tapes and all $A V B$ window substitutions with $3^{s - 1} \le 2^l$).
Its tightness is witnessed by the binary ratio `73/64` (blocks `001` and `100`
on period-4 tape `0011`, where $q(w) = 73, g_* = W = 1, Q^2 = 64$). Clause (b)
establishes exponential rarity of small denominators inside every balanced
cell $(n, K)$ uniformly over arbitrary divisors $d \mid \Delta$, including
divisors exponential in $n$. Clause (c) complements pointwise and cellwise
bounds by bounding the **global** count of exceptional coprime cells $(n, K)$
across all lengths simultaneously for arbitrary fixed-$r$ finite-dictionary
motif runs; the concrete 3-run cycle `0^4 (10)^3 (110)^2` ($\Delta = 63349$,
$\rho(w) = 134992$, $g = 143$ coprime to every closing difference $15, 37, -17$)
shows why direct 2-run gcd reduction breaks down at $r \ge 3$ and why the
inductive torus-translate elimination of Clause (c) is needed.

## Dependency roles

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]: supplies
  effective lower bounds on $|2^n - 3^K|$ in Clause (c) to ensure
  $g > 2^{e n}$ and exclude $q \mid D_0$ above $N_*$.
- Published peer-reviewed literature (in `library/`):
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002) Theorem 3.1]]
  (claims-checked on the author preprint) and
  [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse–Schlickewei–Schmidt (2002) Theorem 1.1]]
  drive the large-regime subspace step and nondegenerate $S$-unit count in
  Clause (c).

## What it does not give

- **No pointwise exclusion of general arbitrary-alphabet cycles.** Clause (a)
  requires equal-weight blocks, Clause (b) is an almost-all cellwise bound,
  and Clause (c) fixes the motif-run count $r$ and bounds the number of
  exceptional cells rather than excluding every cell individually.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Clauses (a) and (b) are 100%
zero-import; Clause (c) uses `L328` and published Evertse–Schlickewei (2002) /
Evertse–Schlickewei–Schmidt (2002). No tier-granting review record is filed
under the verification contract, and no Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import for Clauses (a)–(b); subject to `L328` and published Subspace Theorem imports in Clause (c)).
- [ ] Extend pointwise cycle-denominator floors beyond equal-weight blocks and fixed-$r$ motif runs toward unrestricted arbitrary-alphabet words.
