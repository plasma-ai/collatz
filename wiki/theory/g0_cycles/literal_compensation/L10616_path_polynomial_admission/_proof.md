---
name: theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission/_proof
desc: "A path-polynomial multiple transfers full native admission at coprime counts, but need not decrease primitive-period/maximum rank."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission/_proof

***

For abs(D)=1 the forcing claim is immediate. Otherwise choose
uK+vA=1 and put tau=2^u m^v modulo abs(D). Both bases are units.
Using 2^A=m^K gives tau^K=2 and tau^A=m. Hence

    C(w) = tau^(min n_i) P_w(tau) mod abs(D).

The exponents n_i have distinct residues modulo K because gcd(K,A)=1.
After normalization they still represent every residue. Therefore P_w
is divisible by Phi=1+t+...+t^(K-1), since modulo t^K-1 it equals
Phi. Also (tau-1)Phi(tau)=tau^K-1=1 modulo abs(D), so Phi(tau)
is a unit, not a source of forced determinant cancellation.

If P_f=P_e Q, the evaluation identity gives C(f)=u_0 C(e)Q(tau)
modulo abs(D), with u_0 a unit. Thus gcd(abs(D),C(e)) divides C(f),
which is exactly g(f)|g(e). This includes negative D and multiplier
five; no multiplier-three distinction enters the argument.

At counts(3,7), m=5, D=3, the words have

    e=(1,3,3), P_e=1+t^2+t^4, x=(17,43,27);
    f=(1,1,5), P_f=1+t^4+t^8, y=(13,33,83).

The polynomial quotient is t^4-t^2+1. Every displayed phase is an
ordinary positive integer and both words have primitive period three.
Their maxima show that admission transfer alone does not lower the
fixed rank. A theorem forcing a distinct useful multiple is still missing.
Finite checks cover the exact domain described by the evidence contract;
the divisibility proof does not rely on that sample.
