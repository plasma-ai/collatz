---
name: theory/models_computation/L11189_positive_common_twist_control
title: "A fixed positive integer with a smooth common twist"
desc: "Multiplying both exact exponential components by one positive integer twist preserves the local profile and strong log-concavity while forcing an integer original."
tags: []
sources: []
id: L11189
statement: |
  Let f_k=q^binom(k,2)r^E_k(c0*z0^k+c1*z1^k) be the complete
  quadratic source of L11178 on any binary tape epsilon. There are
  positive integers m_k prime to 6 with
  2^(10k+60)<=m_k<2^(10k+60)(1+6/2^21) such that
  f_k*=m_k*f_k has 2-adic sum S*=-(27M*+35)/(2^11/3^7),
  where M*=1895 if epsilon_0=0 and M*=8039 if epsilon_0=1.
  Every tail beginning at k has valuation
  a_k=10binom(k,2)+38k+E_k. Each f_k* has exactly the same
  binary and ternary valuations and denominator support as f_k.
  The real series of positive f_k* converges, h_k*=f_k*/q^binom(k,2)
  grows at most exponentially, and for every k>=1,
  (f_k*)^2/[(f_(k-1)*)(f_(k+1)*)]
  > (2187/512)(1+6/2^21)^(-2)>4.
  The same fixed-source induction can instead choose
  0<m_k<6*2^(10k+38+epsilon_(k+1)), without the smooth-ratio assertion.
status: proved
tier: 0
depends_on: [L11178, L11184]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:16:57Z
---

# A fixed positive integer with a smooth common twist

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11189_positive_common_twist_control/_proof|_proof]]: Residue lifts preserve both local valuations, while an exponential target interval controls the real ratios.

***

**Standing.** Author-recorded, tier 0. No real-rootedness or total
positivity theorem is used or inferred in this claim.

**Scope of the obstruction.** The control keeps the same two
exponential components with one common twist on both. It has positive
real deposits, the exact local source profile, only 2 and 3 in the
denominators, exponential real coefficient growth and the displayed
adjacent-term ratio. These shared inputs cannot by themselves imply
an affordable nonzero value at every positive integer original.

The extra multiplier has prime factors outside 2 and 3. In particular,
the actual twist r^E_k and its exact recurrence with coefficients
restricted by the binary tape are not retained. This is a distinction
available to a repair, not a theorem that every successful proof must
literally invoke unit support. A precise real growth rate or some other
unshared source property could also distinguish the families.

**How to verify.** Run

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part twist_controls
```

The evidence reconstructs both choices on four deterministic tapes,
and replays complete source pairs at n=12 for the two Thue controls.
Eight supplied independent directions in each control have primitive
pair (1,-1895), up to sign. They are supplied vectors, not certified
successive minima. The infinite sum equality uses the written induction.

## Roadmap

The control settles the stated shared-hypothesis shortcut. The
actual-source slab escape, contact and odd-coset height problems remain open.
