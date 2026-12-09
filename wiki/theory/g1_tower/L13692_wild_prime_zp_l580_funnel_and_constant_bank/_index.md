---
name: theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank
desc: |
  Wild-prime multiplicative Zilber-Pink on the L580 funnel and exact free-gap
  constant-bank exclusion from L13675, L13676, L13653, and L13649: uniform
  count <= ack(26, 10) and effective height H_ZP(g_0, g_1) on every divergent
  positive orbit (no H1 needed), exact 130-partition m_0 = m_1 = m_2 exclusion,
  W-hop fixed-word count <= ack(26, W + 7), and 2D optimal V_free boundary.
tags: []
sources: []
id: L13692
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13675, L13676, L13653, L13649).
  Let T be the shortcut Collatz map, alpha := log_2 3 = 1.5849625007..., and
  E_wt(7, 1) the weighted Effective Evertse constant of L13677(c1).
  (a) FIXED-GAP WILD-PRIME 2-HOP L580 FINITENESS (L13675-L13676; NO H1 NEEDED):
  Fix any positive integer gaps g_0, g_1 >= 1 and put C_i := 2^(g_i) - 1.
  Consider all positive integer 2-hop consecutive-anchor chains
  m_0*3^(d_0) + 2^(g_0) - m_1*2^(g_0 + d_1) = 1 and
  m_1*3^(d_1) + 2^(g_1) - m_2*2^(g_1 + d_2) = 1 with arbitrary depths
  d_0, d_1, d_2 >= 1 and arbitrary odd mantissas m_0, m_1, m_2 >= 1 obeying
  rank(<2, 3, m_0, m_1, m_2> / <2, 3>) <= 1 (i.e., two Q-linearly independent
  multiplicative relations modulo <2, 3>, varying arbitrarily per solution)
  and EITHER (a1) d_1 >= (g_0 + g_1)/(alpha - 1) and m_1 not in <3> (using
  L13675-L13676 alone), OR (a2) middle-anchor height
  h(x_{c_1}) = d_1 + log_2 m_1 > h_crit(g_0, g_1) := max((alpha/(alpha - 1))*(g_0 + g_1),
  3^(2^420)*(1 + ln(6*C_0))/ln 2, 3^(2^420)*(1 + ln(6*C_1))/ln 2 + g_1)
  (via L13682(a2)/L13649, with zero lower bound on d_1 and no wild-prime
  assumption on m_1). Then: (i) there are at most ack(26, 10) distinct tuples
  (X_0 = m_0*3^(d_0), d_1, d_2, m_1, m_2) uniformly independent of g_0, g_1,
  d_j, and the wild primes (and at most ack(26, 10) full solutions with
  3 not dividing m_0); (ii) every full solution obeys an effectively computable
  height bound max(h(x_{c_0}), d_0, d_1, d_2, log_2 m_0, log_2 m_1, log_2 m_2)
  <= H_ZP(g_0, g_1); and (iii) for every fixed G_max >= 1, no divergent positive
  integer T-orbit (whether H1 or H2) contains infinitely many 2-hop
  consecutive-anchor windows with g_r, g_{r+1} <= G_max and rank <= 1 odd
  mantissas modulo <2, 3>.
  (b) EXACT FREE-GAP 3-ANCHOR CONSTANT-BANK EXCLUSION (L13653 + L328): For any
  (d_0, d_1, d_2, g_0, g_1) in Z_{>= 1}^5 and any odd m >= 1 (completely free
  gaps and arbitrary rad(m)) solving m*3^(d_0) + 2^(g_0) - m*2^(g_0 + d_1) = 1
  and m*3^(d_1) + 2^(g_1) - m*2^(g_1 + d_2) = 1, either
  (d_0, d_1, d_2, g_0, g_1, m) = (1, 1, 1, 1, 1, 1) (the unique 1-circuit cycle)
  or max(g_0, g_1, d_0, d_1, d_2) <= 4*E_wt(7, 1)*(1 + ln 6)/ln 2
  (< 5*E_wt(7, 1)*(1 + ln 6)/ln 2) and 1 <= m < 2^(g_0). Hence no divergent
  positive integer T-orbit contains any late consecutive-anchor triple with
  m_r = m_{r+1} = m_{r+2}.
  (c) FIXED-WORD W-HOP LOW-RANK RECYCLING (L13675-L13676): For any parity word
  w in {0, 1}^L with W + 1 >= 3 odd-run anchors 0 = c_0 < c_1 < ... < c_W < L
  (and identically for c_W = L on seeds whose L-th iterate is odd), at most
  ack(26, W + 7) positive integer seeds following w (uniformly independent of L)
  have rank(<2, 3, m_0, ..., m_W> / <2, 3>) <= W - 1, all of effectively bounded
  height via L13676.
  (d) EXACT FREE-GAP V_free BOUNDARY: On the free-gap 2-hop variety
  V_free := {2} x {3} x {X_0 + Y_0 - Z_0 = 1} x {X_1 + Y_1 - Z_1 = 1} subset G_m^8,
  the explicit infinite positive Collatz family m_1 = m_2 = 1,
  d_0 = d_1 = d_2 = g_1 = 1, g_0 odd arbitrary, m_0 = (2^(g_0) + 1)/3 lies on
  a 1D atypical curve W inside the genuine 2D optimal subvariety
  W' := {2} x {3} x H_0 x {(3, 2, 4)} subset V_free (defect 3 = defect(W)),
  confirming necessity of the middle-anchor height/wild-m_1 floor; moreover,
  4-term Ostrowski factorizations such as u^2 + v - u*v - 1 = (1 - u)*(v - u - 1)
  obstruct a naive trinomial-irreducibility lift to free gaps. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13675, L13676, L13653, L13649, L13677, L13682, L13688, L328, L580]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_proof|_proof]]: Complete proof of L13692: HNF Eisenstein irreducibility of non-collinear
trinomials, MixedShimura.Datum(7) realizing G_m^6 and 4-step L13676 height
bridge for fixed-gap wild-prime 2-hop finiteness, 130-partition constant-bank
exclusion via L13653 + L328, fixed-word W-hop recycling, and V_free boundary.

[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence/_index|evidence/]]: Verification suite for L13692 checking MixedShimura.Datum(7) axioms for G_m^6,
column Hermite normal form, rank-3 independence and Perm 1/2 elimination,
exhaustive 130-partition constant-bank sweep (123 rank-5 + 5 cycle + 2 mod-2),
L328 cutoff d <= 97, infinite Type-I V_free family, Ostrowski factorization,
and 2D optimal W' defect.

***

## Significance and scope

Linear $S$-unit methods (`L580`, `L13682`, `L13637`, `L13653`) become vacuous whenever odd anchor mantissas $m_r$ carry huge unknown wild primes $p_r \ge 5$ with $\ln\operatorname{rad}(m_r) = \Omega(h_{c_r})$. This card penetrates the wild-prime recycling regime on **arbitrary divergent positive orbits** (no `H1` assumption required):

- **Fixed-gap wild-prime 2-hop finiteness (`<= ack(26, 10)`):** Using `L13675`–`L13676` on $\mathbb{G}_m^6$ together with Hermite-normal-form Eisenstein irreducibility of non-collinear trinomials and `L13682(a2)` (`L13649`), rules out infinitely many bounded-gap 2-hop rank-$\le 1$ wild-prime windows on every divergent positive orbit, even when $p_r$ grows arbitrarily fast and $d_{r+1}$ drops to $1$.
- **Free-gap 3-anchor constant-bank exclusion (`m_0 = m_1 = m_2 = m`):** Eliminating $m$ produces an 8-term pure $\{2, 3\}$-unit equation whose 130 valid signed partitions split cleanly into 123 rank-5 partitions (base-anchored $\|A^{-1}\|_\infty \le 5$, all-pairs $\le 4$), 5 partitions collapsing to the unique 1-circuit cycle $(1, 1, 1)$ via `L328` ($d_0 \le 97$), and 2 mod-2 obstructions.
- **Fixed-word $W$-hop recycling and exact `V_free` boundary:** Extends `L13688` to arbitrary $W$-hop odd-bank tuples ($\le \operatorname{ack}(26, W + 7)$) and records the exact 2D optimal subvariety $W' \subset V_{\mathrm{free}} \subset \mathbb{G}_m^8$ and 4-term Ostrowski factorization obstruction for free-gap variable-exponent recycling.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/_index|L13675]] and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|L13676]] supply the uniform `ack(26, 10)` and `ack(26, W + 7)` optimal-subvariety counts and effective height bounds via [[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_index|L13688]]'s `MixedShimura.Datum` construction.
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]], [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]], and [[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]] supply the pure-$\{2, 3\}$-fiber height cutoff `h_crit(g_0, g_1)` in Clause (a2) and the weighted Effective Evertse bound `E_wt(7, 1)` of `L13677(c1)` in Clause (b).
- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]] supplies the consecutive-anchor hop identity, and [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] resolves the 1-circuit cycle $m(2^{g_0 + d_0} - 3^{d_0}) = 2^{g_0} - 1$ to $d_0 \le 97$.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13675`, `L13676`, `L13653`, and `L13649`, treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13675`, `L13676`, `L13653`, and `L13649` are released and independently verified.
- [ ] Classify positive-dimensional optimal subvarieties of $H_0 \times H_1 \subset \mathbb{G}_m^6$ to determine whether Clause (a) extends to completely free gaps with unbounded variable wild-prime exponents.
