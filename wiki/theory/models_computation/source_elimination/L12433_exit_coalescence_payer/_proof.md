---
name: theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof
title: "Exit-coalescence payer for the fixed hard original: proof"
desc: "Literal source and donor prefixes, an exact 1165-letter affine identity after the exits, and the original price."
tags: []
sources: []
created: 2026-10-29T11:45:00Z
updated: 2026-10-29T11:45:00Z
---

# Exit-coalescence payer for the fixed hard original: proof

***

Write D=3^23, C0=452462283127 and T_W(x)=(3^o x+k_W)/2^l for a parity word
W of length l with o odd letters. Then k_empty=0, k_WE=k_W and
k_WO=3k_W+2^l. Fix j>=0 with j=j* modulo 2^1161.

## The source prefix

Put N0=181549864782. The family constant P=188286357654 equals 2*3^23. Since 3 divides
181549864782 and P, it divides N. The congruence 2^(N+36)=C0 modulo D holds
at j=0, as the evidence computes. The order of 2 modulo 3^23 divides P, so
the congruence holds for every j, and n=R-1 is a positive integer.
The same computation modulo 3D gives 2^(N0+36)=C0 modulo 3D and
2^P=1 modulo 3D. Thus n is divisible by 3, whereas R is not. The numerator
of n is odd and D is odd, so n is odd and R is even. This proves that R
is canonical throughout the stated family.
Modulo 2^40, n=-C0/D, so its first 34 parity letters are
W0=(OOE)^10 EOOO. This word has 23 O letters and constant
k_W0=C0-5*2^34. Hence T^34(n)=(2^(N+36)-C0+C0-5*2^34)/2^34=2^(N+2)-5.

For a>=3 and e>=0,

    2^a 3^e-5 -> 2^(a-1)3^(e+1)-7 -> 2^(a-2)3^(e+2)-10 -> 2^(a-3)3^(e+2)-5,

with parities odd, odd, even, because a-2>=1. Starting from a=N+2, e=0 and
taking N/3 such blocks reaches 4*3^(2N/3)-5 at clock 34+N. Two more odd
steps give 2*3^(2N/3+1)-7 and then y=3^A-10. So T^(N+36)(R-1)=y.

## The donor prefix

For 0<=k<F=A+63, the value 3^k 2^(F-k)-1 is odd and maps to
3^(k+1)2^(F-k-1)-1. Thus T^F(Q-1)=3^F-1. Q=2^F is even and not divisible
by 3. Since A+63=2N/3+65<=N-2 and D(R-2^(N-1))=2^(N-1)(2^37-D)+(D-C0)>0,
we have Q<2^(N-1)<R.

## The meeting after the exits

Let W_y and W_z be the first 1165 parity letters of y and z=3^F-1. They
depend only on y and z modulo 2^1165, hence on 3^A modulo 2^1165. The
multiplicative order of 3 modulo 2^1165 is 2^1163. Moreover
A(j)-A(j*)=4*3^22(j-j*), which is divisible by 2^1163 when 2^1161 divides
j-j*. So both words are the same for every j in the class. At j=j* they are
computed from the residues of the actual integers.

The words have o_y=649 and o_z=586 odd letters. Thus

    T^1165(y)=(3^(A+649)-10*3^649+k_y)/2^1165,
    T^1165(z)=(3^(A+63+586)-3^586+k_z)/2^1165.

The exponents agree, A+649=A+63+586, and the evidence verifies the exact
integer identity k_y-10*3^649=k_z-3^586. Therefore T^1165(y)=T^1165(z), and

    T^(N+1201)(R-1)=T^(A+1228)(Q-1).

Both literal words and the exact decimal constant K=k_y-10*3^649 are
retained in `evidence/assets/payer_words.json`. Thus the common endpoint is
exactly (3^(A+649)+K)/2^1165. The checker reconstructs the words from the
actual residues, recomputes both constants, and compares this witness.

The affine identity treats 3^A as a variable. Its words are literal on the
stated guard; no assertion of native words outside that guard is used.

## A short-clock comparison bound

The diagnostic exclusion of earlier meetings needs a size bound as well as
unequal affine data. For a length i word with a odd letters its physical
constant satisfies 0<=k<=3^i-2^i, by induction on the letters. Therefore a
suffix of length i<=H from 3^A-c, where 1<=c<=10, has form
(3^(A+a)+K)/2^i with |K|<=10*3^H.

Compare suffixes of lengths i,l<=H from 3^A-10 and 3^F-c, F>=1. Assume
A>=6H+10. Equality gives

    2^l*3^(A+a)-2^i*3^(F+b)=2^i*J-2^l*K,
    |2^i*J-2^l*K|<=20*6^H.

Put B=3^floor(A/2). If F+b>=floor(A/2), B divides the right side and
B>20*6^H, so that side is zero. Unique factorization then gives i=l,
A+a=F+b and K=J. Otherwise the left side is at least
3^A-2^H*3^(floor(A/2)-1)>B^2/2>20*6^H, which is impossible.
Here B>2^(H+1) and the displayed bounds follow directly from A>=6H+10.

Thus equality of affine data is necessary for these short-clock meetings.
It is not necessary for arbitrary concrete integers or unrestricted clocks.
For example T(1)=T(4)=2, although starting with b=a+3 gives the normalized
relation b_1=a_1/3+4/3 at that meeting.

## Remarks on scope

No earlier equal-clock meeting with this donor exists: A>=6*1200+10 and the
affine data differ at every clock below 1165. A two-track panel over
exit centers 1, 5, 7 and 10 and shifts -1100..1100 has its first merger at
clock 1165. This finite panel is not a classification of all cheaper
canonical entrances. It is a diagnostic, not a hypothesis of the statement.

The proof uses the ordinary positive source in the full divisor D, in the
literal words of the actual integers and in the exact equality of integer
constants. It uses no residue match, formal carry or rational shadow. The
3x-1 and 5x+1 controls have different affine letters. Their complete cycles
through 5, 17 and 13, 17 are replayed by the evidence, and no merger is
forced on them.
