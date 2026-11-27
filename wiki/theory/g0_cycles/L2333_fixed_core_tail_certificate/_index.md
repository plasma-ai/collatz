---
name: theory/g0_cycles/L2333_fixed_core_tail_certificate
desc: "Each fixed normal exponent core admits only finitely many seed-return failures after an arbitrary tail of ones."
tags: []
sources: []
id: L2333
statement: |
  Let B=2^H, c=B-1, H>=3. Consider a normal signed excursion
  z_0=v>0, 0<3v<c, z_i=(3z_(i-1)-c)/2^alpha_i, with exact positive
  valuations, ending at z_m=-s<0 and alpha_m=ell>H. For the normal
  prefix beta of length m-1 and exponent total P, put N=3^m and
  R=sum_(i=0)^(m-1) 3^(m-1-i)*2^(alpha_1+...+alpha_i).
  Every failure s>v satisfies 2^H<R*(1+N/2^(P+1)).
  If beta=gamma followed by k ones, with a fixed finite positive exponent
  word gamma and any k>=0, there is an explicit computable M(gamma)
  given in the proof such that every failure has m<=M(gamma).
  Thus all failures for each fixed gamma can be decided by finitely many
  exact word cylinders, uniformly in H, k and the final exponent ell.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2333_fixed_core_tail_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2333_fixed_core_tail_certificate/_proof|_proof]]: Exact high-event cylinders and a rational minus-map reference give finite bounds on both tail length and height.

***

**Conventions.** The last exponent does not enter $R$. A normal step
uses $3z-c$ without a sign reversal; all states after the crossing seed
are negative. The result also applies to divisors $d\mid c$ by multiplying
both endpoints and all signed states by the odd integer $c/d$.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
integer argument; it assumes neither convergence of a Collatz map nor
finiteness of a seed orbit. It gives a bound for each fixed core, not a
bound uniform over cores. The finite applications in
[[theory/g0_cycles/L2334_uniform_seed_return_families/_index|L2334]] use exact executable base cases.

## Roadmap

The finite reduction is complete. Controlling the remaining cylinders
uniformly as the core varies is open in
[[theory/g0_cycles/L2332_seed_return_comparison/_index|the seed-return problem]].
