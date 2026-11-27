---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/controls
title: "Failures of source-forgetting scale payment and the amortized repair"
desc: "Complete full-pd sources refute finite contraction rules, while persistent late mass forces a permanent source charge and a paid first-moment budget."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:15:10Z
---

# Failures of source-forgetting scale payment and the amortized repair

***

The scale-contraction tests use the scale-closed original-source bank, successor cost w_r and paid cutoff J of [[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820]]. The separate long-window parity test below specifies its full coherent space. All finite quantities are rational; all shallow predicates on completed sources use their complete eventual periodic histories. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|executable evidence]] reconstructs every witness without numerical quadrature.

## A resolution margin is not a contraction

Two candidate finite inequalities are

    P0: w_r<=(3/4)w_(r-1)+epsilon_N,
    P1: w_r<=(3/4)w_(r-1)+2^(-r)+epsilon_N,
    epsilon_N=3(n+1)(3/4)^N.                            (3)

The allowance is deliberately generous compared with the sufficient exact-grid height margin. It is not a proved error bound for these optimized values.

P0 is false on the complete source 27 at the full shallow cut N=64, r=1. Through r=3 its bank is constant-only, and

    (w_0,w_1,w_2,w_3)=(64/65,16/17,4/5,1/2),
    w_1-(3/4)w_0=224/1105>1/5,
    epsilon_64=84(3/4)^64<1/100000.

P1 is false on the complete source n=2081751768559 at the full shallow cut N=511, r=3. Its banks at r=2 and r=3 are constant-only, and

    w_2=511/527,  w_3=511/575,
    w_3-(3/4)w_2=195713/1212100,
    w_3-(3/4)w_2-1/8=88401/2424200>1/32,
    epsilon_511<10^(-40).

Full shallow cuts 508, 509 and 513 give the same strict failure. Cut 512 is a useful prefix control but is not full pd and is not substituted for these witnesses. The fine spatial grids are already exact: improving their error certification cannot repair (3).

The failed inference is specifically from a shrinking spatial resolution margin to a contraction of an inverse Gram form. The exact finite evaluation survives; the inequality does not.

## A later start does not remove the source charge

Suppose some universal finite A>=0 made

    w_r<=(3/4)w_(r-1)+A2^(-r)+epsilon_N                (4)

hold at every r=1,...,J(N)-1 on arbitrarily late selected cuts for each source; the cut selection and its starting delay may depend on n. L4820's exact signed identity gives

    sum_(r<J)w_r<=4(1+A+(J-1)epsilon_N).

For fixed n the chosen J is O(log N), N4^(-J) tends to zero, and J epsilon_N tends to zero. L4819 would therefore give a universal upper limit along those cuts,

    limsup M_N<=log(4)[4(1+A)+10/3].

[[theory/g2_divergence/L4821_persistent_source_mass_lower_bound/_index|The persistent source lower bound]] contradicts this for a sufficiently large fixed n=2^m. For A=1, take the explicit finite integer n=2^(2^280). The lower bound exceeds (277/12)log 2; the proposed upper limit is (68/3)log 2=(272/12)log 2. The contradiction holds regardless of how late the selected cuts begin. This refutes universal A in (4), not a permanent source-dependent allowance in the total sum.

## Pointwise and total source allowances have different costs

For n=2^m the prefix of length m is collision-free at every nonzero lag:

    x_(t+h)-x_t=-2^(m-t-h)(2^h-1).

For fixed h these differences are distinct. For n=(2^m-1)/3 with even m, the differences at t>=1 are distinct by the same argument. A difference starting at t=0 is odd, since the source is odd and every later state within this prefix is even. All differences starting at t>=1 are even. Thus no collision occurs. All earlier retained banks are consequently constants at cut N=m.

For m=8*4^k, k>=1, both completed families give exactly

    w_r=m/(m+4^r),
    w_k-(3/4)w_(k-1)=16/99,
    sum_(r=0)^(2k+3)w_r=k+2,
    0<sum_(r>=2k+4)w_r<1/(3m).

Pair r with 2k+3-r to prove the finite-sum identity; each pair sums to one. The geometric constant-trial bound proves the tail.

A pointwise rule with only A(n)2^(-r) must therefore spend

    A(2^m)>=(16/99)2^k=(4 sqrt(2)/99)sqrt(m),

although the fully amortized scale sum is only log_4 m+O(1). This early-cut conclusion excludes a separate height allowance. It cannot be applied to (3) when its early epsilon_N is large; the obstruction to an eventual universal allowance is the all-later-cut mass argument above.

## Coupled parity payment and endpoints

For source 1, use the full coherent monomial space on S_(N,r), and retain the six-piece Schur expansion into four predecessor-parity kernels and the source and negative terminal kernels. Use the same full Schur complement for every term. Direct enumeration at N=2,...,18 checks the closed correlation formulas, which then evaluate 90 consecutive windows at r=0,2,4 from cuts 4 to 2^32, and 12 windows directly from cut 4. The reported gains belong to that coherent space.

At r=0, the consecutive-window sum of the full gain lies between 1/6 and 1/5, while its separate six-piece energies exceed 8/5 and their signed cross sum is below -1. Thus even the accumulated cross payment on these windows is not nonnegative. These finite tests do not prove that every finite source-dependent cross allowance fails.

Combining all four parity vectors before squaring, and pairing the endpoint vectors, preserves a different finite payment. The endpoint part has a general invariant bound

    z_D* Sigma^(-1)z_D<=32 lambda,  0<lambda<=1.        (5)

To prove it, choose an unweighted orthonormal old-space basis and its orthogonal new complement. Then Sigma>=I. With Q=F+D and |D|<=2,

    abs(|F|^2-|Q|^2)<=4|F|+4  pointwise.

Multiplying by the old minimizer q, projecting to the new space, and using ||q||^2+lambda||Fq||^2<=1 bounds the square of the endpoint vector by

    32 lambda^2 (||Fq||^2+||q||^2)<=32 lambda.

Schur inversion cannot increase it in these coordinates. This proof does not assert Sigma>=I in a raw nonorthogonal grouped basis. Bound (5) is per window and cannot be summed over infinitely many windows for free. L4819 instead pays both endpoints once per cut with total scale error 10/3.

## Scope of the full controls

The finite scale tests keep sources 1, 16, 27, both completion families, the completed long glide, the signed positive cycle from 5 and the quinary positive cycle from 13. Quinary source 7 is a finite-prefix control with no infinite H2 assertion. A quadratic non-orbit and the three retained formal marking families L4901_k1, L4901_k2 and L4902 also enter the algebraic tests. Their successor polynomial is computed using T(x_t), never silently using their next tape term.

Those formal sequences can have mixed Schur credit, but they have internal forcing failures. The quadratic sequence has no repeated nonzero lag difference and hence zero credit. Its depth-one property supplies no endpoint identity. The controls preserve the distinction between algebraic matrix identities and the source-dependent arithmetic bound still missing in L4822.

The paid deeper-cut tests independently verify the block inverse formula for every tested Gram matrix, as well as the three weighted contributions and the final row. They do not establish a uniform bound on the first moment. The best repair of (3)-(4) is the total joint credit with a permanent source charge, rather than a source-forgetting local contraction.
