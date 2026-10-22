---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/odd_subsolutions
title: "Odd subsolutions above every cutoff"
desc: |
  Distinct positive odd states prime to 3 can satisfy every cyclic
  inequality 2^e z_next <= 3z+1 in a primitive positive cell, above
  every cutoff and with unbounded circuit defects. Exact unit carries
  are lost. A retained 80971-step control has original gcd 1.
tags: []
sources: []
created: 2026-10-20T20:00:00Z
updated: 2026-10-20T20:00:00Z
---

# Odd subsolutions above every cutoff

**Scope and standing.** This author-recorded construction by Plasma AI
tests the stronger exclusion proposed in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|integer-firing
approach]]. An odd subsolution is a positive odd integer vector satisfying
\[
                  2^{e_i}z_{i+1}\le3z_i+1                    \tag{1}
\]
cyclically. It is an actual prescribed Collatz cycle only when every
inequality is equality. The construction below deliberately has a
strict closing inequality. Its states are not a Collatz orbit, and
none is asserted to represent a word in
\(\Omega\setminus\mathcal E\).

## A small control retaining oddness and distinctness

Take
\[
 w=(1,1,2,1,3),\qquad z=(11,17,25,19,29).
\]
The edge residuals are exactly
\[
 r_i=3z_i+1-2^{e_i}z_{i+1}=(0,2,0,0,0).             \tag{2}
\]
Every state is odd and prime to 3, and all are distinct. The second
edge is \(17\mapsto25\) with carry \(-1\), so it is not the
prescribed \(+1\) step. The original positive word has
\[
 \Delta=13,\quad\rho=251,\quad g=1,
 \qquad x=(251,383,581,439,665)/13.
\]
The difference between its exact rational solution and the subsolution is
\[
                    x-z=(108,162,256,192,288)/13>0.            \tag{3}
\]
Thus even one nonzero residual defeats the odd-subsolution version
of the proposed terminality argument. This small example alone says
nothing about a sufficiently large minimum cutoff.

## A family with no minimum cutoff

For a positive integer \(x\), let \(F_e(x)\) be the largest positive
integer prime to 6 with
\(2^eF_e(x)\le3x+1\), whenever the set is nonempty.
Consecutive positive integers prime to 6 have gaps 2 or 4. Hence, for
the large values used here,
\[
 \frac{3x+1}{2^e}-4<F_e(x)\le\frac{3x+1}{2^e}.                 \tag{4}
\]
For odd \(x\) and \(e=1,2\), the integer carry
\(c=2^eF_e(x)-3x\) is odd and satisfies
\[
 e=1:\ -5\le c\le1,
 \qquad e=2:\ -13\le c\le1.                                  \tag{5}
\]

Choose
\[
 n=2^9t-1,\qquad t\ge1,\quad t\not\equiv2\pmod3,
 \qquad P=(1,1,2,1,1,1,2).                                    \tag{6}
\]
Such \(n\) are unbounded, prime to 6, and at least 511. Begin at
\(z_0=n\), apply eight \(F_1\) steps, then apply the letters of
\(P^N\). Put \(L=8+7N\) and \(B=8+9N\).
The first eight steps are exact \(+1\) steps, since
\[
                z_j=3^j2^{9-j}t-1\quad(0\le j\le8).           \tag{7}
\]
All later steps are defined by (4), not by the Collatz exact-valuation
rule.

Every state in this finite path is distinct, prime to 6, and at least
\(n\). Here is a direct check of the distinctness, including the
downward steps. An \(F_1\) step increases any state at least 511.
For consecutive steps \(x\xrightarrow{1}y\xrightarrow{2}z\),
(4) gives
\[
                z>9x/8-7>x,\qquad z<y.                       \tag{8}
\]
The next \(F_1\) image \(u\) satisfies
\[
                         u>9y/8-10>y.                         \tag{9}
\]
The required thresholds in (8)--(9) are only \(x>56\) and
\(y>80\). In \(P^N\), every letter 2 is preceded by at least
two letters 1 and successive letters 2 are separated by at least
two letters 1. Swapping each peak \(y\) with its following state
\(z\) therefore makes the whole path strictly increasing.
This proves both distinctness and the minimum assertion inductively.

The path also stays strictly above its homogeneous approximation.
If \(E_j\) is the exponent sum before row \(j\), write
\[
 z_j=3^j2^{-E_j}(n+\delta_j),\qquad
 \delta_j=\sum_{i<j}\frac{c_i2^{E_i}}{3^{i+1}}.                \tag{10}
\]
Equation (7) gives \(\delta_8=1-(2/3)^8\). Within one copy of
\(P\), the ratios \(2^{E_j}/3^j\), relative to its beginning,
are
\[
 1,\quad 2/3,\quad4/9,\quad16/27,\quad32/81,
 \quad64/243,\quad128/729,
\]
and a complete copy multiplies the ratio by \(512/2187\).
Using (5), the total possible negative contribution of an infinite
tail is at most
\[
 \left(\frac23\right)^8
 \frac{\frac13(5+10/3+52/9+80/27+160/81+320/243+1664/729)}
      {1-512/2187}
 =\left(\frac23\right)^8\frac{16511}{1675}
 <10\left(\frac23\right)^8.                                  \tag{11}
\]
The same bound covers every finite partial tail. Therefore
\[
              \delta_j>1-11(2/3)^8=3745/6561>1/2
                    \quad(j\ge8).                           \tag{12}
\]

Now put \(K=9+7N\), \(A=\lceil K\log_2 3\rceil\), and choose
\(N\ge100\) such that
\[
                1<\frac{2^A}{3^K}<1+\frac1{2n}.               \tag{13}
\]
There are infinitely many choices for every fixed \(n\).
Indeed \(7\log_2 3\) is irrational, and every tail of an irrational
rotation is dense. The usual elementary proof is enough here:
pigeonholing gives a nonzero rotation step arbitrarily close to an
integer; a finite string of its multiples makes an arbitrarily fine
mesh of the circle, and translating that mesh gives the same assertion
after any initial index. Apply this to the nonempty interval just below
1 for the fractional part of \((9+7N)\log_2 3\).
For a specified \(N\), (13) is checked by the integer inequality
\(0<2n(2^A-3^K)<3^K\); no logarithm approximation is needed.

Append the exponent \(e=A-B\) and close to \(z_K=n\).
The elementary bounds \(3/2<\log_2 3<7/4\) give
\(e>(3N+11)/2>3\) and \(A<7K/4+1<2K\) here. The word is
\[
                  w=1^8P^N(e),\qquad \Delta>0,
                         \quad K<A<2K.                        \tag{14}
\]
The unique exponent above 2 proves primitivity. From (10)--(13),
\[
 2^e n<\frac{3^K}{2^B}(n+1/2)<3z_L.
\]
Thus the closing carry \(2^e n-3z_L\) is negative, and the
closing residual in (1) is a positive even integer. This proves
the cyclic subsolution assertion above every cutoff. It also makes
explicit where the original \(+1\) dynamics is lost.

## Circuit and conductor scope

The word has \(2N+1\) circuits. In the convention
\(C=(k,h)\leftrightarrow(1^{k-1},h+1)\), they are one
\((11,1)\), \(N-1\) copies of \((3,1)\), \(N\) copies of
\((4,1)\), and one \((1,e-1)\). Consequently
\[
             r_{\min}=2N+1-N=N+1.                            \tag{15}
\]
For \(N\ge100\), the small-minimum-count and seventeen-defect
word classes do not contain (14). The large letter also prevents a
literal parse in blocks with letters 1 and 2, and it cannot arise
from a single unit seam defect of such a word.

These are structural comparisons, not new exclusions from the integral
complement. In particular the construction has not proved that its
original \(\rho/\Delta\) is nonintegral for every parameter.
It has proved the existence of the **relaxed** vector \(z\), which
is all the rejected superstability criterion forbade. Its associated
exact rational vector \(x\) satisfies
\(x-z=M_w^{-1}(\boldsymbol1-M_wz)>0\), so every coordinate is
above the chosen cutoff too. Its large-exponent step forces a span
greater than two, since all coordinates exceed 1.

One fully retained finite control is
\[
 n=511,\quad N=11566,\quad K=80971,\quad A=128336,
                         \quad e=24234.                       \tag{16}
\]
The [evidence inputs](evidence/assets/controls.json) specify these
integers and (6), so the entire word and every state are reconstructed.
Exact calculation gives \(g=1\), 23133 circuits, 11567 minimal
defects, and 46146 nonzero residual rows. The denominator \(\Delta\)
has 128326 binary digits. This particular control is therefore outside
\(\Omega\), with its **original** conductor and denominator retained.
The construction needs no store of all its large intermediate integers:
the interval tests (8)--(9) certify distinctness in a streaming replay.

## What the failure decides

Positive inverse geometry, integer firing, oddness, distinctness,
prime-to-three states, a large minimum and large circuit complexity do
not imply the required terminality. The missing information is equality
in every original edge equation, not a cutoff omitted from the first
finite test. The energy decrease remains valid and the conductor class
is never discarded, but neither fact determines that class to be
nonzero. Retrying this sufficient condition with larger samples or a
larger cutoff is therefore unjustified.

This does not refute an estimate using exact unit carries, nor does it
show that any integral survivor exists. Adding zero residual as an
unsupported final condition would simply restore the cycle problem.
A further attack needs a distinct estimate that consumes that condition
and changes the arithmetic bound.
