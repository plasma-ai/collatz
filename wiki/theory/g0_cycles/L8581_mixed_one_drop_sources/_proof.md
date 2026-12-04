---
name: theory/g0_cycles/L8581_mixed_one_drop_sources/_proof
desc: "Literal mixed one-drop sources with a random closing exponent."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8581_mixed_one_drop_sources/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

Denote the mixed law by BOD; UOD retains its separate definition. Keep the same
upper convergent E/K, ell, M=(K-ell)/4 and

    k0=E-6M-(ell-1).

Choose independent fair bits tau_b, b=0,...,M-1. When tau_b=0 choose one of
the four permutations of 1113 uniformly and independently. When tau_b=1 use
1111. Append ell-1 ones and the closing exponent

    k=k0+2 sum_b tau_b.

The period and total exponent sum are exactly K and E for every draw. Thus
D=2^E-3^K and rho=3^K/2^E are deterministic. The cyclic numerator formula
constructs a positive literal rational orbit with its exact valuations.
Coprimality of E,K gives primitive period K as in L8569. All states are
odd 2-adic units with denominator prime to six; no relaxed orbit is used.

Block multipliers are 81/64 or 81/16, both at least 81/64. The interior
partial multipliers remain in [3/8,27/8]. Thus L8569's height occupation,
bounded return offset, growing minimum height b0 and maximum height O(K)
arguments apply with the same kind of absolute constants. In particular
k>=k0~(log2(3)-3/2)K. The UOD upper bound k<K/8 is false
for this law. For all cylinder arguments below use r<=k0 instead. The
cyclic multiplier rho and its bound rho>1/2 are unchanged.

Conditional on all tau bits, all complete blocks have fixed multipliers.
Each tau=0 block still has four independent affine constants. Its forward
map is (81x+beta)/64 with beta in {65,89,125,179}; a tau=1 block is
(81x+65)/16. Reverse signed virtual maps are (64a-beta)/81 and
(16a-65)/81. Their absolute-value invariant remains bounded by 179/17 at
block boundaries and by 64 inside a block.

For completeness, for cumulative exponents A_i put

    S=sum_(i=0)^(K-1) 3^(K-1-i)2^A_i,
    x0=S/(2^E-3^K), x_(i+1)=(3x_i+1)/2^e_i.

Composition gives xK=x0. The cyclic numerator has exactly one odd term;
the transition modulo three also shows each numerator prime to three.
Thus every exponent is the exact literal valuation. A shorter primitive
period would make a common divisor greater than one of E and K, impossible
for a convergent pair. This verifies literal positivity, integrality of the
valuation word, and primitive period separately from properness.

Writing P_i=3^i/2^A_i gives P_i*x0<=x_i<=P_i*x0/rho.
The full return offset is (rho/3) sum_i P_i^(-1). The lower block growth
81/64 and partial inverse bound 8/3 give x0(1-rho) in [1/6,64], uniformly
over the types. Hence xmin>=3x0/8 and the deterministic lower height
floor(log2(1/(16(1-rho)))) tends to infinity. The same product comparison
gives the width-W occupation bound 16W+128. Since D>=1, x0<=C*3^K;
the maximum height is O(K). None of these bounds assumes a logarithmic
estimate for the closing defect.

Subtracting the virtual recurrence gives

    x_i-a_i=2^(k+A_(i,K-1))*x0/3^(K-i).

Consequently, for an integer-coefficient form T=c0+sum c_i*x_i with
beta=c0+sum c_i*a_i=0, clear only powers of three to get
T=x0*2^k*M_int/3^r. A nonzero aligned form therefore has
N(T)=x0*strip23(M_int)>=x0; distinct aligned norms differ by at least 2x0.
The signed backward block maps, not their absolute-value inequalities,
have the negative beta signs displayed above.
