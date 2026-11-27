---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks
desc: A degree-paid polynomial exclusion and exact nonstationary controls isolate the missing reset-content estimates.
tags: []
sources: []
created: 2026-10-30T01:53:59Z
updated: 2026-10-30T06:24:34Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/_index|evidence/]]: Exact complete polynomial contents, nonzero binary values, ternary row bounds and nonstationary reset controls.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527 at its
full tending-depth quantifiers]]. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/_index|complete-class sketch]]
retains two open inputs: an estimate for the entire H1-conditioned
Schur minimum and useful paid transport through increasing excess.
The polynomial construction below excludes one fixed formal source.
It supplies neither of those whole-target estimates.

## Complete polynomial exclusion

The shallow-interval word is

    product_(i>=1) O^(4i+8) E(OE)^i.

Let C=x0+1 at its original first deep start, and put
q=243/64, Q=1/q, alpha1=512/6561, alpha2=128/2187,
x1=alpha1/q and x2=alpha2/q. Its unique formal seed is

    C2=(1-4T(x1)+3T(x2))/2,
    T(x)=sum_(n>=0) x^n Q^binom(n,2).

[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399
proves C2 irrational by complete polynomial determinants]]. Its affine
state polynomials obey v_0=2C and
v_n=q^n v_(n-1)+4alpha1^n-3alpha2^n. The primitive polynomial of
det(v_(i+j+1)) has degree h. Unique least binary moment terms give
nonvanishing and valuation (5/4)h^3+O(h^2); finite ternary annihilators
bound every coefficient and give content at least
(35/54)h^3+O(h^2) in ternary valuation. After the entire coefficient
gcd and all denominators are paid, the surplus is at least

    [21/4-(145/54)log2(3)]h^3-O(h^2+h log h).

The coefficient is greater than103/108. A fixed rational C=a/b with
odd b gives the upper bound h log2 max(|a|,|b|), using the nonzero
integer b^h W_h(a/b). This pays degree h and contradicts the surplus.
The original-prefix identity
v_n=2^13(2^13/3^8)^n z_(n+1) makes the seed coordinate explicit.
This polynomial is not an affine member of the literal contact lattice.

The source is also inside the printed two-point window of
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev's
Theorem 1.1]]. At P(y)=y, m=2 and s_1=s_2=1, its parameters are
alpha=5/24, beta=7/54 and gamma=7/54+Z(4,3)+Z(4,4); the threshold
(7/8)/(2/3-gamma) exceeds189/116. The height ratio is
5log2(3)/6<4/3<189/116. The two points have ratio4/3 outside q^Z,
as their binary/ternary valuation vectors (2,-1) and (-6,5) are not
proportional. The nonzero-point condition holds since P(0)=0.
English print pages179--180 support this comparison. The theorem's
proof is unaudited here; L12399 re-derives its consumed estimates.
No novelty over the q-series literature is asserted.

## The affine family has a different unresolved question

[[theory/g1_tower/L12397_fixed_order_hankel_obstruction/_index|L12397 proves
only fixed-h failure for the normalized affine determinant]]. Uniform
real coefficient and complete-content bounds for h=h(j) are open.
An O(h^3) content bound without its coefficient would not suffice to
compare with a paid cubic loss.

The assertion that its content away from2,3 is independent of anchor j
is false. Clear the two denominators of the exact affine form, take
its complete coefficient gcd, and remove powers of2 and3. At h=6,
the content is1022739902797415 for j=9 and17334574623685 for j=10,
a factor59. At h=8, anchors7 and20 have11 times the content at
anchor10. The evidence reconstructs these forms; it makes no all-h
obstruction claim. A family-specific affine failure cannot exclude the
successful unnormalized polynomial construction.

## Nonstationary shallow resets

At stage i, replace the final OE by EO according to an arbitrary bit
epsilon_i. The word becomes

    product_(i>=1) O^(4i+8) E(OE)^(i-1) [OE or EO].

Every choice remains formal H1, with the same stage lengths and
odd/even counts. Outside the original deep runs, each bounded-depth
position is dominated by the next deep start. The possible final O
joins the next deep run and has depth4i+13. Inside an original deep
run, the same count as in L12397 bounds a present-dominated offset by
floor((12i+6)/5), giving depth at least(8i+34)/5. This proves the full
tending-depth assertion for these formal words, not merely a subsequence.

The exact recurrence changes by

    b_i^epsilon=b_i+epsilon_i/2^(4i+14),
    u_n^epsilon=4alpha1^n-3alpha2^n+(epsilon_n/2)alpha1^n,
    C_epsilon=C2-(1/4)sum_(n>=1)epsilon_n x1^n Q^binom(n,2).

Thus formal H1 does not force a fixed finite exponential forcing.
For epsilon supported on powers of two, such a representation would
make epsilon eventually satisfy a constant-coefficient linear
recurrence. A finite-valued recurrent sequence is eventually periodic:
its finitely many state tuples determine all successors. The power-of-two
support has unbounded gaps and infinitely many ones, so is not eventually
periodic. This formal-source control is not an ordinary integer orbit.

The complete polynomial price tests, using coefficient l1 bit length
as a conservative height debit, give these surpluses before division
by degree h:

| Fixed source | h=4 | h=8 | h=12 | h=16 |
| --- | --- | --- | --- | --- |
| No swaps | 116 | 743 | 2390 | 5525 |
| Alternating swaps | 28 | 207 | 643 | 1625 |
| Power-of-two swaps | -18 | -488 | -1904 | -4748 |
| Thue--Morse swaps | -21 | -491 | -1904 | -4751 |

Every row uses one fixed infinite source. Each polynomial is computed
in the original C; its complete content and degree are paid. Finite
negative margins are not asymptotic obstructions or rationality claims.
The missing argument must replace the separated binary moment expansion
and common ternary annihilator when reset forcing varies.

## Clean intervals pay a rational translation

For power-of-two swaps and M a power of two, define

    c_M=(1/4)sum_(k<=M; k a power of two) alpha1^k q^(-binom(k+1,2)),
    t_M=(1/4)sum_(k>M; k a power of two) alpha1^k q^(-binom(k+1,2)).

For every M<=n<2M, unrolling the finite recurrence gives

    v_n^epsilon(C)=v_n^0(C+c_M),
    C_epsilon+c_M=C2-t_M,
    v3(c_M)=-8M-5binom(M+1,2),
    v2(t_M)=12M^2+24M-2.

Both valuations have a unique least summand. A clean interval therefore
gives a rational translation of the full polynomial, not a new free
seed. For the original state matrix with j=M+1 and h=M/2, all entries
precede the next reset. The complete primitive surpluses are -148 for
M=8, -996 for M=16, and -6061 for M=32. Six further shifted tests
cross the next reset and are labeled separately in the evidence.

The precise analytic repair has two open inputs. For
D_(a,h)=det(v^0_(a+i+j)), a=M, it is sufficient to prove for every
1<=k<=h that

    v2(D_(a,h)^(k)(C2)/k!)+k*v2(t_M)>v2(D_(a,h)(C2)).

This would preserve the base nonzero binary valuation. Simultaneously,
one must bound the complete ternary coefficient content of
D_(a,h)(C+c_M), paying the displayed denominator of c_M.
[[theory/g1_tower/L12404_sparse_reset_polynomial_supplier/_index|The exact Taylor spectrum and translated annihilator bounds]]
resolve both estimates on swap sequences with infinitely many successive
support ratios at least three, using a=M,h=floor(3M/4). They do not
discharge the arbitrary-H1 supplier or these ratio-two windows.
Assuming the untranslated content survives would omit the original-prefix debit.

## Functional repair and whole-target gap

Let S use power-of-two indices and H use tm(n), with common summand
x^n Q^binom(n,2), and let T use all indices. Exact splitting gives

    S(x,Q)=x+S(x^2 Q,Q^4),
    H(x,Q)=H(x^2 Q,Q^4)
                 +x[T(x^2 Q^3,Q^4)-H(x^2 Q^3,Q^4)].

The first identity separates the index1; the second uses
tm(2n)=tm(n), tm(2n+1)=1-tm(n), and separates even and odd indices.
Finite coefficient tests through degree63, with two incorrect-twist
controls, support the retained identities. No irrationality theorem
is imported from them. The next input is a coupled nonvanishing and
height bound for the perturbation and the two base theta values.
No reduction of arbitrary H1 to these structured sources is claimed.

For L527, the original complete-class route still needs an estimate
over every odd integral old direction and every integral extension,
followed by paid increasing-excess transport. The nonzero image-kernel
branch in [[theory/g1_tower/L12395_complete_image_kernel_cutoff/_index|L12395's
complete Schur decomposition]] cannot be deleted. A polynomial route
instead needs corresponding complete estimates for arbitrary actual
H1 forcing, with nonvanishing, content, degree and original prefix paid.
These remain unknown here. The supplier remains target-equivalent;
no weaker keystone is asserted.

[[theory/g1_tower/L12400_translated_reset_obligations/_index|The three clean translations have exact derivative and coefficient-content losses]],
and [[theory/g1_tower/L12401_nonstationary_hankel_cofactor/_index|an odd forcing cofactor gives a conditional raw binary valuation formula]].
Their [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|complete nonstationary account]]
retains the tested polynomial repairs and the weighted full-class
alternative. None is an all-orders obstruction or an arbitrary-H1 supplier.

One fixed positive ordinary integer is used in the final integer
consumer and must own every cofinal prefix. Formal words and changing
finite realizers remain controls. The signed and quinary roots, the
negative five-map allowance, and Delta(M)=9(M-7)/4096 are preserved.
The analogue of the displayed surplus coefficient with log2(5) is
negative; the restricted proof is not a generic cycle exclusion.
Source462 still forbids rank inference by equation counting.

All results are author-recorded. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/polynomial_clocks/evidence/_index|finite evidence contract]]
states the exact domains, arithmetic and reproduction command. The
finite checks certify neither the all-h proof nor any whole H1 estimate.
