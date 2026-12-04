---
name: theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope/_proof
desc: |
  L12659: Author argument at its exact native and conditional scope.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope/_proof

***

The complete proof is the section below. Its scope is in
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential|the terminal carry envelope]].
Exchanging adjacent10 to01 preserves final Z and increases R by Z/3.
Putting all zeros first thus maximizes R at fixed(H,w), giving the
displayed geometric-sum envelope. Subadditivity of the alpha power
and the count guard bound the three weighted terms by Hth powers of

    3^(363/1280)/mu<989/1000,
    3^(363/1280)2^(18/1280)/mu<999/1000,
    3^(341/1280)2^(40/1280)/mu<124/125.

Their exact rational comparisons imply both conclusions.
The proof is for a word and its starting positive coordinates; the
rearranged upper-bound word is not claimed to be its actual continuation.

That research page gives an actual positive-integer forced-step counterexample
to a universal9/16 cutoff and a native example with g_p<0<g_Y.
The first is not asserted to lie in the two-block core.

**Verification record.** Author-recorded argument and exact finite checks; no independent review. This page holds the complete argument. The linked mathematical pages keep the qualifications.

## A full-carry envelope

Use the
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|native terminal moments and original-source carry]].
Set alpha=1/32, s=33/64, q=3^s and mu=(1+q)/2. For any actual
proper word of length H with w ones, starting at R_0,Z_0>0,

    M_H/M_0=q^w/mu^H,  Z_H=Z_0 2^H/3^w,
    R_H<=R_0+Z_0 2^(H-w)[1-(2/3)^w].              (ENV)

Exchange adjacent bits10 to01. Both orders end with the same Z, while01
adds an extra Z/3 to R. Subsequent equal suffixes preserve that R
difference. Moving all zeros first maximizes R at fixed(H,w), and a
geometric sum gives (ENV). Reordering only supplies an upper bound; it
is not asserted to be the original's actual continuation.

For 0<alpha<1, (u+v)^alpha<=u^alpha+v^alpha. Hence

    Y_H/M_0 <= (q^w/mu^H) R_0^alpha
      +Z_0^alpha(q^w/mu^H)
         [2^(alpha(H-w))+6000*2^(alpha H)3^(-alpha w)].

If H>=1 and20w<=11H, the three products increase with w and are bounded
by the Hth powers of

    A=3^(363/1280)/mu                   <989/1000,
    B=3^(363/1280)2^(18/1280)/mu         <999/1000,
    C=3^(341/1280)2^(40/1280)/mu         <124/125.

Raising to1280 and using outward rational bounds for q certifies these
comparisons. Therefore

    M_H <(989/1000)^H M_0,
    Y_H <=max(A^H,B^H/6000+C^H)Y_0
         <(5953/6000)Y_0<Y_0.                     (LOW)

The last strict bound uses A<989/1000 and
B^H/6000+C^H<1/6000+124/125. Every admitted native original in
this region supplies terminal capacity in both modes, at any height and
in either first family, with its original x retained throughout.
