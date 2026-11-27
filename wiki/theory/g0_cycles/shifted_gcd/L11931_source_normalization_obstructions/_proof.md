---
name: theory/g0_cycles/shifted_gcd/L11931_source_normalization_obstructions/_proof
title: "Proof of actual-source limits of the block rank"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of actual-source limits of the block rank

***

Use the constants and rank R_C(y)=max(-y,0,y-C) of L11929. A complete
asymmetric context is a finite window with a marked source position. Its
future fixes the exact dyadic residue and its past fixes the ternary
residue, including the initial z=C modulo a condition. Write rho and M
for the least simultaneous residue and its product modulus. Qualification
at the original K=5C is the separate requirement 5z<M.

## Leaving the specified family

The L11927 physical source has past A and future 1111011011111000.
Reduce its original Z by five and follow every indicated original map,
writing z_i for its phases. The inputs at positions 4 through 7 are 01|10.
For the 01/10 family let

    p=3a^2, q=2b^2, J=ab, S_V=2b(a+b),
    y_i=((q-p)z_i-C*S_V)/J.

The exact retained witness has integral y_4>y_6>y_8>C. At positions
4,6,8 each z_i is the least source of its shifted complete asymmetric
context and satisfies 5z_i<M_i. This is a valid application of the rank.
The next two inputs are 11. The same formula gives an integer y_10 with

    y_10>y_8>C.

Both z_8 and z_10 are again their least complete-context sources and pass
the original-five endpoint bounds. Hence this particular rank increases
on a fully valid finite continuation. It does not have universal finite-path
scope. Since the context shape changes asymmetrically, this is not a
counterexample on the target's fixed-radius zero-source graph.

## Changing the normalization at a single source

A second exact witness is specified by the complete window and position

    window = 100110010001,       position = 2.

Take its least simultaneous residue at offset C. Its 5489-bit integer z is
retained in evidence/assets/paid_finite_source.json under the source-switching
argument; the checker recomputes it by the complete-context CRT and compares
the exact integer, not a checksum or a cached verdict. The source has
primitive offset C and sole scale one. Reconstructing

    Z=5z=2^17*(3^82*u+N),
    N=11839660693375499763094865902530833059878748532867040171455559530

gives positive u, u=2 modulo 243 and 5|u. Its future starts 01|10|01
and has a valid next input after these three blocks. At all four block
boundaries, z is the exact least source of the shifted full context and
5z<M. The rank strictly decreases there; its bit lengths are
5488,5487,5487,5487.

At the boundary after the first two blocks, both actual prefixes 01 and
010 are valid. Compare the families (01,10) and (001,010). Their full
constants are (D,J,S_V) and (Dprime,Jprime,S_Vprime), with D=q-p in
each case. The two separately valid finite-context lattices give integers

    y=(D*z-C*S_V)/J,
    yprime=(Dprime*z-C*S_Vprime)/Jprime.

The retained exact source satisfies yprime>y>C. Each normalization has
a valid subsequent step in its own family, on which its own rank decreases.
The endpoints for both choices retain their full contexts and 5z<M.
Thus gluing these local ranks without a transition charge is false.
Subtracting the two definitions gives the precise charge

    J*Jprime*(yprime-y)
      =(Dprime*J-D*Jprime)*z-C*(S_Vprime*J-S_V*Jprime).   (1)

In particular it has a term proportional to the unchanged source z;
keeping only an offset-proportional term loses information.

## A whole-cycle reference does not remove the constant case

There is also an exact conditional payment calculation. Suppose U is a
whole hypothetical ordinary cycle and V its adjacent-swap reference as in
L11929, so D=q-p divides C*S_U. Then its actual boundary has y=C,
where the strict rank is zero. Because S_U-S_V=J and gcd(J,D)=1,

    gcd(D,C*S_V)=gcd(D,C).

If p_V/q_V=C*S_V/D in lowest terms and z_U=C*S_U/D, then

    q_V*z_U-p_V=C*J/gcd(D,C) >= J.                     (2)

The full reference price is at least one lattice spacing, not a strict
saving. The retained checks verify (2) on 351 changed-offset ordinary
base cycles and odd scales, including five and seven. They do not assert
an ordinary base cycle at actual C.

These counterexamples settle the stated free-extension and free-switch
shortcuts. They do not prove that every source-conditioned transition
payment is impossible. An estimate that uses the fixed-radius endpoint
constraints to pay the height term of (1) remains unproved. The full
induced offsets, including a^2*K/[b*(3a-2b)], remain in every retained
physical calculation.
