---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions
desc: "Exact failures of prefix-margin pruning, unrestricted affine spanning and fixed signed or dyadic seed families."
tags: []
sources: []
created: 2026-10-29T11:00:00Z
updated: 2026-10-29T11:15:22Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions

The [[theory/g0_cycles/L10824_joint_integer_near_return_window/_index|joint window criterion]]
decides a specified source ray and target word. The results below test
specific proposed ways to force a member. They are author-recorded exact
arguments and finite checks, with no ordinary cycle exclusion.

## Closing margin is not a prefix invariant

On the rank-floor source c=14303, z=1010135 first goes to 761177 by
exponent two. Its error is −248958, outside the strict 2c window.
The complete fifteen-row prefix in L10824 has error 3776, inside that
window. Therefore rejecting every prefix whose current terminal error
is too large deletes a real later near return. Prefix congruence and
positivity can be propagated; this current-margin test cannot.

The backward half-error equation Dz=c rho−2^(a+1)s with
s=c rho·2^(−a−1) modulo D and |s|<c avoids that pruning error. In
this example s=1888 recovers the same seed. At c=1 the sole possible
s is zero, so ordinary word admission remains exactly the missing input.

## Full centered span forgets the source constraint

Let c be the minimal native forcing of a positive primitive rational
cycle, with its actual integer states all above c. Then c is odd and
prime to three, and gcd(c,x_i)=1 at every phase. At least one exponent
is one, since exponent at least two strictly decreases every state
above c. Put g=gcd_i(x_i−c). At an exponent-one row,

\[
 2(x_{i+1}-c)-3(x_i-c)=2c.
\]

Thus g divides 2c. Since gcd(g,c)=1 and all differences are even,
g=2. Consequently

\[
 \{c+\sum_i b_i(x_i-c): b_i\in\mathbb Z\}=c+2\mathbb Z.
\]

Unrestricted integer coefficients represent every odd integer and no
longer encode a useful closed-source restriction. The one-row word (2)
has exactly the near-return seeds

\[
 z=c+8j\longmapsto c+6j,\qquad 1\leq j\leq c-1.
\]

Indeed its exact valuation is two precisely when z−c is divisible by
eight; positivity above c gives j>=1, and error 2j<2c gives j<c.
There are c−1 such points at native forcing, none at ordinary forcing.
Full spanning and abundant native examples therefore do not select an
ordinary target. Constrained cyclic coefficients are outside this
inference failure.

## Complete fixed signed-seed failures

Consider only seeds x_i+x_j−c, abs(x_i−x_j)+c, 2x_i−x_j, their
reverses, and (x_i+x_j)/2 when this is odd, retaining seeds above c.
For each seed follow its unique actual orbit while all states stay above
c; require D(f)>0 and displayed R(f)<R(source). On the 306-row source
with exponents 61 at positions 0,102, exponent 60 at 204 and one
elsewhere, c=D=2^485−3^306 and G=1. The complete 187777 distinct
seeds give 22761012 eligible prefixes, none with error below 2c. The
smallest absolute error is greater than 16c.

The analogous evenly spaced four-high and six-high words split excess
179 as evenly as possible. Their complete counts are respectively
187725 seeds / 20993618 eligible prefixes and 188275 / 16180896,
again with no hit. These examples already fail the older phase-separator
filter, so they refute only this forcing-uniform fixed seed family.

The searches have a proved stopping rule. With excess at most b,
an eligible near return needs
3^k z<2^(k+b)(z+2c). Once this fails it stays false as k grows.
For b=179 it fails by k=2b+2 even after replacing z+2c with 3z.
Excess spent and a state at or below c also cannot be repaired in a
prefix required to stay above c. The checker exhausts precisely this
domain; it does not assume a general stopping-time bound.

## An all-shortcut affine obstruction and its next scalar repair

[[theory/g0_cycles/L12543_all_phase_affine_separator_floor/_index|L12543 records the complete fixed-family witness and its repair]].

Write odd(L)=abs(L)/2^v2(L) for nonzero integer L. The explicit word
in `evidence/assets/joint_selector_adversary_witness.json` has
K=306,A=485,G=1,c=D, primitive rank (179,151), minimum above 6621c,
and density below 8/5. Let Y_0,...,Y_484 be every state of its
shortcut period, including even states. Exhaust all i<=j and the four
forms

\[
 Y_i-Y_j,\quad Y_i+Y_j-2c,\quad
 2Y_i-Y_j-c,\quad 2Y_j-Y_i-c.                         \tag{1}
\]

Of 471420 evaluations, 485 are zero; every nonzero value has odd
part at least c. The minimum equals c, already forced by an even edge
Y_j=2Y_i through the form 2Y_i−Y_j−c=−c. Its old pair minimum is
approximately 1.1072043000762448. Coprime counts prove primitivity,
and full reconstruction checks every source row and the closing seam.

This is an all-height failure for the one-row construction
z=c+2^h abs(L), L from (1): exponent two and odd endpoints require
h+v2(L)>=3, so its error is at least 2 odd(L)>=2c. It is not a
failure of every longer target path, every scalar coefficient or every
higher-support construction.

An extra scalar subtraction repairs this same source. At phases 378,400,
L=Y_378−Y_400 has valuation 11. Put n=odd(L). Then c<n<3c and
v2(n−c)=2, giving

\[
 d=(n-c)/4,\qquad 0<d<c,\qquad
 c+8d\longmapsto c+6d.
\]

The exact d is retained in the witness; d/c is approximately
0.026801075019061187. The literal one-row error is −2d, with both
states above c and rank (1,1). It remains an open native path. On the
other retained binary 306-row word, already
odd(2x_12−x_265−c)<c, with valuation ten and ratio approximately
0.4018233939465353; the stronger word above is needed to test (1).

Repeated n↦odd(n−c) strictly decreases an odd n>c until it reaches
at most c. If n is not divisible by c it cannot finish at c, since
reversing a step preserves divisibility by c. This explains many native
repairs. At c=1 every integer is divisible by c and the endpoint is
one. Source closure supplies no exclusion of this terminal-c case.
Thus unbounded scalar normalization is not an ordinary separator theorem.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/binary_carries|source-preserving block repair]] instead retains
phase and height. Its missing periodic carry is stated explicitly.
