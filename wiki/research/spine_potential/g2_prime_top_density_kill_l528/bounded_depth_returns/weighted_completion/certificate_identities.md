---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/certificate_identities
title: "Prefix lattices, cofactors and parity collisions"
desc: "Exact fixed-seed lattice and cofactor identities, finite cheap-direction calibration, and the growth cost of low parity complexity; none supplies a selected-height impossibility theorem."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Prefix lattices, cofactors and parity collisions

***

These elementary identities calibrate a selected-height argument.
They do not imply that structural selection has no leverage. A full-rank
prefix lattice includes both expensive and cheap directions, and a fixed
positive seed imposes an upper bound on every actual surplus without
deciding how a hypothetical H2 history would produce a contradiction.
All statements here are author-recorded; they do not alter any target's
standing.

## Ordinary prefix lattice

Set z_t=x_t+1, P_t=3^O(t), and define E_t by
2^t z_t=P_t z_0+E_t. Under finite deposits put c_t=E_t/P_t,
alpha_t=P_t/2^t, xi=z_0+c_infinity and
f_t=alpha_t(c_infinity-c_t), so z_t=xi alpha_t-f_t.

For t<=T set g_t=2^(T-t)(P_t,E_t), and
Lambda_T={ (A,B): A z_0+B=0 modulo 2^T }. Every g_t belongs to Lambda_T.
At an even-x step s<T,

    2g_(s+1)-g_s=(0,2^T).

The gcd of the first coordinates is one, since they include 2^T and the odd
P_T. The span therefore contains (1,b) and (0,2^T), and has index 2^T.
Containment in Lambda_T gives equality. An all-odd prefix has E_t=0 and rank
one. The proof also works for a finite formal parity prefix with its two-adic
seed residue. It does not classify that seed as a positive integer.

The ordinary return-pair determinant is:

    det(g_s,g_T)/2^T = P_s 2^(T-s) z_T - P_T z_s.

If d_s<T-s, its valuation is d_s. Odd saturation of that two-generator span
therefore has index 2^d_s in Lambda_T. This is an index/availability statement,
not a short-vector theorem.

The analogous unit-index assertion for arbitrary full-digit transport is false. For the
control z'=ceil(243z/128), z_0=4 gives z_1=8 and deposit 52. At one macro step
the two prefix vectors are (128,0) and (243,52). Their determinant is
52*128, so their span has index 52 in the seed lattice, not one. The Collatz
proof uses a unit vertical deposit. Signed c=-1 and quinary c=1 shortcut
coordinates still have that unit deposit; arbitrary full-digit prefixes need
not. The Collatz prefix-lattice statement retains its unit-deposit hypothesis.

## Exact cofactor identity

For any integer combination of ordinary prefix vectors write

    (A,B)=2^T(S,Y),       A z_0+B=2^T V != 0,
    g=gcd(A,B)=2^e h,     h odd,
    kappa=|V|/(2^v_2(V) h).

Then h divides V, kappa is a positive odd integer, and the exact identity is

    2^sigma = |V| / ((|S|+|Y|) kappa),
    sigma = v_2((A z_0+B)/g)-log_2((|A|+|B|)/g).

Under finite deposits, write xi=z_0+c_infinity,
F=sum gamma_i f_(t_i), so Y=S c_infinity-F and V=xi S-F. When S!=0,

    |V|/(|S|+|Y|)
      = |xi-F/S|/(1+|c_infinity-F/S|) <= z_0.

For S=0 the ratio is one. None of this supplies an impossibility result for
using a structural consequence of H2 to construct a contradiction.

The window-matching sentence needs its missing quantitative hypothesis.
Matching raw windows and sum gamma_i=0 give exactly

    F=(2^j/3^k) sum gamma_i f_(t_i+j).

They do NOT alone prove F/S tends to zero. The required condition is the
vanishing of the displayed right-hand side divided by S, with the coefficients
and their cancellation included. Also a normalized window match need not be a
raw window match: replacing a normalized image by its abstract ordinary-prefix
lift can destroy the original support and norm bounds. L4363's correction
cannot be dropped in that change of representation. L4363 is stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

## A finite legal calibration

The macro word with depths 23 has recurrence 128z'=243z+172.
At every finite order m a positive integer realizer has
115z_0+172 divisible by 2^(7m), while the primitive pair (115,172)
has height 287. These seeds depend on m. Thus prefix-lattice membership
and cofactor accounting by themselves cannot prohibit a cheap selected
direction. This gives no infinite fixed integer realizer.

For ordinary window combinations write Y=c_infinity S-F and
V=(z_0+c_infinity)S-F. Cancellation of common word deposits leaves
a tail-error sum F, but does not imply F/S tends to zero: S can be
smaller than the error. A normalized-window match is also not a raw
branch-word match. Any proposed limit must prove its relative estimate.

## Parity complexity and the second prime

For a non-eventually-periodic positive
integer orbit, every state is distinct. Equal length-n parity windows at i<j
force z_i=z_j modulo 2^n. Thus if all z_t at N starts are at most 2^n, those
N windows are pairwise distinct. In particular, since
z_t <= z_0(3/2)^t,

    p(n) > (n-log_2 z_0)/log_2(3/2).

More generally z_t<=2^(s t+o(t)), s>0, implies
p(n)>=n/s-o(n). To justify the o(n) substitution, work on any subsequence on
which p(n)=O(n); if there is none, the conclusion is automatic. Subexponential
orbit growth implies p(n)/n tends to infinity. Hence cofinal p(n)<=Kn with
sK<1 excludes a divergent orbit.

The mechanism also appears in L346, proof sections 4--5. On a binary circle-rotation coding by one
interval there are at most 2n phase cells, hence p(n)<=2n without needing the
unresolved claim of equality. Conditional on the stated frequency c, the
prefix product has exponent s=c log_2 3-1; when s>0, its reciprocal sum
converges exponentially, giving z_t<=2^(s t+o(t)). The complexity argument
therefore reaches s<1/2 in that scope. For
Sturmian complexity n+1 it covers every possible positive Collatz drift.
This is a partial-complexity result, not an upper complexity bound on H2.
L1022 already uses the same congruence/height mechanism in its P5 scope.

Backward ternary precision supplies no additional gain in the following collision identity.
If the same length-L word occurs at i,j and its first ell positions have k
odd letters, then exactly

    2^ell (z_(j+ell)-z_(i+ell)) = 3^k(z_j-z_i).

The apparent extra modulus 3^k at the middle point cancels against precisely
the same multiplier in the size of the difference. The divisibility by
2^(L-ell)3^k is equivalent to the original divisibility by 2^L. Thus this
particular two-place repair supplies no extra budget. 1,610 exact comparisons
check the identity and the nonzero collision bound. It is not a prohibition
on other uses of ternary arithmetic.

No step proves a low-complexity premise for all H2 tapes. The formal 23/32
language retains positive entropy. The complexity route therefore remains
open at that exact missing premise, rather than being called a refutation of
all possible complexity arguments.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|The consuming sketch retains structural selection as an open input]], rather than treating these identities as a closure theorem. The evidence checks the prefix determinants, the full cofactor identity, finite 23-word realizers and actual equal-word collisions.

[[theory/g2_divergence/L4379_complete_content_weighted_precision/_index|L4379 makes the full odd-cofactor identity explicit and gives an original-pd counterexample to literal-word necessity]].
[[theory/g2_divergence/L4386_repetition_product_excess/_index|L4386 computes complete repetition content and the excess ternary valuation needed by that conditional consumer]].
