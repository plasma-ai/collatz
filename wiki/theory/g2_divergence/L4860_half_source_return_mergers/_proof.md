---
name: theory/g2_divergence/L4860_half_source_return_mergers/_proof
title: Actual half-source returns and original mergers — proof
desc: Complete argument, hypotheses and limitations of the claim.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# Actual half-source returns and original mergers — proof

***

For a finite word w define its affine branch

    T_w(x)=(3^s(w)x+C(w))/2^|w|,
    C(w)=sum over i with w_i=1 of 2^i 3^(number of later ones).

Since 3^s(w) is odd, the unique input residue is
-C(w)3^(-s(w)) modulo 2^|w|. This formula, or inverse-branch
induction, proves literal occurrence for every positive integer in
that residue. Write X for the n track and Y for the fixed h track.

## Exact edges and their guards

The following table gives equal-length, equal-weight word pairs.
Their input and output guards are computed from the carry formula above;
the starting difference relates those two residues.

| Start | Input/output | End | Carry difference | Input/output residues | Modulus |
| --- | --- | --- | --- | --- | --- |
| X=Y-1 | E/E' | X'=Y'+2 | 1267 | 248/249 | 512 |
| X=Y+2 | C/C' | X'=Y'+2 | -2 | 3/1 | 8 |
| X=Y+2 | F/F' | X'=Y'-1 | -146 | 98/96 | 128 |
| X=Y-1 | 001/100 | X'=Y' | 3 | 4/5 | 8 |

For each row, substitution of Y=X-b into the two residue formulas
shows that the input guard forces the output guard. Equivalently
rho(input)-b=rho(output) modulo 2^length. These four exact
congruences and their carries are checked in the evidence. The endpoint
differences are respectively (243*(-1)+1267)/512=2,
(9*2-2)/8=2, (9*2-146)/128=-1, and (3*(-1)+3)/8=0.
Thus no output parity has been selected independently.

The composition U_q/V_q returns X=Y-1 to itself. Its length is
16+3q, weight 7+2q and common multiplier

    lambda_q=(3^7/2^16)(9/8)^q.

It is at least one exactly when q>=29; the boundary comparisons are
3^63<2^100 and 3^65>2^103. Every input prefix of U_q has
multiplier at least 1/8 for q>=29. For E its minimum is 1/8;
all partial multipliers of C are at least one; for the final F its
minimum is 9/128. Multiplying this by the accumulated E C^q
factor reduces the last assertion to lambda_q>=1/8, which follows
from lambda_q>=1. These are exposed finite prefix calculations,
not a path-occurrence inference from a graph census.

## The entire original prefixes

Let n have initial word P_r=1^r011000. With n+1=2^r u,
the first r+3 input and r+2 output steps give X=9Y-1.
The following three input zeros force output 101: the positive
rational center 1/9 follows 101 to 1. Direct substitution also gives

    T^(r+6)(n)=X,
    T^(r+5)((n-1)/2)=X+1,
    Q_r=1^(r-1)001101.

Starting from these actual values, apply the guarded edges successively
for each q_j, then the guarded merger 001/100. The same original
h=(n-1)/2 is positive and below n throughout. Every finite input
word is one inhabited binary residue class, so the statement applies
to all of its positive integer members. It proves a common future,
which preserves both divergence and the tail property H2.

For the empty list the input is 1^r011000001. Its smallest possible
post-initial homogeneous multiplier is 3^(r+2)/2^(r+8), at least
one for r>=9. For any list with q_j>=29 and r>=10, the multiplier
at the first reset is

    3^(r+2)/2^(r+6) >= 3^12/2^16 > 8.

The earlier P_r prefixes have multiplier at least one. Each U_q
loses at most a factor eight internally and has endpoint factor at
least one; final 001 loses at most a factor four. All original
prefix multipliers are therefore at least one. The additive carries
are nonnegative, so every displayed n value is at least n. The
smaller h supplies the descent of originals even when this displayed
input segment has no forward descent.

## Conditional infinite transport

If one actual ordinary n continues with an infinite concatenation
of U_q, each finite prefix forces the same h to follow the corresponding
V_q prefix. These are not different inverse completions. Inspection
of the token interiors and their boundaries gives input odd runs at
most five and output odd runs at most three, uniformly in q.
For shortcut 3x+1, v2(z+1) is exactly the initial odd-run length.
Thus at every output time after Q_r its full envelope
sup_s(3v2(T^s(z)+1)-2s) is at most nine.

The return endpoints differ by one. If either ordinary orbit diverges,
the other has an unbounded subsequence. A deterministic positive
integer orbit with an unbounded subsequence tends to infinity: otherwise
some bounded finite set is visited infinitely often, a state repeats,
and the orbit is eventually periodic and bounded. This proves both
directions of divergence transfer. A hypothetical least divergent H2
original cannot lie in this infinite literal language, since h<n
is divergent H2. No assertion that such an ordinary infinite tape
exists, or that arbitrary H2 forces it, is used.

The abstract finite-affine transport theorem L4553 is consistent with
this example, but its proof is not needed for the elementary run count
here. The words are specific to 3x+1: their return carry identities
fail for 3x-1 and 5x+1, as exact substitutions show. A finite graph
of possible words by itself would supply no positive ordinary source.
