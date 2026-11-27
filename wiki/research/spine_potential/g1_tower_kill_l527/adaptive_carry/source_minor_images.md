---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images
desc: |
  Full source-kernel minor images, their first-jet conditional supplier,
  and the exact actual-chain repeated-root obstruction to uniform escape.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|exclusion of an
actual positive integer orbit satisfying H1]]. This construction
replaces a growing-term arithmetic constant by an explicit lattice
of polynomials at one original bank. Its complete H1 supplier
remains open. An unconditional short-squarefree supplier is false
even on an actual finite chain.

## Whole-target sketch

Put alpha=log2(3). The
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|pd exit-mass
argument]] supplies selected depth F>2N/5 and anchor count k=o(N)
under H1. The
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|positive
bank-chain identity and height estimates]] eliminate all intermediate
banks and give

~~~text
2^K m_k=3^D M+sum_(i<k)3^alpha_i 2^beta_i A_i,  K=N,
R_epsilon=K-log2 M-sum_(i<k)log2 A_i
            -epsilon log2(2^K m_k),
liminf R_epsilon/N >= 1-3alpha/5-epsilon alpha.
~~~

Choose epsilon<(1-3alpha/5)/alpha. Actual-chain U, the uniform bound
R_epsilon<=A(epsilon)k+B(epsilon), would contradict this lower
bound. A sufficiently small upper loss only on cofinal chains of
the same H1 integer orbit would also suffice. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|dimension-loss
argument]] records why fixed-term source constants and the restricted
substitution budgets do not supply this whole-target estimate.

The replacement below seeks Q in Z[X] with a proved congruence
precision V at the original positive M. If Q(M) is nonzero, then

~~~text
2^V <= |Q(M)| <= M^degree(Q) ||Q||_1.
~~~

Cofinal certificates with
(V-log2 ||Q||_1)/degree(Q) tending to infinity would exclude that
same M. This is an alternative sufficient input, not a derivation
of U or a claimed strictly weaker keystone.

## Eliminate the banks before taking the image

For consecutive odd-run depths d_j and even gaps g_j, put
A_j=2^g_j-1, G_j=sum_(r<j)g_r and q=3/2. Define

~~~text
w_0(X)=-3^d_0 X-A_0,
w_j(X)=q^d_j w_(j-1)(X)-A_j 2^G_j,
w_j(X)=a_j X+b_j,
u_j=(a_j/a_(j-3))b_(j-3)-b_j.
~~~

On an actual word, w_j(M)=-2^(G_(j+1)+d_(j+1))m_(j+1).
The source u_j is independent of M. For n rows, m=3n columns,
c>=3 and stride three, form

~~~text
U_ik=u_(c+i+3k),    W_ik(X)=w_(c+i+3k)(X).
~~~

Clear and primitively divide each rational row of U. Find a full
saturated integer kernel basis K. Clear every coordinate of W
using one common denominator, and form the n by rank(K) pencil
W(X)K^T. Take all its n-column determinants and their full integer
coefficient span. Divide by one global coefficient gcd. The resulting
Gamma lies in Z[X]_(<=n); if it has rank n+1, write Delta for its index.

Using the entire image allows cancellations after eliminating all
intermediate banks. It does not charge a needlessly large chosen
preimage, nor does it silently divide the separate denominators of a
rational nullspace basis. Cauchy--Binet and its inverse show that the
full image is independent of the integral kernel basis.

A fixed source width cannot be assumed from H1.
[[theory/g1_tower/L3384_formal_h1_full_source_rank/_index|The quadratic-depth
formal H1 word]] has rank-n source matrices for every n. Its proof
also checks every possible interior pd time. In general, pd times
are not only the anchors: two first runs of depth two and gap one
have scores 6 at the first anchor, 1 at its odd interior time, and
0 at the next anchor. The interior time can be pd too.

For an interior pd offset r in a run d_j followed by gap g_j,
comparison with the next anchor always gives

~~~text
d_j-r >= (3d_(j+1)-2g_j)/5.
~~~

Together with anchor scores tending to minus infinity and this
right side tending to infinity, the inequality supplies formal H1.
It supplies no infinite integer realizer.

## Local modules do not control the short nonvanishing direction

For a compatible dyadic bank rho, let t_j be the minimum binary
order of the jth Taylor coefficient at rho over Gamma. If
v2(Delta)=sum_j t_j, the centered binary module is exactly the
diagonal lattice with coefficient ideals 2^t_j Z_2. Without that
equality it can have additional coupled congruences. Full odd-prime
modules must also be retained; separate coefficient valuations need
not describe their couplings.

Even keeping the entire modules does not remove the coordinate
issue. The
[[theory/g1_tower/L3385_local_module_translation/_index|integral translation
countermodel]] preserves all odd local modules, the complete centered
binary module, index and Smith factors, while aligning the center
with any prescribed positive integer M. It then forces every
nonvanishing direction to pay the value-precision norm cost.
This is not a canonical-word counterexample: translation changes
the original bank height. A supplier must use the canonical word's
arithmetic position in that coordinate.

Full rational coefficient span is likewise insufficient. Clearing
the inverse of an image basis can produce a scalar multiple of a
monomial, but primitive division removes that scalar. At an odd
dyadic bank the primitive monomial has binary value precision zero.
Algebraic normal forms need quantitative integral height bounds to
yield a certificate here.

## A first-jet repair and its exact limitation

Suppose Gamma has rank n+1 with n>=3. Put

~~~text
B=floor(Delta^(1/n)),    H=(2n-1)(n+1)B.
~~~

Since (B+1)^n>Delta, the
[[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|two-vector
bound and squarefree-pencil theorem]] supplies two independent
polynomials p,q with sup norm at most B. If their common gcd is
squarefree, some Q=p+u q, 0<=u<=2n-2, is squarefree and
||Q||_1<=H. The gcd condition is an additional arithmetic input.

Let t_0 and t_1 be the minimum orders of values and first
derivatives at rho. If one integer M=rho realizes the whole
word, a squarefree Q must either have nonzero value, or a simple
root at M. For M>1 these alternatives give

~~~text
2^t_0 <= H M^n,
or 2^t_1 <= H M^(n-1)/(M-1).
~~~

For the root case write Q=(X-M)R; then
||Q||_1>=(M-1)||R||_1 and Q'(M)=R(M). For M=1 the bound
2^t_1<=nH suffices instead. Thus cofinal images with squarefree
pairs and, for example, both

~~~text
(t_0-log2 H)/n -> infinity,
(t_1-log2 H-log2 n)/(n-1) -> infinity
~~~

would exclude every fixed positive M. These are explicit sufficient
conditions. Their restriction to all hypothetical H1 integer orbits
is not claimed to be strictly weaker than L527.

The finite actual example
[[theory/g1_tower/L3383_actual_minor_repeated_root/_index|at seed 837799]]
defeats the unconditional squarefree premise on this exact image
construction. At n=6 it has original bank M=104725, full image rank
seven, index bit length 4902, t_0=1106, and t_1=892. With H=77B,

~~~text
2^1106 > H M^6,
2^892(M-1) > H M^5.
~~~

Every polynomial in the full norm range ||Q||_1<=H has the
common double factor (X-M)^2. This is an obstruction for the
entire allowed short range, not an unlucky choice of reduced basis.
No infinite H1 property is asserted for that finite word.

A naive higher-multiplicity replacement also lacks a volume margin.
For r independent degree-n polynomials, forcing a common root
multiplicity n-r+2 would contradict the dimension of that root
subspace. Put j=n-r+1. An index-only r-vector height budget has
leading logarithm log2(Delta)/(j+1). The attempted comparison then
requires (j+1)min_(i<=j)t_i>log2(Delta), before additional norm
factors. But the coefficient divisibilities give
log2(Delta)>=sum_i t_i>=(j+1)min_(i<=j)t_i. This rules out that
particular index-and-jets argument, not stronger bounds on actual words.

## Exact remaining link and controls

The open link is to show that every actual H1 orbit supplies cofinal
images in the original-bank coordinate with useful index/jet margins
and a short subspace escaping a common repeated factor, or to replace
this construction by another proved arithmetic supplier. The
pd mass bound has not been converted into such arithmetic control.
Appending a formal H1 tail to the finite counterexample does not
supply the required integer realizer.

The tests separate the possible repairs: full kernels remove bounded
source-rank assumptions; full local modules retain hidden congruences;
first derivatives handle a simple integer root; the actual example
then forces a repeated root throughout the proposed short range.
None of these statements excludes the seed-seven root or the positive
3x-1 and 5x+1 cycles. Any future success must identify a hypothesis
or coefficient inequality specific to the required positive 3x+1
H1 chains. There is no unconditional arithmetic escape estimate here.
