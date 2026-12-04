---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/one_edge_exclusions
desc: "Actual binary contents and complete residual amplitudes exclude two forward one-edge H/L classes."
tags: []
sources: []
created: 2026-10-29T00:48:18Z
updated: 2026-10-29T00:48:18Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/one_edge_exclusions

***

Standing: author argument only. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|literal-source conventions]] retain actual primitive coefficients, signed normalizers and one positive rational full return. No integer coverage, probability theorem, source-proof acceptance or independent verification is asserted. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|runnable evidence]] reconstructs all required inputs.

## 1. an exponent-1 H edge with the L upper label later

Standing: author proof, at the following exact scope. Assume the positive
BOD source is sufficiently large for the state/multiplier order lemma
in terminal_slopes.md, section 2.3. Let H have one initial label a and its two high labels
b,c=b+1, with e_b=1 and distinct heights. Then h_c=h_b+1. Let L have
height-ordered initial labels A,B and a high label C>=c. Require all
mentioned forward words to be nonclosing; the forced initial words below
also remain nonclosing. Suppose the actual high-leading equality and
K1=0 hold. Set

    D0=2^(h_B-h_A)>1, q_H=2^(h_c-h_a),
    q_L=2^(h_C-h_B), g_L=2^gcd(h_C-h_B,h_B-h_A)-1,
    U_L=u_L/g_L, P_C=mu_C/mu_b,
    M=(D0 mu_B-mu_A)/(D0-1),
    B0=(D0 z_B-z_A)/(D0-1).

Here z_i=T_(0->i)(0), so all intercepts are retained. With positive-top
orientation both actual units are positive once the clusters separate:
H's leading term is positive, while the L barycenter is below 2x_B and
x_C>2x_B. The primitive H divisor is 1. The two equalities become

    u_H q_H/2 = U_L q_L(D0-1)P_C,
    B0=T_(b->C)(-1).                                      (H1)

The exact remaining gap is

    Z/u_H = [q_H/(2P_C)] M x0 + x_a-2x_b-1
            -(U_L/u_H)(x_B-x_A).                          (H1-GAP)

This identity contains the entire leftover amplitude, not merely the
virtual point. It follows by writing

    T_H=q_H(x_c-x_b)+x_a+x_b-2x_c,
    g_L T_L=q_L(D0-1)(x_C-Mx0-B0)+(x_B-x_A),

and using x_c=(3x_b+1)/2. Thus no whole high slope was silently set to
zero and no first-response equation was substituted for an affine one.

### 1.1 Two impossible lower intercepts

For any genuine initial height barycenter, B0 is neither -1 nor -1/4,
under the eventual state/multiplier ordering. Here the two initial labels
may have either temporal order; write j<k temporarily and d=h_k-h_j!=0.

For B0=-1 the equation is

    2^d(z_k+1)=z_j+1.

For every i>=0, v2(z_i+1)=-S_i (including i=0). Hence d=S_k-S_j>0.
Actual positive height order then gives mu_k>mu_j; since z_k is a
positive affine image of z_j, z_k>z_j. This contradicts the equation.

For B0=-1/4 put y_i=4z_i+1>0. Its binary valuation is 2-S_i when
S_i>=3. If S_j>=3, the same argument forces d=S_k-S_j>0 and gives the
same contradiction. The only earlier exceptions are S_j=0,1,2. Their
values y_j are respectively 1,3,6, and their valuations are 0,0,1.
For S_k>=3, the identity 2^d y_k=y_j forces respectively
d=S_k-2,S_k-2,S_k-1. Positivity y_k>1 leaves no case for y_j=1,
only S_k=3 for y_j=3 or 6, and that prefix must be 111. It has
y_k=21/2, which fails both equalities. The cases S_k<=2 are direct:
the only identity is y_2/2=y_1, requiring d=-1 on the actual exponent-1
edge from label 1 to label 2, whose height cannot decrease. This also
explains why dropping the actual height condition really fails:
z_1=1/2,z_2=5/4 with the nonliteral choice d=-1 gives B0=-1/4.

### 1.2 Actual contents force a forbidden word

If every letter from b to C is 1, H1 would give B0=-1. Otherwise let
the word begin 1^r 3, with r>=1, and let G be the total exponent after
this first 3, before C. If G=0, H1 gives B0=-1/4. Thus G>=1.
Write F=r+3+G and R=C-b. Literalness of the prefix 1^r3 gives

    x_b+1=2^(r+1)k,
    3^(r+1) k == 5 (mod 8).

These are equalities/congruences in rationals with odd denominator.
The odd virtual state Y=2x_b+1 follows 1^(r+1), then exponent 2:
after those r+1 ones the next numerator is
2(3^(r+2)k-1), which has valuation exactly 2. This is a forbidden BOD
letter. If h_c-h_a>=4, the term q_H(x_c-x_b) is divisible by
2^(r+4). Therefore s_H>=r+4 would imply x_a==Y modulo 2^(r+4),
forcing precisely that forbidden word, including its final oddness bit.
Consequently

    s_H<=r+3.                                              (H1-CONT)

This argument FORCES forward literalness using the actual content; it
does not assume a virtual point stays odd after its last known edge.

### 1.3 The remaining amplitude is too large to be close

Taking binary valuations in the first H1 identity, with the actual odd
g_L and D0-1 retained, gives

    q_H/(2P_C)=2^(h_C-h_B+s_H-s_L)/3^R.

The order lemma gives M>0, and
M x0 < D0*x_B/(D0-1) < [D0/(D0-1)]2^(h_B+1).
Also x_C=P_C x_b+c_W, with 0<c_W/P_C<=64 by DENS. Thus

    ([q_H/(2P_C)] M x0)/x_b
      < [D0/(D0-1)] 2^(s_H-s_L+1-F)(1+64/x_b)
      <=2^(1-G)(1+64/x_b)
      <=1+64/x_b.                                         (H1-SIZE)

Here s_L>=1 is the actual evenness of an integer zero-sum form at odd
literal vertices, and H1-CONT supplies the other valuation bound.
Since x_B-x_A>0, H1-GAP now yields

    Z/u_H < x_a-x_b+63.

If h_c-h_a>=4 then x_a<x_b/4. For x_b>=252 this proves

    Z < -u_H x_b/2.                                       (H1-EXCL)

In particular a close gap would require u_H x_b<4. On the existing
nonaligned content carrier u_H>=2^(-C Theta), a sufficiently separated
high cluster makes that impossible. This excludes the stated one-edge
H/L class even without using Q further. It does not bound an unmatched
aligned form's ternary content and does not supply the global carrier.

The actual witness in mixed_identity.md satisfies H1-GAP and the stronger
negative bound exactly. mixed_single_edge_checks.py also checks the
forbidden-word algebra at r=1,...,20 and the negative height control.
Those checks support the displayed proof; finite r is not the claimed
reason the bound is uniform.

## 2. an exponent-3 H edge and a sufficiently later L label

Standing: author proof with a finite, exhaustively checked local
certificate. No independent verification tier is asserted. This is a
second repair of the actual-amplitude branch, not an extension by
analogy of section 1's forbidden-2 calculation.

Let H have labels a; b,c=b+1, e_b=3 and distinct heights. At large
positive states m=h_b-h_c is 1 or 2. Put M0=2^m, q_H=2^(h_b-h_a),
g_H=2^gcd(h_c-h_a,m)-1 (an actual odd divisor of M0-1), and U_H=u_H/g_H.
The exact raw identity is

    g_H T_H=q_H(x_b-x_c)+(M0-1)x_a+x_c-M0 x_b.

The relevant virtual initial state is

    Y=(M0 x_b-x_c)/(M0-1)
     =[(8M0-3)x_b-1]/[8(M0-1)].

When h_b-h_a>=22, large binary content forces x_a to agree with Y
modulo the same power of two: x_b-x_c is even and the q_H term vanishes
at every precision used below. The coefficient M0-1 and the actual
primitive divisor are odd, so neither changes this binary implication.

### 2.1 Finite certificate for the binary content bound

The allowed local source words are precisely those with a phase in the
four-letter partition for which each intersected block contains at most
one 3. Allowing all four phases is a superset of both actual endpoint
phases. For an upper word w of total exponent F, its literal residue
including the final oddness bit is known modulo 2^(F+1). The affine
formula for Y loses exactly three binary bits, so Y is known modulo
2^(F-2). Its forced valuation prefix can be inspected only while the
required oddness bit lies below this precision.

The finite prefix tree closes as follows:

| m | largest upper length | obstruction leaves | complete admissible words at that length | largest required Y precision | largest Y prefix length |
| --- | --- | --- | --- | --- | --- |
| 1 | 5 | 4 | 5 | 7 | 3 |
| 2 | 15 | 24 | 490 | 22 | 11 |

At each leaf Y either has an exponent outside {1,3}, or its forced
prefix admits no four-letter phase with at most one 3 per block. Every
admissible full upper prefix has exactly one obstruction leaf. For each
leaf the retained required bits are sum(forced exponents)+1 <= F-2;
no unknown suffix bit is inspected. Changing the upper residue by
2^(F+1) changes Y by an odd multiple of 2^(F-2), proving that the
certificate applies to the entire residue class.

The complete leaves are retained in evidence/assets/mixed_edge_prefixes.json.
The separate direct checker mixed_three_edge_certificate.py enumerates
all admissible full prefixes and verifies unique leaf coverage, exact
residues, every forced obstruction, and every precision bound. It
recomputes the required maximum precision from the leaves. Cached
success is never an input. This is an algorithmically separate coverage
check at author standing, not an independent verification tier.
It also checks 12 actual H forms on the mixed_identity.md literal source,
including both height drops and their actual primitive divisors, and the
complete H3 gap expansion with BOTH uncancelled defects retained. Thus the
gap algebra is tested without assuming the equalities have examples in
this subfamily.

Hence, provided the b-prefix of length 15 and the a-prefix of length
11 are nonclosing, the actual contents obey

    s_H<=6 if m=1;   s_H<=21 if m=2.                       (H3-CONT)

This finite certificate proves only a local BOD content bound. It is
neither an ordinary-orbit finite graph nor integer-cycle coverage.

### 2.2 Return the bound to the entire gap

Use L's D0,q_L,U_L,M,B0 from section 1, and let C>=c. The virtual
fixed point of H's exponent-3 edge is 1/5. High-leading and K1=0 give

    U_H q_H*(5/8)=U_L q_L(D0-1)P_C,
    B0=T_(b->C)(1/5).

Their exact residual is

    Z/U_H = [q_H*(5/8)/P_C] M x0
            +(M0-1)x_a-(M0-3/8)x_b+1/8
            -(U_L/U_H)(x_B-x_A).                         (H3-GAP)

Writing F=S_C-S_b, R=C-b and using binary valuations in the amplitude
identity gives

    q_H*(5/8)/P_C = 5*2^(h_C-h_B+s_H-s_L)/3^R.

The same positive-size argument as H1-SIZE bounds the first term
divided by x_b by

    5*[D0/(D0-1)]2^(s_H-s_L+1-F)(1+64/x_b)
      <=5*2^(s_H+1-F)(1+64/x_b).

If F>=26, H3-CONT and x_b>=64 make this strictly less than 5/8.
The separation h_b-h_a>=22 implies x_a<x_b/16. Since
M0-1<=3, M0-3/8>=13/8, and the last pair term is negative,

    Z < -U_H x_b/2.                                      (H3-EXCL)

The source carrier and g_H<=3 exclude closeness on separated clusters.
F>=26 and DENS in fact leave enough room for the required 15 upper
nonclosing letters; the initial eleven letters are also explicitly
required. Keeping those requirements visible avoids using the
certificate through the exceptional closing edge.

For C closer than F=26, for C before b, and for longer H upper words,
this argument supplies no classification. These are remaining cases,
not examples refuting H3-EXCL.

## 3. Remaining configurations and controls

The transfer of the exponent-1 first-defect argument
to a longer H word is also false as a local claim. For H word 11 and
height gap 2, its virtual initial state satisfies

    Y+1=(8/3)(x_b+1).

At x_b=55 the upper prefix is 113, whereas Y=445/3 has prefix
111113. Its next defect is still the allowed exponent 3, not exponent
2. This is a first test of the natural extension, not an actual mixed
canonical counterexample. The general repair needs to track the affine
relation after that allowed defect; section 1's one-step contradiction
cannot simply be copied. No uniform finite closure for variable H
words is proved or asserted. The short exponent-3 and preceding-C cases
also remain open at their simultaneous amplitude/intercept/close
classification, with actual units still retained.

The remaining general input is therefore precise: classify the
simultaneous high-leading and K1=0 equations TOGETHER WITH closeness
and Q (or an equivalent lower gap bound), outside H1-EXCL and
H3-EXCL, at the actual content carrier. A classification from just the
two equalities is not the correct nonvanishing statement. It must allow
the actual solutions of mixed_identity.md and control their residual.

No global rational assembly is concluded. Unmatched aligned forms,
other grouped-weight patterns, conditional source/probability inputs
and the integer full-return supplier remain as in the complete supplier sketch. The
integral supplier is still equivalent to L526; these rational conditional
subclass exclusions do not reduce that final equivalence. No recognized
published open-problem implication for the isolated residual
classification is known here in either direction.

Controls: H1 uses the 3x+1 fixed point -1, H3 uses 1/5, and both use the
specific BOD block restriction and the literal content congruence of one
rational source. The forbidden-2 step and finite block certificate do
not apply to the native control cycles (the generic shifts remain x-1
and x+1/3, as already checked in transport_controls.py). No formula was
ported by dropping +1, and no virtual point was declared an ordinary
integer orbit. The positive full-return counterexample is rational; it
does not weaken the integer norm bound or refute L526.

[[theory/g0_cycles/L10893_forward_one_edge_mixed_exclusion/_index|L10893 records the exponent-one exclusion]]; [[theory/g0_cycles/L10894_forward_three_edge_mixed_exclusion/_index|L10894 records the exponent-three content bound and exclusion]]. The order lemma is in [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/terminal_slopes|terminal slopes]]; [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/remaining_patterns|the grouped identity]] defines the residual equations.
