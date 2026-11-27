---
name: theory/spine_potential/L8978_critical_weak_moment/_proof
desc: "A critical weak fourth-moment decays polynomially and bounds each exact parity window by a Lorentz norm. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8978_critical_weak_moment/_proof

***

**Verification.** Author-recorded argument only. Finite executable checks do not replace its universal reasoning.

The first t parity bits on a complete dyadic block have the uniform
Bernoulli law. Hence F_t is exactly the normalized weak-l4 norm of
lambda_t^(1/4), and its fourth power is the displayed binomial maximum.
The exact fourth moment is one, so F_t^4<=1.

For k<=5t/8, bound the binomial tail by 2^t. Its expression is at
most (243/256)^(t/8)<=exp(-13t/2048)<=9/sqrt(t), by maximizing
sqrt(t)exp(-13t/2048). For k>=5t/8, successive binomial coefficients
in the tail have ratio at most (t-k)/(k+1); their sum is at most
4 binom(t,k). The resulting expression is at most four times the
maximum mass of Binomial(t,3/4). A Fourier coefficient has magnitude
at most (1/(2*pi))integral_(-pi)^pi |1/4+(3/4)e^(i theta)|^t d theta.
The squared modulus is 1-(3/4)sin^2(theta/2). Use 1-u<=exp(-u)
and sin(|theta|/2)>=|theta|/pi, then extend the Gaussian integral
to the real line. The result is sqrt(2*pi/(3t)); four times that
is less than 9/sqrt(t). This proves the bound for all t.

On B_H every length-t parity word occurs 2^(H-t) times. The ith
largest multiplier is at most F_t(2^H/i)^(1/4). Rearrangement
proves the Lorentz inequality. If its concentration ratio is at
most C for all actual A_L on all sufficiently large bands, the
window drift ratio is at most sqrt(3)C H^(-1/8), so it is uniformly
less than one after increasing the fixed core. L8973 then implies
L529. Summing the partial-window bounds gives O(H^(7/8)), not a
uniform payment of the full reward.

For native five the analogous fourth power is at least
(3/2)^t/(t+1), since the maximum weighted binomial mass is at
least the average of the t+1 masses, whose sum is (3/2)^t.
For native minus the parity estimate is shared, but L8973's
pointwise core payment fails.
