---
name: theory/g2_divergence/L4391_fixed_source_surplus/_proof
title: "Proof: Complete surplus bound in a fixed source fiber"
desc: "Keeping a bounded source while adding source-null corrections forces surplus to zero in the stated regime; varying the source repairs only this limitation."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Complete surplus bound in a fixed source fiber

***

## Conventions

Use the positive shortcut map x odd ->(3x+1)/2, x even ->x/2, and z=x+1.
The prefix identity is 2^t z_t=3^O(t)z_0+E_t. Put P_t=3^O(t),
c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)), k_t=O(t)-ell_t.
At a common refinement h>=0 use J_t=ell_t-h in [0,O(t)],
M_t=3^J_t, r_t=z_t mod M_t, u_t=(z_t-r_t)/M_t.
Original pd means a suffix maximum of 3v_2(z_t)-2t over the whole future.
For finite horizon N put xi_N=z_0+c_N and f_t=(P_t/2^t)(c_N-c_t).
For selected starts align v_i(s)=3^(Omega_s-k_(t_i+s)+k_(t_i))u_(t_i+s),
where Omega_s is the maximum modified count on the stated start set.
The innovation row is delta_s=2v(s+1)-3^(Omega_(s+1)-Omega_s)v(s).
For a selected vector N_s=gamma.v(s), T=max starts,
A=sum gamma_i 3^(h+k_(t_i))2^(T-t_i), B=2^T N_0-z_0 A.
Full primitive division always uses gcd(A,B); zero evaluation is never
assigned a finite precision or consumed.

## Argument

The bounded-gap basis is useful inside a source fiber. The next attempt
was to choose a small initial sum-zero vector, keep its surviving source
A fixed, and solve the innovation rows by adding that basis. There is a
strict limitation on this version of the construction.

Suppose q is odd, S=T+m, A is a fixed nonzero odd integer and
B=2^S q-z_0 A. Put

```text
epsilon=(z_0-1)|A|/2^S.
```

If epsilon<1, every primitive pair in this fiber satisfies

```text
sigma <= -log_2(1-epsilon).                         (F1)
```

Proof: its full gcd is the odd number g=gcd(A,q), so precision is S.
The triangle inequality in the needed direction gives

```text
(|A|+|B|)/g
  >= 2^S |q|/g -(z_0-1)|A|/g
  >= 2^S -(z_0-1)|A|.
```

Dividing 2^S by this positive lower bound proves (F1), including the
entire odd content. This argument is specifically about a fixed source;
it is stronger than merely repeating the seed ceiling.

The same bound holds for an even nonzero source whenever its primitive
precision is positive: first divide the common two-part 2^v_2(A), and
both S and the logarithmic source scale decrease by v_2(A), leaving
epsilon unchanged. At primitive precision zero the surplus is at most
zero already.

For a uniformly bounded-l1 base vector gamma_0, the actual column bound
gives |A|/2^T<3^(h+1)||gamma_0||_1. Hence, if
m-h log_2(3) tends to infinity, (F1) tends to zero. Arbitrarily many
source-null corrections cannot turn this version of the construction
into an unbounded-surplus supplier. For a fixed positive surplus delta,
(F1) also shows the necessary source scale

```text
(z_0-1)|A|/2^(T+m) >= 1-2^(-delta).
```

The relevant source must vary with the selected order; preserving a
bounded initial source is not the intended remaining height problem.

This failure and the source-varying repair were tested on the **same**
positive seed x_0=27, using all 21 original pd starts below 40, with
T=37, h=0. At m=4,8,12,16 the image is exactly (1,0),(0,9).
The difference of the last two columns has fixed source
A_0=3^22=31381059609. It belongs to each selected image. The q=1
lift is an exact odd-next selector and attains equality in (F1).

The fixed-source precision is S and its exact primitive height is
2^S-27*3^22 in all four cases. The variable-source heights and all
integer lifts are recomputed by the evidence.

The seed ceiling is log_2(28). The variable-source
construction chooses the odd integer a near 2^(T+m)/28 minimizing
|a|+|2^(T+m)-28a|. Its full primitive pair is exactly
(a,2^(T+m)-28a), the ordinary prefix optimum in the unit-value,
odd-source slice.
In each displayed case an odd multiplier nine clears the image, the
resulting complete gcd is exactly nine, and primitive precision is T+m.
Every selector equation, original constant division and nonzero evaluation
was rebuilt. The returned coefficient norms are attained norms, not minima.

Thus varying the source repairs the fixed-fiber limitation, but this
particular repair gives ordinary prefix reconstruction. Neither (F1)
nor these tests rule out a new all-H2 estimate on varying-source selected
cosets. The exact missing input is still a bound across the changing
banks, with the same odd target, source scale and full content.
