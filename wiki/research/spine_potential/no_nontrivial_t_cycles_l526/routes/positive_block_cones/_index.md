---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones
title: Positive integral cones of affine block columns
desc: |
  Positive composition weights and a two-column determinant exclude
  same-sign block monoids, including arbitrary switching of adjacent
  Christoffel words. Positive integral refinement extends the consumer
  to more block types. Actual unrestricted extraction remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-05T10:34:48Z
---

# Positive integral cones of affine block columns

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/evidence/_index|evidence/]]: Exact composition, adjacent-floor commutator and whole-gcd checks,
with retained three-column, positive-refinement, mixed-sign coordinate
and induced-return controls. Finite corroboration of the written
arguments, not an unrestricted extraction theorem.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/extraction_boundary|extraction_boundary]]: Three block types retain a kernel cancellation that pairwise smooth
minors do not remove. Mixed-sign Cramer coordinates preserve integer
recovery but normalize idempotently; induced returns preserve the
conductor and increase exponent costs. A full weighted residual is
a valid certificate, with its size and nonvanishing still to prove.

***

**Standing and target.** These are elementary author-recorded arguments
by Plasma AI. They supply a sufficient structural exit in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
argument]], without a period floor or an external gcd theorem. They do
not supply a decomposition of an arbitrary integral cycle. The
[extraction boundary](extraction_boundary.md) retains the failed
multi-column and mixed-sign extensions and their exact recovery costs.

## Binary convention and the complete composition weights

A nonempty binary word acts from left to right, with
\(T_0(x)=x/2\) and \(T_1(x)=(3x+1)/2\). Write
\[
 N(w)=|w|,\quad k(w)=\sum_i w_i,\quad
 D(w)=2^{N(w)}-3^{k(w)},\quad
 S(w)=\sum_{i:w_i=1}2^i3^{\#\{h>i:w_h=1\}}.
\]
Thus \(T_w(x)=(3^{k(w)}x+S(w))/2^{N(w)}\). The two
concatenation identities are
\[
 S(uv)=3^{k(v)}S(u)+2^{N(u)}S(v),\qquad
 D(uv)=3^{k(v)}D(u)+2^{N(u)}D(v).                 \tag{1}
\]
The latter follows by canceling the middle product. Repeated application
to an actual concatenation \(w=B_1\cdots B_r\) gives
\[
 (D(w),S(w))=\sum_{j=1}^r c_j(D(B_j),S(B_j)),\quad
 c_j=2^{\sum_{h<j}N(B_h)}3^{\sum_{h>j}k(B_h)}>0.       \tag{2}
\]
No endpoint or ordering is changed. An odd-exponent word
\((e_i)\) expands to the binary word \(10^{e_0-1}\cdots
10^{e_{K-1}-1}\); its \((N,k,D,S)\) are exactly
\((A,K,\Delta,\rho)\). Hence this convention retains the
original conductor and numerator.

Suppose the complete word has at least one 1. Then \(D\) is prime
to 6. Its gcd \(G=\gcd(|D|,S)\) is invariant under rotation.
For a one-symbol rotation the identity is
\(2S_{i+1}=3^{w_i}S_i+w_iD\); multiplication by 2 or 3
is invertible modulo \(D\). No assertion about arbitrary prescribed
integer itineraries is needed for this gcd invariance.

## The two-column bound

Fix nonempty binary prototypes \(u,v\), and put
\[
 X=D_uS_v-S_uD_v\ne0,\qquad
 H=\frac{|X|}{2^{v_2(X)}3^{v_3(X)}}.
\]
Let the actual word use only these two prototypes, both occurring,
in any order. Aggregate (2) into positive integers \(C_u,C_v\).
Then
\[
 D=D_uC_u+D_vC_v,\quad S=S_uC_u+S_vC_v,
\quad D_uS-S_uD=XC_v,\quad D_vS-S_vD=-XC_u.             \tag{3}
\]
Writing \(h=\gcd(C_u,C_v)\), (3) proves
\[
                         G\mid Hh.                    \tag{4}
\]
Indeed \(G\) divides both right sides in (3), and removing powers
of 2 and 3 from \(X\) is legal because \(\gcd(G,6)=1\).
No inverse of \(D_u\), \(D_v\), or \(X\) modulo a factor
of the conductor was taken.

If \(D_uD_v>0\), then
\[
 |D|=|D_u|C_u+|D_v|C_v
       \ge (|D_u|+|D_v|)h,
\qquad
 \boxed{\frac G{|D|}\le\frac{H}{|D_u|+|D_v|}.}         \tag{5}
\]
In particular, \(H<|D_u|+|D_v|\) excludes integral closure
at every rotation. The simpler condition
\(H\le\max(|D_u|,|D_v|)\) suffices. If \(X\) is a
signed \(\{2,3\}\)-unit, then \(H=1\), so
\(2G\le|D|\).

Here is the exact denominator-one specialization. If \(G=|D|\)
and \(H=1\), (4) forces both \(C_u/|D|\) and
\(C_v/|D|\) to be positive integers. But division of the
same-sign conductor sum by \(|D|\) would give
\[
             1=|D_u|\frac{C_u}{|D|}
                 +|D_v|\frac{C_v}{|D|}\ge2.            \tag{6}
\]
This explicitly uses integrality before relaxing the weights. For
opposite signs the two terms subtract, and this contradiction disappears.
For the offset \(-1\), the numerator is \(-S\), so all gcd
conclusions are unchanged. Same-sign conductors, rather than a
sign-blind size fence, are essential.

## A many-type extension with the exact missing hypothesis

The two prototypes need not themselves be the literal block alphabet.
Suppose instead that the actual blocks in (2) have certified refinements
\[
 (D(B_j),S(B_j))
       =a_j(D_u,S_u)+b_j(D_v,S_v),\qquad
       a_j,b_j\in\mathbb Z_{\ge0}.                    \tag{7}
\]
Require \(C_u=\sum_j c_ja_j>0\) and
\(C_v=\sum_j c_jb_j>0\). Then (3)--(5) hold with these
refined weights. Therefore the same strict bound excludes closure,
with no bound on the number of literal blocks or different block types.
The proof substitutes (7) into (2); it uses positive **integer**
coefficients, not just a real cone or a rational change of basis.

The refinement is an algebraic certificate about the actual blocks.
It need not be a literal parsing of each block into \(u,v\).
It can be checked without a search or factorization: the unique possible
coefficients are
\[
 a_j=\frac{D(B_j)S_v-S(B_j)D_v}{X},\qquad
 b_j=\frac{D_uS(B_j)-S_uD(B_j)}{X},                      \tag{8}
\]
and both must be nonnegative integers. A two-prototype word is the
special case with coefficient pairs \((1,0),(0,1)\).

No extraction theorem produces (7) on the unrestricted complement.
For positive original conductor, the same-sign hypothesis forces all
nonempty blocks covered by (7) to have positive conductor. In particular
it does not evade the known obstruction to a proper all-contracting
partition by merely renaming the blocks.

## Adjacent Christoffel prototypes

For coprime integers \(0\le k\le N\), with \(N\ge1\),
define the lower binary Christoffel word by
\[
 c(N,k)_i=\left\lfloor\frac{(i+1)k}{N}\right\rfloor
              -\left\lfloor\frac{ik}{N}\right\rfloor.
\]
The cases \((1,0)\) and \((1,1)\) give 0 and 1.
Let \(u=c(N_u,k_u)\), \(v=c(N_v,k_v)\), and assume
\(N_uk_v-k_uN_v=1\). Then
\[
 uv=c(N_u+N_v,k_u+k_v),\qquad
 X=3^{k_u}2^{N_v-1}.                                   \tag{9}
\]

For completeness, compare prefix counts. Put \(N=N_u+N_v\)
and \(k=k_u+k_v\). For \(0\le t\le N_u\),
\[
 \frac{tk}{N}-\frac{tk_u}{N_u}=\frac{t}{NN_u}.
\]
Its size is at most \(1/N<1/N_u\), smaller than the distance
from a nonintegral multiple of \(1/N_u\) to the next integer;
an integral endpoint also does not cross the next integer. For
\(t=N_u+s\), \(0\le s\le N_v\), the analogous difference
from \(k_u+sk_v/N_v\) is \((N_v-s)/(NN_v)\).
Thus every prefix count agrees with \(uv\).

Compare instead with \(vu\). Up to \(N_v\) the difference
is \(-t/(NN_v)\); after it the difference from
\(k_v+sk_u/N_u\) is \((s-N_u)/(NN_u)\). Coprimality
makes every interior nonzero fractional part at least the relevant
\(1/N_u\) or \(1/N_v\). Hence the prefix counts agree
except at \(t=N_v\), where \(vu\) has one extra 1.
The words differ only by exchanging 01 and 10 at positions
\(N_v-1,N_v\). The moved 1 has \(k_u\) ones after it.
Their numerator difference is therefore
\(3^{k_u}(2^{N_v}-2^{N_v-1})\), proving (9) by (1).
For determinant \(-1\), interchange the prototypes, giving
\(X=-3^{k_v}2^{N_u-1}\).

Consequently every actual word over a same-sign adjacent Christoffel
pair, using both prototypes, obeys \(2G\le|D|\), regardless
of its switching order. No mechanical order of the prototype labels
is required. This is distinct from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/balanced_block_transfer|balanced-order
consumer]], which allows arbitrary prototypes but requires an actual
mechanical ordering and its stated mismatch bound.

There is a sharper two-run specialization. For \(w=u^mv^n\),
\(m,n\ge1\), set
\[
 Q_u=\frac{2^{mN_u}-3^{mk_u}}{D_u},\qquad
 Q_v=\frac{2^{nN_v}-3^{nk_v}}{D_v}.
\]
Both are positive integers by the geometric-sum identity. The weights
in (3) are \(C_u=3^{nk_v}Q_u\) and
\(C_v=2^{mN_u}Q_v\). Smoothness of (9) and (4) give
\[
 G\mid\gcd(Q_u,Q_v),\qquad
 |D|=3^{nk_v}|D(u^m)|+2^{mN_u}|D(v^n)|\ge3G.           \tag{10}
\]
The last inequality uses \(N_u\ge1\),
\(|D(u^m)|=|D_u|Q_u\ge G\), and the corresponding
inequality for \(v\). Formula (10) implies the gcd inequality
posed in
[[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's
two-run statement]] under its exact Christoffel and same-sign hypotheses.
An independent whole-statement review and grade of 2026-10-21 examined
this argument with L411's complete statement and accepted it: L411 is
proved at reviewed tier 1. The acceptance makes no literature comparison
and reaches no unrestricted cycle conclusion. On 2026-12-05 a second
reader confirmed that the two-run proof above needs no size clause, and
that the clause \(|D(u)D(v)|\ge2\) of L411's statement removes exactly
the pairs \(\{0,01\}\) and \(\{011,1\}\), which the proof covers
([[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|finding 5 of the first report of a record filed with L13571, lines 103 to 122]]).

The [evidence](evidence/_index.md) checks the composition and refinement
identities, the floor-word commutator, the gcd inequalities and the
failure controls. Universal conclusions above rest on the displayed
proofs. The next missing operation is actual extraction of a certified
cone or another sufficient original-conductor deficit; the local
consumer does not classify all integral words.
