---
name: theory/g1_tower/L3727_ternary_graph_mass_cascade/source_tests
desc: Exact complete-return certificates, original bidisk residual schedules and a late same-source additive witness delimit the missing cumulative estimate.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3727_ternary_graph_mass_cascade/source_tests

These finite tests keep each displayed family at one positive ordinary
integer. They neither assume nor establish that any tested source is H1.
Their exact inputs and outputs are rechecked by the
[evidence](evidence/_index.md), including complete product support.

## Signed conditional payment across complete returns

Let L_k and L'_k be the two certificates in the proof, and
S_N=sum_k max(L_k,L'_k). Every row includes the full original prefix.
At source 65535, cuts 23 and 40 include successive complete returns.
Their exact rational certificates obey

    172/1000 < S_23 < 174/1000,
    181/1000 < S_40 < 182/1000,
    0 < S_40-S_23 < 9/1000.

The increase in the baseline is log(41/24)>1/2, so this certificate
does not pay the return. At source 9, the complete-return cuts satisfy

    194/1000 < S_11 < 196/1000,
    189/1000 < S_14 < 190/1000,
    S_14 < S_11.

Thus monotonicity of this certified payment is false even on one source.
The cubic correction improves some finite certificates without changing
that conclusion. The retained cases also include the initial odd-only
cut 16 at source 65535 and the distinct original graphs at sources
25 and 57, cut 4.

For an odd-only graph beginning at 2^D-1, the quadratic certificate
has the closed expression

    sum_k L_k=(8/9)sum_(L=2)^D (L-1)/(D+L-1)^2
      -> (8/9)(log 2-1/2).

At a nontrivial scale the remaining fibre of size L splits into a
singleton and L-1 points. Distinct timed two- and three-sums of the
affine slopes, as in
[[theory/g1_tower/L3721_timed_affine_source_grams/_proof|L3721]], give
B=L-1 and D_weighted=(L-1)(D+L-1); substitution gives the expression.
Its limit is the Riemann integral of x/(1+x)^2 on [0,1]. The same
binary calculation has coefficient one instead of 8/9. Exact replay
checks D=4,8,16,32,64. There is no automatic ternary advantage from
this moment relaxation, and no positive fixed payment per depth level.
This computation concerns the stated certificate on an odd-only prefix,
not every mixed correction on a larger graph.

## Full original bidisk residuals

On the original bidisk let A=I+M_F^*M_F and let P project to the
nonnegative time and spatial indices other than the origin. A polynomial
h with h(0,0)=1 has full projected gradient R=PAh. Put

    rho=||R||^2,       gamma=||R||^2+||RF||^2.

When R is nonzero, h_new=h-(rho/gamma)R preserves the origin and

    E(h_new)=E(h)-rho^2/gamma.                            (1)

Indeed <h,AR>=<PAh,R>=rho, and expansion of the complete quadratic
form proves (1). R retains every admissible spatial index, including
time-zero indices with positive spatial exponent. All rows of RF,
including the entire terminal region, enter gamma.

The retained schedules start at h=1, perform six steps at source 25
and six at source 57, both cut 4; carry one step at source 65535,
cut 23, into one additional step at cut 40; carry two steps at source
9, cut 11, into two at cut 14; and separately take two steps at
source 65535, cut 23. The same-source carried schedules have higher
energy after the new return even though each residual step saves energy
at its own cut. The source-65535 final product has 2204353 nonzero
monomials and reaches time degree 100; they are all charged by a
streaming complete-row computation. Integer coefficients and common
denominators reconstruct every multiplier exactly from the stated schedule.

At the six-step cut the coefficient of s^13 u^0 is nonzero for source
25 and zero for source 57, confirming the
[[theory/g1_tower/L3729_private_prime_word_realizers/graph_scope|original boundary distinction]].
This is not a comparison of their unrestricted infima.

The implicit version solves (I+tau B)v=-tau r, with B=PAP,
r=PAh and tau>0. Then

    E(h)-E(h+v)=2||v||^2/tau+<v,Bv>.

It is another exact optimizer identity, not an estimate of the cumulative
return cost. Across cuts one must retain
E_new(h_old)-E_old(h_old) as well as the full savings in (1).

## A sharper necessary additive budget

Let X=|F|^2 and S2=integral X^2. Time orthogonality gives integral X=N.
The function g(x)=log(1+x)/x, continuously extended at zero, equals
integral_0^1(1+tx)^(-1)dt and is convex. Jensen in the probability
measure X/N therefore proves

    M_N >= (N^2/S2)log(1+S2/N).                          (2)

By Parseval,

    S2=N^2+2sum_(p=1)^(N-1)sum_d c_(p,d)^2,
    c_(p,d)=#{t<N-p:x_(t+p)-x_t=d}.

Since S2>=N^2, a bound M_N<=C requires

    S2 >= N^2 log(N+1)/C.                                (3)

This strengthens the layer-cake estimate in
[[theory/g1_tower/L3715_lag_correlation_mass_bounds/_index|L3715]].
It is necessary, not sufficient; a successful upper argument could
prove it as a consequence rather than as a separate input.

At source 65535 and cuts 16,23,40, S2=2N^2-N. At source 9, cuts
11 and 14 have excesses 24 and 48 above that value, although S_N
decreases. Larger additive count does not pay the conditional estimate.

Let n be the least positive ternary realizer of the word
1^1 0 1^2 0 ... 1^60 0. The exact n is retained in the evidence;
it is independently reconstructed from the entire parity residue.
This n has 1890 bits. At cuts 90,350,1890 and 3782 it has distinct
states and S2=2N^2-N. The last cut is after twice the source bitlength,
at a complete return ending in an odd state of 2525 bits. In particular

    S2=28603266,
    M_3782 >= (3782/7563)log(7564).

Crossing this past-modulus threshold alone has not produced additional
timed additive quadruples. The finite lower bound does not contradict
a constant depending on n, and the continued word is not asserted H1.

The signed period-three and quinary period-seven controls at N=30
and 70 have S2=10050 and 60970. Their full periodic multiplier
energies remain eight and sixteen. The general joint-parity-cell
multiplicity bound in L3715 still applies, but it bounds counts above;
it does not supply the lower weighted payment required in (3).
