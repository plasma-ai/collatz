---
name: theory/g2_divergence/L4937_state_dependent_original_run_clearing/_proof
title: "State-dependent clearing of one originally paid source \u2014 proof"
desc: "An exact run recurrence retains the integer comparison term and primitive ternary conductor; cofinal growing guards imply divergence and bounded original normalized deposits."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# State-dependent clearing of one originally paid source — proof

***

Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
ones. In shifted coordinates z=x+1, the two literal maps are
F_1(z)=3z/2 and F_0(z)=(z+1)/2. A word is read from left to right;
1 denotes an odd native step. Put I=110, J=101, d(x)=v2(x+1),
J9(x)=(x+1)^9/2^(8d(x)), and D(x)=sup_(t>=0)(3d(T^t x)-2t).
H2 means that D is bounded at cofinal times. Every original below is
one ordinary positive integer. Rational comparison values prescribe words
but never replace an original source.

At a block boundary let p=-4 for a run of I and p=-6 for a run of J.
The coupled state has the form

    a=3^e/2,  Y=aX+b,  B=b+ap-1,
    Y=B+1+(3^e/2)(X-p).                              (1)

B is a NATIVE rational comparison value; it is never a replacement source.
Here P_t=3^O_t/2^t and Q_s=3^O_s/2^s are the original input and source
gains. Their clocks continue to differ by k, so throughout

    a=a_0 Q/P,        a_0=2^(-k-1).

Immediately after the first I^k, the initial J-run has e=0,B=-2,p=-6.
If that J-run has one block, the next I-run has e=0,B=0,p=-4.
After I^ell it is e=-2ell,B=-3^(-2ell),p=-6, as follows directly from the first-run identity.

Follow the rational native shortcut orbit of B for 3r steps, writing its
literal word w and endpoint C. Then the next, opposite maximal input run
has state

    e' = e + O(w) - 2r,
    p' = -10-p,
    B' = C + ((p'-p)/2) 3^e'.                        (2)

These equations retain the integer anchor, all its subsequent deposits and
the original slope factor. There is no return to offset 1 or new original.

At every switched run start the reduced denominator of B is exactly
3^q, q=max(-e,0). Proof: the denominator exponent after w is
max(-e-O(w),0)=max(-e'-2r,0). When e'<0 this is strictly less than -e';
adding the signed unit 3^e' therefore creates a primitive denominator
3^(-e'). When e'>=0 both terms are integers. The initial B=0 is integral.
This supplies the complete primitive cancellation that a reset argument
would lose.

Let K be the first integer time of the rational B orbit, A its native
integer value, and q=max(-e,0). Exactly q odd steps occur before clearing.
Clearing is finite: a nonzero nonintegral rational cannot remain even
forever, and each odd step removes one remaining factor of three. Let
N=3^(e+q)=3^max(e,0). For a maximal run of r blocks followed by its other
letter, X-p=8^r u with positive even u (indeed u=6 mod8 for I, u=2 mod8
for J). Its source perturbation in (1) has binary valuation 3r.
Consequently K<=3r makes the actual fixed source follow the clearing word.
The clearing formulas and bound need only X-p=8^r u with positive even u;
they also apply to a partial I/J run followed by any odd native step.
The opposite next block is required for the switched-state formula (2),
not for this local clearing inequality.

Advance the input by those same K bits; write o for its odd count and
p_K for its rational pole, which is in {-4,-6,-9}. Exact cancellation gives

    Y_c = A+1 + N(X-p)/2^(K+1),
    a_c = N/(2*3^o),   b_c=A+1-a_c p_K,
    Y_c = a_c X_c + b_c.                             (3)

This covers positive and negative rational anchors and e of either sign.
The original source itself remains an ordinary positive integer. For
h=3r-K>=3, the genuinely signed carry satisfies

    |b_c|/(a_c X_c)
      <= (|A+1|/N + 9/2)/(2^h-9/2).                 (4)

Indeed a_c X_c=N(X-p)/2^(K+1)+a_c p_K is at least
N(2^h-9/2), and |b_c|<=|A+1|+(9/2)N. The bound (4) prices the
carried anchor at every run, including its changed odd-count defect.
For a requested epsilon=2^(-j), it suffices to choose r with

    2^(3r-K) > 2^j (|A+1|/N+9/2)+9/2.              (5)

The literal recurrence and bound were tested on 24 original pairs:
ell=1,3,8,16; the first J-run just below/above the initial negative-unit guard; and the next I-run
short or just below/above its newly computed guard. A third J-run used its
own state price. All 24 originals were three-divisible, remained strictly
paid, and retained their complete original J9 forward floor on the head.
There were 65 literal clearings in the 72 tested runs. Seven short runs
did not clear; they are recorded as such, not counted as passing clearings.
Both coordinates, initial a_0, clocks and counts were checked at every
clearing, and all 72 complete run words were checked on the same originals.

Examples of genuine carried states are B=55/27,e=-3 with (K,A)=(9,1),
B=6560/6561,e=-8 with (K,A)=(19,3), and a later state with A=412.
These cannot be replaced by the special negative-unit comparison value.

### Cofinal growing guards give original completion: proved conditionally

Suppose an ordinary positive input has an infinite I/J continuation and
its ACTUAL run lengths meet (5) at cofinal clearings, with j tending to
infinity. Then (3)-(5) give

    Y_c > (2^j-1)|A+1| + (9N/2)(2^j+1) > 2^j.

The unchanged source is unbounded and hence divergent: a positive integer
orbit returning infinitely to a finite set repeats a state and is eventually
periodic. This argument uses one ordinary integer, not merely rational or
2-adic realizations of arbitrarily long words.

There is also an actual original-completion conclusion. Write C=X/P and
C'=Y/Q in the original clocks. An odd step preserves completion; an even
step adds the positive reciprocal of its preceding gain. The whole I/J input has finite C_infinity,
since its gains grow by 9/8 per block and its normalized deposits sum.
At every paired clearing,

    C'/(a_0 C)=1+b_c/(a_c X_c).

The right-hand side tends to 1 under (5). Since C' is nondecreasing and
the source clocks are cofinal, C'_infinity=a_0 C_infinity<infinity. This
bounds the entire original normalized deposit series, including deposits
between clearings; it is not just an assertion about a reset potential.
No unrecorded later slope increase has been discarded.

A twelve-run exact first test used j+5 in place of j and one extra block
per computed guard. One original pair (input 2658 bits) passed all original
prices, floor checks, literal words, clocks, rho<2^(-j-5), and Y_c>2^j.
Its successive (e,K,A,r) were

    (-2,2,1,5), (-3,9,1,8), (-8,18,1,11), (-14,29,1,15),
    (-22,55,3,24), (-40,89,1,36), (-62,128,1,49),
    (-88,185,1,68), (-126,272,1,98), (-185,369,16,131),
    (-252,528,1,184), (-356,684,3,236).

Its computed complete source depths at these cuts were 3,3,3,3,6,3,3,3,
3,0,3,6. These twelve values are finite evidence only. The proof above
does NOT show that an arbitrary H2 input, or even an arbitrary I/J input,
supplies the cofinal growing guards. Nor does it establish source H2.

## Verification standing

This is the author-recorded argument for the exact statement above. The
shared evidence recomputes the finite inequalities and witnesses; passing it
is not independent mathematical review and does not establish an unrestricted
original-source supplier. Native signed and quinary cycle controls are
replayed and remain admitted.
