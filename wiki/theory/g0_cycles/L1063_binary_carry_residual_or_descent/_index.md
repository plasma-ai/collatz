---
name: theory/g0_cycles/L1063_binary_carry_residual_or_descent
desc: "An adaptive three-coordinate full-conductor residual for binary carry decorations, with an admissible base-cycle descent in the remaining cases."
tags: []
sources: []
id: L1063
statement: |
  Let v=(e_0,...,e_(t-1)) have positive integer letters and
  e_(t-1)>=2. Set a=sum e_i, X=2^a, Y=3^t, r=rho(v),
  u=Y/X and c=r/X, and assume X>Y and c*(1-u)<=1.
  For any d>=1 and cyclic binary sequence b of length d, form w
  from d copies of v by adding b_(j+1)-b_j to the last letter
  of copy j. Put Delta=X^d-Y^d and let x_j be the rational odd
  cycle value at the start of copy j.
  If b_j=b_(j+1)=s and b_(j+2)=1-s, then
  R=2^s*x_j-2^(s+1)*x_(j+1)+2^(1-s)*x_(j+2)
  satisfies 0<abs(R)<c*(1-u)<=1, sign(R)=(-1)^s,
  and Delta*R is an odd integer. Thus w is not an integer cycle.
  Otherwise b is constant or alternating. In either case an
  integral cycle for w implies an integral cycle for v; if d>1,
  this is a strictly shorter admissible word. In the alternating
  case, orient b_0=0,b_1=1; then r/(X-Y)=(x_0+2*x_1)/3.
  If v_i=floor((i+1)a/t)-floor(ia/t), the decorated word w
  realizes an integer cycle if and only if a=2t and b is constant;
  its odd cycle is then the point 1. For this mechanical base,
  0<a*log(2)-t*log(3)<=3/t is sufficient for c*(1-u)<1.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1063_binary_carry_residual_or_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_proof|_proof]]: Local second differences, binary-pattern classification, exact integer descent, and the mechanical-word unit argument.

[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence/_index|evidence/]]: Exact binary-decoration, local-residual, mechanical-unit and admissible-descent checks, including perturbation and map controls.

***

The [proof](_proof.md) chooses its three coordinates from a local `001`
or `110` pattern. Its coefficients are $(1,-2,2)$ or $(2,-4,1)$;
their odd sum supplies nonvanishing over the original full conductor.
This is a bounded integer-coefficient certificate. It is not a claim
about three distinct coordinates with coefficients restricted to $\pm1$.

The only binary patterns without that local test are constant and
alternating. Their integer cycles descend to the actual admissible base
word. A unit-divisibility argument for mechanical words then handles
these cases completely, including why descent to the point 1 cannot
lift to a nonconstant decoration.

This extends the adaptive selection available in
[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_index|L1062's
two-period grid]] to every binary decoration of the specified base.
The proof is independent of L1062 and uses no denominator search or
Diophantine approximation theorem. The number of copies is unrestricted.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean proof is claimed. No decomposition of arbitrary cycle words into
these decorated copies is established. The remaining target implication
is stated in the [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed
carry argument]].

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1063_binary_carry_residual_or_descent/evidence/main.py
```

The checks include all binary decorations of lengths 1 through 10 on two
bases, a literal one-bit perturbation of a decorated grid, the mechanical
unit identity, the alternating descent identity, a failure without the
size bound, and the sign and multiplier controls. These checks support
the implementation and indexing; the proof establishes the unbounded
statement. No open obligation remains in this lemma.

## Roadmap

The stated binary carry-decoration certificate and descent are closed at author standing (tier 0; no independent review or Lean formalization). Decomposing arbitrary cycle words into decorated copies or extending coverage in [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|the signed carry sketch]] remains open.
