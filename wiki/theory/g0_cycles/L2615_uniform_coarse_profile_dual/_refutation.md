---
name: theory/g0_cycles/L2615_uniform_coarse_profile_dual/_refutation
desc: The uniform coarse-cost profile certificate supplier is refuted by one exact dyadic 70-vertex cycle.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2615_uniform_coarse_profile_dual/_refutation

***

## Exact compact counterprofile

Use [[theory/g0_cycles/L2614_literal_unit_profile_dual/_index|L2614's graph, filters and dual]].
The word has 70 entries. Its first 49 entries are 1+b_j, 0<=j<49,
where b_j is bit j (least significant first) of 532095612691849;
these are followed by twenty entries 1 and one entry 17. Its sum is 112
and its prefix sum before the final row is 95. Define

    D=2^112-3^70=2689141353541586027214924343134247,
    B=12002372216045676301528981900573919,
    m=118110682985673654660602656,  d=2^m,  M=12d.

B is computed by B<-3B+2^prefix along the word, starting at zero.
The explicit exponent satisfies the following modular identity:

    2^m = -B*(12*2^95)^(-1) mod D.                       (POWER)

The evidence checks POWER by modular exponentiation. No factorization,
primality or discrete-log assumption is required and 2^m is never expanded.

Put N_0=B, 2^e_i*N_(i+1)=3N_i+D, s_i=sum_(j<i)e_j, and

    V_i=3^i*2^(95-s_i),       H_i=(N_i+M*V_i)/D.

All N_i and V_i are small explicit integers reconstructed from the word.
The exact closed rows are AN=D*1 and AV=D*e_69, hence
AH=1+M*e_69. POWER and invertibility of 2 modulo odd D make every
H_i integral. The N_i and D are odd, making H_i odd. Modulo three
every row has forcing one, so all endpoints are nonmultiples of three.

The reconstructed coefficients satisfy

    max V=V_69=834385168331080533771857328695283,
    max N=N_69=524390747320061780869326500249227192307,
    D-3 max V=185985848548344425899352357048398>0.

Already with M0=12*2^512 one has M0*min(V)>7D,
M0>max(N)-min(N), and M0*(D-3max(V))>3max(N); all V_i are distinct.
Since m>512 these inequalities prove min(H)>7, distinctness, and
max(H)=H_69<M/3=4d. Native rows have the required rise/fall direction;
the final exponent 17 falls from the maximum to H_0. All exponents
are less than t=m+2, so their exact 2-adic valuations force them to be
the least graph labels.

This is one connected simple graph cycle of length 70 with Kmin=2
and Kmax>=70. Its sorted rank excesses are nonnegative integers with
sum (max(H)-(2K+1))/2<2d. But its coarse cost is exactly

    112-(8/5)*70-sum_i 1/(2H_i) = -sum_i 1/(2H_i) < 0.

The actual cycle passes both necessary filters. For any beta and p,
duality gives U>=70, strictly if beta>0. Hence U<Kmin is impossible.

## Why the target is not refuted

The literal-unit rational solution of these exponents is Y=N/D.
Every H_i-Y_i=M*V_i/D is positive. The profile therefore fails the
full unit-source floor comparison Y>=H. Its integer rows have one
positive carry M; they are not all literal-unit rows. No ordinary
Collatz cycle, nor a failure of rational propagation, has been produced.

The obstruction is a fixed per-vertex error 8/5-log_2(3) accumulated
over the word. No potential coefficients can repair a cost which is
already negative on an admitted connected profile. A summable approximation
to the exact unit logarithm rejects this entire positive-carry family;
its uniform certificate supplier remains a separate open statement.
