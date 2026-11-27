---
name: theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_proof
title: Quadratic block comparison and exact survival entropy
desc: Conditional compositions give Schur bounds; exact one-step and paired killing give a common-path inverse profile for failure of joint mixing.
tags: []
sources: []
created: '2026-10-24T21:00:00Z'
updated: '2026-10-24T21:00:00Z'
---

# Quadratic block comparison and exact survival entropy

***

Fix n and a primitive xi modulo 3^n. Write e_q(x)=exp(2pi i x/q).
Every inverse power of two inside e_q is taken modulo q. The
independent letters have P(a=l)=2^(-l), l>=1, and A_j=sum_(i<=j)a_i.
Use Y_j=sum_(i<=j)3^(i-1)2^(-A_i) and

    c_j(A)=E[e_(3^n)(-xi Y_j)1_(A_j=A)],
    E_j=sum_A|c_j(A)|^2,    (Kv)(A)=sum_(l>=1)2^(-l)v(A-l).

Sequences are extended by zero to all Z.
The [[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|actual filter theorem supplies c_j=g_jKc_(j-1), monotonicity of E_j, and its terminal mixing criterion]].
All results below are author-recorded, with no independent review.

## Exact block comparisons

Consider a block of m letters after column j, with ambient conductor
N=n-j>=m and q=3^N. For a positive composition a of h into m parts, put

    R_m(a)=2^h Y_m(a)=sum_(i=1)^m 3^(i-1)2^(h-A_i),
    psi_(m,h)(t)=binom(h-1,m-1)^(-1) sum_(a: A_m=h) e(t R_m(a)),
    p_m(h)=binom(h-1,m-1)2^(-h),
    t_B=-xi 2^(-B)/q mod 1.

R_m is an ordinary positive integer; the first letter cancels from it.
Conditioned on h the geometric word law is exactly uniform on these
compositions. Affine concatenation therefore gives the exact block
operator, for any v in l2(Z),

    (T_m v)(B)=sum_(h>=m) p_m(h) psi_(m,h)(t_B) v(B-h).     (8.1)

For the actual reached vector, T_m c_j=c_(j+m). Notice that the
argument t_B of psi depends on the OUTPUT height, not on h. In the
original offset notation the frequency is xi 2^(-(B-h)); multiplying
Y_m=2^(-h)R_m cancels that h.

Define

    S_m(t)=sum_(h>=m) p_m(h)|psi_(m,h)(t)|^2,
    C_m(A)=sum_(h>=m) p_m(h)|psi_(m,h)(t_(A+h))|^2.

Both lie in [0,1]. Cauchy--Schwarz in two different ways proves

    |T_m v(B)|^2 <= S_m(t_B) (K^m |v|^2)(B),             (8.2)

    ||T_m v||_2^2 <= sum_A C_m(A)|v(A)|^2.                (8.3)

For (8.2), use the factors sqrt(p_m(h)) psi_(m,h)(t_B)
and sqrt(p_m(h))v(B-h). For (8.3), first use Jensen with
the probability weights p_m(h), then sum B and set A=B-h.
These are inequalities for the actual complex block operator. No
phase independence, stationarity of reached amplitudes, or density
bound for their normalized heights has been assumed.

## A four-letter weighted observation

At h=9 the four words with one 3 and three 2s have numerators

    175, 239, 287, 323.

Their successive differences are 64,48,36, and 64-2*48+36=4.
If z_i=e(t R_i), the character-product triangle inequality and
Cauchy--Schwarz give

    |1-e(4t)|^2 <= 6 sum_(i=1)^3 |z_(i+1)-z_i|^2.

The variance identity for their uniform mean gives a lower bound
|1-e(4t)|^2/96 on its deficit from modulus squared one. Their total
unconditional probability is 4*2^(-9)=1/128. Conditional variance,
partitioned into this packet and the other height-nine words, is
nonnegative on each part. Consequently

    1-S_4(t) >= |1-e(4t)|^2/12288.                       (8.4)

The same argument in (8.3), whose height-nine argument is t_(A+9),
proves the actual weighted loss

    E_j-E_(j+4)
      >= (1/12288) sum_A |c_j(A)|^2
           |1-e_q(-xi 2^(-(A+7)))|^2.                  (8.5)

It also gives the pointwise positive comparison

    |c_(j+4)(B)|^2
      <= [1-|1-e_q(-xi 2^(2-B))|^2/12288]
            (K^4 |c_j|^2)(B).                          (8.6)

The four-letter loss is therefore valid against the actual surviving
prefix. A positive lower bound for the weighted phase expression in
(8.5) remains unproved.

## The unmarked paired-height comparison

The same comparison has a simpler, stronger local form. For m=2,h=3
the words (1,2),(2,1) have numerators 7,5. Since p_2(3)=1/4,

    1-S_2(t) >= |1-e(2t)|^2/16.                         (8.7)

In particular, for every v,

    |T_2 v(B)|^2
      <= [1-|1-e_q(-xi 2^(1-B))|^2/16]
            (K^2 |v|^2)(B).                           (8.8)

Here the potential is imposed at **every** output height. It is not
conditioned on the realized pair sum being three. The mass p_2(3)
was integrated inside Cauchy--Schwarz before the positive comparison.
It would be invalid to impose this unmarked factor directly on each
original complex two-letter path; equation (8.8) is the proof that it
is valid for the quadratic comparison.

Let J=floor(n/2), let b_1,...,b_J be independent with
P(b=h)=(h-1)2^(-h), and B_i=sum_(r<=i)b_r. Define

    V_i=|1-e_(3^(n-2i+2))(-xi 2^(1-B_i))|^2,
    Z_n(xi)=E product_(i=1)^J (1-V_i/16).             (8.9)

Iterating (8.8) from c_0=delta_0 and summing the endpoint proves

    E_n <= E_(2J) <= Z_n(xi).                         (8.10)

This is an original paired-height-walk expectation at one actual
primitive frequency. It keeps the same decreasing conductors as Tao's
paired phases, while removing the b_i=3 mark from this sufficient
positive supplier. It does not identify the original walk with the
actual quadratic law.

A sufficient next input is now stated without a measure ambiguity:
for some delta,c>0, uniformly in n and primitive xi,

    P(sum_(i=1)^J V_i <= delta J) <= C exp(-cJ).        (UW)

Then Z_n<=C exp(-cJ)+exp(-delta J/16), so (8.10) and
L1168 give (H), uniformly in the size twist. Conversely, a positive
exponential bound on Z_n implies a version of (UW): because 0<=V<=4,

    V/16 <= -log(1-V/16) <= V/12,

and on sum V_i<=delta J the product is at least exp(-delta J/12).
This is equivalence of positive rates for this positive supplier,
not equivalence with the original joint Fourier estimate.

**Standing:** (8.1)--(8.10) and (UW)->(H) are **proved here,
author-recorded**. (UW) is **open, unknown**. No all-time phase lower
tail follows from the one-block loss. The same xi must be retained
through every column; maximizing separately in each column is not
an admissible replacement for that requirement.

## Exact killing and terminal conditioning

There is also an exact positive representation, distinct from the upper
bound above. Set r_j(A)=|c_j(A)|^2 and define

    k_j(A)=|Kc_(j-1)(A)|^2/(K r_(j-1))(A)

when the denominator is positive, and zero otherwise. Jensen gives
0<=k_j<=1, and unit modulus of g_j gives exactly

    r_j(A)=k_j(A)(K r_(j-1))(A).                       (9.1)

The k_j are deterministic functions of the actual reached complex
vectors and the same fixed xi. They are not an independently supplied
bound for those vectors.

Let P be the original independent geometric increment law on the full
height path A_0=0,...,A_n, and set w=product_j k_j(A_j). Iterating
(9.1) proves

    r_j(A)=E_P[1_(A_j=A) product_(i<=j) k_i(A_i)],
    E_n=E_P w>0.                                      (9.2)

Thus r_j/E_j is the height law conditioned on survival to j in this
killed chain. This representation is defined directly from the actual complex
amplitudes. It does not interpret the complex off-diagonal two-copy
expansion as positive.

For a single common path conditioned on survival to n define
dQ/dP=w/E_n. If

    h_j(A)=E_P[product_(i=j+1)^n k_i(A_i) | A_j=A],

then its j-th marginal is

    Q(A_j=A)=r_j(A)h_j(A)/E_n,                         (9.3)

which is in general different from r_j(A)/E_j. Terminal conditioning
cannot be omitted in a simultaneous path argument.

Put L_n=log(1/E_n) and ell=sum_j -log k_j(A_j). Zero weights have
Q-probability zero. The exact relative entropy identity is

    D(Q||P)+E_Q ell=L_n.                               (9.4)

Indeed log(dQ/dP)=L_n-ell. Integrability follows from
0<=-w log w<=1/e. Nonnegativity of relative entropy gives
0<=D(Q||P)<=L_n and 0<=E_Q ell<=L_n.

If (H) fails, L1168 supplies actual frequencies with L_n=o(n).
For those same frequencies, (9.2)--(9.4) produce a single actual
survival-conditioned path with both entropy cost and total expected
killing charge o(n). In particular every exponentially unlikely
original-walk event remains exponentially unlikely, since

    Q(F)<=exp(L_n)P(F).                                (9.5)

This is stronger path bookkeeping than unrelated one-column
marginals, but it does not preserve the local inverse-square-root
exit saving. More precisely the binary entropy inequality gives

    Q(F) log(1/P(F)) <= D(Q||P)+log 2.                 (9.6)

For P(F) polynomially small, the available L_n=o(n) is still too large.

The limitation is sharp for general killed chains: let all k_i be one
except k_j(A)=1_(A=2j). Then survival probability is
P(A_j=2j)=binom(2j-1,j-1)2^(-2j), of order j^(-1/2), while the
survival-conditioned probability of that event is one. Its entropy
cost is only of order log j. This is a counterexample to a generic
probability-preserving use of (9.1), **not** a claim that those killing
functions arise from the actual Syracuse phases.

Likewise, a proposed product of inverse-square-root exit costs only
charges sums of logarithms of crossing lengths to L_n. Growing
sublinear numbers of increasingly long crossings can still have a
sublinear total logarithmic charge. The [[theory/models_computation/tao_power_rate/L1173_composite_conductor_pinning/_index|fixed-description pinning bound is a comparison that does not eliminate that range]]. The missing input
is a linear total charge for the actual common-frequency family, or
an arithmetic budget that forces it.

**Standing:** (9.1)--(9.6) are **proved here, author-recorded**. The
representation repairs existence of a positive path measure; it
does not repair substitution of the unconditioned exit law into
W_j/E_j. An actual lower bound on its total killing/entropy cost is
**open**. No generic killed-chain example is a refutation of (O).

### A single actual path with small accumulated phase cost

Combining the two repairs gives more than their separate statements.
Regroup the exact quadratic evolution into two-letter blocks and put

    kappa_i(B)=r_(2i)(B)/(K^2 r_(2i-2))(B),            (9.7)

with value zero at zero denominator. Equations (8.8) and (9.7) give
the pointwise bound

    0<=kappa_i(B)<=1-V_i(B)/16,                       (9.8)

where V_i(B)=|1-e_(3^(n-2i+2))(-xi 2^(1-B))|^2.
The original paired-height walk killed by these kappa_i has exactly
r_(2i) as its surviving mass at each checkpoint. If n is odd, append
the final single-letter step with its exact killing function. Its
total surviving mass is E_n in either case.

Call the reference law P_2 and its terminal-conditioned law Q_2.
Regrouping defines a **different** killed path law; it need not be
the even-time marginal of the one-step law Q. Its terminal marginal
is nevertheless the actual r_n/E_n. The same entropy calculation,
with ell_2 the sum of all its killing charges, yields

    D(Q_2||P_2)+E_(Q_2) ell_2=L_n,
    D(Q_2||P_2)+(1/16)E_(Q_2) sum_i V_i(B_i)<=L_n.    (9.9)

The second inequality uses -log kappa_i>=V_i/16; the possible final
single-step charge is nonnegative. Thus actual failure of (H) supplies
one terminal-conditioned path measure, at the same primitive xi,
whose relative entropy and total expected unmarked phase cost are
both o(n). Its paired heights satisfy B_i=4i+o(n) uniformly in
probability, because original-walk exponential deviation bounds
transfer through Q_2(F)<=exp(L_n)P_2(F).

This is a simultaneous path consequence of the actual amplitudes,
not a selection of unrelated quadratic marginals. It does not
exclude that consequence. The arithmetic growing-chain problem
remains in exactly these common-frequency quiet paths.

An equivalent formulation of a sufficient positive input is an
entropy/occupation inequality: for every path law nu,

    D(nu||P_2)+(1/16)E_nu sum_i V_i >= c n            (EO)

uniformly in the primitive frequency, for some c>0 and large n.
It would imply E_n<=exp(-cn) by (9.9). Its relation to (UW) is
precise: if S=sum V_i, the elementary Gibbs identity gives

    inf_nu [D(nu||P_2)+E_nu S/16]
      =-log E_(P_2) exp(-S/16).                      (9.10)

To prove the identity, set dP_star/dP_2=exp(-S/16)/Z and subtract
D(nu||P_star); equality holds for nu=P_star. Positive exponential
decay of Z is equivalent to (UW), by splitting at delta J in one
direction and Markov's inequality in the other. No equivalence of
(EO) with (H) is asserted. The inverse-square-root pinning cost is
only logarithmic in this variational formulation, so it still
cannot prove (EO) without a new cumulative arithmetic estimate.

**Standing:** (9.7)--(9.10) and the necessary actual low-loss path
profile are **proved here, author-recorded**. (EO)/(UW) remains
**open, unknown**. This specifies the sufficient entropy input for combining arithmetic
pinning with reached energy.

## Controls and scope

Sign reversal conjugates the amplitudes and leaves every squared deficit
and killing function unchanged. The block and entropy algebra works at
base five as well, where positive joint exponential mixing is obstructed.
It therefore supplies no rate by itself. The outstanding observation
must use the actual base-three phase geometry. These are laws of finite
integer residue words, not assertions about each positive-integer orbit.
