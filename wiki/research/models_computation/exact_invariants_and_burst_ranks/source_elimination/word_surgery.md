---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery
title: Native word surgery and a guarded quarter exit
desc: Single-edit redundancy, complete bounded incoming searches and a paid quarter exit sharpen the unresolved actual-original source selector.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Native word surgery and a guarded quarter exit

***

The target is termination of every positive integer under the shortcut
map T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Write native
letters E,O. A canonical rank is R=2^i w, i>=1, gcd(w,6)=1,
with head R-1 and first-even endpoint U-1, U=3^i w. Every
comparison below retains that original R. For positive a define
kappa(a)=2^v3(a)*a/3^v3(a), and put
rho(n)=kappa(oddpart(n)+1).

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|complete source-induction sketch]]
reduces the target to a literal merger with some smaller canonical
Q<R for each original. Its complete inverse supplier remains equivalent
to convergence, not a weaker keystone. The tool acting on that form is
a native word compiler retaining all incoming branches, complete
valuations, original binary guards and the unchanged price.

## What moves the supplier

[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|A guarded quarter exit]]
pays the same original Q=R/4 after any finite actual code of the two
specified expanding returns followed by the absorbing guard. This is
a new exit clause; finite-code realizability is not universal occurrence.
It pays the fixed original R=834146339962880 at endpoint clock 39,
where both forward normalization and every valid direct odd-only price
through that clock remain at least R.

[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_index|Single substitution redundancy]]
excludes one-letter repair beyond the elementary EE/EO half case and
an earlier direct odd-only source, for original i>=2.
[[theory/models_computation/source_elimination/L8721_single_clock_edit_redundancy/_index|Single insertion/deletion redundancy]]
likewise supplies a direct odd-only source at the actual common prefix
whenever the edited source pays. For an insertion that donor may meet at
the same actual clock, not a strictly earlier one. Neither theorem says
ordinary forward normalization already paid.

The exact statements, proofs and controls have author standing. They
leave multiple edits, general unequal clocks, i=1 exceptions and
complementary original-unit guards outside their claimed scope.

## Affine decoder and support limits

For a word A of length s with r odd letters write

    A(U-1)=(3^r U+D_A)/2^s, D_A=C_A-3^r.

Given a physical meeting y, the only possible first-even input for A is
U'=(2^s y-D_A)/3^r. Admit it only when positive, odd and divisible
by three. Its complete valuation j=v3(U') gives the exact canonical
price Q=2^j U'/3^j. A direct canonical-head decoder instead uses
Q=(2^s y+3^r-C_A)/3^r and requires a positive even 3-free integer.
These are different interfaces. The result must merge literally from
Q-1; a rational or a free word is not an admitted source.

Once a formal letter is nonnative on an integer, its reduced dyadic
denominator doubles at every subsequent letter. Thus an integral final
value forces every intermediate branch to be native. All executable
candidates are nevertheless replayed with their positive parity guards.

A first-E word of length L has

    -1<=D_A<=3^(L-1)-2^L.

In the coefficient-aligned subclass Q=2^(i-d)(w-2h), with incoming
odd count p+d when the original count is p, equal-clock equality
requires D_V-D_W=2h*3^(i+p). For nonzero integral h the support
bound forces L-p>=i+2. At L=28,p=16,i=11 only twelve even
letters are available, so that aligned nonzero-shift subclass is
excluded. The alignment is an extra hypothesis, not a consequence of
pointwise integrality.

For zero shift, any first-E word with q odds satisfies
D_V>=3^q-2^(q+1). The required carry C=3^q+D_W has a forced
decoder: an even carry begins E and is halved; an odd carry begins O
and is replaced by (C-3^(q-1))/2 while q decreases. A negative
residual fails. At q=0,C=0 only trailing E letters remain. This
decides every extra even tail in the aligned equal-carry subclass.
For the seed EOEEEO, only q=3 needs testing and fails. For either
length 28 upper return word, q=17,18,19 all fail. Pure even padding
cannot repair these aligned identities. The positive control E^7 O
versus EOEOOOEE, R=784,Q=98, meets 47.

## Complete three-run exclusion on one fixed window

Fix R=494130268160=2^11*241274545 and U=42741061823115.
At each actual endpoint clock 0 through 28 test all incoming words

    O^s E^e O^t E^f O^r E^g O^u,
    s,e,t,f,r,g>=1, u>=0.

Reverse from the meeting y by

    z0=2^u(y+1)/3^u-1, 0<=u<=v3(y+1),
    A2=2^g z0+1, z1=2^r A2/3^r-1, 1<=r<=v3(A2),
    A1=2^f z1+1, z2=2^t A1/3^t-1, 1<=t<=v3(A1),
    A0=2^e z2+1, s=v3(A0), Q=2^s A0/3^s.

The bound is rank-derived. Start B0=R-1 and for j=0,1,2 set

    h_j=floor(log2 B_j), H_j=floor(3^h_j B_j/2^h_j),
    B_(j+1)=floor((H_j-1)/2)+1.

Any paying head has shifted value Q<=B0. Each following complete odd
run starts with shifted value at most B_j, has length at most h_j,
and ends at most H_j-1. A nonempty even run halves it at least once.
Thus every paying candidate satisfies

    2^g z0<=H2-1, 2^f z1<=H1-1, 2^e z2<=H0-1.

The resulting complete finite enumeration visits 16307 native candidates
and finds none with Q<R. The one/two-run counts 930 and 4705 are
reproduced. At clocks 25/26 the bounded search recovers the unpaid donor
500871818240; raising the comparison threshold to that donor would lose
the original obligation.

A directed graft at the donor's first-even endpoint28882792964114
likewise finds no payment of R: the one/two/three-run candidate counts
are 101,388,1269. The three-run minimum 2110669719658 is still too
large. The i=10 positive control recovers 129367632896 at clock 20.
The fixed i=11 original later admits160641144340 at clock 36,
already after an ordinary normalization observation at 32. None of
these finite exclusions concerns all source words or all later meetings.

## Actual block deletion and arbitrary inverse clocks

After cancelling a common suffix, deleting a contiguous block means
actual word A C and incoming word A. Let A have length s, odd
count r and offset D_A; let C have length L, odd count p, carry c,
and defect d=3^p-2^L. The unique source is

    U'=(3^p U+a)/2^L,
    a=(dD_A+2^s c)/3^r.

Complete integrality and valuation are tested rather than imposing
alignment. In a positive noncancelling case a=3^k h,0<k<i+p,

    Q=2^(k-L)(3^(i+p-k)w+h),
    leading Q/R=2^(p-L)(3/2)^(i+p-k).

Across83334 originals i>=2,R<=500000 and at most80 clocks,
stopping before the first ordinary/direct-odd-only/initial-half payment,
there are 2855312 block candidates,153391 canonical candidates and
4497 paying cases. These need not be distinct originals. For R=284,
U=639, actual A=EO,C=OOOOOEE and incoming U'=1215,Q=160
meet 911 at clocks(9,2), before elementary payment. The known i=10
donor is also recovered. The fixed i=11 and i=14 originals have no
such block deletion before their first normalization observations32
and 40 respectively. This class works but fails on those two windows.

An unrestricted bounded inverse tree keeps every native inverse
E:z->2z and O:z->(2z-1)/3 when z=2 mod 3. At each visited odd
or 2-mod 3 state, its full ternary valuation k=v3(z+1) supplies the
canonical odd-only head Q=2^k(z+1)/3^k. This initial odd segment is
uncharged in the inverse-depth budget; when z is odd it need not be
the source's complete forward odd run. No growing even sibling is pruned.

At the fixed i=11 actual clock 28, depth 54 visits 30874389 nodes
and its minimum is still R. At clock 20, depth 44 also finds no
smaller source. At the fixed i=14 clock 39, depth 54 visits 47363848
nodes and finds the quarter source at incoming clock 39. The smaller
bounded minimum 123577235550056 is a graft of that quarter head,
not a new general rule or a global minimum beyond depth 54. These exact
finite searches discover proposed words; the guarded theorem is proved
separately by its affine identity.

## Absorbing exits and first-return obstruction

For the quarter seed the actual pair is (3m-1,m), with
m=(3U+31)/64. Both specified length 22 returns preserve this pair.
The exit F=OEEOEEEEOEO, G=EOEEOEOOOEE merges it on
m=1754 mod 2048. The quarter source remains attached to the same
original through every return; no intermediate CRT original is chosen.

Splitting the driver one binary bit at a time and stopping at exact
equality gives 51 minimal absorbing cylinders through depth 11,
covering 409/2048 of the driver residues. The remaining1639 residues
are unresolved at that depth. The first absorber is m=3 mod 16,
upper EEEO and lower OOEE at clock 4; the new exit is one of the
clock 11 clauses, not a globally shortest absorber.

Stopping also when the pair returns to (3m'-1,m') gives 137 minimal
absorbers and 246 minimal returns through 15, leaving12872/32768
residues unresolved. All those short returns have contracting driver
slope. The first, m=1 mod 4, has upper EO, lower OE and
m'=(3m+1)/4<m for m>1. At m=1 the pair(2,1) is terminal
with opposite phase, so same-clock equality never occurs; a complete
argument must handle phase explicitly.

Universal first-return contraction is false. Both held length 22
returns have no earlier absorption or return to this affine pair
relation, but slope 4782969/4194304>1 and positive intercept.
They occur in ordinary original cylinders, including the fixed i=14
example with initial driver11414612061040639. Thus passing to first
returns alone does not remove recharge. The quarter exit pays after
any finite actual return code followed by its guard; no theorem forces
that event for an arbitrary original.

## Other boundaries and the next mathematical input

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/adjacent_surgery|Adjacent two-edit normal forms]] retain the exact
negative-five and negative-two classes and all valuation regimes.
Their universal redundancy is unproved. A finite scan of 52693
originals with2<=i<=80 and odd 3-free w<=2000 gave1949 canonical
adjacent candidates at 3011296 unpaid positions and no payment.
A different two-substitution scan over33334 originals, i>=2,
R<=200000, through 64 clocks gave966647 mutations and 5495
canonical pairs with no payment before its elementary stops. These
are different finite panels, not all-word exclusions.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/template_surgery|Integer and moving rational template repairs]]
give literal smaller sources, but every retained successful template
has a uniform earlier forward-payment certificate on its entire stated
unit progression. The negative boundary is a finite construction tool,
not the original orbit. Selecting a template and then a different CRT
original does not solve selection for the fixed positive original.

The remaining bet is a compiler for the residual **actual** pair
language, retaining original price, full ternary units, binary guards
and terminal/unequal-phase recovery. It needs an arithmetic occurrence
or well-founded progress certificate for unabsorbed branches. The
finite compiler and the first-return contraction shortcut have already
been tested; the latter is false. A full history or height condition
would be additional structure, not a consequence of those finite tests.

The natural 3x-1 grammar has the same finite identities on opposite
guards, with pair(3m+1,m) and exit294 mod 2048. Therefore a successful
global occurrence argument must supply more than these local identities.
Known positive control cycles are explicitly retained in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/_index|rerunnable evidence]].
No density, family of binary cylinders or generic inverse algebra
discards any one positive ordinary original.
