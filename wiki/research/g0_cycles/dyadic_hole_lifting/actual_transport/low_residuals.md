---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals
desc: "Actual LOW counterexamples, adaptive primitive expansion, and the open bound on full affine constants at surviving scale."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:35:31Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/low_residuals

***

LOW concerns a complete actual normalized difference whose labels lie in
a fixed \(O(\log K)\) initial interval.
[[theory/g0_cycles/L10885_conditional_low_response_avoidance/_index|The conditional response theorem]]
pays the both-nonaligned pair/canonical class under its explicit fixed-arity
S-unit and actual-carrier hypotheses, without the affine residual bound.
This page retains that bound as a separate sufficient route and records
the counterexamples any stronger affine-constant assertion must respect.
The residual has the full affine form
\[
 Z=N(T_1)-N(T_2)=\Lambda x_a+C.
\]
Both actual primitive divisors, signed units and every presentation are
retained. The problem is to rule out a distinct close gap or pay its
occurrence on sources without an original strict certificate.
The following results have author standing only.

## Why the raw expansion has 24 terms

For a genuine triangle each coefficient is a dyadic difference divided
by its actual primitive divisor \(g_j=2^{d_j}-1\).
Multiplying \(\Lambda\) by \(G=g_1g_2\) leaves the other form's
divisor in every contribution. Its expansion costs another factor two:
there are at most four unit terms per label, hence 24 for six labels.
A 12-term argument which omits that multiplier is invalid. This does
not rule out alternative shorter expansions in particular cases.

The two retained BOD sources, at (K,E)=(306,485) and (15601,24727),
each have 24 selected close comparisons of actual presentations among
the first 28 labels. Respectively 15 and 11 of these have no vanishing
subsum at all in the full raw expansion. Thus leading degeneracy is
not necessary for a finite close gap.

One K306 example has
\[
 T_1=x_2-9x_8+8x_{17},\quad g_1=7,\ u_1=1/1728,
 \qquad
 T_2=5x_2-21x_6+16x_{20},\quad g_2=3,\ u_2=1/3072.
\]
Its full gap at x2 is
\[
 Z=-\frac{225425x_2+26620049}{7247757312},\quad -2<Z<0.
\]
All 24 terms of \(21\Lambda\) are needed for the stated no-subsum
check. These finite sources are not asserted to be free of original
strict members, so the witness does not refute asymptotic LOW avoidance
on that restricted class.

## Optimal remainder means optimal for one recorded expansion

For a fixed nonzero sum \(S=\sum z_i\), enumerate all subsets summing
to S and discard those containing a nonempty zero subset. These are
exactly its fully nondegenerate remainders. Maximize their largest
coordinate to obtain the optimal surviving amplitude.
The evidence retains every mask in a meet-in-the-middle calculation.
It does not optimize over all possible unit expansions of the same S.

The initial tests contain five distinct gap values whose chosen
presentations lose amplitude. Representative optimal fractions are
\[
 4194304/387420489,\quad262144/10460353203,\quad32/59049
\]
at K306 and \(131072/1594323,1/243\) at K15601.
Other presentations of the same gap can have different optimal
fractions. Every tested loss in this initial group has
\(C=\Lambda\), a literal first exponent 1, and \(N(2\Lambda)\ge1\).
It projects as \(Z=2\Lambda(x_{a+1}-x_a)\) to an original strict
pair. One of the required scalar norms is five. That finite pattern
does not extend to every loss.

## Literal loss without any affine pair projection

Three K306,E485 sources begin with the indicated periodic word repeated
through the first 32 letters. Their complete words are retained.
All listed actual primitive divisors equal one.

| Prefix | Actual forms and units | Optimal fraction | Global affine root |
| --- | --- | --- | --- |
| 31111131 | \(T_1=x_{16}-2x_{20}+x_{24},u_1=1/36;\ T_2=x_3-3x_{12}+2x_{23},u_2=1/48\) | \(64/81\) | \(-331186811/16425\) |
| 3111 | \(T_1=-x_2+3x_{15}-2x_{26},u_1=-1/36;\ T_2=x_{21}+x_{22}-2x_{25},u_2=-1/24\) | \(131072/177147\) | \(16067833855/9635371\) |
| 1113 | \(T_1=3x_7-x_9-2x_{25},u_1=-1/54;\ T_2=2x_{23}+x_{24}-3x_{26},u_2=-1/48\) | \(134217728/387420489\) | \(1032161841203/698996061\) |

The first and second rows retain an all-equal fallback. Both forms
in the third row are genuine triangles. Its gap is exactly
\[
 Z=\frac{-698996061x_0+1032161841203}{4398046511104}.
\]
The respective approximate gaps are -0.207448, -0.506817, -0.295538.
Each optimal remainder is unique in its recorded expansion.
The deleted terms' full affine constants are respectively
\(1/72,1/36,-43/432\), all nonzero.

For each root, the virtual states at all 306 labels are pairwise
distinct. Hence no original pair has the same affine root, at any
scalar. The separate first-28-label enumeration also finds no
canonical or bounded-family affine projection there. It includes
reduced presentations, inactive anchors, and allowed coalescing labels.
For the bounded family it solves \(p/q\) exactly in
\(qT+p(x_s-x_t)\), with nonzero coprime \(|p|,|q|\le3\),
s distinct from t at the same height, and t any presentation label.
No canonical or bounded enumeration outside that local window is claimed.

These refute the unqualified claim that optimal amplitude loss forces
a periodic root or an original-pair affine projection. They have modest
loss and already contain strict original pairs. They do not refute a
severe-loss or strict-original-free alternative.
The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/periodic_certificates|separate repeated-word certificate]]
pays them with exponent budgets/heights (36,13), (42,13), (42,12).
Thus the failure of gap projection does not eliminate a separate
original-certificate repair.

## Surviving amplitude and the full constant

Deleting leading zero groups does not delete their affine constants.
The stronger algebraic reduction is
[[theory/g0_cycles/L8609_conditional_low_affine_bound/_index|L8609]].
Large primitive divisors are expanded as geometric quotients; only
small divisors remain in \(G_s<2^{2\delta h}\). With actual content
\(V\le bh\), every nonempty remainder then has
\[
 B_*\ge\tfrac18\,2^{-(b+2\delta)h},
\]
in fixed dimension and with \(\log_2 Q\le Ah\).
This floor makes a lower bound on the fraction of the largest original
term unnecessary. The open input is instead the full affine residual bound
\[
 |C|\le A_0 B_*2^{dh},\quad d<1,
\]
for a suitable remainder, or an original-certificate/probability payer
for its failures on strict-original-free, nonaligned LOW sources.
The natural object is the sum of the discarded groups' affine constants,
not each group's leading sum or each group's constant separately.

Under the explicit S-unit premise below, this inequality excludes
distinct close gaps. It holds when the total discarded affine constant
is zero, and when the reference root is a literal nonclosing BOD
fixed point. The latter root has absolute value below 2560; it need
not project with a unit scalar.

On the 48 initial comparisons and the three nonperiodic-root examples,
the greatest observed \(|C|/B_*\) in the raw expansions is exactly
\(54480484761/17179869184<3.172\). The least \(B_*\) times the largest
actual unit denominator is 4/3. Four separate PS large-loss regressions
have \(|C|/B_*<1.537\) even when the fraction falls below \(10^{-73}\).
Those PS words are retained explicitly and are not BOD draws.
For its six-label comparison with root
\(-240856663735435684181/357665921168968373\), none of twelve fixed-prefix
BOD completions retains both coefficient vectors together with their
actual units. A second fixed test uses each of five prepended blocks and nine
closing-count residues: nine retain the coefficient vectors, none retain
both actual branches. These failures concern the declared transplants,
not every possible transfer between source laws.
The 28 adaptive tests include six genuine large-divisor comparisons;
every reconstructed surviving floor holds.
None of these finite ratios is asserted as a universal constant.

## External statement interface and exact remaining gap

The required SU-infinity-N interface is the fixed-dimensional,
archimedean statement written explicitly in L8609. The held
[[../library/evertse_1984_sums_of_s_units/_index|Evertse source card]]
records Theorem 2 display (14), whose statement form is specialized with
the chosen place subset \(\{\infty\}\); conditions (2), (3), (13)
must be retained. This is distinct from the ternary SU3 specialization.
For rational signed 2,3-units, clear denominators and divide by the
integer coordinate gcd. The resulting primitive coordinates are still
signed 2,3-units; each product over the fixed places
\(\{\infty,2,3\}\) is one, and their maximum absolute coordinate is Q.
Taking the place subset \(\{\infty\}\) in (14) yields the stated
inequality after rescaling. The finitely many arities at most N use
the minimum of their positive constants. This is a statement
specialization, not a reconstruction of the source proof.
The source proof and its Schlickewei input have not been re-derived or
accepted here, so the LOW implication is explicitly conditional on the
displayed interface. Its constants cannot be chosen anew with K.

The retained small-carrier input for nonaligned forms is also a separate
author premise (L8585); L8609 assumes its numerical content bound rather
than certifying that probability theorem. Likewise the single-state
tail theorem L8608 does not pay a root encoded by the same source word
without a union over its values or fresh independent information.

Long terminal B-G2 still allows \(\log Q=O(K)\), so the fixed-epsilon
argument need not beat a source height of order \(\log K\).
Unmatched aligned forms and simultaneous assembly remain separate gaps.
Even rational avoidance of all certificates would refute only the
stronger rational supplier. A certificate for every integral full return
still requires the literal constraints of one positive integer cycle.
No recognized external open-problem equivalence for ARB is known here.

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|shared exact evidence]]
contains every complete word and comparison needed for the stated
counterexamples and first tests. The evidence is deterministic and
checks the current inputs; no scratch result or cached output is a premise.
