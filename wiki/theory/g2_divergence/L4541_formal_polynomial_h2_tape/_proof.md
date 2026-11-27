---
name: theory/g2_divergence/L4541_formal_polynomial_h2_tape/_proof
title: "A word-complete formal H2 tape with polynomial growth \u2014 argument"
desc: "A formal tape has polynomial multipliers, finite completion and positive forward-minimum lifts, while forced source bits exclude an ordinary infinite realizer."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# A word-complete formal H2 tape with polynomial growth — argument

***

The statement is [[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_index|L4541]].

**Formal construction.** There is one
binary tape which is word-complete, has cofinal full formal depth
envelope at most six, and whose multiplier

    P(t)=3^(number of ones before t)/2^t

satisfies, for all sufficiently large t,

    (t+1)^3/16 <= P(t) <= 16(t+1)^5.                 (11.1)

It has finite formal shifted completion. Every finite prefix has
positive ordinary integer lifts, divisible by three if desired, for
which the original depth-two source has least forward odd part on
the whole prefix. Nonetheless this particular infinite tape has no
ordinary nonnegative integer realizer: its construction deliberately
forces infinitely many source binary digits to one. No statement
that an actual divergent orbit coasts is made.

### The explicit tape

Start with 512 copies of 110. At subsequent filler boundaries, with
clock t, append 110 if P(t)<(t+1)^4, and append 10 otherwise.
The filler multipliers are respectively 9/8 and 3/4, and their
depths are at most two. For each integer i>=16, stop at the first
filler boundary s_i>=i^3 and insert

    b_i w_i 0,

where w_i enumerates all nonempty binary words in length order,
starting with w_16=0, w_17=1. Equivalently, w_i is the binary
expansion of i-14 with its initial one removed. Then
|w_i|<=log2 i. The bit b_i is specified below. Resume the filler
controller after this insertion. Since each filler has length at
most three, i^3<=s_i<=i^3+2 once the preceding insertion and its
recovery are over.

Here are explicit estimates justifying that last qualification and
the multiplier control; they are not a numerical stability premise.
At a filler boundary let r=P(t)/(t+1)^4. For t>=100, the band

    2/3 <= r <= 9/8

is invariant under the controller. A downward step from r>=1
that crosses one ends above 2/3; an upward step from r<1 ends
below 9/8. Starting at t=1536, even the loose initial bound
r<2^128 makes at most 512 contracting filler blocks sufficient to
enter the band, before t=2560<16^3.

At any later insertion the band holds. The inserted block has
length at most log2 i+2 and ends in zero. During this block the
ratio remains between 1/(12i) and 2i; the change in (t+1)^4 is
less than a factor two. At a subsequent expanding filler boundary
with t>=4096 and r<1, the ratio grows by a factor at least 11/10.
Eight such blocks increase the ratio by more than two. At most
8 ceil(log2(12i)) expanding blocks therefore restore the band.
An above-band recovery is faster, using the multiplier at most
3/4 per contracting block. Since ceil(log2(12i))<=i for i>=16,
recovery takes at most 24i+6 steps. This is shorter than the gap
to (i+1)^3. It proves the induction on the insertion clocks and
the band hypothesis.

Between filler boundaries allow a further factor two below and
four above. Thus throughout stage i one may use

    1/(24i) <= P(t)/(t+1)^4 <= 8i.

Since t+1>=i^3, these bounds imply (11.1). All constants are
deliberately loose. The initial finite part also has P(t)>=1.

### H2, completion and the minimum inequalities

Let a_i be the position immediately after b_i w_i 0. In the
filler, an odd run has length at most two. In a later inserted
block j>i it has length at most log2 j+1. Its start is at least
j^2 steps after a_i: use

    s_j-a_i >= j^3-((j-1)^3+log2(j-1)+4) >= j^2

for j>=17. Therefore every such future run contributes a score
3d-2h<=0 at a_i. The filler contributes at most six. Hence the
full infinite formal envelope at every a_i is at most six. At
the original position it is six as well. Each finite word appears
in some w_i, and hence appears arbitrarily late inside longer
enumerated words. This is word completeness, not a frequency claim.

For a formal positive real branch orbit, shifted completion obeys

    H(t)=(x_t+1)/P(t)
        =x_0+1+sum_(h<t, e_h=0) 1/P(h).

Equation (11.1) makes the sum finite. Since P(t)>=1, every
chosen x_0>0 gives positive real branch values. They grow between
polynomial bounds, so log(x_t)/t tends to zero. This uses externally
assigned branches; it does not define parity of a nonintegral real
number or assert the branches are the literal orbit of an integer.

The formal source-depth comparison is also valid at every time:

    2^(2-d_t) P(t) >= 1.                            (11.2)

In the filler d_t<=2 and P>=1. In an inserted block,
2^(d_t-2)<=i/2, whereas (11.1) is much larger than i/2 for
i>=16. The initial all-110 part satisfies (11.2) directly.

For a positive ordinary lift n of any finite prefix, d(n)=2.
At every prefix position with its next zero included, literal
shifted evolution and its nonnegative even deposits give

    T^t(n)+1 >= P(t)(n+1).

Together with (11.2) this gives u(T^t n)>=u(n). At t>0 the
leading comparison is strict whenever it could affect the depth
tie, because a positive power of three cannot equal a power of
two. These are actual finite forward minima, not merely a formal
analogy. Adding a suitable positive multiple of the prefix's
power-of-two modulus also makes n divisible by three. No assertion
about all ancestors of later states is added.

### Explicit failure of the ordinary-integer limit

Let r_s in [0,2^s) be the unique ordinary binary residue realizing
the input prefix of length s. Its current branch endpoint X_s is
an integer. Replacing r_s by r_s+2^s changes X_s by 3^(number
of previous ones), an odd number. Choose b_i opposite to the parity
of X_(s_i). This forces the next binary digit of the source residue,
at position s_i, to be one. Later prefix extensions preserve that
digit. The infinite compatible 2-adic source therefore has ones at
unbounded positions and is not any ordinary nonnegative integer.

The choices of b_i affect only one bit in each inserted block;
all multiplier and depth estimates were uniform in that bit.
This demonstrates, within the construction itself, why finite
ordinary lifts and formal completion cannot replace one fixed
ordinary source. It is not a refutation of an ordinary-integer
growth theorem which uses additional arithmetic.

### Exact first test and controls

polynomial_tape.py builds the first 32 inserted blocks, through
i=47. It uses integer comparisons of 3^A with (t+1)^4 2^t;
there is no floating-point decision. It checks 103831 parity
positions, all words of lengths at most four, 32 anchors with
finite envelope at most six, the polynomial bounds at every
position from the first insertion, and every forced source digit.
It reconstructs one ordinary positive lift and checks all 103831
literal parity steps and original forward odd-part inequalities.
The lift is chosen divisible by three. Its size grows with the
horizon and is not an infinite realizer.

The multiplier-balancing device is not a control exclusion: it
uses an expanding block and a contracting block and makes no
whole-orbit conclusion for any map. The ternary positive shifted
completion identity is the one used here. For the signed and
quinary maps its shifted odd deposit changes, so that identity
cannot be imported unchanged. Both controls were separately
checked in the algebraic-cover and first-gap tests above.

**Post-mortem.** The ordinary coasting case in L4538 is
still open. A claim of exponential growth cannot be deduced just
from the formal H2, W, completion and forward-minimum inequalities
used here. The repaired route needs an arithmetic theorem about
the one ordinary source, or a transport whose conclusion covers
the coasting case directly. The construction is a test of that
specific proposed implication, not a candidate counterexample.
