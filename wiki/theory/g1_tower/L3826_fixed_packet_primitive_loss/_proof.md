---
name: theory/g1_tower/L3826_fixed_packet_primitive_loss/_proof
desc: "Fixed-dimensional primitive packet estimates retain their full gcd, true norm and nonvanishing hypotheses."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3826_fixed_packet_primitive_loss/_proof

***

## Published input and primitive specialization

The external premise is Evertse (1984), Theorem 2, printed page 228,
display (14), recorded on [[../library/evertse_1984_sums_of_s_units/_index|the source card]].
Use the number field Q, d coordinates (the source's n=d-1),
S_places={infinity,2,3} and T={2}. Its hypothesis requires every
nonempty coordinate subsum to be nonzero. For y_l=z_l/g, the ordinary
maximum norm is max_l |y_l| and max_l |y_l|_2=1 exactly. Also

    product_(l,v in S_places) |y_l|_v=product_l out(y_l),
    |sum_l y_l|_2=2^(-(N-beta)).

Substitution in that theorem and taking base-two logarithms proves
the first inequality, with c_d=max(0,-log2 C). This re-derives the
application; it does not reconstruct the published theorem's proof
or estimate its constants as d grows. Positive y_l have maximum at
most X/g<=X. For at most d summands, maximize the constants over
the finitely many possible term counts.

## Positive full-prefix packets

Write N=sum_i K_i. The source and first toll are the only odd
original leaves. If they belong to different positive packets,
those two packets remain odd, so beta=0. Put

    Lambda=log2 M+sum_i log2 C_i,
    F=sum_l log2 out(P_l/g)-Lambda.

The toll floor gives N-Lambda>=.049N-log2 M. The first inequality
gives F>=N-Lambda-epsilon log2 X-c_d, proving the claim.
If both odd leaves are in the same packet, beta must be retained;
its omitted-prefix clock cannot be spent for free.

Signed integer combinations whose coefficients have maximum absolute
value A satisfy max_l |z_l|<=A X. Thus log2 A=o(N) adds only o(N)
to the norm price, but does not prove the needed nonvanishing.
Rational combinations also pay their clearing denominators.

The tuple (1,-1,2^N) shows why the nonvanishing condition cannot be
omitted. Its apparent excess is N, but the zero pair cancels; the
remaining singleton has primitive binary clock zero. This is a
scoped obstruction to that unpaid extension, not a classification
of all bounded-dimensional moving forms or rational centers.

**Verification record.** This is an author-recorded proof, tier 0. Its external inputs and finite computational scope are explicit above. No independent review or solution of L527 is claimed.
