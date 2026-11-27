---
name: theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound
desc: Resonant finite differences give coefficientwise lower divisors and a factorial gain,
  including the cofinal 5/48 quadratic lower rate at p=5.
tags: []
sources: []
id: L3050
statement: 'For the three-phase moments w_j and W_n defined on the common moments

  page, let a be odd and positive, d>=1, eta in {1,-1}, p>=5 prime with

  p not dividing a, m=ord_p(a/2), H=3m, epsilon=(-1)^(m+1), and assume

  2^H=epsilon mod p. Put s=min(v_p(a^m-2^m),v_p(2^H-epsilon)),

  c=s-1/(p-1), L(0)=0, and

  L(r)=max(0,v_p(r!)-floor(log_p r)+ceil(c floor(r/2))) for r>=1.

  With B the backward shift and b(r)=max(L(r),s floor(r/2)),

  (1-epsilon B^H)^r w_j belongs coefficientwise to p^{b(r)} Z_p[X]

  for every r>=0 and j>=rH. Consequently, for every n>=1,

  v_p(content_X W_n)>=min_{pi in S_n} sum_{i<n} b(floor(i/H)+floor(pi(i)/H)),

  and this lower bound is at least

  (s+1/(p-1))n^2/(2H)-O_{p,H,s}(n log(n+1)).

  In particular liminf_n v_5(content_X W_n(3/2,X))/n^2>=5/48.

  The same odd-prime valuations hold after X=-a^d M.

  [lower bounds only; no integer orbit assumed]'
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound

[[theory/g1_tower/three_phase_arithmetic/_index|..]]

[[theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/_proof|_proof]]: Gaussian Taylor coefficients and finite differences prove the resonant factorial content gain.

[[theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/elementary_bound|elementary_bound]]: Integral polynomial differences yield the elementary resonant content divisor.

[[theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/evidence/_index|evidence/]]: Executable exact finite checks supporting L3050, with coverage and limitations stated in the driver.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
p-adic Gaussian differences and their partial sums. The complementary
[elementary difference bound](elementary_bound.md) supplies s floor(r/2).
Neither bound is an equality or an upper bound on the content.

The [evidence](evidence/_index.md) checks both affine coefficients at finite
precision, including the multiplier-5 control. The proof supplies the
all-order quantifiers; the finite checks do not.

For fixed finitely many primes, these explicit lower divisors have quadratic
logarithmic growth. This does not bound the actual content at those primes.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/arithmetic_surplus|The arithmetic-surplus sketch states the remaining cofinal gap]].

## Roadmap

The stated lower bounds are closed at author standing. Exact nested-period
divisibility and the all-prime cubic surplus remain open in the linked sketch.
