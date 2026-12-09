---
name: theory/g2_divergence/L4891_two_return_operation_domains/_proof
title: "Original-prefix domains and two-center cancellation"
desc: "Proofs of exact loop domains, finite all-power candidate bounds and nonrepeatable commutator translations."
tags: []
sources: []
created: 2026-10-28T10:30:16Z
updated: 2026-12-09T08:21:53Z
---

# Original-prefix domains and two-center cancellation

***

Use T(x)=x/2 on even x and (3x+1)/2 on odd x. Fix an ordinary n=2h+1,
X_t=T^(t+1)n and Y_t=T^t h. Put a=s_n(t+1)-s_h(t),
p=3^max(a,0), q=3^max(-a,0), c=q(X+1)-p(Y+1). For an actual
paired carry return i write t_i,L_i,r_i,s_i and kappa_i as in L4889,
and put

    beta_i=3^r_i/2^L_i,
    H_i(z)=beta_i*(z+kappa_i)-kappa_i,
    V_i=v2(h+kappa_i).

H_i is forward deletion and H_i^(-1) is inverse insertion. A positive
power j of deletion has the exact binary domain

    v2(z+kappa_i) >= t_i+j*L_i;                         (P1)

j inverse insertions have the exact binary domain

    v2(z+kappa_i) >= t_i.                              (P2)

These are domains for the prescribed original prefix and repeated word,
not necessary conditions for all conceivable ways two sources could join.

Proof: the rational original -kappa_i follows the actual prefix and then
the loop forever. Its prefix pulls back the loop's fixed point. The paired
line and equal return weights make this true on both tracks. A prescribed
parity word of length N is one residue class modulo 2^N, since its affine
numerator has odd linear coefficient. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Thus agreeing with -kappa_i through
t_i+jL_i is exactly (P1). For inverse insertion only the prefix is needed:
the reverse branch maps 2y and (2y-1)/3 prescribe their parity for every
2-adic target y. Pulling the inserted word back through the prefix proves
(P2). The original itself is in (P2) and in (P1) for j=1.

For insertion the new pair at clock t_i+jL_i equals the old pair at
clock t_i; for deletion the new pair at t_i equals the old pair at
t_i+jL_i. The input original is always 2z+1 and its clock is shifted
by one relative to X. These identities compose even when intermediate
z are odd-denominator rationals. If the FINAL value z' is an ordinary
integer with 0<=z'<h, then 2z'+1 is a smaller positive original with
the same future as n. This preserves divergence and full-depth H2,
not merely a truncated envelope.

Standing: these domain and joining statements are PROVED at author
standing. No occurrence on a hypothetical counterexample is supplied.

## All powers of two negative-center returns reduce to a finite test

Suppose V_i is finite, r_i>=1, and

    v3(kappa_i)=-d_i<0,      i=1,2.

For ordinary h the first insertion power j has ternary valuation
-d_1-r_1*j; the first deletion power j has valuation -d_1. Any first
deletion must have

    1<=j<=R_1=floor((V_1-t_1)/L_1).                     (P3)

The following is an EXHAUSTIVE list of possible positive exponents
for two operations to produce an ordinary integer. Each candidate still
needs the exact domain, final integrality and positive descent checks.

* Insert j, then insert k: necessarily
  j=(d_2-d_1)/r_1 is a positive integer. Set
  z=H_1^(-j)(h), b=v3(z+kappa_2). Then necessarily
  k=(b+d_2)/r_2 is a positive integer. If z+kappa_2=0,
  the final result is -kappa_2 and is not ordinary.
* Delete j, then insert k: j is bounded by (P3), and the same formula
  k=(v3(H_1^j(h)+kappa_2)+d_2)/r_2 gives the only possible positive k.
  In particular d_1=d_2 is necessary here.
* Delete j, then delete k: j is bounded by (P3), and necessarily
  k=(d_1-d_2)/r_2 is a positive integer.
* Insert j, then delete k: necessarily r_2*k=d_1+r_1*j-d_2 (P4).

If the two centers differ, let W=v2(kappa_2-kappa_1), and define

      J=max(0,
            floor((W-V_1)/L_1),
            floor((r_2*floor((W-t_2)/L_2)+d_2-d_1)/r_1)).

For insertion followed by deletion, every possible pair has 1<=j<=J; (P4) then fixes k.

For the ternary statements, compare the two summands in
beta_2^(+/- k)*(z+kappa_2)-kappa_2, or in
beta_2^k*z+(beta_2^k-1)*kappa_2. Unequal negative valuations cannot
cancel. This gives the displayed necessary equalities, not a sufficient
integrality conclusion.

For the finite bound in the last case,

    z+kappa_2=(2^L_1/3^r_1)^j*(h+kappa_1)
                 +(kappa_2-kappa_1).

The summands have binary valuations V_1+jL_1 and W. If j is larger
than the first floor in J, their sum has valuation exactly W. The
second deletion domain then forces k<=floor((W-t_2)/L_2), and (P4)
gives the other bound in J. The exceptional equal-valuation j is
included in the first bound; it has not been discarded.

If kappa_1=kappa_2=kappa, the two rational periodic shadows are the
same original -kappa. They have a common eventual primitive period,
so L_1*r_2=L_2*r_1. Both return words have positive weight. Their
composition has the form lambda*(h+kappa)-kappa. If v3(lambda)>0,
the last summand leaves valuation -d; if v3(lambda)<0, the first
summand has still smaller negative valuation. Hence an integral result
requires v3(lambda)=0. Proportional periods then give lambda=1, so
the result is exactly h. This also covers repeated use of one loop.

Standing: the finite reduction for DISTINCT negative centers, and the
identity-only result for the SAME negative center, are PROVED. This is
not a classification of longer compositions, centers with v3>=0,
prefix-changing operations, or which returns a bad source must contain.

## Exact first tests of the finite reduction

The fixed ordinary controls are 27,703,5535,17023,23547,357917631.
The enumerated window domain is precise: all nonzero-carry paired returns
before either track first reaches 1, with positive loop weight. These
are actual prefixes of the fixed ordinary histories; the enumeration
does NOT include every window in their subsequent periodic tails.

| n | return windows | ordered distinct-window pairs | candidate power pairs for distinct centers | candidates passing binary domains |
| --- | ---: | ---: | ---: | ---: |
| 27 | 0 | 0 | 0 | 0 |
| 703 | 0 | 0 | 0 | 0 |
| 5535 | 16 | 240 | 14 | 12 |
| 17023 | 56 | 3080 | 418 | 258 |
| 23547 | 4 | 12 | 0 | 0 |
| 357917631 | 11 | 110 | 14 | 3 |

All these centers have negative ternary valuation. No distinct-center
candidate passing its domains is integral. Of them, 6,155,1 respectively
on 5535,17023,357917631 are positive rational descents. Their ordinary
denominators are the obstruction. Same-center pairs, respectively
18,106,12,24, yield only the identity by the proof above. These counts
are exhaustive in the powers of the ENUMERATED two returns; no finite
exponent cutoff is used.

An earlier one-copy test had 292 integral compositions across these
controls. All 292 were the original h, and all were valid. Thus merely
observing denominator cancellation would have mistaken undoing an
operation for descent. Each recorded rational joining witness is checked
by actual rational parity iteration on BOTH tracks. The all-power
candidate generator also passes a separate direct check on powers 1..4.
The proof, not that finite direct check, supplies exhaustiveness.

## Commutator repair and its prefix obstruction

Try to cancel both multipliers. Apply, in order,

    H_1^(-1), H_2^(-1), H_1, H_2.

The affine result is the translation h -> h+delta, with

    delta=(beta_1-1)*(beta_2-1)*(kappa_1-kappa_2).        (P5)

If nonzero, v3(delta)=v3(kappa_1-kappa_2), since beta_i-1 is
a ternary unit. This makes a proposed two-center cancellation exact.
The expression alone does not prove a valid path.

If the four steps are valid at h, their common starting domain is
exactly one binary cylinder

    C=h+2^K Z_2,       K=max(t_1,t_2).                 (P6)

To see this, before each step the current value is A*z+B. Pulling its
domain back to z costs its required precision minus v2(A). The four
costs are t_1, t_2-L_1, t_1-L_2, t_2. Since h satisfies them all,
their intersection is (P6).

A nonzero valid commutator necessarily satisfies

    t_2 <= v2(delta) < t_1.                            (P7)

The lower bound holds because the final deletion output follows the
second original prefix. For the upper bound, the total clock change
is zero. Composing the four joining identities therefore supplies a
fixed M with T^M(z+delta)=T^M(z) for all z in C. If v2(delta)>=K,
translation by delta preserves C. Repetition would give infinitely
many distinct points z+j*delta in one fiber of T^M. But every T step
has exactly two inverse branches on Z_2, so each fiber has at most
2^M points. This is impossible. Thus v2(delta)<K; the lower bound
forces K=t_1>t_2 and proves (P7).

Consequently a nonzero commutator cannot be iterated even twice with
these same prescribed words: its first output is outside C. The repair
"repeat the translation an odd power of 3 times to clear its denominator"
is FALSE as an operation with these unchanged domains. Nor may its sign
be freely reversed on the same original. A single integral commutator
with 0<=h+delta<h remains a valid potential descent; it has not been
excluded by this argument.

First test: among the selected controls, 17023 has 19 nonzero valid
commutators; the other controls have none. All 19 are nonintegral.
One literal example uses (t_1,L_1,r_1)=(120,2,1) and
(t_2,L_2,r_2)=(113,7,3). Here

    delta=-2^113/3^70,       K=120.

It is a positive rational descent from h=8511 and satisfies (P7),
but its denominator cannot be cleared by repeating the word. Even the
formal 3^70 multiple has absolute displacement 2^113>h. These late
windows do not retain the original input floor. The exact script checks
both four-step rational paths and all domains before reporting a success.

Standing: (P5)-(P7) and the nonrepeatability consequence are PROVED.
The claim that cancellation alone gives an ordinary descent is FALSE
in the displayed example. Finding useful actual integral commutators
on the bad branch remains OPEN, including their sign and source price.

## Leave the negative-center class: an operation, and its limit

Do not extend the all-powers restriction to all actual centers. For a
single deletion with ordinary h, the binary domain makes its output
2-adically integral. Its only possible denominator is a power of 3:
in (beta-1)*kappa the D denominator cancels. Since beta*h is
ternary-integral and beta-1 a ternary unit,

    H(h) is ordinary  <=>  v3(kappa)>=0.                (P8)

Together with 0<=H(h)<h this supplies a valid ordinary descent guard.
There is no assertion here that the least bad source meets the guard.

The first test outside the negative-center class scans 1666 fixed
sources 7<=n<10000, n=3 mod4, n!=2 mod3, again stopping each paired
prefix when either track reaches 1. Among 6352 nonzero-carry return
windows, 157 have v3(kappa)>=0. All 157 give a smaller positive
ordinary original by deletion. NONE has retained the original input
floor through its window. The assertion "all such centers have negative
ternary valuation" is therefore FALSE, while the needed bad-source
occurrence remains unknown.

For example n=267, h=133 has a return at t=5,L=5,r=2,
(a,c)=(1,-3). Its companion prefix is (9h+19)/32, its loop map
is (9Y+10)/32, and kappa=13/23. Deletion gives

    h'=(9h-13)/32=37,       n'=(9n-3)/32=75.

Both paired joins are exact; in particular T(75)=T^6(267)=113.
But T^5(267)=226<267 already, so this witness gives no new least-bad
exclusion. Indeed its input guard n=267 mod2048 has
T^5(n)=(27n+23)/32<n throughout its positive domain. Do not report
this as a newly useful paid guard.

This is a first test of the missing class, not a survey-based claim that
every guard with v3(kappa)>=0 is dominated by forward descent.

## Controls and verification

For 3x-1, the exact cycle 5,7,10,5 has L=3,r=2,C=-5,D=-1 and
M=0. Its V is infinite, so the nonperiodic finite-power bound (P3)
does not apply; deleting the cycle is the identity. For 5x+1, the
exact cycle 1,3,8,4,2,1 has L=5,r=2,C=7,D=7 and M=0. Replacing
3 by 5 gives the corresponding prime-valuation algebra and the same
finite-fiber fact. Neither the operation algebra nor the commutator
restriction proves a quinary convergence statement. These are checked
in evidence/util/controls.py, alongside the literal 267 -> 75 paths.

**Verification record.** Author proof, with no independent review.
Exact finite checks support the displayed ordinary examples; the universal
domain, finite-reduction and fiber arguments are the written proofs.
