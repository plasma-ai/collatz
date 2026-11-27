---
name: theory/models_computation/L7720_scalar_positive_product_obstruction/_proof
title: "Proof: scalar positive-product min-plus obstruction"
desc: "The head estimates and literal two-run families retain nonempty initial paths and exact integer guards."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:54:03Z
---

# Proof: scalar positive-product min-plus obstruction

***

Let U={n>=1:3 does not divide n}. Write mu for the free-path uniform
cost per digit. Nonnegative transitions bounded by C and a positive-product
word z give, for the free cost g and the first end-position tau(v) of z,

```text
g(uv)>=g(u)+g(v),
g(uv)<=g(u)+g(v)+C*tau(v).
```

When z is absent, set tau(v)=|v| and use an outgoing path. Thus
E g(U_l)<=mu*l<=E g(U_l)+C0 for a fixed C0, since the expected first
occurrence time is bounded. The
[[theory/models_computation/L7716_joint_radix_windows/derivation/concentration|min-plus head proof]]
applies uniformly from a specified incoming state: join through the first
occurrence of z, then follow an optimal free suffix. A nonempty seed
therefore suffices for that estimate; all finite initial costs are needed
only for the separate bounded-zero conclusion, which is not used here.
All final costs are finite, so a read-out path can end wherever the free
suffix ends. On a progression with log_b m=O(s), log_b N=H=L+O(s),
L=ceil(s^(5/4)), one has H(word)=mu*H+o_P(s), with the actual width H.

The same block estimate and the
[[theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails|exact periodic remainder counts]]
make the extremal cost rates on the ternary periods of 1/2^h, and the
binary periods of -1/3^o, tend to mu. Average every block offset, not one
fixed stride. For sufficiently large period parameter the positive word
occurs, so joining a fixed periodic segment costs a bounded amount for
that parameter. Reverse reading preserves the fixed-block law.

Let epsilon>0 be a uniform strict drop, supplied by the common rational
lattice of F. Generic large unit inputs and bounded mean finite-centre
valuations give mu'=mu+beta*log_2(3)>=0 in base three, and mu'=mu+beta>=0
in base two. Finite auxiliary-state coefficients preserve the valuation
mean bound.

For ternary reading choose o with p_o=-1-2^o/3^o outside the finite
centre set, and use the literal parity word 1^o 0 1^j 0^h. Put
k=o+1+j+h and J=o+j. Its source residue modulo 2^k agrees with p_o
to at least o+1+j bits. Source valuations are consequently bounded.
The target lies in -2^(-h) modulo 3^j, giving j prescribed periodic
trits. Source and target are affine images of one progression parameter;
a unit congruence is included and stripped before the head estimate.
Choose their free head scale L=ceil(j^(5/4)). Target head width loses
k*log_3(2) trits, while the target gains its j-trit periodic tail.
The target progression has odd difference 3^J, so its valuation means
are bounded. Markov's inequality also makes the endpoint budget terms
o_P(j). Select a common good integer by the head estimates and a finite
union bound. With theta=log_3(2), the resulting lower cost difference is

```text
F(target)-F(source)
  >= j*(rho_h^- - theta*mu + beta*(log_2(3)-1)) + o(j)-O(o+h).
```

The omitted o fixed tail digits cost O(o), and all constants may depend
on fixed o,h. Choose the source large enough that no step encounters one.
Strict payment gives difference at most -epsilon*k. First let j grow,
then h grow. Since rho_h^- tends to mu, this yields
(1-theta)*mu'<=-epsilon, contradicting mu'>=0.

For binary reading use 1^o 0 1^j and write n_0=2^o*t-1. The guard is
t=-3^(-o) modulo 2^(j+1), so the j long prescribed bits above the first
o bits belong to -1-1/3^o. After a fixed boundary bit this has the
periodic block laws of denominator 3^o. The free high source head has
L=ceil(j^(5/4)) bits. The endpoint progression has odd modulus
3^(o+j) and width logarithm L+(o+j)*log_2(3)+O(1), so the same head
estimate applies. The source head has only a fixed unit restriction.
At fixed o the source budgets are bounded; target budgets have bounded
mean. Using the upper periodic rate rho_o^+ and joining the head and
period by z gives

```text
F(source)-F(target)
  <= j*(rho_o^+ + beta - (mu+beta)*log_2(3)) + o(j)+O(o).
```

This estimate is valid in either reading direction. For a fixed sufficiently
large o, a periodic occurrence of z supplies the needed join; its fixed
cost vanishes after division by j. Strict payment forces the difference
to be at least epsilon*k. First let j grow, then o grow through values
avoiding the finite centre set. Thus
(1-log_2(3))*mu'>=epsilon, another contradiction.

Every block is carried by one ordinary positive integer. The successive
limits choose different finite witnesses; they do not claim one infinite
orbit or freely composable support transitions. A sparse system with a
dead outgoing column or an isolated fallback preventing a positive product
is not covered. Nor may an absent final path be assigned price zero.

## Verification record

Complete author-recorded argument, tier 0. Exact finite family, period and
boundary-control replays accompany it. The proof uses the in-tree joint
window estimate and its explicit derivation, with no new external theorem.
No independent review or Lean proof is held, and the finite replays do
not certify the universal asymptotic conclusion or the conjecture.
