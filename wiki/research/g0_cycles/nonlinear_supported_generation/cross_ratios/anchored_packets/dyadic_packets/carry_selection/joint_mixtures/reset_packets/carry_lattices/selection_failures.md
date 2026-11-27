---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/selection_failures
desc: "Joint prime payment, literal decoding, exposed faces, and return remain distinct obligations."
tags: []
sources: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/selection_failures

***

## Separate prime choices need not select one target

Take the native offset-five source w=11111211212321115, with clock (17,27), conductor 5077565=5*71*14303 and normalized class five. Its integer states are

\[
(187,283,427,643,967,1453,1091,1639,2461,1847,2773,2081,781,587,883,1327,1993).
\]

At cut eight and phases (0,1,4,10), the primitive matrix determinant is 10500440064=2^21*3*1669, coprime to the conductor. Two literal positive full-peak targets are:

| Target | Positive weights | Unpaid conductor factor | Native peak |
|---|---|---|---|
| 11112131222121114 | (215204,97032,40399,2862)/355497 | 71 | 132407/71 |
| 12121222121212212 | (34876016,14081928,16226041,6431136)/71615121 | 14303 | 16872923/14303 |

Every conductor prime is paid by some candidate, and both peaks are below 2773. This does not select one candidate paying every prime. The complete native graph below 2773, already used by L9123 and reconstructed in the evidence, has only cycles with maxima 1,5,37,49. Every one lies below the source minimum 187. Thus a target with paid native integrality, strict complete peak and a periodic positive source-hull boundary does not exist for this source, at any length. A restricted search of all 490 cut/simplex choices for source 11111152 finds no such primewise example; that narrower negative count is not the reason for the obstruction.

## Joint payment still does not imply a word

Add source phase three to the preceding phase list. The positive weights are

\[
\left(\frac{1750}{12507},\frac{1750}{10347},
\frac{8022577}{86273286},\frac{1267015}{43136643},
\frac{49053679}{86273286}\right).
\]

Their common denominator Q=86273286 is coprime to the full conductor. They give native integer boundary 611 and a literal first block 11221113 of clock (8,12), carry C_1=10073, ending at 991. Its actual states are

\[
(611,919,1381,1037,779,1171,1759,2641,991),
\]

all below the source maximum. The remaining formal clock is (9,15) and carry C_2=103079. With G=1015513, joint payment and formal closure read

\[
G\,611=3^9\,10073+2^{12}\,103079,
\quad \frac{3^9\,991+5\,103079}{2^{15}}=611.
\]

All five-donor moment and carry equations hold. Yet C_2 is not a literal carry: unique successive decoding forces prefix 1315 and leaves carry 71 for five positive exponents, below the first necessary summand 3^4. The exact odd successor path from 991 instead runs through 1489,559,841,79,121,23,37,29 and closes on (23,37,29), below the source hull. Formal positive integer endpoints are therefore not a substitute for literal words and periodic joins.

This counterexample leaves genuine joint literal selection open. It disproves the shortcut from paid formal carries to an accepted word, not the possibility of constructing carries and decoding together.

## Saturation can disappear on the required face

The two-letter binary feature hull has vertices 11:(4,5), 12:(8,5), 21:(8,7), 22:(16,7). Among length-two positive-exponent words with power moment in this hull, the only accepted points are these four vertices: at total four, the extra words 13 and 31 have carries 5 and 11 outside the vertical slice at moment 16. Thus a positive accepted packet at a vertex uses only donors of that pair type.

L9124 saturates the full packet lattice under its source hypotheses; it does not saturate the lattice of every face. An actual ordinary open example has word 211121122 and states

\[
(10217,7663,11495,17243,25865,19399,29099,43649,32737,24553).
\]

Its full two-letter matrix has maximal-minor gcd 64. The exposed 21 face has only state values 10217 and 25865, whose difference is 15648, divisible by three. The integer 10219 is between them but differs from 10217 by two, so its face point has no dyadic representation. There is no ordinary cycle in this example; the window establishes the precise failure of the full-to-face inference.

## Three-letter interior points and the remaining scalar fiber

In binary triple order (111,112,121,122,211,212,221,222), strictly positive dyadic weights

\[
(12,142,1,1,97,1,1,1)/256,\qquad
(4,4,4,4,4,156,71,9)/256
\]

give literal projected targets 121 and 131 respectively. Their moment/carry pairs are (16,23) and (32,31). This assumes all eight types occur in the same source. L9124's four-pattern criterion does not imply that hypothesis, an integer scalar in the fiber, or compatible successor fibers.

For a local check, put E=12211121122, F=1222 and w=F^3 E F^2 E, of clock (42,67), and clear only its reduced denominator to a native source. Choose the type phases (15,16,17,12,14,11,13,9). Both displayed weights give exact local literal packets with complete peaks below the source maximum. Their scalar anchors have denominators two and four. At native odd offset a reduced even denominator strictly increases under every positive-exponent step, so these particular anchors cannot close. Local literal acceptance remains useful, but it is not a cycle construction.

## Bounded paths do not force return

The full formulas and proof in L9126 give a positive reset path on one native source, confined to [10000,20000), with all coefficients paid against the source conductor and every target value below the source maximum. Its dyadic denominators grow forever. Its exact integer section has no directed cycle; allowing a coarse excursion from 10007 reaches a native cycle entirely below the source hull. Hence neither a real trap nor a high transient anchor supplies the missing periodic object.

A uniform bound on denominators in a bounded rational trap would yield finitely many values and a repeat. That is an additional missing input. Likewise, once an odd integer target value is fixed, its exact next exponent is determined; resetting its coefficients cannot steer it. The live construction must select the value and prove cyclicity using actual source arithmetic.
