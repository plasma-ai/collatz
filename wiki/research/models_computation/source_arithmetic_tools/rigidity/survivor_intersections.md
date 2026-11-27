---
name: research/models_computation/source_arithmetic_tools/rigidity/survivor_intersections
title: "Ordinary survivors, strict bands and saturation barriers"
desc: "Bands, CRT cylinders, backward histories and Newton carries retain one ordinary source; the missing quantitative estimate is kept explicit."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T10:22:12Z
---

# Ordinary survivors, strict bands and saturation barriers

***

The survivor question is whether one positive ordinary integer has every
prefix in q y_(j+1)=p y_j+(p-q)e_j with binary e_j. Finite positive
lifts of unrelated words and zero q-adic measure do not answer it.

## The divisibility floor

For any integral path q y_(j+1)=p y_j+d_j, let A=sum_(i=0)^N a_i X^i
be integral and (AD)_k=0 for N<k<M, where D=sum d_j X^j.
Put w_k=sum_i a_i y_(k-i). Then

    q w_(k+1)=p w_k+(AD)_k,
    q^(M-N-1)w_M=p^(M-N-1)w_(N+1).

Coprimality gives q^(M-N-1)|w_(N+1). For the truncation P of AD
through degree N, direct summation gives

    p^N[p y0 A(q/p)+P(q/p)]=q^(N+1)w_(N+1).

A nonzero w_(N+1) and its coefficientwise price are at least
q^(M-N-1) in absolute value. This is the lower bound a conditional
height contradiction must oppose, not an impossibility theorem for that
strategy. Cofinal infinite-source constructions do not automatically
give finite lifetime bounds: eligible orders may miss a prescribed
window, C(y0) need not be polynomial, and a common root of cheap rows
has not been proved to realize the whole word.

## The exact real band

[[theory/models_computation/fixed_source_rigidity/L11285_strict_corridor_dictionary/_index|The strict-band dictionary]] gives

    theta=y0+((p-q)/p)sum_(j>=0)e_j(q/p)^j, xi=theta/q,
    ||xi(p/q)^n||<1/p for all n, y0=floor(q xi).

Conversely the strict distances at positive xi recover a positive ordinary
binary path from its nearest integers. A boundary value h+/-1/p leaves
the closed band after finitely many steps. All-y exclusion is exactly
the assertion that every positive xi leaves the closed band after every
starting time. Bare limsup ||xi(p/q)^n||>=1/p does not give the converse:
a strict-band sequence could approach its boundary. Native congruence
floor(q xi)=c0 mod (p-q) and u0>0 must also remain.

For beta=q/p and D_i=(1-beta)sum_(k>=0)e_(i+k)beta^k, the expression
D_(n+1)-e_n lies strictly between -1 and 1 for every binary word with
both symbols after every position. That real-tail inequality alone
imposes no additional restriction. Coupling it to the ordinary arithmetic
coordinate remains a different, open task.

The [[theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices/_index|integer-intersection identities]]
retain the distinction between native classes and all-y signed exclusion.
For C_beta={-((p-q)/p)sum e_j beta^j} in Z_2, ordinary membership is
exactly infinite integral survival, and C_beta=-1-C_beta. But reflection
y -> -1-y exchanges the classes 106 and 8 modulo 115, and 0 and 138
modulo 139. Excluding one positive native class does not supply an exclusion
of every signed ordinary class at those ratios.

## Two-sided arithmetic retains the complete forward cylinder

For past and future banks F,G of lengths m,n, the midpoint satisfies

    Y=c F q^(-m) mod p^m, Y=-c G p^(-n) mod q^n, c=p-q.

L11294 proves that its least CRT representative R maps bijectively to

    x=(q^m R-c F)/p^m in [0,q^(m+n)),
    x=-c(p^n F+q^m G)p^(-(m+n)) mod q^(m+n).

This is precisely the concatenated forward cylinder. Restoring the native
class selects u0=(x-c0)c^(-1) modulo q^(m+n); increasing R by one CRT
period increases x by one full original period. No second independent
density saving has been acquired. The midpoint of an actual original lies
in (p/q)^m y0<=y_m<(p/q)^m(y0+1), so a quantitative estimate must control
these coupled residues inside that particular small interval. Such a
source-conditioned estimate is open, not ruled out by the identity.

The positive inverse, when present, is unique:
J_e(Y)=(qY-c e)/p for Y congruent to 0 or -1 modulo p. If b(Y) is its
positive backward lifetime, b(Y)<=log_(p/q)Y and along one actual path
b(y_m)=m+b(y0). Backward contraction pays exactly the existing history;
it does not independently reduce the available forward length.

## Newton carries are actual state differences

For p=q+1, write t0=y0 and t_(M+1)=(t_M+Delta^M e0)/q. L11294 gives

    t_M=Delta^M y0,
    |t_M|<=y0/q^M+(2^M-q^(-M))/(2q-1).

The bound grows exponentially. Positivity of the actual path does not imply
positivity of these differences: the exact 9/8 original y0=891711488,
physical N=1783422971, realizes word 0000100010010101 and has
Delta^10 y0=-15. The retained evidence reconstructs its complete endpoints.
A successful use of this transform needs a stronger quantitative property
of these same-source differences; a separate carry integrality assertion
only restates their definition.

## Repetitions exclude specific words

Equal length-k factors at positions a<b of one positive ordinary path
have equal carry banks, hence

    q^k | y_b-y_a, q^k<=y_b-y_a<theta(p/q)^b.

The states increase strictly. Equal infinite tails would force one fixed
nonzero ordinary difference to be divisible by every q power. Thue-Morse
has equal factors of length 2^j at 0 and 3*2^j and is excluded when
q^4>p^3, as at the three native ratios. The criterion fails at 3/2.
This mechanism occurs in Theorem 3 of
[[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas's integer-sequence paper]];
it is re-derived here and is not a new general exclusion theorem.

The word 0 1^1 0 1^2 0 1^3 ... calibrates the boundary. Its real-tail
limsup is 1 while each value is strictly inside. Any repeated factor
contains at most one zero: two zeros fix a unique gap and position.
Its repetition lengths at a later start b are at most 2sqrt(2b)+5.
To see this, a repeated factor with one zero is trapped between that zero's
neighbors; if its zero is z_t=t(t+3)/2, then b>z_(t-1), giving t<=sqrt(2b)
and length at most 2t+2. A zero-free factor is bounded by its containing
run. The stated bound also covers the initial cases. Hence for every
lambda>0 its repetition lengths are at most lambda b+5+2/lambda.
With lambda=log(p/q)/log q this satisfies the necessary source repetition
bound for a sufficiently large fixed constant. The formal tail at a zero
followed by t+1 ones is at least 1-beta^(t+1), so the repetition constraint
alone does not force escape from the strict band.
The finite check uses its first 495 letters. No ordinary realization
is asserted.

There is also a precise low-recurrence exclusion. If every length-k factor
occurs in every window of length ceil(Rk), the factor at
b=ceil(Rk)-k+1 occurs earlier in the initial window. The repetition bound
then implies k log q<=log(theta)+b log(p/q). Dividing by k and taking
k to infinity yields R>=1+log q/log(p/q). This concerns only words with
the stated recurrence property, not arbitrary hypothetical survivors.

## Grouped carries retain their full price

Grouping k steps yields

    q^k y_(j+k)=p^k y_j+c F_k,
    F_k=sum_(i<k)e_(j+i)p^(k-1-i)q^i, c=p-q.

Over all binary blocks gcd(F_k)=1, since the first-only and last-only
digits give coprime p^(k-1) and q^(k-1). The maximum c F_k is p^k-q^k.
There is no extra uniform content p^k-q^k, nor a binary grouped carry.
For sampled Hankel order r, row subtraction and Hadamard give only

    |delta_(r,k)|<=(y0+1)r^(r/2)(p/q)^(kr)
                   (((p/q)^k-1)/c)^(r-1),

after removing c^(r-1). For k=ceil(log2 r), the logarithm of this
bound divided by kr tends to 2 log(p/q)+(log 2)/2>0. The estimate
therefore does not become less than one. A repair needs structure or
common content of actual same-source blocks. This does not refute all
determinant methods or other S-unit compression mechanisms.

## Solenoid intersection and saturation

[[theory/models_computation/fixed_source_rigidity/L11290_solenoid_saturation/_index|The solenoid theorem]] embeds the paired real and 2-adic
binary sums as a compact graph X in (R x Q_2)/Z[1/2], satisfying
(p/q)X=X. Intersection with the real leaf away from zero is exactly
an integer survivor other than 0,-1. That leaf is dense and not closed;
an orbit closure or invariant-measure limit need not retain it.

Separate p- and q-invariance is false, with explicit rational cylinder
counterexamples. The repair closure(union_(j in Z)q^j X) is the entire
solenoid at each native ratio, without an ordinary-survivor hypothesis.
Thus this unweighted saturation loses the binary restriction.

A quantitative source-preserving invariant under the added action remains
unbuilt. The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite cylinder and unit-subgroup checks]] are exact.
A finite box count does not disprove a general slicing theorem, and
entropy of the full symbolic space does not supply positive entropy for
an individual hypothetical orbit. The active
[[research/models_computation/source_arithmetic_tools/rigidity/quotient_height|paid quotient approach]] retains the source explicitly;
its height supplier is still open.
