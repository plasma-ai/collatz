---
name: theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_proof
desc: "Proof of L8997."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8997_original_source_repetition_toll/_proof

***

Let a=|U|, b=|V|, N=a+b and L=a+rb. At the actual entry x_a,
iteration of the affine period gives

    D*x_L+B_V=(P_V/Q_V)^r*(D*x_a+B_V).

Multiply by Q_U Q_V^r. Since P_V is odd and Q_U=2^a, the integer
R=D(P_U*m+B_U)+Q_U*B_V is divisible by 2^L. It is positive because
D>0, m>0 and the additive terms are nonnegative. Composition gives

    R=P_(UV)*m+B_(UV)-Q_V*(P_U*m+B_U),

whose last subtracted term is positive. This proves the stated bound.
Every prefix carry and admission is retained. If all prefixes through N
are coefficient live, then

    B_(UV)/P_(UV)=sum_(i<N, odd) 1/(3*lambda_i)<=N/3,
    m+N/3>2^L/3^(o_N).

For the code in the statement put A=1101 and B=1110. Their affine maps
are (27x+23)/16 and (27x+19)/16. Each block has three odd letters and
all its relative coefficient prefixes are at least one. The substitution
0 -> 01, 1 -> 10 and the initial symbols 011 show that for each
ell=2^k the code begins U V V with U,V each containing ell blocks.
Here N=8ell, L=12ell and P_(UV)=27^(2ell). The full normalized
carry is less than (23/27)*sum_(j>=0)(16/27)^j=23/11. Hence

    m+23/11 > (4096/729)^ell.

For agreement through H>=12 choose H/24<ell<=H/12, giving the stated
bound on H and excluding any one positive integer for the entire code.

For irrationality, suppose its 2-adic source is p/q in lowest terms,
q>0 odd. The integer

    R_q=D*(P_U*p+B_U*q)+Q_U*B_V*q

is divisible by 2^L and has absolute value less than
27^(2ell)*(|p|+(23/11)q). It cannot be zero: zero makes T_V fix the
value after U, so the literal code becomes U V^infinity. Thue-Morse is
not eventually periodic. Indeed t_(2j)=t_j and t_(2j+1)=1-t_j reduce
an eventual even period by two; an odd period 2h+1 forces
t_(j+h)=t_(j+h+1) eventually, hence constancy, contrary to those identities.
Replacing its symbols by distinct fixed-length blocks preserves
nonperiodicity. Thus |R_q|>=2^L for every ell, which contradicts
(4096/729)^ell<|p|+(23/11)q as ell tends to infinity.

At the negative native-three cycle with source -5 and period 110 the
numerator is zero. At the positive native 3x-1 reflected cycle it is also
zero. Native five gives blocks (125x+43)/16 and (125x+31)/16, and
the source factor is 4096/15625<1; this argument gives no corresponding
exclusion there. These are material sign and multiplier restrictions.
