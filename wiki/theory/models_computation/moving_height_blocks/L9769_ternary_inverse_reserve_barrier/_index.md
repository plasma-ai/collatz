---
name: theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier
desc: |
  L9769: Native binary words resist every fixed incoming reserve on a matching ternary divisibility class, and resist v3(x)+4 when v3(x)>=6.
tags: []
sources: []
id: L9769
statement: |
  Let S(n)=(3n+1)/2^v2(3n+1) on positive odd integers, with 1 absorbing, and let m_D(y) be the least positive odd source reaching y in at most D odd edges. Suppose a positive odd x follows a nonempty native concatenation of M0=(1,2,1,1,2) and M1=(1,1,2,1,2), with T total odd edges and endpoint y. Write r=v3(x), and b(r)=r for r<6 and b(r)=r+4 for r>=6. Then m_(T+b(r))(y)=x. Consequently m_(T+q)(y)=x whenever 0<=q<=r, and m_(T_j+b(r))(B^j(x))=x at every actual moving-height boundary lying inside the given prefix, where T_j is its cumulative odd-edge count and the original source x is unchanged.
status: proved
tier: 0
depends_on: [L9764]
created: 2026-10-28T18:00:00Z
updated: 2026-10-28T18:01:05Z
---

# theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier/_proof|_proof]]: Divisibility transfers the excess inverse word to the positive carry; a small integral ancestor and the absorbing orbit of 1 exclude payment.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
algebraic. Its only finite input is the displayed six-source table,
which is checked by the literal odd trajectories printed there.
No infinite positive-integer binary path or D16 counterexample is asserted.

**Dependency role.**
[[theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_index|L9764 supplies the native equal-depth pair invariant and the bound C/3^T<=287/115]].
The new step retains the original source's divisibility when the
incoming path extends beyond the reference depth.

**Scope.** Every fixed reserve q has unbounded positive native families
with 3^q dividing x on which it cannot pay while the orbit remains in
the binary language. Even the source-dependent reserve v3(x)+4 fails
there when v3(x)>=6. Finite native words have arbitrarily large lifts;
they are not infinite or fixed-boundary-horizon witnesses.

## Roadmap

The stated obstruction is proved at author-recorded standing.
[[research/moving_height_block_potential/native_selection|Uniform native selection]]
still needs payment after escape, an escape theorem, or a reserve
construction outside the stated bounds. None is supplied here.
