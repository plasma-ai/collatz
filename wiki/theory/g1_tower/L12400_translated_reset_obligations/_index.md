---
name: theory/g1_tower/L12400_translated_reset_obligations
desc: Full past-reset translation and future divided derivatives identify exact clean-window losses.
tags: []
sources: []
id: L12400
statement: |
  For q=243/64, alpha1=512/6561 and alpha2=128/2187, let
  v_0(C)=2C and v_n=q^n v_(n-1)+(4+epsilon_n/2)alpha1^n-3alpha2^n.
  Let C_epsilon be its formal two-adic seed. For epsilon_n the indicator
  of powers of two and M a positive power of two, put
  c_M=(1/4)sum_(k<=M, k a power of two)alpha1^k q^(-k(k+1)/2).
  On M<=n<2M, v_n^epsilon(C)=v_n^0(C+c_M). Moreover
  C_epsilon+c_M=C_0-t_M, with v3(c_M)=-8M-5M(M+1)/2 and
  v2(t_M)=12M^2+24M-2. For h=M/2 and M=8,16,32, the primitive
  polynomials of det(v_(M+i+j)) have respectively complete bit margins
  -148,-996,-6061 at C_epsilon. In the translated primitive base
  polynomial, the complete ternary coefficient minima are -56,-356,-2299,
  attained in its constant coefficient by original powers 1,2,4.
  The minimum strict divided-derivative margins are 29,-263,-2636;
  the latter two give actual binary value losses 263 and 2636.
  These are finite failures of the stated clean windows, not an all-order
  obstruction or a proof about an actual positive H1 orbit.
status: proved
tier: 0
depends_on: [L12399]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T05:08:16Z
---

# theory/g1_tower/L12400_translated_reset_obligations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12400_translated_reset_obligations/_proof|_proof]]: Unrolling the forced recurrence gives both reset prices; complete exact coefficients certify the three finite failures.

***

Author-recorded, with no independent or formal verification claim. The
exact argument is in [_proof.md](_proof.md). No whole-L527 conclusion follows.

**Dependency roles.** [[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399 supplies the base recurrence, moment seed and the formal H1 swap family]]. The translated obligations here are recomputed in the original coordinate.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|nonstationary selection sketch]] states the role of this
result and the remaining arbitrary-H1 supplier. Its
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|evidence owner]] gives the complete replay domain.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/main.py`.

## Roadmap

The stated result is closed at author scope. The linked sketch keeps
adaptive original-source selection and its nonvanishing/content prices open.
