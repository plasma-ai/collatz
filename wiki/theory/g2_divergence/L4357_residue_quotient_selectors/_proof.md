---
name: theory/g2_divergence/L4357_residue_quotient_selectors/_proof
title: "Proof: Fixed residue quotients and their primitive comparison"
desc: "Fixed ternary residue levels retain cofinal algebraic selectors; matched interlevel forms have the same primitive image, while near-maximal levels erase the values."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:20:00Z
---

# Proof: Fixed residue quotients and their primitive comparison

***

## Fixed levels and decoding

Since M divides P_t, the ordinary integer prefix identity implies
`r_t=z_t mod M`. Both `P_t/M` and `(E_t-2^t r_t)/M` are integers.
Substitute `z_t=M u_t+r_t` in the shortcut identity to obtain

```text
d_t=(3^epsilon_t r_t+1-epsilon_t-2r_(t+1))/M,
2u_(t+1)=3^epsilon_t u_t+d_t,
epsilon_t=1-r_t-(u_t mod 2) mod 2.
```

The state r_t and output bit y_t=u_t mod 2 uniquely determine
epsilon_t and `r_(t+1)=(3^epsilon_t r_t+1-epsilon_t)/2 mod M`.
If y is eventually L-periodic, the M*L state/phase pairs force
eventual periodicity of the original tape. Conversely, periodic
epsilon makes the residue state eventually periodic by the same
finite-state argument, and the decoder then gives periodic y.

A divergent positive orbit has no eventually periodic parity tape:
on a periodic tail the unique 2-adic seed of that tape is the rational
fixed point of its affine period map, so its actual orbit is periodic.
The standard leading-Hankel argument and odd-minor integral lift in
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 apply to the quotient rows]]
`(y_s,...,y_(n+s),1)` modulo two. This supplies cofinal nonzero
forward selected values at each fixed a. It says nothing about their
height or about adding arbitrary backward equations.

## Adjacent levels

The canonical residues give `r^(a+1)=r^a+3^a e` with e in {0,1,2}.
Keep the common original multiplier clock and set

```text
D_s=sum_i gamma_i lambda_(i,s)e_(t_i+s)+mu_a-3mu_(a+1).
N_s^a=3N_s^(a+1)+D_s,
delta_s^a=3delta_s^(a+1)+2D_(s+1)-P_s D_s.
```

The stated choice of mu_a gives D_0=0 as a polynomial identity in
the original seed, not only as an evaluation. Thus its complete
integer source pair is exactly three times the higher-level pair.
For a nonzero pair their full primitive reductions coincide. Their
dyadic precisions agree because multiplication by three is odd.
If both first m defect banks vanish, the last displayed recurrence
forces D_0=...=D_m=0. These are additional digit-annihilation equations;
one cannot transfer kernel membership merely by dividing by three.

## The near-maximal-level trap

There are infinitely many odd steps: an eventually all-even positive
integer orbit is impossible. Iteration of the prefix recurrence gives

```text
z_t/3^O(t)=z_0/2^t
  +sum_(j<t,epsilon_j=0) 2^(j-t)3^(-O(j)).
```

For fixed J the terms with j<J tend to zero; the remaining geometric
sum is bounded above by `3^(-O(J))`. Taking J to infinity proves that
the displayed ratio tends to zero. For every fixed b, eventually
`0<z_t<3^(O(t)-b)`. At that available level the canonical residue is
z_t itself and the quotient is zero. Divergence does not prevent this
loss of a nonzero value. A finite-state selector at each fixed level
therefore supplies no selector uniform in rapidly growing levels.

The formulas have literal counterparts for the quinary and signed
controls and for V after its branch decoder is changed. These
comparisons are coding identities, not a multiplier-three exclusion.
