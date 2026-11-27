---
name: theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction
desc: "Exact nonnegative carries with either binary matrix of rank one cannot give a positive-state loop certificate, regardless of the other binary rank."
tags: []
sources: []
id: L5364
statement: |
  Let F,T,A,B,C be nonnegative real d by d matrices, d>=1, with F,T
  having positive row sums and at least one of F,T having rank one.
  There are no positive column a and nonnegative nonzero row r
  satisfying AF=FA, BF=TA, CF=FB, AT=TB, BT=FC, CT=TC,
  Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0,
  with e+o nonzero. All comparisons are entrywise. The other binary
  matrix may have any rank. Either strict dynamic parity is excluded
  without a coefficient bound or an assumed uniform strict margin.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:12:24Z
updated: 2026-10-27T01:12:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/evidence/_index|evidence/]]: Exact rank-one and rank-two carry calibrations, geometric moments at three scales, and all four finite strict-step patterns.

***

This excludes a singular supplier in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|ordinary nonnegative certificate construction]],
including supports with no positive product. A rank-one binary digit
resets the state to a positive ray. The carries force exact geometric
moments on every run of the other digit, regardless of its rank.
Scalar output bounds then follow from the dynamic comparisons, and
finite integer segments force repeated strict decreases from a bounded
output.

## Geometric moment identity

The leading-unit comparisons imply positive row sums for A,B,C.
First suppose F=u p has rank one, with u>0 and p>=0 nonzero, and put
lambda=pu>0. Commutation AF=FA gives

    Au=alpha*u, pA=alpha*p

for alpha>0. Likewise CF=FB gives

    Cu=gamma*u, pB=gamma*p

for gamma>0. In each case, equality of the two nonzero rank-one outer
products gives the stated scalar, and positive row sums make it positive.

From BF=TA, apply both sides to u to obtain

    Bu=(alpha/lambda)*Tu.

From BT=FC, multiply on the left by p to obtain

    pC=(gamma/lambda)*pT.

Since Cu=gamma*u, evaluating this last identity on u yields
pTu=lambda^2. Evaluating the identity for Bu with p now gives
gamma=alpha. Finally CT=TC gives C T^j u=alpha*T^j u for every j>=0.
Multiplying on the left by p and using pC=(alpha/lambda)*pT proves

    pT^{j+1}u=lambda*pT^j u,
    pT^j u=lambda^{j+1},  j>=0.

Thus, for every binary word w of length l,

    p M_w u=lambda^{l+1}.

One can verify this directly by splitting w into runs of T separated
by F=u p: each F resets to u and each run consumes the displayed
moment identity. This includes words containing no F.

If instead T=u p has rank one, exchange F with T and A with C. The
six carry equalities and positive row-sum hypotheses are invariant
under this exchange. Hence the same conclusion holds, with the powers
of the other binary matrix and the rank-one digit playing the reset
role. No exchange of the Collatz map is made.

Choose c,C>0 with c*u<=a<=C*u. Nonnegativity gives, for every binary
word w of length l,

    c*lambda^{l+1}<=p M_w a<=C*lambda^{l+1}.

A word ending in the rank-one digit has state u p M_v a, and therefore
has a coordinatewise lower bound by a fixed positive multiple of
lambda^l*u. No lower bound on arbitrary binary states is asserted.

## Scalar upper bounds on integers prime to 3

The coefficient conditions give H(n)=rS(n)>0 and weak descent under
the shortcut map Phi for all n>=2, with dynamic drops at least eS(m)
on 2m and oS(m) on 2m+1. The odd comparison follows by appending the
ternary digit 2 and normalizing with nonnegative carry and boundary
comparisons. No comparison at the terminal odd step is used.

If F=u p, the even row comparison says (ru)*p>=r. Consequently

    H(n)<= (ru)*p M_w a <=C_1*lambda^{len(w)}

for every canonical word w below the leading unit.

If T=u p, the same bound first holds for every odd integer: its last
digit is the reset, so H(n)=(ru)*p M_v a. Every sufficiently large
integer n prime to 3 is reached from an odd integer of comparable size
by one or two shortcut steps. If n=2 mod 3, its odd predecessor is
(2n-1)/3. If n=1 mod 3, the odd predecessor (4n-1)/3 reaches 2n and
then n. These predecessors exceed 1 for n large. Weak descent gives

    H(n)<=C_2*lambda^{len(w)},  3 does not divide n.

The binary lengths of the predecessors differ by a bounded amount;
the finitely many smaller exceptions are absorbed into C_2. Thus this
upper bound on integers prime to 3 holds for either reset parity.
A matching lower bound holds on integers ending in the reset digit,
by the coordinatewise bound above and ru>0.

## The length factor is one

If lambda<1, the upper bound on integers prime to 3 makes H(2^K*2)
tend to zero, contrary to H(2^K*2)>=H(2)>0. Hence lambda>=1.

If lambda>1, use the exact all-odd segment

    Phi^j(2^K*M-1)=3^j*2^{K-j}*M-1, 0<=j<=K.

Choose M=3 when F is the reset, and M=6 when T is the reset. Every
value is 2 modulo 3. The endpoint is even in the first case and odd
in the second, so it ends in the reset digit. Its binary length
exceeds the initial length by K*(log_2 3-1)+O(1). The initial upper
bound and endpoint lower bound contradict weak descent. Thus lambda=1.

H is now bounded above on all integers prime to 3. The state of any
prefix ending in the reset digit has every coordinate bounded below
by a fixed positive multiple of u.

## Recurrent strict steps on finite integer segments

Choose a parity b whose dynamic row e or o is nonzero. We exhibit
arbitrarily many selected steps of that parity, each with its
below-last-bit prefix ending in the reset digit. In the following table
M is a fixed positive multiple of 3, K is arbitrary, and j runs from
0 through K-1. Every displayed selected input is prime to 3.

| Reset digit | Strict parity | Selected inputs |
|---|---|---|
| F (0) | even | 2^{K+1-j}*M, with M instead chosen prime to 3 |
| F (0) | odd | 3^j*4^{K-j}*M+1 |
| T (1) | even | 3^j*4^{K-j}*M+2 |
| T (1) | odd | 3^j*2^{K+1-j}*M-1 |

The first row is an even trajectory and its selected inputs end in 00.
The second row consists of successive odd-even two-step blocks, and
the selected odd inputs end in 01. The third consists of even-odd
blocks, and the selected even inputs end in 10. The last is an all-odd
segment whose selected inputs end in 11. The formulas follow directly
from Phi. Every input used exceeds 1; M can be chosen large if needed.

For each selected step the prefix state is u p M_v a, bounded
coordinatewise below uniformly because lambda=1. The nonzero
nonnegative dynamic row therefore supplies a fixed drop epsilon>0.
All intervening steps are weak. This requires a drop at least K*epsilon
from a positive output whose initial value is uniformly bounded on
integers prime to 3. Arbitrary K is impossible.

## Standing and verification

Author-recorded, tier 0. The algebraic and integer arguments above are
the warrant; no independent verification or Lean proof is claimed.
Every cancelled scalar is positive. No inverse, irreducibility,
finite search, rational orbit or conjectural source theorem is used.
The binary maps can both be singular, and their sum can be reducible.

The result requires exact carries. It does not cover two binary
matrices of rank at least two or weak carries with genuine slack.
It proves no integer-cycle exclusion.

## Roadmap

No gap remains in the stated obstruction at author standing. An
exact-carry supplier must have both binary ranks at least two. The
[[research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity|sparse support and phase questions]]
retain that general certificate gap.
