---
name: theory/g1_tower/L3805_adaptive_word_prefix_price/_proof
desc: Even adaptively chosen actual-word prefix centers pay essentially the entire binary clock with both endpoint heights and the full gcd retained.
tags: []
sources: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T12:50:00Z
---

# theory/g1_tower/L3805_adaptive_word_prefix_price/_proof

***

## Exact primitive direction

Fix e<j and write L=N_j-N_e, T=S_j-S_e, O=T+z_j-z_e and
t=v2(r_e). By L3804 the segment from r_e to r_j has L ordinary shortcut
letters and O odd letters. It includes the next selected odd run, so
O>=1 and L>t. The ordinary, unshifted positive toll is

```text
B_arc=2^L r_j-3^O r_e>0.
```

Its first odd letter occurs at position t and contributes
2^t 3^(O-1). All later contributions are nonnegative, so

```text
B_arc>=2^t 3^(O-1),  v2(B_arc)=t,  v3(B_arc)=0.          (4)
```

For the last valuation use r_j=-1 modulo 3 and O>=1. Clearing the two
rational denominators and dividing the complete gcd, as required by
L3798, gives

```text
P=3^O r_e/g, Q=B_arc/g,
g=gcd(r_e,B_arc)=gcd(r_e,2^L r_j).
```

Since r_e is prime to three and L>t,

```text
g=2^t gcd(r_e/2^t,r_j)<=2^t r_j.                       (5)
```

The residual Q is positive and prime to six. Its outside part is Q itself.
The terminal bank in (5) is essential: bounding g only by r_e discards a
charge needed for uniformity when the real sizes of the banks fall sharply.

## Both boundary prices

The fraction A_e has reduced numerator 2^N_e r_e and denominator
3^(S_e+z_e). Writing q0=A_e-M in lowest terms retains that denominator,
and its numerator differs by M times the denominator. Thus

```text
(M+1)H(q0)>=2^N_e r_e,   H(qj)=3^z_j.
```

Combining these with (4)--(5) yields

```text
W >= 2^N_e r_e 3^z_j 3^(O-1)/r_j
  = 2^N_j (U_e/U_j) 3^(z_j-1)
      * r_e/(r_e+1) * (r_j+1)/r_j
 >= (2/3)2^N_j U_e/U_j.                                (6)
```

The equality uses U_e/U_j=2^(-L)3^T m_e/m_j and
r_i+1=3^z_i m_i. The final bound uses z_j>=1 and r_e>=2.
It holds for every cut e separately, so a different cut at every endpoint
cannot evade it.

Under the additional floor hypotheses let E_j=log2(U_j/M). The edge
identity gives U_(i+1)/U_i=(1-delta_i)^(-1), where
0<delta_i=C_i/(2^K_i m_(i+1))<=2^(-.049K_i) tends to zero.
The increments of E_j tend to zero, hence E_j=o(j), and N_j/j tends to
infinity. In particular E_j=o(N_j). Since U_e>=M, (6) implies

```text
log2 W >= N_j-E_j-log2(3/2)=N_j-o(N_j),
```

excluding each fixed-fraction cofinal saving in this entire adaptive family.

## Controls and limitations

The exact finite test clears the global denominators independently for all
516 prefix/endpoint pairs in the regular, burst and two-even-letter families
through endpoints 8 and 16. It retains ternary bank phases and replays every
ordinary shortcut letter. Finite varying-source realizers support these
identities but are not infinite positive integer orbits.

The proof consumes positive ordinary tolls in (4), one original source in
the boundary price, and the terminal integer gcd in (5). It does not exclude
fresh noncanonical source/endpoint directions, proper bank-cofactor centers,
or other moving forms. No moving-target theorem is invoked, and no signed
or multiplier-five cycle exclusion is claimed.


**Verification scope.** Author-recorded proof. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|shared exact finite evidence]] checks the stated controls; it does not confer an independent tier.
