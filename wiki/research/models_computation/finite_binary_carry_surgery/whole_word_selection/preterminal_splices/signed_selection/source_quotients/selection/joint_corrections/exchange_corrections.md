---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/exchange_corrections
title: "Exchange corrections with the full source quotient"
desc: "Wronskian increments retain the old divisor but leave arithmetic, placement and final height coupled."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Exchange corrections with the full source quotient

***

For temporal binary words, F_W(x)=(A_W x+dS_W)/Q_W, with
A_W=3^(ones W), Q_W=2^(length W) and D_W=Q_W-A_W. Concatenation gives
S_uv=A_v S_u+Q_u S_v. Hence

    S_(PvuT)-S_(PuvT)=2^|P|*3^(ones T)*X(u,v),
    X(u,v)=D_v S_u-D_u S_v.                             (1)

If v is a complete clean winding of the actual source at boundary x_c,
then dS_v=D*x_c and the increment after multiplying by d is

    -2^|P|*3^(ones T)*D*(D_u x_c-dS_u).                 (2)

This uses the complete source label, not independent residue choices.
When D_prime=D H, a move (2) pays the old divisor and changes the exact
quotient modulo H. It does not itself solve the new cofactor condition.

An accepted unit output cannot retain a clean full source run: a retained
g-letter run forces 2^g to divide its nonzero integral starting difference,
whose magnitude is below M<Q. This concerns a final capped output.
It does not require every formal intermediate permutation to be capped.

## Sparse moves and the factor-five exception

The [[theory/models_computation/L12781_two_exchange_full_zero_barrier/_index|two-adjacent-exchange theorem]]
excludes the guarded full-zero supplier for all repeated lengths. Its
proof needs the source to be a full zero, not merely a congruent numerator
difference. General factors have the nonunit Wronskian (1), so remain
outside that theorem.

Both J=01 and K=11 can cross a segment v without changing S modulo D
exactly when

    S_v=2D_v (mod D),       5D_v=0 (mod D).             (3)

Indeed X(J,v)=2D_v-S_v and X(K,v)=5(D_v+S_v).
If gcd(D,5)=1, (3) forces D|D_v and D|S_v. If 5 divides D, it need
not: at D=5, v=J has D_v=1,S_v=2. Also X(J,K)=-15.
Thus the coprime qualification cannot be dropped. Paying this factor
still does not pay the other old factors or the new cofactor.

## Explicit native factor repair

Use offset d=233 and the complete source w=0000111111101, with phases

    14704,7352,3676,1838,919,1495,2359,3655,5599,8515,12889,19450,9725.

An interval triple (a,b,c) exchanges [a,b) with [b,c). From w^2,

    (2,15,20): 00001111111010000111111101
               ->00001110011111110100111101,
    (14,18,25): ->00001110011111001111011011.

The exact increments are

    4572288=2^2*3^5*4704,
    193708032=2^14*3*3941,
    total=198280320=1920*103271.

The output has D_prime=24062143, S=1716777104,
gcd(D_prime,S)=103271 and conductor D_prime/gcd(D_prime,S)=233.
Its native maximum is 16624<19450. The intermediate maximum is
287816762/14753>19450. This refutes a restriction requiring all formal
intermediates to respect the cap, while preserving the final-cap duty.

The candidate is not unit integral: its starting value is 16624/233 at
offset one. It also has no source-advancing J/K embedding from w at any
winding, as the complete finite word transducer verifies. The other
primitive word 00011110111011101101011001, of native maximum 15490,
does have such an embedding. An exchange path to a supplied word therefore
does not settle the simultaneous arithmetic and placement problem.

Rotate the displayed output to its minimum 1015. Its proper prefix is
U=1111100111101101100001110. The actual splice certificate is

    Delta=24062143, J=209581265530, h=8710,
    1501793762/177147<h<9725.

Its canonical native exponent is 21320004, endpoint exponent 21319979.
The canonical ordinary unit exponent is 18627459, endpoint 18627434.
The latter prefix maximum occurs at prefix 17 and equals

    (1594323*2^18627459-63527215693824)/5642219814912.

The checker uses exact modular logarithm lifting and symbolic peak
comparison; it does not expand this large power. Native cycle height
is not substituted for the canonical ordinary prefix cost.

The remaining repair must select the full-unit zero and its actual
source embedding jointly. Arbitrary exchange circuits are not excluded
by the sparse theorem; no source-dependent supplier for them is given.
