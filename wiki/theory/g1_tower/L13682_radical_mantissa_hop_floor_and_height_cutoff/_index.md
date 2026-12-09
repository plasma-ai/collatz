---
name: theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff
desc: |
  Explicit radical-mantissa hop floors and HEIGHT-CUTOFF discharge from
  L13653 and L13649 via L13677(c): L580(a) upgraded to 2^(2^567)*(1 + ln rad(6 m m'))
  (with sharper fixed-gap constant 3^(2^420) + 1 via L13649), effective
  L580(b) W-hop endpoint-only radical floor discharging ESS-EFFECTIVE
  Bridge 1 (HEIGHT-CUTOFF) on L580/L612, and explicit d_0 <= 2^567
  (n_* = 81, d >= 435) discharging change_of_depth Displays (4)-(5).
tags: []
sources: []
id: L13682
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13649).
  Let T be the shortcut Collatz map, alpha := log_2 3, h(x) := log_2(x + 1),
  B(r, R, d, n) the threshold function of L13653, and E_wt(r, A) the weighted
  Effective Evertse function of L13677(c1).
  (a) EXPLICIT L580(a) RADICAL-MANTISSA HOP FLOOR: Let c_r < c_{r+1} be any
  two consecutive odd-run anchors on any positive integer T-orbit with
  x_{c_r} + 1 = 2^d * m, x_{c_{r+1}} + 1 = 2^(d') * m', gap g = c_{r+1} - (c_r + d) >= 1,
  d, d' >= 1, m, m' >= 1 odd (so m*3^d + 2^g - m'*2^(g + d') = 1).
  (a1) From L13653 (r = 3, R = 4, n = 0, with descent to r = 2, n = 1),
  unconditionally in g:
  max(ln(m*3^d), ln(m'*2^(g + d'))) <= 2^(2^567) * (1 + ln rad(6*m*m')).
  In particular, every fixed-bank hop (m, m' <= M) obeys
  h(x_{c_r}) <= (2^(2^567) / ln 3)*(1 + ln(6*M^2)) + log_2 M.
  (a2) From L13649 (AllDegrees.Siegel), using g_0 := gcd(m*3^d, m'*2^(g + d'))
  = gcd(m*3^d, m') | (2^g - 1), on any fixed-gap slice:
  max(ln(m*3^d), ln(m'*2^(g + d'))) <= 3^(2^420)*(1 + ln rad(6*m*m'*(2^g - 1))) + g*ln 2
  <= (3^(2^420) + 1)*(1 + g*ln 2 + ln rad(6*m*m')),
  and on any single-run peak 3^d * m = 2^g * w + 1,
  ln(3^d * m) <= 3^(2^420)*(1 + ln rad(6*m*w)).
  (b) EFFECTIVE L580(b) W-HOP RADICAL FLOOR AND HEIGHT-CUTOFF DISCHARGE:
  For every fixed hop span W >= 1 and every W-hop anchor bridge of L580(b)
  from odd bank m_0 to odd bank m_W with total odd-run length D_0 and total
  exponent shift A_W, L13677(c1) gives the endpoint-only radical floor
  max(D_0 * ln 3, A_W * ln 2) <= E_wt(2*W + 1, 1) * (1 + ln rad(6*m_0*m_W)).
  Consequently, for every fixed (M, W), every W-hop low-low anchor pair
  (m_0, m_W <= M) on L580/L612 occurs below the explicit height cutoff
  h(x_{c_0}) <= h_max(M, W) := (E_wt(2*W + 1, 1)/ln 3)*(1 + ln(6*M^2)) + log_2 M,
  completely discharging ESS-EFFECTIVE Bridge 1 (HEIGHT-CUTOFF).
  (c) EXPLICIT d_0 <= 2^567 FOR CHANGE-OF-DEPTH STATEMENT (iii) DISPLAYS (4)-(5):
  (c1) From L13653, for any reals 0 < c < c' and eta > 0, put
  n_* := ceil((2*c'*log_2 6 + 1)/eta), A_0 := max(4*c'/eta, 2*c', 2*c'/(c*log_2 3)),
  and M_0(c, c', eta) := max(16, 4*A_0*log_2(8*A_0 + 4), (2/(c*ln 3))*B(2, 3, 1, n_*)*(1 + ln 6) + 1).
  Then for every M >= M_0(c, c', eta), every integers m, v in [c*M, c'*M], every
  integer a with 0 < |a| <= M^(c'), every odd g with 1 <= g <= M^(c'), and
  every integer w with g*3^m*w = a (mod 2^v), one has |w| > 2^(v - eta*M).
  (c2) For every integer depth d >= 6, set e := d + 1, M := 2^(d - 6),
  L := ceil(2*M/d), H := M*2^(6*M), and for f in {d, e} and constant-window
  letter c_f in {0, 1} put a_f := floor(alpha*f) - 2, q_f := a_f + c_f,
  D_f := 3^f, C_f := 3^f - 2^f, F_f := D_f - 2^(q_f), b := F_d*F_e,
  K := F_e*C_d - F_d*C_e, T := 3^(d*L), and S := 2^(q_e*L). Then v_2(K) = d
  (so K != 0 and K/2^d is an odd integer) and 0 < C_f < 2*F_f. At
  (c, c', eta) = (2, 5, 1/3), n_* = 81 satisfies
  (5*log_2 6 + 1/2)/82 = 0.163717... <= 1/6 and
  log_2 log_2 B(2, 3, 1, 81) = 566.602462... < 567, while the rounding slope
  (4*alpha - 6 - 1/3) - 2*(3 - alpha)/d is strictly positive for all d >= 435.
  Hence for every depth d >= d_0 := max(435, 6 + ceil(log_2 M_0(2, 5, 1/3))) <= 2^567
  and all four constant-window letter pairs (c_d, c_e) in {0, 1}^2, both
  Display (4) (the least non-negative residue w_4 of K*T^(-1) mod S obeys
  w_4 > b*(H + 2)/T) and Display (5) (the least non-negative residue w_5 of
  (K/2^d)*(F_e*T)^(-1) mod (S/2^d) obeys w_5 > (F_d*H + C_d)/(2^d*T)) hold. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13649, L13677, L580, L611, L612, L613]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_proof|_proof]]: Complete proof of L13682: L580(a) radical-mantissa floor from L13653 and
L13649, effective L580(b) W-hop radical floor via L13677(c1) discharging
HEIGHT-CUTOFF, and explicit d_0 <= 2^567 for change-of-depth Displays (4)-(5).

[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence/_index|evidence/]]: Verification suite for L13682 checking exact E(3, 4, 1, 0) = 2^567,
r = 2 descent absorption, L13649 fixed-gap constant comparison, real-orbit
4-term hop identities and gcd(m 3^d, m') | (2^g - 1), W-hop L580(b)
bridges (W = 1..5), and change-of-depth n_* = 81, d >= 435, and M_0 guard.

***

## Significance and scope

Unconditionally, `L580` proved only qualitative finiteness of bounded-bank anchor hops (`L580(a)` and `L580(b)`), leaving `ESS-EFFECTIVE` Bridge 1 (`HEIGHT-CUTOFF`) on `L580`/`L612` and the change-of-depth congruence threshold `d_0` ineffective. Conditionally on `L13653` (and `L13649` for fixed-gap slices):

- **Polynomial-radical upgrade of `L580(a)` and `L580(b)`:** Replaces bounded-bank finiteness by explicit inequalities linear in `ln rad(6 m m')` (with zero intermediate-mantissa dependence on `W`-hop bridges via `L13677(c1)`), completely discharging `HEIGHT-CUTOFF`.
- **Explicit change-of-depth threshold `d_0 <= 2^567`:** Self-contained discharge of Displays (4)–(5) of [[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|change_of_depth]] Statement (iii) with exact `n_* = 81` and rounding cutoff `d >= 435`.
- **Honest scope:** Bridges 2 and 3 of `ESS-EFFECTIVE` (`MOVING-BANK` and `PD-TRANSFER`) remain open because `E_wt(2W + 1, 1)` grows double-exponentially in `W`, and an effective Spacing Lemma (deferred in Roadmap) is NOT claimed here.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] (Clause (c1)) supply the `r = 3` and `r = 2` Subspace calls in Clauses (a1) and (c) and the strictly-linear-in-`ln rad_T` weighted Evertse bound `E_wt(2W + 1, 1)` in Clause (b).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]] ([[../library/alpoge_2026_diophantine_statements/effective_mordell_sharp|library result page]]) supplies the sharper `3^(2^420)` fixed-gap and single-run-peak bound in Clause (a2).
- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]], [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]], [[theory/g1_tower/L612_low_low_hop_census/_index|L612]], and [[theory/g1_tower/L613_pair_uniform_census_rate/_index|L613]] supply the anchor-hop bridge identities, strict 2-adic valuation ladder, and low-low hop census framework.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13653` and `L13649` from `statements_only.tar.gz`, treated as proved for conditional research while their proofs remain unreleased. The deductions in this card survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653` and `L13649` are released and independently verified.
- [ ] **Effective Spacing Lemma (deferred — not claimed here):** Replacing the ineffective Corvaja–Zannier call in the change-of-depth Spacing Lemma (`m + sum_{i=1}^t 2^k x_{1,i} - sum_{i=1}^t x_{2,i} = 0 mod 3^(t*e)`) with `L13653` requires tracking the non-`{2, 3}`-unit leading term `m` (whose radical can reach `~ 2^(c*e + 1)` and cannot be absorbed into `T = {2, 3}`), handling both `y_0 = 0` and `y_0 != 0` descent branches down to `r = 1`.
