---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase
desc: |
  Common source lifts obstruct every bounded pair, and a clean two-prime image still leaves the native phase unpaid.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase

***

Use the nonlinear coefficient module of
[[theory/g1_tower/L11696_modular_source_image/_index|L11696]], its
[[theory/g1_tower/L11702_bounded_binary_basis_phase/_index|bounded binary basis]] and the
[[theory/g1_tower/L11704_pade_flag_ternary_content/_index|exact Padé image ideals]]. Write alpha=log2(3) and

    H_j=j(m+n-j)+c_(m-j)+17m, H=max H_j,
    H_Q=n(m+17)-16, G=H-H_Q,
    ell=3^H P(z), Araw=3^(H+16)Q(z),
    W=sum_j |a_j|2^((m+18)j)/3^(j(m+n-j)+17j),
    T=E-alpha[n(m+17)+1]=E-alpha(H+16-G+1).          (1)

The final extra ternary digit in T is retained. All Araw are divisible
by 3^G.

## Actual binary reduction and a common-source obstruction

Let H_i be upper-triangular binary HNF rows, v_i their canonical centered
reductions and q_ij the subtracted integers. Exactly,

    v_i=H_i-sum_(j>i)q_ij v_j,
    ell(v_i)=ell(H_i)-sum_(j>i)q_ij ell(v_j).        (2)

The HNF off-diagonals are in [0,d_j) and centered remainders have absolute
value at most d_j/2. Therefore

    |q_ij|<=3/2+(1/2)sum_(i<l<j)|q_il|<=(3/2)^(j-i). (3)

This holds for every coefficient-unit system with the same binary flag.
It cannot distinguish the native coefficients from the fixed-source twin.

Suppose one ordinary positive u supplies precision E and the real series
satisfies 0<F_real<3^16. For each v define

    z_v=(Araw(v)u+ell(v))/2^E in Z,
    ell(v)=2^E z_v modulo3^G,
    |z_v|<=C_u W(v), C_u=(u+1)3^(H+16)/2^E.        (4)

The complete endpoint identities give integrality; the full numerator and
denominator give the size bound. If ell(v) is a ternary unit, z_v is
nonzero. For weights U=W(v),V=W(w), the vector (z_w,-z_v) is a nonzero
kernel vector for their ternary images. In the weighted Euclidean metric,

    lambda<=sqrt(2) C_u U V,
    eta>=T+alpha-alpha G/2-(log2 U+log2 V)/2
             -log2(u+1)-1/2.                       (5)

Here eta=max(0,log2(sqrt(3^G U V)/lambda)). In the
[[theory/g1_tower/L11705_fixed_source_profile_twin/_index|infinite profile twin]] u=7 is fixed, so every pair at the retained
bounded-basis scale has positive quadratic shape loss, with leading lower
coefficient at least (2-alpha)/4. This obstructs **all** such bounded pairs,
including canonical ones. Small binary reduction quotients alone do not
supply a useful native phase bound.

The exact first test chooses the first ternary-unit head-zero canonical
row and its next neighbor (previous at the boundary), then pays the
specified affine target. It uses one 5260-bit native source and source7
for the twin. Approximate displays are:

| r | Max native/twin quotient | Native eta | Twin eta | Native gain | Twin gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 / 1 | 0.218 | 18.274 | 22.389 | 2.808 |
| 4 | 1 / 1 | 1.636 | 29.182 | 31.020 | 2.808 |
| 8 | 3 / 3 | 0.422 | 58.322 | 60.327 | 2.808 |
| 16 | 3 / 4 | 2.257 | 127.180 | 128.882 | 2.808 |

This table uses dyadic upper weights, whereas (5) uses exact W weights.
The twin has nonnative carries and fails positive clearance; no native
price theorem is refuted.

## An index-three reduction with the full rank cost

For any binary-lattice vector with s=v3(ell)<G, whole primitive division
gives a ternary nonroot guard and

    gain>=E-alpha(H+16-s)-log2 W
         =T-alpha(G-1-s)-log2 W.                  (6)

Multiplying by 3^(G-1-s) leaves the primitive pair and binary precision
unchanged. Its scaled weight yields gain>=T-log2 W_scaled.

Let S be a head-zero sublattice with v3(ell(S))<G, and put

    S'=S intersect {3^(G-1) divides ell},
    S_G=S intersect {3^G divides ell}.

Then [S':S_G]=3, and its two nonzero cosets have equal W-distance by
negation. If S has a ternary-unit vector v, one coset is
3^(G-1)v+S_G. If k independent vectors in S_G have norm at most L,
express any coset point in their real basis and subtract nearest integer
coordinates. The result stays in the same nonzero coset and has norm
at most kL/2. An integral basis is not needed. Thus

    dist_W(3^(G-1)v,S_G)<=(k/2)lambda_k(S_G;W).     (7)

For S=Lambda_0 intersect V_t with t<j_star, the retained cofactor unit
has support j_star-t,...,j_star, which is head zero, and rank n-t.
The residue clause is proved. The native price

    dist_W(3^(G-1)v,S_G)<=2^(T-omega(r))            (8)

cofinally remains open. A determinant or first minimum does not estimate
the last minimum. In the twin the distance is at least 2^(T-3), and (7)
forces lambda_k>=(2/k)2^(T-3). Valuation profiles therefore cannot close (8).

Finite scaling of the four retained unit vectors at r=4,8,12,16 preserves
the exact primitive pairs, complete residuals and gain lower bounds
28,83,154,235. Rounding at r=2,4,8 deliberately uses independent vectors
of index2^k in S_G; all coset and kL/2 checks pass. No minimum estimate
is inferred from this accounting test.

## Pure two-prime source image: the remaining obstruction

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/native_polynomials|literal polynomial construction]] at r=6,tau=33 gives the exactly
verified paid source-image HNF

    (3^142,b), (0,2^945 3^8),
    b=4117 modulo3^8, b+3^142 u_0=0 modulo2^945.   (9)

No outside prime remains in its index. The full binary phase is still
the original source modulo2^945. The tempting conclusion that this
structural information ensures growing useful gain is false, by
[[theory/g1_tower/L11707_clean_index_source_barrier/_index|L11707]]. For e,v,s>=1 and 3 not dividing beta, let

    L(e,v,s,beta;u)={(3^v a,B):
       B+3^v a u=0 modulo2^e, B-beta a=0 modulo3^s}. (10)

The determinant is 2^e 3^(v+s). For 3 not dividing a the primitive pair
has 3|A and 3 not dividing B. If g is the whole content, any nonzero
primitive source value obeys

    e-v2(g)-log2 max(|3^v a/g|,|B/g|)<=log2(u+1).   (11)

This is simply the nonzero ordinary-integer size inequality, with every
content paid. Fix u=7 before varying all orders: (10) then preserves
pure two-prime index and the exact ternary slope but every guarded gain
is at most3. This is a counterexample to that structural implication,
not to the literal native coefficient construction.

The exact test keeps (e,v,s,beta)=(945,142,8,4117) from (9) and changes
only the binary phase to7. Its short primitive direction (1,-7) has
zero source value; its apparent gain approximately942.193 is invalid.
The guarded reduced direction has paid gain approximately2.837. Both
complete residuals are checked on all82 rows of the fixed-source twin,
with full carries and whole gcd. These rows are explicitly nonnative
and fail clearance.

A cofinal native polynomial-image theorem consequently needs a bound on
its actual binary phase, or a direct guarded representative of height
2^(e-omega(r)). Nonzero polynomial kernels, bounded support, saturation
and a pure two-prime index alone leave that gap. The separate acquisition
of useful forms on every actual growing-phase H1 orbit also remains open.
No strictly weaker keystone or external digit implication is established.
