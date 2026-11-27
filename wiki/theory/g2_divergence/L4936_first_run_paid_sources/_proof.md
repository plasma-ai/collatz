---
name: theory/g2_divergence/L4936_first_run_paid_sources/_proof
title: "Original sources paid by a first block run \u2014 proof"
desc: "An expanding block graph pays a depth-five original exactly through delay seventeen; first-run stripping pays an original for every delay but need not preserve divergence."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Original sources paid by a first block run — proof

***

Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
ones. In shifted coordinates z=x+1, the two literal maps are
F_1(z)=3z/2 and F_0(z)=(z+1)/2. A word is read from left to right;
1 denotes an odd native step. Put I=110, J=101, d(x)=v2(x+1),
J9(x)=(x+1)^9/2^(8d(x)), and D(x)=sup_(t>=0)(3d(T^t x)-2t).
H2 means that D is bounded at cofinal times. Every original below is
one ordinary positive integer. Rational comparison values prescribe words
but never replace an original source.

Let I=110,J=101 and use the one-state graph

    H(Z)=(5Z+12)/2,
    H F_I = F_I H,  H F_J = F_011 H.                       (1)

These equations are exact. Every input block cut has even Z, so H(Z) is
integral and positive. Every next input block has an even endpoint, making
the next H endpoint integral; the standard endpoint-integrality argument
forces all emitted parities. Thus the same H original follows the entire
output alphabet {110,011} on every actual whole B9/8 input. The output
has odd runs at most four, so its full D is at most twelve, and positive
input block growth gives divergence of that original.

Although H has slope greater than one, a later depth-five original can pay.
Suppose the input begins I^k J I, k>=1. Write Z=n+1. At source clock
3k+1, the H output is

    Y=(5/4)(9/8)^k(Z+4)-3/2.

It has depth four, because the output after that cut is 11110. Its ternary
valuation is exactly one: in its numerator the first term has valuation at
least two and the second has valuation one. Hence the literal odd predecessor
V=(2/3)Y is an integer of depth five. Define the ORIGINAL source p=V-1:

    p+1 = a_k(Z+4)-1,  a_k=(5/6)(9/8)^k.                 (2)

It joins the fixed H source at that cut. It is positive and, on the whole
B9/8 hypothesis, divergent H2. All joining clocks are finite and all guards come
from the displayed original word; no new source is paid at a later input.

The input depth is two, and therefore

    J9(p)/J9(n) = [a_k+(4a_k-1)/Z]^9 / 2^24.             (3)

I^k J forces Z+4=8^k u with u=6 mod8, so Z>=6*8^k-4. Substituting this
lower bound into (3) proves it is less than one for every 1<=k<=17.
These seventeen rational inequalities are checked exactly. For k>=18,
a_k^9>2^24 and 4a_k-1>0, so the price is greater than one for EVERY
positive realization. This is an exact failure of this formula, not a search
cutoff. In particular the first-switch classes I^k J I, 1<=k<=17, cannot
contain a global J9 minimum in S. No unrestricted B9/8 exclusion follows.

The source has an extra finite transient and is chosen from a deep output cut;
its price is against the original n.

The native graph is H_x(x)=(5x+15)/2. For H_x T_u-T_v H_x the constant
residuals on the two edges are zero for 3x+1, -15/8 on both signed edges,
and -117/8,-119/8 for 5x+1. These literal constants identify the ternary
plus arithmetic. The six native cycles were replayed and are not excluded.

## First-run stripping

Suppose the input begins I^k J, k>=1. Write Z+4=8^k u, u=6 mod8. Define
one new ORIGINAL coordinate

    M=m+1=2^(2k-1)u=(Z+4)/2^(k+1).                     (4)

It is a positive integer of depth 2k, is smaller than Z/2, and hence has
J9(m)<J9(n). The actual source begins with 2k odd steps. At clocks
input 3k, source 2k, the same source satisfies

    Y = X/2+2.                                         (5)

If the next input run is J^r I, r>=1, its actual source word is
0 1^(3r-1), and at its end

    Y_end = (3^(r-1)/2)(X_end+6).                       (6)

Indeed X+6=8^r v with v=2 mod8; after the first source even step the
source coordinate is 8^r v/4 and has exactly 3r-1 initial odd letters.
This proves literal changed-count transport for arbitrarily large k,r.
No finite source bank is refreshed within a row.

The strongest simple repair fails at the next long I-run. When r=1 and
that next run is I^ell J, the same source makes 3ell even steps and becomes

    Y_new = 1 + (X_new+4)/(2*9^ell).                    (7)

Thus the true slope becomes 1/(2*9^ell), with offset 1+2/9^ell.
Both coordinates and that odd conductor must survive. A uniform lower slope
or bounded odd-count-defect inference from the finite head is false.

### Exact convergent family beyond the delay wall, with finite original floors

Fix k=18, v=30689662460883289022 and

    ell = 1 + 900567811781994726 h,       h>=0,
    u_ell=(8^(ell+1)v-2)/9^19,
    Z_ell=8^18 u_ell-4,
    M_ell=2^35 u_ell.

The displayed period preserves 8^(ell+1)v modulo 3*9^19. At ell=1,
8^(ell+1)v-2 is 2*9^19 modulo 3*9^19. Hence every u_ell is an
integer congruent to 2 modulo 3; also u_ell=6 mod8. Therefore the native
original Z_ell-1 is divisible by three.
The input has prefix I^18 J I^ell. The same source M_ell-1 follows

    1^36 011 0^(3ell)

and reaches the FIXED native integer

    v/2 = 15344831230441644511.

The exact retained 373-step trace reaches 1. Every source in this family
therefore converges. Its original price remains strict. The input retains
the entire original J9 forward floor through the displayed head: only
potential depth-three cuts need an extra check, and their first possible
multiplier is (3/4)(9/8)^18, whose ninth power exceeds 2^8. Later such
cuts only increase this lower bound. Thus the floor length is unbounded.

At h=0 the coordinates are

    Z=26192935432786804732,    M=49959059587072.

Their complete initial depths are 6 and 108, checked using the universal
15*bit_length cutoff. Complete input D=6 is claimed for this sample only;
it has NOT been proved uniformly for the entire h-family. The family is a
counterexample to this particular source's divergence being forced by an
arbitrarily long prescribed head plus its original finite floor. It is not
a counterexample under a complete minimum or a whole B9/8 realization.



## Verification standing

This is the author-recorded argument for the exact statement above. The
shared evidence recomputes the finite inequalities and witnesses; passing it
is not independent mathematical review and does not establish an unrestricted
original-source supplier. Native signed and quinary cycle controls are
replayed and remain admitted.
