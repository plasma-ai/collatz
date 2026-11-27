---
name: theory/g0_cycles/L2823_ordinary_transfer_isolation/_proof
desc: "An explicit logarithmic hypothesis and finite prefix exclude every two-position clock transfer on a hypothetical nontrivial ordinary cycle."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# theory/g0_cycles/L2823_ordinary_transfer_isolation/_proof

***

Put C(w)=sum_i 3^(K-1-i)2^(sum_(j<i)e_j), A=sum w,
D=2^A-3^K>0. An admitted positive cycle at positive odd forcing d has
D|d C(w); put g=D/gcd(D,d), so target admission at the same counts is
g|C(target). Since D is coprime to 6, all powers of 2 and 3 below are
units modulo g. Set B_short=2^(A-K)3^floor(K/2).

**Explicit external hypothesis.** In the ordinary corollary only, assume
that every nontrivial positive ordinary cycle with minimum at least
33000 satisfies

    A ln 2-K ln 3 > exp[-13.3(0.46057+ln K)].

This is the printed estimate consumed by
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_proof|L135, Part C]],
from Simons--de Weger (2010 revision), Lemma 12. The library source card
records claims checked, with its proof and Rhin's input consumed at
printed strength rather than independently verified. The present claim
is conditional on this explicitly stated estimate; it does not promote
that source warrant. The finite calculation pays the minimum floor.

## 1. Two elementary carry facts

A positive word v of r letters and clock B has

    0 < C(v) < 2^(B-r) * 3^r.

For fixed B,r the carry is maximized by putting all B-r extra clock
units in the first exponent. The maximum is

    3^(r-1) + 2^(B-r+1)(3^(r-1)-2^(r-1)),

which is strictly less than the displayed bound. The formula also
works at r=1, where the carry is 1.

At fixed r,B the carry determines the entire word. For r>1,

    C(v) = 3^(r-1) + 2^v_0 C(tail(v)),

and the tail carry is odd. Thus v_0=v2(C(v)-3^(r-1)); decoding
continues recursively, and B determines the last exponent.

Any subword of w with r letters has B<=A-(K-r), so if r<=K/2
its carry is strictly less than B_short. This applies equally to a
replacement block of the same clock and length.

## 2. Algebraic isolation criteria

**Local rewrite.** Suppose g>B_short. An admitted word f with the
same (K,A) cannot differ from w only on a cyclic interval of at most
floor(K/2) exponent positions.

Rotate that interval to be an ordinary contiguous block. The change
of full carry is a 2,3-unit times the difference between the two block
carries. Admission of both words forces their difference to be zero
modulo g. Both block carries lie strictly between 0 and B_short<g,
so they are equal, and carry decoding makes the blocks identical.

**One-clock transfer at arbitrary distance.** Under the same inequality,
no transfer e_i -> e_i-1, e_j -> e_j+1, i!=j, e_i>=2, gives an
admitted word. This is stronger than bounded support near one position.

Rotate and split w=u v so that the moved exponents are the last
letters of u and v, and let B=sum(u). Their individual carries do not
depend on their last letters. Therefore the transfer changes the full
carry by

    C(f)-C(w) = -2^(B-1) C(v).

Admission implies g|C(v). Since

    C(w)=3^|v| C(u)+2^B C(v),

also g|C(u). One of u,v has at most K/2 letters and hence carry
strictly between 0 and B_short<g, a contradiction.

**Transfer of h clock units.** More generally the required modulus for
both block carries is

    g_h = g/gcd(g,2^h-1).

The same contradiction applies when g_h>B_short. The simpler
sufficient condition (2^h-1)B_short<g follows immediately. The proof
uses the exact factor 2^h-1; it does not replace it by its radical.

**Stronger donor-budget bound (L2786).** In fact every admitted
two-position transfer of h units satisfies

    g^2 < 2^(A-K+h) 3^K <= 2^(2(A-K)) 3^K,

because h<=A-K. For completeness, rotate so that v ends at the donor
and has r letters of clock B. Put g0=gcd(g,C(v)). Source closure gives
g0=gcd(g,C(u)) for its complementary arc, and admission gives
g/g0 <= 2^h-1. The donor exponent is at least h+1, so

    C(v)<=2^(B-r-h)(3^r-2^r),
    C(u)<=2^(A-B-K+r)(3^(K-r)-2^(K-r)).

As g0^2<=C(u)C(v), the asserted strict bound follows. Thus the
single inequality

    g/2^A >= (sqrt(3)/2)^K

excludes every transfer size h, even when the previous separate
g_h test is inconclusive. This is an application of L2786, not a new
claim about arbitrary multiple intervals.

## 3. Consequence for every hypothetical ordinary nontrivial source

For ordinary d=1, g=D. The required inequality D>B_short holds for
every nontrivial ordinary cycle, using the explicit finite calculation
and the held linear-form input below.

First, no such cycle has K<1024. For each 1<=k<=1023 take
a=bit_length(3^k). Any positive cycle of period k has clock at least a.
If B is an integer with

    (3B+1)^k < 2^a B^k,

its minimum is below B, by multiplying 3+1/x_i around the cycle.
Exact integer binary searches give a largest such chosen bound of
330750, at (k,a)=(971,1539). Every one of the 165375 odd positive
starts below 330750 is followed to 1 in the shared evidence's `util/local_barrier.py`. Thus a
nonconstant ordinary cycle has K>=1024; the same check supplies the
minimum floor above 33000 required for the next paragraph.

Let Lambda=A log 2-K log 3. At the held printed strength,

    Lambda > exp(-13.3(0.46057+log K)) > 1/(512 K^14).

For the latter comparison it suffices that log 2>0.69 and
13.3*0.46057<9*0.69; three positive terms of the atanh series for
log 2 certify the first inequality rationally. Therefore

    D/2^A = 1-exp(-Lambda) > 1/(1024 K^14).

On the other hand

    B_short/2^A <= (sqrt(3)/2)^K < 1/(1024 K^14)  (K>=1024).

The last comparison is checked without floating point at K=1024 by
3^512<2^874. It persists for consecutive integer K because
3*(1025)^28<4*(1024)^28 and (1+1/K)^28 decreases. This proves
D>B_short.

Consequently **no hypothetical nontrivial ordinary cycle admits any
nonidentity same-count rewrite confined to half of its exponent
positions, or any transfer of any number of clock units between two
positions anywhere around the cycle.** The latter conclusion uses
L2786's stronger bound and the strict continuous comparison just proved.
In particular the successful small native transfer
chain is not an ordinary-source constructor. The failure is structural,
not a missing heuristic choice of the donor and recipient.

The claim does not prohibit simultaneous distant edits involving more
than two exponent positions, changes in (K,A), or every non-affine
operation. The finite prefix and the displayed logarithmic hypothesis jointly
pay every period. No independent warrant is added to that literature
input or to L2786.

## 4. Exact native controls and repair tests

The forcing-125 source of L2821 has K=74,A=118.
Here g/B_short>130. Its largest exponent is 5, so all allowable
two-position transfers have h<=4 and (2^h-1)<=15. The criterion
therefore excludes every such transfer, not just h=1. Direct checking
agrees: 1825 distinct h=1 candidates admit none, and all 3212
ordered arbitrary-h candidates admit none.

A simultaneous repair was also tested. Take two disjoint intervals in
the fixed prefix coordinates 1,...,73 and shift their prefix heights
by +1 or -1, subject to positive output exponents. Their exact carry
changes add, so modular matching checks the complete chosen class.
There are 1825 admissible single intervals and no matched disjoint
pair. This bounded failure is not a statement about every multiple
edit.

An independent full-count calculation makes the scope stronger for
this particular source: all 3110 odd starts below 6221, followed for
74 steps, produce exactly one primitive necklace of counts (74,118),
the source itself. The same product bound proves those starts cover
every cycle of that count cell. Thus no different same-count target
exists at all at forcing 125. Changing the counts is necessary here;
the shorter native period-3 target proves it is possible.

The 5x+1 control (1,1,5) -> (1,3,3) needs h=2 and genuinely lowers
83 to 43, despite the failure of every h=1 move. The multiplier-three
ordinary corollary cannot be copied to that control: its carry bound
uses sqrt(3)/2<1. The positive 3x-1 and negative unit controls do not
meet the positive D and ordinary minimum hypotheses. Changed forcing
retains g=D/gcd(D,d), rather than silently replacing it by D.
The retained L2786 forcing-4759 control is also replayed: g=329,
and an admitted h=1 transfer lowers 71219 to 49835. Its g is below
the exclusion threshold, as the theorem requires.

The literal fixed-point formula supplies every forward and inverse
phase of an admitted rewrite. Reversing the recorded transfer recovers
the original word. Actual primitive periods are recomputed; repeated
presentations do not count as a separate rank decrease.
