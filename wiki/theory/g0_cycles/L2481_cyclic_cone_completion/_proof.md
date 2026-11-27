---
name: theory/g0_cycles/L2481_cyclic_cone_completion/_proof
desc: >-
  A closed weighted slope identity proves localization and eventual
  affine-cone completion without producing a new comparison value.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2481_cyclic_cone_completion/_proof

Let a_i=3/2^e_i. Unfolding the K terms from phase i and comparing
with the unfolding from i+1 gives

```text
A_i = a_i A_(i+1) + (1-rho)c_i.
```

Indeed the c_i term has slope one from i, whereas its copy at the end
of the unfolding from i+1 has slope rho after multiplication by a_i.
Every other term has the same slope in both expressions.

Put h_i=A_i/(1-rho), t_i=h_i y_i and w_i=1/(3y_i+1).
Multiply the recurrence by y_i and use the literal unit row:

```text
t_i-t_(i+1) = c_i y_i - h_(i+1)/2^e_i,
x = sum_i h_(i+1)/2^e_i = sum_i w_i t_(i+1),
product_i(1-w_i) = rho.
```

The sum telescopes because incoming and outgoing occurrences have exactly
the same shared values. The product telescopes since
1-w_i=3y_i/(2^e_i y_(i+1)). Thus 0<w_i<1 and
sum_i w_i>=1-product_i(1-w_i)=1-rho. This last inequality is
the elementary finite product bound, obtained by induction.

If x>0, the positive weighted identity forces some t_i>0 and hence
some A_i>0. If all A_i>0, choose a phase minimizing t_i. Then
x>=t_i sum_j w_j>=(1-rho)t_i=A_i y_i, so B_i>=0.

Otherwise, along the cyclic list there is a positive-to-nonpositive
crossing h_i>0,h_(i+1)<=0. Its recurrence gives
0<h_i<=c_i, so c_i>0. Consequently
x>=(1-rho) max_(c_j>0)c_j y_j implies x>=A_i y_i,
again yielding a cone rotation. These cases exhaust the possibilities.
For a nonzero ternary vector, no A_i vanishes by the unique smallest
dyadic valuation in its prefix slope; at a crossing h_i<c_i strictly.

Finally choose any phase with A_i>0. The
[[theory/g0_cycles/L2480_selective_lap_cone/_index|full-lap operator of L2480]]
gives, after t common delays,

```text
A_i(t) = rho^t A_i,
B_i(t) = x-rho^t A_i y_i.
```

Since 0<rho<1, some integer t has rho^t A_i y_i<=x.
The original coefficients are unchanged and all occurrences belong to
one delayed actual lap. The result is conditional on x>0. If x=0,
B_i(t)=-A_i(t)y_i excludes A_i(t)>0,B_i(t)>=0 at every t.

This proof is author-recorded. No bound of two laps, no subunit value,
and no supplier from exact zeros follows. The
[[theory/g0_cycles/L2482_universal_two_lap_placement/_index|two-lap placement
counterexample]] demonstrates why an eventual result cannot be silently
made uniform at that bound.
