---
name: theory/g2_divergence/L4874_half_source_normalized_price/analysis
title: "Original binary lifts and the unpaid zero-lift step"
desc: "The exact source-dependent recurrence, shifted alignment, controls and open valuation supplier."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-28T03:46:07Z
---

# Original binary lifts and the unpaid zero-lift step

***

The proposed price is [[theory/g2_divergence/L4874_half_source_normalized_price/_index|L4874]].
Write B=X-3^aY and R=|B|/max(1,3^a)=|b|/3^|a|. All partial
arguments below are author-recorded; the price remains open.

## Complete original-prefix interface

At pair clock t retain the least positive odd original residue r
modulo 2^(t+1), its actual endpoints

    X=T^(t+1)(r), Y=T^t((r-1)/2),
    P=3^s_r(t+1), Q=3^s_((r-1)/2)(t), P/Q=3^a.

The auxiliary cylinder r=1 is permitted with companion zero, but the
claim concerns n>=3. For the next binary digit epsilon in {0,1}, the
two exact lifts are

    r_epsilon=r+epsilon*2^(t+1),
    X_tilde=X+epsilon*P, Y_tilde=Y+epsilon*Q,
    f=X_tilde mod 2, e=Y_tilde mod 2,
    X'=(3^f X_tilde+f)/2, Y'=(3^e Y_tilde+e)/2,
    P'=3^f P, Q'=3^e Q, a'=a+f-e.                 (1)

The endpoint increments follow from the two complete original affine
prefixes. Since qP=pQ, both lifts have the same current b and R.
Both next parities flip when epsilon changes. They cannot be chosen
independently of the original.

With p'=3^max(a',0), q'=3^max(-a',0), the exact next carry is

    k=f+min(a,0)-min(a',0) in {0,1},
    b'=(3^k b+q'f-p'e)/2,
    R'=|3^k b+q'f-p'e|/(2*3^|a'|).               (2)

Checking the four parity pairs and the possible crossing of a=0,
the normalized coefficient of b in (2) is either 1/2 or 3/2;
the absolute normalized additive term is at most 1/2. Thus

    R' <= (3/2)R+1/2.                            (3)

If R<r, (3) pays the one lift:

    R' < (3r+1)/2 < r+2^(t+1),

where 1<=r<2^(t+1). The initial cylinder r=1 has R=2/3<1.
Consequently a first failure of this binary induction must be a
zero lift. Every fixed positive integer eventually follows zero lifts
forever; the original is not allowed to change at those steps.

**Exact open input.** Before the first price failure, prove that an
actual retained original prefix with R<r has R'<r on its zero lift.
Equations (1)-(2), including X,Y,P,Q and the original residue, must
remain in this assertion. The coarse iteration
R_(t+j)+1<=(3/2)^j(R_t+1) is insufficient.

A state-only version is false: X=5,Y=7,a=0 gives R=2<r=3, but
the next endpoints 8,11 give R'=3. These are not the actual endpoints
of original r=3. Even on an actual source R need not decrease:
n=111 has R=16,24 at consecutive pair clocks 22,23 with a=0.

## Shifted alignment and discrimination

Put E=X+1-3^a(Y+1), c=qE=b+q-p. Initially c=0, and

    E'=(3^f E+(1-f)-3^a'(1-e))/2,
    c'=(3^k c+q'(1-f)-p'(1-e))/2.                (4)

Common odd steps multiply nonzero c by 3/2. The initial alignment
does not prove monotonicity. For the native map T_(m,sigma), shifting
x by sigma/(m-2) gives initial defect, for n=2h+1,

    m(m-2-sigma)/(2(m-2)).

It equals zero for (3,1), three for (3,-1), and 5/3 for (5,1).
The native prices themselves fail: for 3x-1, n=5,h=2 at pair clock
six has (X,Y,a)=(7,1,0), so R=6>5; for 5x+1, n=23,h=11 at
clock sixteen has (8749,8958,0), so R=209>23. Inequality (3)
still holds for the signed ternary map, so the missing zero-lift
argument must use more than (3).

Ordinary integrality is also essential. The positive rational original
n=491503/80001, h=205751/80001 follows the first 23 input letters
of 111 and companion letters of 110, has the entire displayed input
floor, but at first balance X=115328/2963,Y=162736/2963 and
R=16>n. The [[theory/g2_divergence/L4872_half_source_balance_price/analysis|balance-price analysis]]
derives this control. It has the same initial zero shifted alignment.

## Original-preserving finite stress

In the integral state recurrence (2), output 0011 takes (a,b)=(1,2)
to (1,-2). Thereafter the rule e=0 if a=1 and b is odd, and e=1
otherwise, keeps a in {1,2} and b negative. To pay the whole input
floor, prepend output 11, which leaves the initial state fixed.
For feedback lengths L=64,128,256,512,1024, use that whole word V
of length d=L+2 and weight s. If C(V) is its affine carry, set

    h=-C(V)*3^(-s) mod 2^d,   n=2h+1.            (5)

Use the positive representative of h if the residue is zero. Each
result is one fixed ordinary source for its entire test, but the five
rows are different sources. Every displayed homogeneous input prefix
multiplier is at least one, hence every displayed input value is at
least n. Direct replay checks that stronger sufficient floor as well.

| d | bits of n | terminal a | bits of abs(b) | complete pair states |
| --- | --- | --- | --- | --- |
| 66 | 60 | 2 | 15 | 426 |
| 130 | 131 | 1 | 25 | 874 |
| 258 | 259 | 1 | 46 | 1720 |
| 514 | 515 | 1 | 93 | 3596 |
| 1026 | 1023 | 2 | 202 | 7214 |

Each pair reaches a certified repeated triple (X,Y,a); its whole future
therefore has no price violation. The maximum nonzero v2(c) within
the respective displayed prefixes is 5,10,10,10,10. Large carry
size in a changing family is not an unbounded carry or valuation on
one infinite ordinary source.

Two tempting valuation substitutes fail. For n=167,t=21,
(X,Y,a,c)=(577,593,0,-16) and the whole input minimum is 167,
but v2(c)=4>v2(n+1)=3. In (5)'s d=130 example,

    n=1782428089548412690567606538185276508327,
    t=86, (a,b,c)=(2,-82936,-82944).

Every prefix lag is one or two and the original floor holds, but
v2(c)=10>v2(n+1)+2*2=7. Thus neither the initial odd run nor that
run plus twice the lag bound supplies L4873's hypothesis. A bound
depending on the full ordinary n remains open.

## Targeted search and its limits

The retained beam extends (1) through pair depth 512, retaining at
most 2048 cylinders at each depth by current R/r. It keeps only
histories with all homogeneous input prefix multipliers at least one.
This is sufficient for the displayed original floor; it is not a
characterization of hypothetical least bad sources.

Of 2041518 candidate extensions, 18146 fail that floor filter.
There are 1011678 checked zero lifts and 1011694 checked one lifts,
with no price failure; 1000566 candidates are discarded by the beam.
The maximum tested ratio is exactly 2/9 at r=3,t=1. Failure and
maximum comparisons use integers; floating values rank candidates only.
The maximizing history and sixteen final histories are replayed from
their originals. These finite, pruned tests do not prove the open input.

An alternative counterexample criterion retains another original
integrality obligation. At nonzero lag, a same-clock merger X=Y=m
requires m=b/(q-p)>0. For its preceding output word v of length t
and weight s, the original must satisfy

    h=(2^t m-C(v))/3^s in the positive integers.   (6)

If (6) holds, the common future has R=(1-3^(-|a|))T^j(m).
A sufficiently high peak would refute the price. No such violating
ordinary merger is supplied here; searching selected representatives
of carry states does not decide (6) for all original paths.

## Complete source tests and a stronger open price

The stronger candidate \(R_t\leq2n/9\) is also **open**. Its one-lift
step has slack. If \(3\leq r<m=2^L\) and \(R\leq2r/9\), the
existing exact transition estimate gives

\[
R'\leq\frac32R+\frac12\leq\frac r3+\frac12
<\frac{2(r+m)}9,
\]

because \(2m-r\geq m+1\geq5\). The auxiliary original \(r=1\)
does not satisfy the proposed starting bound and must be treated
separately. Its endpoint has \(Y=0,Q=1\), while \(X\) is 1 or 2.
At its first one lift \(Y'=2,Q'=3\). For \(X=1\),
\(R'=|-1/2+3/(2P)|\leq1/2\); for \(X=2\),
\(R'=|-1/2+7/(2P)|\leq2/3\), using \(P\geq3\).
Since the resulting original is at least 3, this lift is paid too.
The zero-lift step remains open for both the stated price and this
stronger candidate. No induction conclusion is being asserted.

The [complete evidence suite](evidence/_index.md) fixes 52937 originals
and follows their full paired futures to the 1,2 cycles. It includes every
odd original below 100001, explicit neighbors of long-flight sources,
deterministically seeded samples through 128 bits, and six literal long
originals. It checks 4918197 paired clocks, including 4015821 after the
last source bit. A second complete range contains all 950000 odd
originals from 100001 through 1999999 and checks 96346446 paired clocks.
The known final cycles bound the omitted future. No tested value exceeds
\(2n/9\); equality occurs at the initial pair for \(n=3\).

Together the suites cover every odd \(3\leq n<2000000\), plus the
specified larger originals. Some structured sources overlap the second
range, so suite sizes are not a count of distinct combined inputs.
No source is discarded for losing its original floor. These are finite
counterexample tests, not a proof of either price or of cofinal occurrence
on one hypothetical divergent original.

## Endpoint bounds do not supply the zero-lift price

For an ordinary least representative \(0\leq r<2^L\), its endpoint
\(U=T^L(r)\) and multiplier numerator \(P=3^s\) satisfy
\(0\leq U<P\). The binary-lift induction is exact: the lifted
endpoint before the next step is \(U+\epsilon P<2P\). An even
step ends below \(P\); an odd step ends below \(3P\), since its
odd integer argument is at most \(2P-1\).

Thus for odd \(r\), the two length-\(L\) endpoints of \(r,r-1\)
satisfy \(0<X<P\), \(0\leq Y<Q\). A high lift \(r+k2^L\)
can merge them, when \(P\ne Q\), only at
\(k=(Y-X)/(P-Q)\). The unequal powers have ratio at least three,
so \(-3/2<k<1/2\). For integer \(k\) and a positive original,
only \(k=0\) remains. This excludes positive high-lift mergers at
nonzero lag. It says nothing about later zero-lift mergers or about
the price of unequal endpoints.

Adding just these real endpoint inequalities to a proposed zero-lift
induction is insufficient. The rational control \(n=491503/80001\)
has, at every \(3\leq L\leq23\),
\(n<2^L\), \(0<X<P\), \(0<Y<Q\), and retains the whole
displayed input floor. Its first all-clock price failure occurs at
\(L=19\):

\[
X=614095/2963,\quad Y=92266/2963,\quad
P=14348907,\quad Q=1594323,\quad R=73/9>n.
\]

At its first balance, \(L=23\), the price is \(R=16>n\).
The missing input is the ordinary integral least-source representative,
not merely these endpoint order bounds. This rational control does not
refute the ordinary price. The native \(3x-1\) and \(5x+1\) price
failures above remain separate sign and multiplier controls.
