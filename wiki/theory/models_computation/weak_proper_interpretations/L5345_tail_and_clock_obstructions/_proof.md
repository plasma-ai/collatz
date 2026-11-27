---
name: theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_proof

***

Put L(n)=|b(n)| and r(n)=v_2(n+1), counting
the leading 1 when the numeral consists entirely of ones. For any integer
d>=1 define

    P_d(n)=L(n)+r(n)^d.

This is a nonnegative rational word series (a finite affine run counter,
followed by its d-th symmetric power) and is uniformly proper. For odd
n>=3, the shortcut step decreases r by exactly one: if r>=2 the image
is odd with run r-1, while if r=1 it is even with run zero. Binary length
increases by at most one. Since r^d-(r-1)^d>=1, **every odd inequality
holds**. This is a real successful half of the desired construction.

But for n=2(2^K-1), K>=2,

    P_d(C(n))-P_d(n)=K^d-1>0.

The even inequality is false. A finite exceptional correction cannot
repair this infinite family. For a fixed pump v=pi 1^a containing a zero,
the terminal r is bounded independently of the number of copies; on a
word u1^K it grows like K. Thus the first test also confirms why the
interior-pump and trailing-run demands can be separated outside BID.
For d=1 this is already max-plus/unambiguous territory and L5336 excludes
a complete certificate; higher powers are still genuine tested failures,
not a new possible certificate.

The natural repair is to preserve the run through halving:

    Q_d(n)=L(n)+r(oddpart(n))^d,
    oddpart(n)=n/2^(v_2(n)).

Now Q_d(2m)=Q_d(m)+1 for every m, so the even inequality is repaired.
For each odd K>=3, however, take

    n=(2^(K+2)-5)/3,       y=2(2^K-1)=C(n).

These are positive integers, both with L=K. The start has r(n)=1, while
the odd part of y is 2^K-1 with run K. Consequently

    Q_d(y)-Q_d(n)=K^d-1>0.

The family begins with 9->14 and 41->62. The test covers d=1,2,3
and K=3,5,11,21, as well as every odd n<10000 for P_d and every m<5000
for the even repair. The prose proves the infinite families for all d.
The first failure of Q_1 over all odd starts is already 5->8, with values
3 and 4.

The actual finite comparison representation was also tested. For P_1 use
the row state z=(1,L,r), initial row (1,0,1), terminal column (0,1,1),
and digit matrices

    F=((1,1,0),(0,1,0),(0,0,0)),
    T=((1,1,1),(0,1,0),(0,0,1)).

For Q_1 use six coordinates (one-mode, L-one, r-one, zero-mode, L-zero,
r-zero), initially (1,0,1,0,0,0), and readout (0,1,1,0,1,1). A zero
moves to zero-mode, increments L, and preserves r. A one moves to
one-mode, increments L, and either increments r from one-mode or resets
it to one from zero-mode. Its digit matrices, in row convention, are

    G=((0,0,0,1,1,0),(0,0,0,0,1,0),(0,0,0,0,0,1),
       (0,0,0,1,1,0),(0,0,0,0,1,0),(0,0,0,0,0,1)),
    H=((1,1,1,0,0,0),(0,1,0,0,0,0),(0,0,1,0,0,0),
       (1,1,1,0,0,0),(0,1,0,0,0,0),(0,0,0,0,0,0)).

They are nonnegative integral matrices.

In each model retain the four actual rows

    q(m)=(z(m),z(3m),z(3m+1),z(3m+2))=(a,b,c,d).

Their exact binary updates are

    q(2m)=(aF,bF,bT,cF),
    q(2m+1)=(aT,cT,dF,dT).

The checker reconstructs all four rows and both update identities for
1<=m<=4096, and computes the two comparison slacks with the actual
readout. P_1 first fails at 6->3 (slack -1); Q_1 first fails at 5->8
(slack -1). Both give 3 and 3 on 3->5, 6 and 9 on 27->445, and 6 and
10 on 41->167. The checker reconstructs the complete finite orbit segments for the latter two comparisons. Thus the failure is at an actual
reachable comparison row, not at a relaxation that might exclude a
valid invariant. No global invariant is claimed.

Post-mortem: charging just the present dangerous run is insufficient,
and preserving it through trailing zeros exposes a new run after the
next odd step. The candidate must account for that arithmetic tail
transformation, not merely its position in the current word. A signed
linear series is not automatically capable of doing this; run-counting
already has a nonnegative finite representation and no sign cancellation
was needed to pass the pump/stretch first test. Passing an interior-pump versus terminal-run test alone does not select a surviving signed mechanism. A deeper arithmetic-tail state would need a genuine
closure/invariant argument; a finite fit or renamed lookahead is not one.


## Every plateau clock has an exact odd failure

For integer B>=1 let W_B(n)=max(B,L(n)) and put

    n_B=(2^(B+2)-(-1)^B)/3,
    C(n_B)=2^(B+1)+(1-(-1)^B)/2.

The first expression is a positive odd integer. Since
2^B<=n_B<2^(B+1), it has L(n_B)=B, whereas L(C(n_B))=B+1.
Hence W_B(n_B)-W_B(C(n_B))=-1. Such clocks satisfy the even inequality
and uniform properness, and can hide their odd failure beyond any chosen
finite length window. For the rational plateau B=19/2, the actual pair
683->1025 has slack -1/2.

## Exact fitted counter witnesses

The retained rational models use p_i'=max(0,min/max_j(p_j+w_bij)),
with a fixed clock coordinate p_clock=0 and readout L+p_0. Their exact
initial vectors, weights, row operations, comparison rows, and orbit
controls are in evidence/assets/counter_models.json. Independent rational
replay verifies their evaluation without an optimizer.

The three one-counter witnesses have W=max(B,L), with B=19/2,10,11;
their first displayed failures are 683->1025, 1365->2048, and 2731->4097.
For example B=19/2 uses G_0(p)=max(0,p-1) and
G_1(p)=max(0,min(9,p-1)); on its reachable states the cap is inactive,
so induction gives p(n)=max(0,B-L(n)).

The two-counter witness starts at (2,8), uses max in every row, and has
the following weights, whose columns correspond to (0,p_0,p_1):

    F=((0,-1,0),(0,-8,-1)),
    T=((-1/2,-1,0),(0,-2,-1)).

After either first digit it is (8,7). Its reachable states thereafter
are (a,max(a-1,0)); either digit sends such a state to
(max(a-1,0),max(a-2,0)). Therefore W(1)=2 and W(n)=max(9,L(n))
for n>1. It fails at 683->1025. All four witnesses satisfy every edge
of the recorded 3->5, 27->445, and 41->167 control paths. This finite
success does not certify the untested odd comparisons.
