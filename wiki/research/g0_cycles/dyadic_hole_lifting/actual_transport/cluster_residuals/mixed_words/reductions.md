---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/reductions
desc: "Actual H/L homotheties, prime-part rigidity and complete short-word exclusions."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-10-29T03:49:08Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/reductions

***

Standing: author-recorded conditional mathematics. The source convention,
actual canonical normalization and alignment are fixed in
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual-transport conventions]].
No independent tier, mixed extension of L8602, external source-proof
acceptance or integer-cycle conclusion is asserted.

Setting (the two-cluster H/L geometry, inheriting LAST => high-leading
equality and quietness+closeness => K1=0, the order lemma of terminal_slopes
2.3, nonclosing words, actual content carrier |U|>=2^(-C Theta), cluster
separation W>>Theta). H=(a;b,c): one low label a, high labels b<c, upper word
w=e_b...e_(c-1) with r letters, exponent F, P_w=3^r/2^F, n_w=2^F T_w(0), fixed
point phi_w=T_w(0)/(1-P_w) (odd denominator). m=|h_c-h_b|>=1, p=2^m,
q_H=2^(h_top-h_a), g_H=2^(e_H)-1, e_H=gcd(m,h_mid-h_a). L=(A,B;C): h_A<h_B<h_C,
d=h_B-h_A, D0=2^d, q_L=2^(h_C-h_B), g_L=2^(e_L)-1, e_L=gcd(X0,d),
M=(D0 mu_B-mu_A)/(D0-1), B0=(D0 z_B-z_A)/(D0-1), z_i=T_(0->i)(0).
U_H=N(T_H)/raw_H and U_L=N(T_L)/raw_L are the actual signed units divided by
the actual primitive divisors, relative to the raw orientations below.

## 1 General residual identity (proved; exact)

Up (h_c>h_b): raw_H=q_H(x_c-x_b)-(p-1)(Y-x_a), Y=(p x_c-x_b)/(p-1),
lambda=(pP_w-1)/(p-1). Down (h_b>h_c): raw_H=q_H(x_c-x_b)-(p-1)(x_a-Y),
Y=(p x_b-x_c)/(p-1), lambda=(p-P_w)/(p-1). In both cases

    Y - phi_w = lambda (x_b - phi_w)                              (HOM)

(affine maps with a common fixed point commute, so Y o T_w = T_w o Y), and
raw_L=q_L(D0-1)(x_C-Mx0-B0)+(x_B-x_A). For C>=b the two forced equalities are

    |U_H| q_H |P_w-1| = U_L q_L (D0-1) P_C          (AMP)
    B0 = T_(b->C)(phi_w)                             (K1)

and for C<b: AMP with P_C replaced by 1/P_(C->b), and T_(C->b)(B0)=phi_w.
After AMP and K1 the gap is exactly

    Z = U_L[q_L(D0-1)M x0-(x_B-x_A)] - |U_H|(p-1)|Y-x_a|.          (G1)

H1 and H3 are the cases w=1 (phi=-1) and w=3 (phi=1/5). Checked exactly on
the K306 witness (AMP, K1-as-transport, G1, all valuations below) and on 1,513
random H forms over 128 distinct H words (HOM, raw form = primitive form times
2^gcd-1, binary content = virtual agreement). general_identities.py.

## 2 AMP rigidity (proved; elementary)

Taking prime-to-6 parts of AMP (q's are powers of 2, P's are 2,3-units,
3^r-2^F is prime to 6, g's are odd):

    |3^r-2^F| * 3^j * (2^(e_L)-1) = (2^(e_H)-1)(2^d-1),  j>=0,
    e_L | d,  e_H | m.                                             (RIG)

Bound on d: if t=d/e_L>=2 then (2^d-1)/(2^(e_L)-1)>=2^(d/2), and LTE gives
j<=2+log3(e_H d), so 2^(d/2)<=9 e_H d N, N=|3^r-2^F|. If t=1 then
2^(e_H)-1=3^j N with e_H|m. For m=1 this forces N=1, hence r<=2. For m>=2,
N>=2^min(F,r alpha)(2^(m-1.01)-1)>2^m once r>=3. Either way t=1 is impossible
for r>=3. The exact factoring-free enumeration rigidity.py (every d through
the proved bound, r<=200, with the d=e_L family treated separately) over every BOD
shape F=r+2t', t'<=floor((r+6)/4), and every m with |m-(r alpha-F)|<1.01,
yield exactly eight shapes. Both are complete for each r, by the d bound:

| (r,F) | words | N | forced (d,e_L) |
| --- | --- | --- | --- |
| (1,1) | 1 | 1 | d=e_L any, or (2,1),(6,3) |
| (1,3) | 3 | 5 | (4,1),(4,2) |
| (2,2) | 11 | 5 | (4,1),(4,2) |
| (2,4) | 13,31 | 7 | (3,1),(6,1),(6,2) |
| (3,3) | 111 | 19 | (18,9) |
| (3,5) | 113,131,311 | 5 | (4,1),(4,2) |
| (4,4) | 1111 | 65 | (12,3),(12,6) |
| (4,6) | 1113,1131,1311,3111 | 17 | (8,4) |

(A first, looser m window admitted w=33 with e_H=4, m=4. HW allows only
m in {2,3}, so 33 is not rigid.) The long up case r>=201 is excluded
conditionally by [the effective estimate](long_words.md). Down shapes need
F>r alpha-1.01 and F<=1.5r+3, hence r<=46: all are covered. For up shapes the binary congruence of RIG modulo
2^min(e_H,e_L,F) gives 3^(j+r)==-1, so e_H<=2 or e_L<=2. RIG is then a
6-term {2,3}-unit equation with bounded coefficients. No external S-unit finiteness or effective logarithmic-form theorem
is a premise here. An effective estimate for the displayed equation is
still missing; in the e_H<=2 subcase the 2-adic expansion forces
e_L=2+v2(J+r) (or e_L=1). No solution for
5<=r<=200 (5,270 shapes for 31<=r<=200).

## 3 K1 valuations (proved)

Since x_C-B0=P_C(x_b-phi_w) and v2(z_i)=-S_i (i>=1):

    v2(x_b-phi_w) = F_bC - nu,   nu:=-v2(B0) = max(S_A, S_B-d)     (K1-2)

unless S_A=S_B-d. By HW that cancellation needs d in {1,2}. Also
B0 == c_bC mod 3^R (phi_w is 3-integral), and B0>0 whenever A precedes B or A=0.

## 4 Closeness threshold (proved, extends H1-SIZE/H3)

The binary valuations of AMP give
q_H|P_w-1|M x0/P_C = 2^(s_H-s_L+h_C-h_B)|3^r-2^F|M x0/3^R. With M x0<[D0/(D0-1)]2^(h_B+1)
and x_C<=P_C x_b(1+64/x_b), G1 and |Z|<2 force (C>=c, F_cC=S_C-S_c)

    s_H > F_cC + (s_L-1) + log2 Lambda_w - log2(D0/(D0-1)) - o(1),
    Lambda_w = (p-1)lambda/|P_w-1|,                                  (THR)

and s_H=v2(x_a-Y) while it is below v2(q_H(x_c-x_b)). With the forced d, the
D0 correction is at most log2(16/15) except for w=1.

## 5. Complete local exclusions and their scope

For preceding C, K1 transports B0 to an odd-denominator odd cycle point.
A negative binary valuation becomes more negative under every positive
exponent branch, so B0 must be 2-integral. At d>=3 the lower terms cannot
tie. Integrality forces A=0 and S_B<=d; HW then forces B<=2 and d<=2,
a contradiction. For w=1 and d=1,2, any tied cancellation is a one- or
two-letter all-one interval. Direct substitution makes every 2-integral
B0 positive, so it cannot map to -1. Barycenters in arbitrary temporal
order need not be positive; a negative nonintegral one does not evade
the valuation argument.

The run-relative content proof strips only common literal words with
enough final-oddness precision. For all-one words retain
max(0,-v2(lambda)) ones before the first defect. For rotations of 1113,
retain one complete period before the departure and strip only older
copies. Exact commutation then reduces every first departure to a finite
rooted tree. Every tree in relative_cert.py closes:

| H word / m | sigma | leaves | maximum reduced upper length |
| --- | --- | --- | --- |
| 1 / 1 | 3 | 1 | 1 |
| 11 / 1 | 2 | 1 | 2 |
| 11 / 2 | 11 | 3 | 4 |
| 111 / 1 | 0 | 1 | 3 |
| 1111 / 2 | 0 | 1 | 3 |
| 1111 / 3 | 1 | 1 | 2 |
| each rotation of 1113 | -2 | 4 | 8 |

For all-one H word 1^r, K1 forces b->C=1^j 3 g, G=sum(g)>=1.
The threshold and s_H<=j+sigma exclude the class when
sigma<4-r+tau, with tau=log2(Lambda_w*(1-2^-d)). The respective lower
bounds for tau in the six all-one rows are 1, 1.392, 2.585, 1.276,
2.245 and 3.282. Only 11/m2 leaves G<=7; the exact K1 search has
26 targets and no initial-word hit. Rotations of 1113 have d=8 and
sigma=-2, so the threshold would require -v2(B0)<1, excluded by the
preceding valuation argument.

For closed shapes 3,13,31,113,131,311, closed_check.py keeps every upper
word representing each target, not just one representative per value.
It closes the entire content tree, bounds the remaining terminal exponent
sum by the exact threshold, and reconstructs every initial K1 hit.
The 3/m2 case has 15 initial hits and 21 upper-word comparisons; their
threshold ratios are at most 1/696. The three rotations of 113 each have
9 hits and 9 comparisons, with ratios at most 1/7104. The other cases
have no K1 hit. Every comparison has a closed content tree. The strict
positive ratio margins justify eventual exclusion, including the short
terminal words not covered by the single-edge long-terminal estimate.

The resonant shape 111/m2 has unbounded admissible local content and needs
the complete initial-word numerator. The [resonant exclusion](resonance.md)
supplies its contradiction under the actual precision hypothesis
W_H>=G+5, together with the same nonclosing and initial phase-zero BOD
conditions. In particular it does not assume a uniform binary-content cap.

Conclusion: under the complete stated genuine H/L source, actual-carrier,
separation, quietness and closeness hypotheses, the retained finite shape
reduction leaves only the long up case r>=201. The
[conditional effective exclusion](long_words.md) pays that case under its
additional Matveev statement premise. This composition does not classify other
support distributions, fallbacks, unmatched aligned forms, or supply an
integral full-return certificate.
