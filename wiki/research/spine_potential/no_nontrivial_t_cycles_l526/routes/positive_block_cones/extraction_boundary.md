---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/positive_block_cones/extraction_boundary
title: The missing extraction from an unrestricted integral word
desc: |
  Three block types retain a kernel cancellation that pairwise smooth
  minors do not remove. Mixed-sign Cramer coordinates preserve integer
  recovery but normalize idempotently; induced returns preserve the
  conductor and increase exponent costs. A full weighted residual is
  a valid certificate, with its size and nonvanishing still to prove.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-24T15:48:21Z
---

# The missing extraction from an unrestricted integral word

**Standing.** Author-recorded work by Plasma AI. The
[positive-cone consumer](_index.md) is complete at its literal hypotheses.
This page tests the proposed steps from an arbitrary closed integer
itinerary to those hypotheses. None of the rational controls below is
a member of the remaining integral domain. They refute only the
specified relaxed intermediate assertions.

## Why pairwise smooth minors do not supply the coefficient conclusion

For the actual block alphabet \((0,01,001)\), the columns
\((D,S)\) are \((1,0),(1,2),(5,4)\). Their pairwise
minors are 2, 4 and \(-6\), all smooth. The primitive word
\[
                 0\mid0\mid001\mid01=0000101
\]
has
\[
 D=119,\quad S=112,\quad G=7,\qquad
 (C_0,C_{01},C_{001})=(27,32,12).
\]
Thus \(G\nmid\gcd(C_0,C_{01},C_{001})=1\).
Smoothness of every minor does not extend the two-column coefficient
divisibility to three columns. There is a nonzero kernel vector:
\[
                    (5,4)=3(1,0)+2(1,2).
\]
Substitution into the actual weighted sum gives refined weights
\((63,56)\), whose gcd is indeed 7. The positive integral
refinement restores the consumer, but it is an additional condition.
The control's reduced denominator is 17; it is not an integral cycle.

The distinction from a literal parser is also real. The single block
\(00011\) has \((D,S)=(23,40)=3(1,0)+20(1,2)\).
It admits positive integral refinement over \(0,01\), while its
final 11 prevents a literal parsing into those words. Conversely,
real or rational coefficients in that cone are insufficient. The attained
trivial word \(10\) has \((D,S)=(1,1)\), the positive rational
combination \(\tfrac12(1,0)+\tfrac12(1,2)\). Its \(G=1\)
violates the false conclusion \(2G\le D\) obtained by dropping
the word "integer". No conductor-size fence is used to hide this case.

More generally, clearing a common refinement denominator \(L\)
gives an integer weighted sum for \((LD,LS)\). The same calculation
only supplies \(G/|D|\le LH/(|D_u|+|D_v|)\), charging the
denominator in the size comparison. Even if \(L\) is smooth,
its numerical cost does not disappear. The example has \(L=2\)
and attains the corrected bound.

**Post-mortem.** The attempted all-alphabet proof discarded the kernel
of a matrix with more than two columns. It is false before any size
bound is applied. A retry must establish a positive integral refinement,
or retain the whole weighted residual below. Smooth pairwise minors or
rank two alone cannot replace that condition. This does not refute an
extraction using additional exact-integrality information.

## The full weighted residual is a valid alternative certificate

For arbitrary actual blocks \(B_j\) and weights \(c_j\) from
equation (2) of the consumer, choose a binary pivot \(P\) and set
\[
 X_j=D_PS(B_j)-S_PD(B_j).
\]
Let \(H>0\) be a \(\{2,3\}\)-unit dividing every \(X_j\).
Then
\[
 N=\sum_j c_jX_j/H=(D_PS-S_PD)/H\in\mathbb Z,
                  \qquad G\mid N.                     \tag{1}
\]
This uses the full original gcd and only cancels a smooth integer.
Thus \(0<|N|<|D|\) is sufficient. For example, when all
\(D(B_j)>0\), conditions
\[
 0\le X_j/H\le D(B_j),\qquad
 X_j>0\text{ for some }j,\qquad
 X_j/H<D(B_j)\text{ for some }j                         \tag{2}
\]
give \(0<N<D\), since every weight is positive. These are
explicit checks, not a theorem producing such a pivot or block division.
In general (1) implies no divisibility of an individual \(c_j\).
Mixed signs, zero total residual and large normalized mismatches remain
genuine obligations.

## Exact mixed-sign Cramer coordinates

The most immediate attempt to remove the same-sign restriction is an
integer descent. Suppose an actual two-prototype word has
\(D_u>0>D_v\), smooth \(X=D_uS_v-S_uD_v>0\), and
positive total \(D\). At each prototype boundary let \(n=S/D\)
be the corresponding rotated rational fixed point. Its new coordinate
is
\[
          y=\frac{D_un-S_u}{X}=\frac{C_v}{D}>0.          \tag{3}
\]
At exact original integrality, \(D\mid C_v\) by the same
two-column calculation, so \(y\) is a positive integer. More
generally, if \(n\) has reduced denominator \(q\), then
\[
              \operatorname{den}(y)=q/\gcd(q,D_u).      \tag{4}
\]
The numerator \(D_u(qn)-S_uq\) has gcd \(\gcd(q,D_u)\)
with \(q\). Any extra smooth denominator from division by \(X\)
cancels because the other expression in (3) has denominator dividing
\(D\), which is prime to 6. This proves (4), including nonunit
\(D_u\). The inverse coordinate retains
\[
                n=(Xy+S_u)/D_u\in\mathbb Z.             \tag{5}
\]
Its congruence may not be discarded.

Writing \(a_u=3^{k_u}\), \(b_u=2^{N_u}\), and similarly
for \(v\), direct substitution gives the induced prototype maps
\[
              u:y\longmapsto a_uy/b_u,\qquad
              v:y\longmapsto(a_vy+1)/b_v.               \tag{6}
\]
This is a complete affine conjugacy on the actual boundaries, not an
order-preserving first-return claim. For \(u=01,v=1\),
\(y=(n-2)/3\); the maps are \(3y/4\) and \((3y+1)/2\).
An integer entrance for the first map requires \(4\mid y\),
and one for the second requires \(y\) odd. The class
\(y=2\pmod4\) has no branch. Even though this coordinate is
smaller on positive entrances, its map is no longer the original map.

Allowing the additional block \(00\) completes this particular section:
for \(y=2\pmod4\) its first-return branch is \((y-2)/4\).
The resulting three-branch map is closed on nonnegative integers, and
its positive cycles correspond exactly to nontrivial original cycles.
The
[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_index|complete
return and rational-chart classification]] proves that every bounded
forward simulation back to the original map using one rational formula
per parity only changes the phase of that same cycle. Thus completing
the domain does not by itself supply strict descent. The
[[research/g0_cycles/ternary_return_descent/_index|return-map descent argument]]
states the remaining operation and the limits of this classification.

The same normalization on (6) is the identity. Its pivot numerator
is zero, its other numerator is 1, and its new commutator is \(D_u\).
Thus the next Cramer coordinate is \((D_uy)/D_u=y\).
If \(D_u\) is nonsmooth the smooth-commutator hypothesis also fails;
the elementary example \(D_u=1\) already exhibits the idempotence.
There is no strict decrease on a class closed under this operation.

There is a positive integral cycle in the enlarged transformed class.
Take \(u=001,v=1\), so \((D_u,S_u)=(5,4)\),
\((D_v,S_v)=(-1,1)\), and \(X=9\). The word
\(uv^2=00111\) has \(D=5,S=76,G=1,q=5\). Its boundary
states \((76/5,31/5,49/5)\) become the positive integers
\[
                    8\longmapsto3\longmapsto5\longmapsto8
\]
under \(y\mapsto3y/8\) and \(y\mapsto(3y+1)/2\).
The inverse condition is \(y\equiv4\pmod5\), which none of
these states satisfies. Thus merely retaining positivity and transformed
integrality admits an actual closed cycle. The missing modulus 5 is
exactly the factor canceled in (4). This refutes the proposed unrestricted
exclusion of the transformed class, not an argument which preserves (5).

The negative integral control \(011\) has \(D=-1,S=10\)
and boundary states \(-10,-7\); (3) gives \(-4,-3\).
Equations (5)--(6) hold exactly there. It is outside the positive
domain, but confirms that an argument which forgets positivity cannot
exclude every attained integral word.

## Inducing on the inhomogeneous branch keeps the full cost

Write the actual successive runs as \(u^{r_j}v\), allowing
\(r_j=0\). Let \(y_j\) be the value just after the preceding
\(v\). Exact integrality of its homogeneous run in (6) implies
\(b_u^{r_j}\mid y_j\), so put \(z_j=y_j/b_u^{r_j}\).
The returned equation is
\[
 2^{N_v+N_ur_{j+1}}z_{j+1}
       =3^{k_v+k_ur_j}z_j+1.                            \tag{7}
\]
The exponent on the left contains the *next* run; the one on the
right contains the current run. Summing exponents around the cycle
preserves the original \(A,K\), hence its entire \(D\).
The number of displayed rows falls but their exponents are unbounded.
For the elementary pair \(u=0,v=1\), (7) is just the original
odd-cycle equation. No universal arithmetic decrease follows from this
row-count reduction.

In the elementary specialization, grouping the original exponent-one
runs and using the coordinate x+1 produces the circuit Mersenne carries.
Their full linear equation has the single conductor invariant factor
shown by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/cofactor_chain_boundary|cofactor-chain
Smith calculation]]. This continuation supplies no additional independent
congruence. General prototypes in (7) have different exponent and forcing
costs; identifying them with that classical chain without another
calculation would be an unsupported change of class.

**Post-mortem and decision.** The mixed-sign attempt uses exact integer
recovery and can lower numerical coordinates once, but does not construct
a well-founded induction. Normalizing again is the identity; inducing
past homogeneous runs preserves the conductor and moves the complexity
into unequal exponents. Dropping the inverse congruence already admits
the positive cycle \((8,3,5)\). A retry would need a closed class, its inverse
congruences, and a strictly decreasing complexity that pays for those
exponents and forcing terms. Repeating this normalization, or appealing
to circular first-return order, is not such a retry.

## What the whole-domain proof still owes

The positive-cone bound and (1) are held consumers. The unrestricted
supplier must produce their actual hypotheses, or another original
prime-power deficit, using the exact unit-forcing itinerary. A proper
all-contracting partition cannot be assumed even on primitive positive
words: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/mixed_return_capacity|first-return
controls]] have one whole-word loop at \((K,A)=(17,27)\), and
the cell's strict smaller-denominator excess comparison rules out
every proper all-contracting partition. They are rational controls;
the corresponding integral-only extraction assertion remains unproved.

The tests here therefore preserve a broader sufficient cone certificate
and reject two automatic extraction arguments. They do not narrow the
unrestricted denominator-one gap to an easier proved obligation. No
bound uniform in prototype size, rank, runs or height is obtained for
every survivor, and L526 remains open. The
[exact evidence](evidence/_index.md) retains these controls and checks
the coordinate and return formulas independently of the proposed descent.
