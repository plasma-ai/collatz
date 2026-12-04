---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/band_transfer
desc: |
  Exact least residues and source-multiplicity transfer preserve native height guards; suffix, small-carry and mixed-window shortcuts fail while uniform signed interval-count bounds remain open.
tags: []
sources: []
created: 2026-10-29T14:18:50Z
updated: 2026-10-29T14:18:50Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/band_transfer

***

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment|conditional Walsh payment]]
would pay the p reveal debt above height4200 if every nonempty character on
every actual label satisfied F_l(T)^2<=4h n_l. This page retains an exact
transfer representation for those characters and tests of simpler versions.
The representation is proved below at author standing. No uniform character
bound, native moment bound, later-block estimate, or pointwise descent follows.

The source population, its four guards and both first-block families are
exactly those of the
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|native signed fields]].
Here k counts the first h shortcut ones, so k=t or t-1, equivalently t=k or
k+1. The proper continuation starts at z=(3y+1)/2 after the forced odd step
from the actual first endpoint y. Characters of the word starting at y would
include a constant odd bit and are not the characters in the hypothesis.

## The native least residue

Write T(n)=(3n+1)/2 for odd n and n/2 for even n, including negative
integers. For the first h shortcut bits w, let their one positions be
i_0<...<i_(k-1) and put

    C(w)=sum_(j=0)^(k-1) 3^(k-1-j) 2^(i_j).

The unique original x=2^h+s with this word has

    s=[-3^(-k)C(w)]_(2^h), 0<s<2^h,
    r=T^h(s), 2^h r=3^k s+C(w), T^h(x)=3^k+r.

In fact r is already the least positive residue of 2^(-h)C(w) modulo3^k.
There is no additional multiple of3^k to choose. To prove this, s and s-2^h
have the same first h bits, so their affine identities give

    T^h(s)-T^h(s-2^h)=3^k.

The shortcut map preserves strictly positive and strictly negative integers.
Thus T^h(s)>0 and T^h(s-2^h)<0, yielding 0<r<3^k. Reducing the affine
identity modulo3^k proves the assertion. This holds at every h, not only on
the finite populations below. The same sign proof works for odd multipliers
a>=3 and additive signs +/-1, with the corresponding signed carry. Therefore
the identity alone does not distinguish the native control maps.

## Exact prefix transfer and terminal guards

At prefix length j retain (s_j,r_j,k_j), where r_j=T^j(s_j),
0<=s_j<2^j, and k_j is its one-count. To append parity bit b set

    d=b XOR(r_j mod2),
    s_(j+1)=s_j+d2^j, u=r_j+d3^k_j,
    r_(j+1)=u/2 if b=0, (3u+1)/2 if b=1,
    k_(j+1)=k_j+b.

The first j bits are unchanged upon adding d2^j, so their homogeneous
transfer adds d3^k_j to r_j. Since3^k_j is odd, d is exactly the choice
making u have parity b. Applying one shortcut step proves the recurrence.

The (r,k) update does not need s. Retain the source multiplicities by the
formal counting polynomial

    P_(j,r,k)(Z)=sum_(prefixes with state (r,k)) Z^s.

For the appended bit, the contribution to P_(j+1,r',k+b) is
Z^(d2^j)P_(j,r,k). Sum contributions at merged states. Start from
P_(0,0,0)=1 and force the first bit to1. The parity bijection implies that
each odd exponent occurs exactly once across all states at a fixed length.
The polynomial is a representation of the original sources, not a law of
fresh continuation bits. Its degree and the number of states are not bounded
polynomially here.

There is an exact terminal consumer. Put N=3^k+r. If N is even, let
v=v2(N); then t=k,A=h+v,y=N/2^v. If N is odd, let v=v2(3N+1); then
t=k+1,A=h+v,y=(3N+1)/2^v. These are the raw first-block data. The count
and power guards are constant on (r,k). For a prescribed homogeneous height H,
the remaining original-source interval is exactly

    2^(H+A) <= 3^t(2^h+s) < 2^(H+A+1), 0<s<2^h.

Sum coefficients of P_(h,r,k) over this integer interval, retaining H>=h
and all other native guards. Its proper-bit character is computed from the
same y. Summing these signed interval counts over states with the same
(t,A,H) gives F_l(T) exactly. No source is replaced at a state merge.

Complete prefix checks through h12 reproduce every one of the2^(h-1) odd
residues by this recurrence and by direct integer iteration. At h7, s49 and51
both give (r,k)=(11,3); at h12 the2048 words occupy1529 states. These are
transfer tests, not assertions that the displayed low-count cells belong to
the high-height core. A scalar state that drops source multiplicities loses
the information needed for the terminal original-height interval.

The remaining input is a uniform estimate for these signed, guarded interval
counts, or for the weighted p-moment aggregate that consumes them. Neither
the recurrence nor its finite test supplies this estimate.

## Complete band diagnostics

For zero-based proper-bit index i=max T, use bands
i<floor(t/4), floor(t/4)<=i<H-floor(h/4), and i>=H-floor(h/4).
The cutoff uses t, constant on the actual label; k need not be constant there.
An integer transform of every label gives the following exact maxima.

| h | native population | t=k / t=k+1 | labels | maximum H | LOW F^2/(hn) | MIDDLE | TOP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 12 | 311 | 97 / 214 | 21 | 18 | 4/24 | 324/264 | 900/552 |
| 14 | 1159 | 338 / 821 | 30 | 22 | 81/154 | 289/238 | 2025/1246 |
| 16 | 5118 | 1624 / 3494 | 40 | 25 | 1600/4064 | 5776/4064 | 27556/15424 |

All nonempty characters satisfy the proposed Walsh bound on these finite
domains. The largest ratios occur in TOP. Their maximizing character degrees
are10,11,6 respectively. At h16 the maximum is attained at label(11,17,16),
n=964, mask34342 and F^2=27556. These observations refute neither an eventual
character bound nor an asymptotic band theorem. They do not support treating
TOP as already paid while only MIDDLE remains.

Let delta_i(c) be the difference between counts of proper bit i equal to0
and1 with lower proper pattern c. Finite Walsh Parseval gives

    sum_(T:max T=i) F_l(T)^2=2^i sum_c delta_i(c)^2.

The triangular parity map relabels the lower ordinary-bit classes and changes
some signs, leaving the sum of squares unchanged. The exact maximum of
sum_c delta_i(c)^2/n_l over labels and i is11/5,4,9/2 at h12,14,16.
The maximizing label/index pairs are(11,15,15)/2, (12,19,14)/0 and
(13,19,18)/0. This is a valid exact band representation. Bounding one
character by band energy alone introduces the factor2^i; no uniform payment
is obtained by this identity.

## Failed compression and top-bit premises

At h12 the following admitted originals share label(9,13,13), k9 and
the same last four first-word bits, w>>8=11.

| x | s | word mask | C(w) | y | proper pattern mask |
| --- | --- | --- | --- | --- | --- |
| 5497 | 1401 | 3053 | 43445 | 13213 | 2796 |
| 6711 | 2615 | 3047 | 36155 | 16129 | 6186 |

Their source bit11 and proper bit12 differ. Triangular parity inversion
depends on all preceding bits; it does not make a source top bit a function
only of a short terminal word suffix. On the complete h12,14,16 core,
every predictor using only(t,A,H,k,last four word bits) makes at least
65,388,2029 errors on the proper top bit, respectively. For the source top
bit the exact minima are52,251,1095. Hypergeometric suffix frequencies on an
unguarded count slice do not prove suffix sufficiency or preserve that law
after imposing native labels and height guards.

Small relative carry does not imply small proper-character error. The admitted
original x=6852539645233079741799 has h72,(t,A,H)=(48,73,75), and

    y=57873813428743248977767,
    floor(3^t x/2^A)=57873813428743248977751.

Both endpoints are odd. The positive block carry satisfies
C_block/(3^t x)<2^-44 and the endpoint difference is16, yet proper bit74,
the highest one, changes. Exact high-height checks also retain both h90
sources1246201574395779596013403703 and1865171594038469733462965815
and the four specified h75 cell originals. Rounded even endpoints use the
explicit integer shortcut extension; the displayed odd/odd witness needs no
such extension. Full carry or a proved integer-digit guard is necessary.

Even a hypothetical bound |F(T)|<=n b^(c|T|), for fixed0<b<1 and c>0,
only ensures F(T)^2<=4hn when

    |T|>=log(n/(4h))/(-2c log b).

If n is exponential in h this threshold is proportional to h. A logarithmic
degree threshold does not follow without another input about label sizes or
cancellation. No exponential lower bound for actual label sizes is assumed.

The state(k,s mod2^q,C mod2^q) does not determine the next inverse extension
bit. Exact collisions are:

| j | q | source residues | carries | endpoint residues | k |
| --- | --- | --- | --- | --- | --- |
| 4 | 2 | 7,11 | 19,23 | 13,20 | 3 |
| 6 | 4 | 1,17 | 37,53 | 1,8 | 3 |
| 8 | 6 | 5,69 | 121,185 | 1,8 | 3 |

Each pair agrees in the compressed state and has opposite endpoint parity.
This refutes that compression, not a moving window carrying the actual
incoming quotient. The exact polynomial transfer retains that quotient.
A one-digit square-wave Fourier estimate also does not automatically extend
to arbitrary proper parity-Walsh products with their lower-bit factors,
valuation shifts and native guards. The uniform transform estimate for that
class is open.

## Mixed binary and ternary windows

Consider the precise state(t,A,H,k,s mod2^L,C mod3^R), predicting proper
bit floor(H/2). On the actual core the optimal total error fractions are:

| h | L2,R1 | L4,R2 | L6,R3 |
| --- | --- | --- | --- |
| 12 | 95/311 | 50/311 | 2/311 |
| 14 | 455/1159 | 333/1159 | 161/1159 |
| 16 | 2282/5118 | 1956/5118 | 1213/5118 |

Every listed error exceeds2^-10. At h12,L6,R3, sources4903 and5735 have
(t,A,H,k)=(9,13,13,9), s mod64=39 and C mod27=8, but proper bit6 differs.
These tests refute precisely these low-window choices. They do not exclude
every differently located pair of windows. A proposed all-height localization
must state its window endpoints, retained state and conditional error measure.

## Standing and continuation

All proofs and checks on this page are author-recorded. The exact source
representation repairs information loss; its required signed interval-count
estimate remains unproved. The native Walsh hypothesis and the separate
signed transport estimates retain finite passing tests. Their all-height
versions, the intermediate height ranges, the separate full-carry Y debt,
later AW estimates and pointwise TAIL remain open. D16 and C are not settled.

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared executable evidence]]
regenerates the finite tables and witnesses, retains both native families,
and replays all seven originals and the five control starts with original
affine carry. No independent-bit replacement is used. A continuation should
bound the actual guarded interval counts with their proper-bit phases, or
the weighted signed aggregate directly. Repeating a suffix-only product law
would reuse a false premise.
