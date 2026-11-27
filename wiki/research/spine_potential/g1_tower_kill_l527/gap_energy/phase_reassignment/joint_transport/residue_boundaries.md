---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/residue_boundaries
desc: Forward-residue size bounds, summed-height phase prices, a finite integral maximum-height counterfamily, and the full cost of sharing its repeated correction.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/residue_boundaries

***

This page records the exact limits of local phase comparisons entering
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|joint transport]]. Logs are base two and out_q removes
two and q. All arguments are author-recorded; no whole-H1 conclusion
or independent tier is asserted.

## Forward phases and literal transport

For one odd bank U, cut K and P>=h>=1, take signed least residues Y,Y'
with q^P U+Y and q^(P-h)U+Y' divisible by 2^K. Then

    q^h Y'-Y=2^K Q.

If h>vq(Y), Q!=0 and q^h|Y'|>=2^K-|Y|>=2^(K-1).
Thus K-log|Y'|<=h log q+1. If h<=vq(Y), Y/q^h is a least
residue at the lowered phase and is a literal correction. The upper
bound grows with h. It does not say all lower phases lose the original
luck or that a normalized forward phase is unique.

Indeed, for even K>=4 take h=2^(K-2), P=h+1 and
U=(2^K-1)/3+2^K. Then 3U+1=2^(K+2), while
v2(3^P U+1)=K. Both phases P and 1 have least correction +1
modulo 2^K. This is an actual finite block beginning at
x=2^P U-1, with P odd steps, one even step and next depth K-1.
For the valuation, v2(3^h-1)=K and (3^h-1)/2^K is odd, whereas
(3U+1)/2^K=4; their sum after multiplying by 3U has odd parity.
The huge phase drop is paid. Varying K varies the source and supplies
no fixed-source H1 orbit.

For positive consecutive rows the literal combined correction is
Ytr=3^D2 A1+2^k1 A2. If lambda_i=k_i-log A_i and
M=min(lambda_2,lambda_1+k_2-log2(3)D2), then

    M-1<=k_1+k_2-log Ytr<=M.

This is the elementary maximum-versus-sum bound. M>=2 makes Ytr
least; M<2 does not force reduction or independence. Actual seed 10741
has successive maximal-run anchors 10741,1007,2551 and complete rows

    2^8*63=3*5371+15,
    2^4*319=3^4*63+1.

Here Ytr=1471<2048 at K=12, while M=12-log(1215)<2.
The literal correction is already least. A bound on lost size cannot
exclude recovery after an arbitrarily large phase change.

Outside price is different from absolute size: at U=5, K=4,
3U+1=16 while U+27=32 and out(27)=1. The endpoints differ, so the
comparison quotient must be retained. At the same endpoint the split
(3^(h+1),3^h) into (3^(h+1),1,3^h-1), for even h,
gains 2+v2(h)-log(1-3^(-h)) in Phi. Its exact same-sign budget is
[[theory/g1_tower/L3836_same_sign_split_budget/_index|L3836]], which
allows individual gains but bounds their accumulated common-phase supply.

## The summed comparison-height condition

[[theory/g1_tower/L3835_bank_elimination_price/_index|L3835]] retains
the quotient Q and proves

    log out_q(Y)+log out_q(Y')>=K-epsilon log H-C_q(epsilon).

For j=o(N), sum K_i=N and sum log H_i=O(N), it gives
sum log out(Y_i')>=N-sum log out(Y_i)-o(N). Independent minimal
local corrections with linear total phase meet the height condition.
The deep fixture's one-step lowerings have summed cut 9771, original
outside cost zero, new outside cost about 9713.94135 and summed log
height 9771. For CRT these are 417,158.41504,412.24511,417.
The finite values illustrate the theorem's domain, not an asymptotic proof.

The maximum height is insufficient. For K>=4 and q in {3,5} set

    r=2^(K-2), j=ceil(r/K), N=jK,
    D=K-1, B=q^D, S=2^K,
    Y=1, Y'=q^(r-1), h=1, Q=(q^r-1)/2^K.

The order of q modulo 2^K is r and v2(q^r-1)=K. Thus Q is
positive and prime to 2q, while both correction outside parts equal one.
The complete comparison has H=q^r and
Phi=K-log(1-q^(-r)). For j copies, j=o(N), max log H=O(N),
but sum log H/N=log(q)r/K tends to infinity. The asserted accumulated
outside price would fail if the sum-height condition were replaced by
a maximum-height bound.

These comparisons have one positive finite integer realizer for each K.
Put C=sum_(i=0..j-1) S^i B^(j-1-i)=(B^j-S^j)/(B-S), and choose
m0 from

    B^j m0+C=2^(jK) modulo 2^(jK+1).

Then the complete local rows are S m_(i+1)=B m_i+1 with all banks
positive and odd. The final parity congruence gives integrality and oddness
at every intermediate row by reduction modulo the corresponding powers
of S. The word has odd-run length D followed by one even letter.
For q=5 take the congruent lift with 2^D m0=1 modulo three; the
source chart is y=3x+1. For negative toll replace C by -C and use
y=x-1. Exact letter-by-letter replay is retained. Different K still
use different starting integers.

## Shared correction: a fully priced first repair

Keep the original weights w_i=S^i B^(j-1-i). The original row and
shared signed repair are

    z=S^j m_j=B^j m0+C,
    z=B^j m0+q^r C-S Q C.                            (SH)

Their source and endpoint agree. The bank-eliminated comparison is C
times (q^r,-1,-S Q); its common weight cancels in the primitive norm.
It has only clock K, not jK.

For positive tolls, the complete repaired row satisfies

    Phi_SH<=log(q^r/Q)=K-log(1-q^(-r))<K+1=o(N).

Here is the full gcd calculation. Both C and Q are prime to 2q, and
m_j is too. Put c0=out_q(m0), d=gcd(c0,C). The full gcd is d,
which divides m_j. Its outside product is c0 m_j Q C^2/d^4.
Its raw height is max(z,q^r C): the other positive source is below z
and SQC<q^r C. If q^r C is largest, its ratio is
(q^r/Q)d^3/(c0 m_j C)<=q^r/Q. If z is largest, the ratio is
(2^N/Q)d^3/(c0 C^2)<=2^N/Q<=q^r/Q.
For the last inequality N<r+K, and for K>=5 one has
r/2>=K-1 and log2(q)>3/2; K=4 is direct. Thus every outside
factor and the common divisor are paid. The positive estimate does
not assume positivity in the negative-toll control.

Fifteen exact fixtures use K=4,6,8,10,12 in the positive-three,
negative-three and positive-five charts. All lose the original full
norm. The universal positive bound applies only to this repeated shared
correction. Distinct corrections with a useful joint gcd remain outside
it, which motivates the coupled operation instead of another independent
minimum-residue scan.

If unit forward corrections share one odd W at two cuts, then
q^h_i W=1 modulo 2^K_i forces the phase difference to be a multiple
of 2^(min(K_i,K_j)-2) when the smaller cut is at least three.
A shorter phase interval forces equality; its repeated correction faces
(SH). Distinct W and nonunit tolls are not covered by that conclusion.
