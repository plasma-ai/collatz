---
name: theory/spine_potential/L11969_partial_sum_green_consumer/_proof
desc: "Complete author argument for L11969 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L11969_partial_sum_green_consumer/_proof

***

[[theory/spine_potential/L11969_partial_sum_green_consumer/_index|Claim L11969]]. All standing is author tier 0.


Use the definitions on the card. The weighted push is
(P_q eta)(y)=sum_(T(x)=y)c(x)^q eta(x), where c(x)=1/2 or 3/2
according as x is even or odd. Every sum is on the actual positive
integers, and H_0=0. The following affine lemma identifies the source
law without replacing its late future by a residue average.

## The exact integer lift

For 0<=a<2^n let its length-n word have o odd inputs at positions
i_1<...<i_o, and put c_v=sum_j 3^(o-j)2^i_j. The affine identity is

```text
2^n T^n(a)=3^o a+c_v,
T^n(a+2^n b)=T^n(a)+3^o b,       b any integer.
```

One has 0<=T^n(a)<3^o. Induct on n. The even case reduces to a/2
at length n-1. In the odd case of length n+1, write
(3a+1)/2=a0+2^n k with 0<=a0<2^n and k in {0,1,2}.
The affine identity and induction give
T^n(a0)+3^o_n(a0)k<3^o_n(a0)(1+k)<=3^(o_n(a0)+1).
The original odd step contributes the extra one. (This affine iterate law along residue classes modulo 2^n is part of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]] and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus rho=T^n(a)
is the least residue of 2^(-n)c_v modulo 3^o. If o>=1, rho is
nonzero modulo 3: the last odd image is 2 modulo 3, and later
halvings preserve nondivisibility.

For E=2^K+a in B_K this yields Y_E=3^o+rho in [3^o,2*3^o).
The level intervals are disjoint. Under mu_K, o has the Bin(K,p)
law with p=3^q/(1+3^q). Explicitly, if N_(K,o)(rho) counts words
with that least residue, the level law assigns mass proportional to
N_(K,o)(rho), not uniformly to the interval. The corresponding
negative-band images are rho-3^o, with the same words and weights.
The all-odd negative source stays at -1. This distinction in actual
integer lifts matters to the late future; residue data alone do not
give the comparison.

## Green induction

The free identity u_t(K)=kappa(q)^t holds for t<=K. Since 0<q<1,
kappa(q)<1 (strict convexity in q and equality at 0 and 1).
Prove G^n(K)<=Gamma_K by induction on n, simultaneously for all K.
The base bands use their assumed complete bounds. For other bands
and n<=K, the free prefix is at most 1/(1-kappa(q))<=Gamma_K.
For n>K, let m=n-K. Because K>K0>=0, m<n. The assumed comparison gives

```text
G^n(K) <= 1/(1-kappa(q))
          +A_K kappa(q)^K sum_J p_K(J)G^m(J).
```

The induction hypothesis applies to every destination band J,
including J>K. From J(Y)<=1+o log_2(3), theta>=1, and the binomial law,

```text
sum_J p_K(J)Gamma_J
 <= C theta [1-p+p theta^(log_2 3)]^K,
kappa(q)[1-p+p theta^(log_2 3)] = theta kappa(q+log_2 theta).
```

Therefore the second term is at most delta C theta^K. The stated
bound on C pays the remaining free prefix. Increasing n and using
monotone convergence gives G(K)<=Gamma_K.

For a fixed m in B_K, f_t(m)<=2^K G(K) at every t. The argument using
distinct positive integers in
[[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]]
then gives nondivergence; its carry-product bound gives the displayed
polynomial exponent after replacing the fixed bound by C theta^K.
This is the integrality step: before a first repeat, the actual positive
odd values are distinct, and a set of t distinct positive values has
maximum at least t. A changing-source or 2-adic average has no such
consequence. At q=1/4 the band contribution to the unweighted source
sum is at most C(theta/2^(1/4))^K. The valuation factor 2^v3(m+1)
has not been paid and is not part of the conclusion.

## Supplier scope

The effective exponent r=q+log_2(theta) makes the allowable constant
A_K=delta theta^(-1)kappa(r)^(-K). The minimum of kappa(r) occurs at
r_*=log_3(log(2)/log(3/2)); this optimizes its exponential rate in K,
not its finite-K prefactor. At q=1/4 the associated theta is about
1.179420, below 2^(1/4). This reparameterizes the free moment; it
does not establish independence of the future. The exact optimized
supplier is [[theory/spine_potential/L11978_partial_sum_green_supplier/_index|L11978]], still open.

Rowwise comparison implies partial-sum comparison after adding all
rows, including age zero. The reverse is false even for two positive
integer laws. With a=2^(-1/4), b=(3/2)^(1/4), rho=ab, the laws
delta_1 and delta_2 have even-age multiplier ratio 1 and odd-age
ratio b/a=3^(1/4)>6/5. Their even-length Green-prefix ratio is
(1+b)/(1+a)<6/5; at odd length the additional common rho^j term
brings that ratio toward 1. Thus every prefix compares at 6/5
although the odd rows do not. This is not a counterexample to the
special band laws. The algebra and rational bounds are replayed
by `evidence/util/base_green.py` under the research owner.

Native minus has an infinite un-killed Green series at its fixed
point 1 and on its 5,7,10 cycle. Native five has kappa_5(q)>1 by
the arithmetic-geometric mean inequality. Neither control supplies
the native-plus free contraction and complete base used here.
