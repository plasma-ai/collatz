---
name: theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier/_proof
desc: "Proof of L8985."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier/_proof

***

Choose o maximal with 3^o<=2^u(m+1)(u+1). Then

    (m+1)(u+1)/3 < lambda=3^o/2^u <= (m+1)(u+1).

For large u, o<=u and lambda tends to infinity. Multiples of the fixed
integer 16*3^ell have spacing small compared with (B-A)lambda, so
choose such a positive multiple y in (A*lambda,B*lambda). Define
E=2^u*y-3^o*(m+1). Since A>Gamma_k>=m+1, E>0. The exact source
residue is m when 2^u>m. The chosen coefficient gives D>=0. Four odd
steps are literal because 16 divides y, and the resulting coefficient is

    (81/16)lambda > (27/16)(m+1)(u+1) > (m+1)(u+5)

for u>=5. Thus the new D is negative. The previous ell odd steps are
literal starting from shifted state y_pre=2^ell*y/3^ell. Their states
are positive integers and land at y; this uses both divisibilities of y.

Set L,b,C as in the statement. For large u, 0<b<L. Direct substitution
gives the exact carry composition and

    C/3^b=lambda_k*(y/lambda-Gamma_k).

This lies between two fixed positive constants. For a literal word with
L letters and b odd letters, switching adjacent 01 to 10 decreases its
carry by Q_prefix*P_suffix>0. Its extreme carries are consequently
2^L-2^b and 3^b*(2^(L-b)-1), attained at 1^b0^(L-b) and
0^(L-b)1^b respectively. Here 3^b/2^L is a fixed positive multiple
of lambda and tends to infinity; also b/L tends to log_3 2<1.
Hence the lower extreme divided by 3^b tends to zero and the upper
extreme divided by 3^b tends to infinity. This proves both inequalities
for large u, without making C a literal carry value.

The evidence checks exact instances (m,k,u,o,x,ell):

| m | k | u | o | x | ell |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 27 | 32 | 4096 | 2594 | 1261007 | 4 |
| 31 | 24 | 4096 | 2595 | 4243103 | 4 |
| 1 | 0 | 65536 | 41359 | 194399 | 4 |

Each uses (A,B)=(Gamma_k+1/8,Gamma_k+1/4). Their complete carries
are reconstructed from the displayed integers. The exact decoder rejects
them. In the first two it follows the true source for 50 and 38 letters
before rejecting, respectively; the third is rejected immediately.
