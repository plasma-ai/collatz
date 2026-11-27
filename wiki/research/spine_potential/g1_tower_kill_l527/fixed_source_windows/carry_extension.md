---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension
desc: |
  Shallow native letters enlarge the complete-carry alphabet; matching
  multipliers loses exactly the unpaid carry-difference precision.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:27:47Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/carry_extension

[[theory/g1_tower/L11694_slow_phase_source_escape/_index|The slow grammar]]
is excluded by a small complete-label alphabet. That proof does not
cover arbitrary complete gaps. The following family and exact first
tests locate the missing hypothesis without asserting an infinite
ordinary realizer.

## Many carries with the same large-scale clocks

At a deep anchor of depth h>=64 put

    r=floor(sqrt(h)),
    D=floor(log_3(2^(floor(5h/2)-r))),
    o=D-h,             R=floor(sqrt(h)/2).

Choose the total clocks by
K_N=floor((log2 3)P_N-2log2(N+2)) for N>=1, K_0=0,
where P_N sums the D values. With constant endpoint depths h,
G_i=k_i-h is the complete gap length. Take a G_i-letter gap with
o odd letters, first letter 0, last three letters 010, and every
interior odd run of length at most R. Here 1 denotes an odd native
step. Its full carry is

    A_i=sum_(even t)2^t 3^(odd letters after t).

It is positive odd and prime to 3: only the last even-letter
contribution survives modulo 3. Every grouped carry is also prime to
3, because its last constituent carry is prime to 3.

One can let h_i=64+floor(log2(floor(log2(i+3)))); its transitions
have size at most one. Since k_i<=floor(5h_i/2)-floor(sqrt(h_i)),

    Q_i=3h_(i+1)-2G_i
       =5h_(i+1)-2k_i >=2floor(sqrt(h_i))>3R_i.

The gap has room for the prescribed odd count and its fences. Every
shallow checkpoint is dominated by the next deep anchor: even at the
start of the gap the next anchor's discounted score exceeds 3R_i.
The deep anchor scores strictly decrease. The present-dominated
positions in the initial odd run therefore have depths at least
Q_i/5, tending to infinity. This constructs formal H1-shaped words.
Every finite prefix has a positive ordinary realizer by the full
parity congruence, retaining the terminal odd bit. No infinite
ordinary realizer is inferred.

The same phase band as in the slow proof holds, and A_i/2^k_i<1.
Consequently S_N<1 and the real bank envelope is again
u_i<2(u_0+1)(i+2)^2. The integer occupation conclusion is compatible
with this envelope; it does not prove realizability.

For a gap of length G the fences leave L=G-4 interior letters with
O=o-1 ones and Z=L-O zeroes. The exact number of allowed interiors is

    sum_j (-1)^j binom(Z+1,j) binom(O-j(R+1)+Z,Z).     (1)

This counts bounded compositions of O into Z+1 zero-separated runs.
The excluded long-run fraction is at most
L(O/L)^(R+1), which tends to zero. Thus with binary entropy H_2,

    log2(number of labels)/k -> eta,
    eta=(3/5)H_2((5-2alpha)/(3alpha))>1/2,
    alpha=log2 3.                                   (2)

Indeed the entropy argument lies between 1/3 and 1/2, and
(3/5)H_2(1/3)=(3alpha-2)/5>1/2. Distinct gap words give distinct
complete labels: at fixed G and o their carries determine the
unique native input parity residue modulo 2^G.

At roughly 2log2 N clock bits, the alphabet estimate from (2) has
size N^(2eta+o(1)), larger than N. It therefore cannot force the
collision used in the slow proof. This is a failure of that count,
not a proof that every refinement of complete-window separation fails.

The retained eight-row fixtures at h=64,128,256,512 replay all
parities at one unchanged source per fixture. Their label bits per
clock are approximately 0.492027,0.528262,0.548419,0.559749, and
their minimum present-dominated depth bounds are 4,5,7,10. All full
block prices Phi-log2 H/64 are negative. The source bit lengths are
1197,2453,4977,10047; allowing these sources to vary does not refute
an estimate on one hypothetical H1 orbit.

## Matching only multipliers fails

For two windows with the same D,M but different complete carries Y,Y',
subtraction gives

    3^D(u-v)+(Y-Y')=2^M(u_end-v_end).                (3)

If v2(Y-Y')<M, then v2(u-v)=v2(Y-Y'), rather than M. The complete
seed 147 contains selected rows

    9*37+3=16*21,
    9*23+1=16*13.

Their starting depths are both 2. The multiplier clocks agree, but
the bank difference has valuation 1 rather than 4. Equal terminal
depths do not fix this: in the complete shallow-carry fixtures at
h=64 and 128, matched multiplier windows have respective clock
precisions 150 and 307 but bank-difference precisions only 1 and 4.
All starting and terminal depths in each fixture agree.

At fixed gap length and odd count, the first mismatched gap letter at
j gives v2(Y-Y')=j. This follows from the parity-residue bijection
used after (2), truncated at each letter. It is checked on the retained
words. The primitive outside content in the two comparisons is one;
the full comparison margins Phi-log2 H/64 are approximately
-1145.120 and -2354.118. Every residual in (3) is retained.

The needed repair is a carry-sensitive restriction at the same
ordinary source: enough congruence of complete carries to create a
useful nonzero comparison, with its outside factors and coefficient
height paid. Equal multipliers, bounded shallow depths, and a raw
alphabet census do not supply that restriction. Its validity on all
actual H1 orbits remains unknown.
