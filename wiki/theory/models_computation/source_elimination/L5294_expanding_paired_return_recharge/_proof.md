---
name: theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_proof
title: "Proof of the two expanding returns and their recharge family"
desc: "Exact physical word identities, native source guards, and a positive integer congruence construction prove the specific return and switching statements."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of the two expanding returns and their recharge family

## Physical affine words and two native blocks

Work in physical coordinates with E(n)=n/2 on even n and
O(n)=(3n+1)/2 on odd n. A length-L word with p odd letters has form
(3^p n+B)/2^L. Its constant updates by B→3B+2^j at an odd letter in
position j and is unchanged at an even letter. These are physical constants,
not the shifted constants used for the overlap seed.

For a pair initially (3m−1,m), let W be the upper word and V the driver
word, with data (L,p,D) and (L,q,B). The final pair is

\[
\left(\frac{3^p(3m-1)+D}{2^L},
      \frac{3^q m+B}{2^L}\right).
\]

A symbolic merger is the identity p+1=q and D−3^p=B. A return to the
same oriented relation is the identity

\[
p=q,\qquad D-3^p-3B=-2^L.
\]

Put a=4782969=3^14, N=4194304=2^22 and d=a−N=588665. The retained
blocks are as follows; all words have length 22 and fourteen odd letters.

| j | Driver V_j | Upper W_j | B_j | D_j | m modulo N |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | `OOOOOOOOOOOOEOEEEEEEEO` | `EEOOOOOOOOOOEEEOOOEOEE` | 6867833 | 21192164 | 2469887 |
| 2 | `OOOOOOOOOOOEOOEEEEEEEO` | `EEOOOOOOOOOEEOOEOOEOEE` | 6886265 | 21247460 | 4007935 |

Direct composition gives D_j=3B_j+d. The driver word is native exactly
when a m+B_j is divisible by N, equivalently when m has the displayed
residue. Final integrality forces all intermediate native binary guards by
induction modulo two. The upper numerator is then

\[
a(3m-1)+D_j=3(a m+B_j)-N,
\]

so the upper word is native on the same cylinder and the output pair is
(3f_j(m)−1,f_j(m)), where f_j(m)=(a m+B_j)/N. All states are positive
for positive m. Further,

\[
f_j(m)-m=\frac{d m+B_j}{N}>0.
\]

The checker composes every proper nonempty prefix of each of these two
word pairs and verifies that neither symbolic identity holds there. This
is a finite assertion about these words. It is not a claim that 22 is the
smallest possible expanding-return length, nor does it exclude an accidental
pointwise relation at an isolated m when the corresponding affine identity
does not hold throughout the cylinder.

For literal calibrations, block one maps m=6664191 to 7599503 and block
two maps m=8202239 to 9353414, with the upper trajectory returning to
three times the new parameter minus one.

## A fixed-original-rank realization

Set i=10, w=186952723 and

\[
R=2^{10}w=191439588352,\qquad
U=3^{10}w=11039371340427.
\]

The integer w is odd and prime to three. It satisfies the explicit guard

\[
w\equiv(64\cdot2469887-31)3^{-11}\pmod {2^{28}}.
\]

Let P=EOEEEO and Q=EOEOOE. In physical coordinates, starting from U−1
and U/9−1 respectively, these words lead to

\[
(3m-1,m),\qquad
m=\frac{3U+31}{64}=517470531583
\equiv2469887\pmod N.
\]

The two starts are the literal odd-run endpoints of the fixed canonical
heads R−1 and R/4−1. Their initial odd runs have lengths ten and eight;
the alternative source rank remains R/4 throughout the comparison.

The actual word P W_1 and alternative word Q V_1 are both replayed with
every binary guard. At the end their physical values are
1770290501819 and 590096833940, again in the relation x=3m−1, with
the new m larger than the old one.

For a positive physical state n, define h=n/2^v2(n) and its odd-head
canonical rank

\[
\rho(n)=\frac{2^{v_3(h+1)}(h+1)}{3^{v_3(h+1)}}.
\]

The exact 29-state trace, including the initial endpoint, has

\[
\min_{0\le t\le28}\rho(T^t(U-1))=258735265792>R.
\]

Whenever a displayed shifted state a is even or divisible by three, its
direct incoming odd-fiber rank 2^v3(a)a/3^v3(a) is also at least R;
the initial state's incoming rank is exactly R. The checker reconstructs
each canonical source path and all the normalizing halving steps. Thus
neither stated class pays the original R during this displayed word.
This is not an exclusion of every other incoming source or every later
clock. It shows that the expanding return can occur while these direct
original-rank comparisons remain unpaid.

## Fixed-block displacement and exact finite repetition

For these blocks define K_j(m)=d m+B_j. Since d≡a modulo N, block j
is native exactly when N divides K_j(m). A direct calculation gives

\[
K_j(f_j(m))=\frac aN K_j(m).
\]

The multiplier a is odd. Therefore each legal application removes exactly
22 factors of two from K_j. For a positive integer m, K_j(m)>0, so the
valuation is finite. This particular block can repeat exactly
floor(v2(K_j(m))/22) times before its own guard fails. The calculation is
the usual affine-displacement identity, applied to the displayed blocks;
it is not asserted as a new general block-compression theorem.

The formal fixed point −B_j/d is negative. It explains the centered
identity but is never substituted for the prescribed positive integer.
Finite replay tests the displayed block-one witnesses with one, two, three
and five consecutive repeats. The proof of the finite bound is algebraic.

## An arbitrary recharge when the block changes

The two constants differ by

\[
B_2-B_1=18432=2^{11}\cdot9.
\]

Fix any integer r≥1 and put M=N^r. Because d and a are odd, choose

\[
t\equiv-B_2d^{-1}\pmod M,\qquad
m_0\equiv(Nt-B_1)a^{-1}\pmod {NM}.
\]

Use representatives 0≤t<M and 0≤m_0<NM. For m=m_0+kNM,

\[
f_1(m)=f_1(m_0)+kaM\equiv t\pmod M.
\]

The division defining f_1(m_0) is integral because of its congruence, and
m has block one's guard. Thus M divides K_2(f_1(m)). Increasing k by one
changes K_2(f_1(m))/M by the odd integer da. Choose a nonnegative k of
the parity that makes this quotient odd, and large enough that m>0. Then

\[
v_2(K_2(f_1(m)))=22r.
\]

Since 22r>11, subtracting B_2−B_1 gives

\[
v_2(K_1(f_1(m)))=11.
\]

Applying the block-one displacement identity backwards in valuation gives

\[
v_2(K_1(m))=33.
\]

Consequently block one occurs exactly once, followed by exactly r
consecutive block-two returns before the second block's own guard fails.
Every pair is native and positive, and every block increases the driver
parameter. For example r=1 admits m=16417452044287; the finite evidence
also replays exact certificates for r=2,3,5.

The old active budget falls from 33 to 11, but the next actual block's
budget is 22r with no bound as r varies. Therefore the valuation of the
currently active defect cannot by itself be a globally decreasing measure.
Each r uses its own finite positive integer. No single infinite switching
trajectory is inferred, and this quantified construction does not assert
that the entire recharge family is unpaid relative to one fixed R.

## Controls and remaining scope

For shortcut ax+b, the image of the odd integer 2m−1 is
a m+(b−a)/2. The corresponding paired controls are (3m−2,m) for 3x−1
and (5m−2,m) for 5x+1. At m=3 the signed pair has driver reaching the
fixed point 1 and upper 7 on cycle (7,10,5). The quinary driver is on
cycle (3,8,4,2,1), while upper 13 is on cycle
(13,33,83,208,104,52,26). The shared checker replays these disjoint
positive native cycles, and the other nonterminal cycles through 17.

The affine-displacement calculation applies to control maps too. It does
not prove termination. What fails here is a proposed scalar progress rule
for two exact native return blocks; a rule involving all actual guards,
the whole carry history and the fixed original rank remains unconstructed.
The argument and finite calculations are author-recorded, without independent
whole-statement verification or a claim to resolve Collatz.
