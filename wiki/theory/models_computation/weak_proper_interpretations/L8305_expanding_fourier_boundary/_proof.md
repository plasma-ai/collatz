---
name: theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_proof
desc: "Explicit Fourier decay and invertibility control the arithmetic boundary; suffix averaging restricts the Perron radius."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_proof

Standing: conditional author derivation. The additional Fourier decay is not
proved from residue-span blindness or from an ordinary Perron eigenvalue.
The regime 1<rho<=2 remains open after this repair.

Let B_0,B_1 be invertible on the actual homogeneous reached space V. Suppose there is
a positive definite quadratic form Q on V with

    (B_0^T Q B_0+B_1^T Q B_1)/2=rho Q,       rho>1.          (1)

The proposed readout q must be comparable to Q on V. A positive definite
inhomogeneous squared norm can be made positive definite on its homogeneous
space by adding a constant; this does not change any weak inequality. A
general singular PSD readout does not satisfy this assumption automatically.

For an odd C and a nonzero k modulo C define

    L(theta)(Z)=(B_0^T Z B_0+exp(i theta)B_1^T Z B_1)/(2rho).

The extra hypothesis is

    L(2pi k 2^(K-1)/C)...L(2pi k/C)(Q) -> 0                (2)

for every such C,k. Only C=3^o is needed. The phases are periodic, so a
sufficient finite condition at a fixed C is that each corresponding cycle
operator has spectral radius <1 on the subspace it reaches from Q. Requiring
that on the entire matrix space is stronger and can be used as a first test.

Fourier inversion of the pullback forms shows that, for a uniform K-bit word
w with operator P_w,

    rho^(-K) E[ P_w^T Q P_w 1_(w=r mod C)] -> Q/C.          (3)

As in the reverse-walk proof, write n'=Cm+d=(C+h)2^K+w. Its carry h is a
permutation of the residue w mod C apart from finitely many boundary inputs.
Those boundary terms are negligible under invertibility. Choose kappa>0 with
B_b^T Q B_b >= kappa Q for both b. Equation (1) then gives

    B_b^T Q B_b <= (2rho-kappa) Q,
    ||P_w||_Q^2 <= (2rho-kappa)^K.

Each exceptional input has probability 2^(-K), so its normalized contribution
is O_(C,d)((1-kappa/(2rho))^K), not the unweighted per-word norm. This also
controls removal of its mass from the residue classes in (3). Consequently

    rho^(-K) E_m Q(X(Cm+d))
       -> (1/C) sum_(t=C)^(2C-1) Q(X(t)).

The robust lower-limit estimate needed for the spectral consumer follows:

    liminf_(K->infinity) rho^(-K) E_m q(Cm+d)
       >= c C^(log2 rho),                                  (4)

where c>0 is independent of the actual suffix's C=3^o and d. The limiting
expression in question is

    (1/C) sum_(t=C)^(2C-1) Q(X(t)).                         (5)

It has the lower bound c_0 C^(log2 rho), uniformly in C. The interval contains
an aligned dyadic block of size at least C/4. Its actual fixed top prefix has
at most three digits after the leading one. Its conditional mean under (1)
is rho^k Q(X(prefix)). The finitely many such prefix values have a positive minimum: the seed is nonzero, each digit map is invertible on V, and Q is positive definite there. The block weight is at
least 1/4 and k>=log2 C-2. This proves the claimed lower bound.

Using the proved actual-offset bound (4), weak AST and (1) force

    ||P_B||^2 >= c_1 rho^(o(B) log2 3)

for every finite suffix B, with c_1 uniform in B. For a periodic digit word u of a rational residue whose shortcut parity
sequence has limiting odd density a, take suffix lengths through multiples
of the digit and parity periods. Fixed initial and final factors have bounded
norm, and polynomial Jordan factors disappear after taking roots. The
necessary periodic inequality is

    spectral_radius(P_u)^(2/|u|) >= rho^(a log2 3).

For a climbing parity pattern a log2 3>1. This is only a necessary rate
bound; it supplies neither the Fourier hypothesis nor the weak inequalities.

Also, averaging over all j-bit suffixes and using (1) to bound the averaged
operator norm by a constant times rho^j gives

    rho >= (1+rho^(log2 3))/2.

For rho>1 this forces rho<=2. It does not contradict 1<rho<=2, and no
inference from the periodic rates to a common conformal layer is proved.


## Scope and controls

Every source average telescopes actual positive integer segments with fixed
suffix and actual prefix. The carry computation retains the true top state
X(C+h). The exponent comparison excludes a proposed representation only;
no growing family of starts is treated as a divergent trajectory. The rule
3x+1 supplies the multiplier C=3^o and the parity-residue bijection. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Their
analogues for another arithmetic map must be proved separately; bounded
3x-1 and 5x+1 cycles are compatible with weak properness.
