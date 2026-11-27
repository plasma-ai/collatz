---
name: theory/g0_cycles/L11654_prime_power_lag_admission/_proof
desc: "Exact argument and scope of L11654."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11654_prime_power_lag_admission/_proof

***

Use the [[theory/g0_cycles/L11649_two_clock_lag_interpolation/_index|literal lag rule]]
and its full prime-power admission criterion. Extend prefixes to all integer
indices by S_(j+K)=S_j+A, and source phases periodically.

If p does not divide D, the exact target fixed point dC(f)/D is p-integral.
The reduced row denominator is N, so the phase-difference criterion gives
the assertion. This also covers p=3 without inverting 3.

Otherwise p>=5. Since p^k divides 2^g-1, modulo p^k the ratio
delta_j/delta_(j-t) equals rho at either clock level. Multiplying every
literal source edge by 3^(-j-1)2^S_j gives

    y_(j+1)-y_j=d delta_j,
    Phi_(j+1)-Phi_j=d(delta_j-rho delta_(j-t))=0.

Also rho y_(j-t)=3^(-j)2^S_j X_(j-t). Thus Phi_j is a unit times
X_j-X_(j-t), proving the single-congruence equivalence at the entire p^k.
Summing the y-walk from -t to 0 gives

    Phi_0=(1-rho)X_0+rho*d*sum_(j=-t)^(-1)delta_j.

If 1-rho is a unit this is the displayed residue equation. If it is a
nonzero nonunit, retain this equation rather than dividing by its residue.

For the automatic case p^k|D makes delta and y K-periodic modulo p^k.
Resonance also makes delta t-periodic, hence h-periodic for h=gcd(t,K).
Closure implies d(K/h) times one h-block sum is zero. Since p does not
divide K/h, d times that block sum vanishes; the t-window sum is a multiple
of it. Consequently Phi_0=0. No assumption that d is a unit is needed.

The [[theory/g0_cycles/L11656_unbounded_resonant_lag_failure/_index|five-lap family]]
shows that the period-divisibility guard is necessary for this implication.
This argument uses the actual integer source X_0. A unit-forcing rational
source with uncancelled p in its denominator does not provide that residue.
No clock or residue supplier for all ordinary words is asserted.
