---
name: theory/spine_potential/paid_excursion/L12967_local_phase_stall_charge/_refutation
title: "L12967: A local phase charge pays every finite source stall"
desc: "A local phase charge pays every finite source stall."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12967: A local phase charge pays every finite source stall

***

## A fully paid finite native counterexample

The word W=111110 has rational native cycle x*=-211/179 and offset
t*=32/179. Its period multiplier is 243/64. Set

    m=(2^183-211)/179
     =68491420820821848418250146464818287536033033393680543.

Since 2^183=32 mod 179, m is an integer and
m-x*=2^183/179. The two rational 2-adic inputs therefore have the
same first 183 parities. All corresponding states from m are
ordinary positive integers. Choose Gamma=m+1+32/179, so the offsets
follow the periodic rational pattern through the complete endpoint.
Every offset is strictly in (0,3/2), and every coefficient is live.

The bit length of m is 176. At times 176 and 182, exact calculation
gives the same t=72/179, the same x mod 2=1, and the same normalized
current cylinder J=(0,9/16). The initial cylinder is not unchanged:
it shrinks by 64/243, which the evidence retains explicitly.
The factor m^2/2^n falls by 64. Thus for b=1 any positive V_m of
the specified arguments has identical endpoint values and cannot
satisfy the claimed monotonicity over those six zero-bit steps.

## Every fixed binary precision has the same obstruction

Choose k>=5, s=k+1, D=3^k-2^(k+1), A=D+2^k, with D>2^(s+b).
The cycle for (1^k0)^infinity is -A/D. Since D is odd, there are
arbitrarily large N with 2^N=2^k mod D. The positive integer
m=(2^N-A)/D admits the first N cycle letters. Its bit length u is
at most N-s-b; choose N large enough that u>=s.

After the first full period the current cylinder is (0,1/4),
and each later full period maps its retained subinterval onto that
same interval. At matching intermediate phases the current cylinders
therefore also agree. Thus at u and u+s the offset and normalized
current cylinder repeat.
The ordinary states differ from their rational cycle states by
quantities of 2-adic valuations N-u and N-u-s, hence have the same
residue modulo 2^b. The source remains m while m^2/2^n falls by
2^s. This contradicts the proposed positive local charge for each b.

## Scope and attempted repair

These are finite native records with every terminal offset paid.
The original changes across the family. They do not refute an
eventual source-dependent estimate restricted to infinite survivors,
nor the open EC or quadratic-separation suppliers.

The current height Z=x+1+t=Gamma lambda grows by 243/64 in the
explicit six-step record. A compensator Z^a can repair the local
inequality only if (243/64)^a>=64. Its resulting endpoint price is
unbounded unless separately paid at the original. Normalizing by
lambda replaces Z by the constant Gamma and removes the repair.
Inverse powers of the initial cylinder width have the same price.
