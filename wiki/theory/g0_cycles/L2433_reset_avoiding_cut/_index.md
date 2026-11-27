---
name: theory/g0_cycles/L2433_reset_avoiding_cut
desc: "A cut outside the reset arcs removes every reset wrap from a positive ordinary cycle with defect below log2, while retaining its full normalization clocks."
tags: []
sources: []
id: L2433
statement: |
  Let one positive ordinary odd Collatz cycle have odd period K,
  total exponent A, minimum m, maximum X and defect
  0<Lambda=A log2-K log3<log2. At consecutive descent states
  x_i=1 mod4 put v_i=3(x_i+1)/2,
  q_i=v2(v_i-1), s_i=v2((v_i-1)/2^q_i+1),
  t_i=((v_i-1)/2^q_i+1)/2^s_i.
  There is a real B>max v_i such that the unique normalized
  U_i=2^a_i v_i in [B,2B), with a_i nonnegative integers, have
  Y_i=U_i+2^a_i(2^q_i-1) in [B,2B). Exactly s_i rows of
  F_B(u)=3u/2 below 4B/3 and 3u/4 otherwise take Y_i to U_(i+1),
  preserving all incident equations and integrality.
  If E_i is their total denominator exponent and alpha=log_2(3/2),
  then E_i=a_i+q_i+s_i-a_(i+1) and
  q_i=D_i+a_(i+1)-a_i with D_i=E_i-s_i in
  {floor(s_i alpha),ceil(s_i alpha)}.
  For R=max a_i-min a_i, one also has
  X+1<(4/3)2^R(m+1)^(8/5).
status: proved
tier: 0
depends_on: [L2917]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:15:43Z
---

# theory/g0_cycles/L2433_reset_avoiding_cut

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2433_reset_avoiding_cut/_proof|_proof]]: The reset product, a cut outside all reset arcs, exact normalized clock transport, and a height comparison retaining clock range.

[[theory/g0_cycles/L2433_reset_avoiding_cut/evidence/_index|evidence/]]: Exact cut construction, normalized integral rows, full clock equations and rational height controls.

[[theory/g0_cycles/L2433_reset_avoiding_cut/limits|limits]]: Complete clock labels, ordinary aliases, rational height controls and the missing restrictions after the reset wrap is removed.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) chooses
one cut for the whole closed ordinary source. The [evidence](evidence/_index.md)
checks the operation exactly on the fixed ordinary cycle, ordinary paths,
and rational closed controls. It does not provide a nontrivial integer cycle.

This specializes the complete physical correspondence of
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|L2917]] by allowing
the normalization cut to depend on the closed source. It removes the
reset wrap label but retains an unbounded clock word. The cut need not
be a prescribed power-of-two scale. No context count from a fixed-cut
graph is transferred without a new proof.

The [limits and controls](limits.md) distinguish the physical exponent
encoding from a complete affine context in the normalized graph. The
height estimate still depends exponentially on R. This is a coordinate
lemma, not a polynomial height bound or a cycle exclusion.

## Roadmap

The operation and its height comparison are proved under the stated
small-defect hypothesis. A sufficient full-language restriction and an
ordinary-source bound on the clock range remain open. They belong to the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]]; no strictly weaker keystone classification is asserted.
