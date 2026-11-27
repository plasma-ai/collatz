---
name: theory/g1_tower/L3812_terminal_removal_source_price
desc: Exact terminal toll removal with a fixed nonpositive source center cannot give a cofinal fractional height saving.
tags: []
sources: []
id: L3812
statement: |
  Let 2^K_i m_(i+1)=3^D_i m_i+C_i be one infinite positive integer
  path, with positive integer exponents and all banks and tolls prime to six.
  Put M=m_0, N_t=sum K_i, S_t=sum D_i and U_t=2^N_t m_t/3^S_t.
  Fix a rational q0<=0 with M+q0>0. At any 1<=e<j compose the suffix
  as 2^L m_j=3^T m_e+B and take qj=-B/2^L. Clear both rational
  denominators and divide the resulting main term and nonzero residual
  by their full gcd, obtaining primitive residual Q. For reduced q=u/d,
  put H(q)=max(abs(u),d), let out(Q) remove all factors two and three
  from abs(Q), and put W=(M+1)H(q0)H(qj)out(Q).
  There exists c>0, depending on the fixed path and q0 but not e,j, such
  that W>=c 2^N_j. The proof also gives an exact residual formula and
  saturated-valuation prices for rational q0 allowed to vary. Fresh endpoint
  centers not equal to -B/2^L are outside this conclusion. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# theory/g1_tower/L3812_terminal_removal_source_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3812_terminal_removal_source_price/_proof|_proof]]: Exact terminal toll removal with a fixed nonpositive source center cannot give a cofinal fractional height saving.

***

The [proof](_proof.md) gives the exact statement at author standing. No independent review, formal verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/_index|The phase and center account]] places this result in the still-open whole-history argument. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/evidence/_index|finite evidence]] checks complete integer words and both rational prices without asserting an infinite realization.

## Roadmap

The stated finite or conditional result is closed at author standing. The whole-history supplier and arbitrary-length fixed-bank cycle bound remain open.
