---
name: theory/g2_divergence/L4392_normalized_repeat_completion/_proof
title: "Proof: Later normalized pd repeats complete an existing odd class"
desc: "An actual later normalized repeat supplies an odd-source zero-evaluation companion, giving full odd-saturated membership conditional on one odd-next class."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Later normalized pd repeats complete an existing odd class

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

There is a general completion statement beyond the finite image table.
It uses actual original pd starts and one fixed seed, and does not assume
finite deposits. Its limitation is cost, not membership.

Fix m and h>=0. Far enough along an assumed divergent orbit, every residual
level needed at shifts 0,...,m+1 is available. At each eligible pd start
record the finite code

```text
(u_t^h,...,u_(t+m+1)^h;
 k_t-k_t,k_(t+1)-k_t,...,k_(t+m+1)-k_t).
```

There are at most U^(m+2)2^(m+1) codes, where U=3^(h+1)z_0:
the quotients are nonnegative integers below U and each modified-clock
increment is zero or one. Cofinality therefore gives two later original
pd starts j<T with identical codes, beyond any previously chosen bank.
The starts may be restricted to the cofinal bounded-depth pd subset if
desired. No claim about an ordinary-time occurrence rate is needed for
this existence argument.

For the enlarged alignment maximum, all their aligned rows agree through
shift m+1. Set zeta=e_T-e_j. It has sum zero, every such row value zero,
and every relevant innovation zero, including the next one. Its full
common-endpoint pair is

```text
(C,-z_0 C),
C=3^(h+k_T)-2^(T-j)3^(h+k_j).
```

C is nonzero and odd. The primitive pair is exactly (1,-z_0), up to
sign, and its evaluation is zero. This is a nonzero polynomial vanishing
at the fixed seed, not a complete-zero-pair direction. It can change A
while preserving the period N_0. It cannot be consumed on its own.

Now suppose an earlier finite pd bank already contains an odd-next vector
gamma at this order m. Extending gamma by zero preserves the zero
innovation equations and next parity: enlarging Omega rescales each
innovation by an odd power of three. Let its enlarged image be
(q_0,A_0), q_0 odd. The two vectors gamma,zeta have image determinant

```text
det[(q_0,A_0),(0,C)]=q_0 C,
```

which is odd. Hence the enlarged selected image has odd index in Z^2;
its odd saturation is the entire plane. [[theory/g2_divergence/L4390_selected_primitive_image/_index|L4390's primitive-image classification]] then applies:
**every nonzero-evaluation primitive integer pair of precision at most
T+m has an odd-next lift on this enlarged actual bank.** In particular
a surviving source and maximal possible primitive precision can always
be supplied after this enlargement, conditional on an original odd class.

This closes the unrestricted odd-saturated membership question at that
scope. It does not provide a coefficient budget, bound the odd clearing
multiplier, shorten the occurrence time, or make an ordinary prefix pair
violate the integer consumer. The bound on the number of possible codes
is already exponential in m, even before converting return count to
ordinary time. All lift multipliers and both complete coefficients must
still be charged. The theorem does not establish cofinal S1.

### Actual first test and the original-word control

On x_0=27, h=0,m=1, original global pd starts j=27 and T=46 have
states z_j=252 and z_T=2309. Their identical recorded code is

```text
quotients:       (28,14,21),
modified count: (0,0,1).
```

Their original parity words are, respectively, **110 and 001**. Thus
even on one ordinary positive integer orbit, with both actual global pd
labels checked, equal normalized windows and equal modified profiles do
not imply the same original parity word. The decoder's residue state
cannot be deleted. This is not an argument from an arbitrary formal code.

The old pd starts (3,4,5,6,7,9,11,14) admit an m=1 odd class.
The checker adds the companion and all intervening pd starts, rebuilds
the enlarged rows, and obtains the exact zero-evaluation primitive pair
(1,-28) for zeta. It then lifts an ordinary prefix pair at precision 47
through the resulting odd-index two-vector image. The complete odd gcd
equals the computed clearing multiplier; the final nonzero primitive
certificate has surplus below log_2(28).

This is a tested repair of the sourceful-membership link, and an exact
counterexample to a proposed original-word extraction. It is not the
unbounded-surplus theorem or the repetition/product hypothesis of L4386.
