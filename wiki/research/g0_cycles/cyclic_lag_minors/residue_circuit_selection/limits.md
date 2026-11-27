---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/limits
desc: "Restricted floor models, repetition repairs, Fourier granularity and failed strict-target constructions at their exact scopes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/limits

***

## Restricted shadow floors

[[theory/g0_cycles/L2987_cyclic_shadow_floor_bounds/_index|L2987 proves only the stated real floor implications]].
For the exact coprime totals

\[
A=325919355854421968365,\qquad K=205632218873398596256,
\]

the evidence proves

\[
2^{73}<Y<2^{74},\qquad 2^{139}<C<2^{140}<H(K),\qquad
H(K)=\frac{2^{18433}}3K^{17/3}.
\]

It uses 180 terms of the positive atanh series for \(\log2\) and
\(\log(3/2)\), with rational remainder bounds. For \(0<z<1\),
\(z<e^z-1<z/(1-z)\) converts those brackets to the displayed bounds.
The estimate \((2/3)^K<2^{-200}\) follows from \(K>400\).
This particular comparison \(C<H\) needs no imported source theorem.

For a conditional infinite family using upper convergents to
\(\log_2 3\), the required input is the *sector logarithm lower bound*
\(\Lambda>2^{-18433}K^{-14/3}\), not just a bound on an ordinary
cycle minimum. [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 records that qualified input]].
With it, \(C<K/(3\Lambda)<H(K)\), while the convergent upper bound
makes \(Y\) unbounded. No fresh upstream audit is asserted here, and
this conditional observation is not consumed by the circuit criterion.

To derive the strict verified-range premise from this bound, use \(Y>X\);
\(Y\ge X\) alone is insufficient:
the exact word \((2)\) at \(X=1\) defeats the latter implication.
Similarly, a fixed-window sufficient threshold \(2^h>qH\) is not
necessary. The source \(19/5\), with \(H=4\), has residue seven
modulo eight, already above the height, although \(8<qH=20\).

## Repeated blocks exceed the displayed floor class

Put \(E=(1,2)\), \(C=(2)\), \(r=2K-A\), and \(s=2A-3K\).
The word \(E^rC^s\) has the large totals above and all its one-runs
have length one. It meets the L2987 real premises for any verified-range
threshold at most \(2^{73}\). But

\[
E(x)=(9x+5)/8,\qquad E(x)+5=(9/8)(x+5).
\]

For an ordinary source, the odd endpoint after \(r\) repetitions gives
\(2^{3r+1}\mid x+5\), hence \(x+5\ge2^{3r+1}\). Its minimum is
at the beginning of the expanding \(E\)-run: \(E\) increases a
positive boundary label, the internal odd label exceeds that boundary,
and \(C\) decreases labels above one. Here \(m+5<C+5<2^{141}\),
whereas \(3r+1>141\). Thus the extra repetition floor excludes this
shadow. This applies [[theory/g0_cycles/L2956_repeated_expanding_contexts/_index|the held repetition identity]]; it does not cover every word with the same totals.

The exact smaller tests at totals \((27,17),(46,29),(65,41),(485,306)\)
all pass the one-run floors and fail the \(E\)-repetition floor. The
restricted floor model cannot justify an exhaustive selected-minor or
macro obstruction. A sufficient repetition cover remains open.

## Five closed floor controls

The exact replay reconstructs all labels with a common integer numerator
and denominator and unrolls the singleton-core macro recurrence through
both seams. All five sources pass the displayed one-run floors and the
paid singleton-core inequalities. The numbers of remaining one-runs are
74,74,77,3644,3692. The long-source minima exceed 76006; the short-source
minima do not, so no verified-range premise at that threshold is attributed
to them. The low-phase distributions are:

| Source | Odd phases at most \(256m\) | Such one-run starts | Ordered odd-label gaps below two |
| --- | ---: | ---: | ---: |
| Original 306 | 26 | 5 | 0 |
| Modified 306 | 26 | 5 | 0 |
| Third 306 | 237 | 66 | 0 |
| Long trial 1 | 98 | 31 | 0 |
| Long trial 3 | 117 | 32 | 0 |

These rational tests give no ordinary-only lower density of suitably
placed low phases. Such a theorem is unknown here, not refuted by the
rational examples. The circuit forms succeed through cancellation of
labels, without assuming this density.

## Fourier and number-field limitations

[[theory/g0_cycles/L2989_cyclic_fourier_granularity/_index|L2989 shows why a Fourier absolute-value lower floor of one is not an impossibility theorem]].
For coprime totals the ordinary raw-word count is a multiple of the
shortcut period \(A\); a bound below \(A\) is enough. Its simple
collision estimate succeeds on three small exact examples and respects
the native \(3x-1\) and \(5x+1\) controls. It fails its first generic
size test at \((27,17)\) because \(E\ge8436285>27^2\). Neither a
sharper absolute-value bound nor a signed bound is supplied.

A whole number-field norm of a substituted divisibility relation can
lose the distinguished prime-ideal information. Numerical complex norm
estimates without outward error bounds supply no exact margin and no
universal vacuity theorem. No such numerical estimate is used as a
premise of the retained circuit, floor or Fourier arguments.

## Induced coordinates do not preserve the unit target

For a one-run of length \(L\), followed by exponent \(a\ge2\), put
\(u=(n+c)/2^{L+1}\). If the next one-run length is \(L'\), direct
composition gives

\[
u'=\frac{3^{L+1}u+c(2^{a-1}-1)}{2^{a+L'}}.
\]

The ordinary prefix \(27\xrightarrow{(1,2)}31\), whose next one-run
has length four, gives \(u=7,u'=1\) and \(u'=(9u+1)/64\).
A standard unit two-odd block has numerator at least five, so this
identity does not produce an original-unit two-odd return map.

For an ordinary nontrivial word using only one and two with no adjacent
ones, group \(E=(1,2)\) and \(C=(2)\). Boundaries follow exponent
two, so \(x\equiv1\pmod6\). The positive integer coordinate
\(u=(x-1)/6\) obeys

\[
C:u\mapsto3u/4\quad(u\equiv0\pmod4),\qquad
E:u\mapsto(9u+1)/8\quad(u\equiv7\pmod8).
\]

This reduces height but changes the return family: the \(C\)-branch
has zero forcing, and the \(E\)-branch has numerator one instead of
the standard unit numerators five or seven. For native \(3x-1\) through
five, the corresponding \(E\)-branch is \((9u-1)/8\), with fixed
point one. Its native sign cannot be changed in the comparison.

A common affine change \(x=\alpha u+\beta\) preserving unit forcing
at both original exponents one and two must satisfy
\(\beta+1=\alpha\) and \(1-\beta=\alpha\); it is the identity.
After an \(E\)-branch followed by \(j\) consecutive \(C\)-branches,
the return on odd \(u\) has

\[
u_{\rm next}=\frac{3^j(9u+1)}{2^{3+2j}},\qquad
v_2(9u+1)=3+2j,\quad v_3(u_{\rm next})=j.
\]

These retain both primes but do not establish a strict ordinary unit
target or a sufficient repetition cover.

## Dyadic rounding repair

[[theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity/_index|L2990 treats different signed dyadic scales at each odd phase]],
under the explicit exponent relation \(b_i=a_i+T_{i+1}-T_i\).
Floors force the identity; ceilings and least odd ceilings force the
identity or trivial source and target. The exact finite test tries scales
from minus three through eight on all five stress words, with residuals
determined by ordinary local binary contexts. No nonidentity profile
closes. This finite result does not prove the all-scale theorem; the
written positive Green comparison does, within its stated class.

The five totals also satisfy \(2^{A+K}<7^K\) and
\(2^{A+2K}<13^K\), ruling out a positive rational target uniformly
below two or four by the closed product identity. Native \(5x+1\)
through thirteen admits scales \((-1,1,1)\) and a different ordinary
target with minimum seventeen, so even a successful native transform
need not decrease the required rank. The rational \(5/7\) profiles
preserve their rational cycle and do not supply ordinarity.

The failed common normalization and the tested signed-scale repair leave
strict-target descent open outside these precise classes. The live
construction remains the local residue-circuit selector. Its next missing
input is the closed ordinary-source packing or other selection theorem
with all costs included. No larger finite census supplies that theorem.
