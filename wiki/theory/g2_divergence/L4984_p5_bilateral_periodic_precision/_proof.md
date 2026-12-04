---
name: theory/g2_divergence/L4984_p5_bilateral_periodic_precision/_proof
title: 'Proof of guarded bilateral periodic precision'
desc: |
  Both endpoint identities preserve the periodic phase and the ordinary integer norm.
tags: []
sources: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:45:00Z
---

# Proof of guarded bilateral periodic precision

***

For `f_d(z)=(3^d z+2^d)/2^(d+1)` and any nonempty period V, let `f_V(z)=(3^k z+c)/2^L`,
`Delta=3^k-2^L>0`, and `rho=-c/Delta`. The inverse maps g_2,g_3 preserve [-4,-8/11] and are strict real contractions. Their composition therefore gives
`rho in [-4,-8/11]` and Delta prime to six. All rotations have the same
Delta, and their periodic points have denominator dividing Delta. None of
this needs V primitive.

Suppose a positive integer z has a matched forward window F of cost L_F,
and a matched actual past P of odd count k_P, phased to this periodic orbit.
Writing the endpoints as z_F and y, and the corresponding periodic endpoints
as rho_F and rho_P, gives

```text
z_F-rho_F = (3^k_F/2^L_F)(z-rho),
z-rho = (3^k_P/2^L_P)(y-rho_P).
```

Thus `N=Delta(z-rho)=Delta*z+c` is a positive integer,
`v_2(N)>=L_F`, and `v_3(N)>=k_P`. The three-adic step follows because
`Delta*y-Delta*rho_P` is integral and `2^L_P` is a three-adic unit.
The rotations in the second identity are essential.

If the forward endpoint is retained in D, then both z_F and rho_F belong to
`4 Z_2`, so `v_2(N)>=L_F+2`. Therefore the guarded version is

```text
4 * 2^L_F * 3^k_P <= Delta(z-rho) < 3^k (z+4).       (PA)
```

Without that terminal guard only the unstrengthened inequality is asserted.
The last strict inequality uses `Delta<3^k` and `z-rho<=z+4`; it does not
use the false strict inequality `z-rho<z+4` at the all-two period.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|finite CRT checks]] construct every period of one through five letters, including
nonprimitive periods, with one through four repetitions, both terminal depths,
and every cut/phase. They check 11312 marked cases for multipliers three and
five, retaining the quinary shifted lattice. All pass (PA). The signed all-two
cycle has z=4, rho=4, N=0. Its valuations are not finite and (PA)'s positive
nonzero conclusion is inapplicable; the cycle is not excluded.
