---
name: research/models_computation/annular_gluing/shadow_corrections
title: "Compatibility costs in integer shadow envelopes"
desc: "Exact center transport loses compatibility under scalar selection; tested normalization and rebate repairs do not glue."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Compatibility costs in integer shadow envelopes

***

All logarithms here are to base 2. Put alpha=log2(3) and

\[
Q_r(n)=\sup_{\substack{c\ge1\text{ odd}\\3^r\mid n+c}}
\left(v_2(n+c)-\log_2(c+1)\right).
\]

For every positive odd n and integer r>=0, this supremum is a finite maximum
and lies in [-r*alpha, -r*alpha+log2((n+1)/2)]. For every actual ell-step
odd-map segment p->q, Q_r(p)>=ell+Q_(r+ell)(q).

The bounds and integral transport are proved in [[theory/models_computation/annular_gluing/L5002_integral_shadow_transport/_index|L5002]].
They do not provide a lower bound uniform in the precision index.

## Compatibility and selection

The unrestricted Q_0 already fails at 3->5, with Q_0(3)=Q_0(5)=1. It fails
unit descent on 556 of the 1023 tested nonterminal starts below 2048, and
on 312 of the 380 tested return edges. These are failures of this formula,
not evidence against C.

There is no bounded loss in choosing a compatible center. For odd k>=3,
let m=2^k-1. This m is not divisible by 3 and is an actual possible incoming
port. The center c=1 attains

    Q_0(m)=k-1, whereas Q_1(m)<0.                     (18)

To prove the second assertion, write t=v2(m+c) for a compatible center.
If t>=k, divisibility by 3 gives m+c>=3*2^t, so c+1>2^t.
If t<k, c cannot be 1, and c-1 is a positive multiple of 2^t, again giving
c+1>2^t. The finite-maximum formula makes the strict bound on the
supremum valid. This family was checked for odd k=3,...,41.

More generally, replacing log2(c+1) by a weight w(c) satisfying
w(c)>=log2(c+1)-K and w(1)<infinity cannot give a bounded selector loss:
the unrestricted score at m is at least k-w(1), while the compatible score
is less than K. This excludes height gauges with a uniformly bounded rebate;
it does not exclude an address-dependent correction with unbounded growth.

There is also a global obstruction to requiring perfect compatibility by
restricting the center sets. Suppose each incoming port q has a nonempty
set C(q) of positive integer centers, and every member of C(q) pulls back
integrally through every positive-integer predecessor path. Such sets do
not exist. Every positive odd q not divisible by 3 has arbitrarily long
predecessor chains whose vertices are not divisible by 3. Given such y,
among a=7,...,12 there is an exponent with

    p=(2^a*y-1)/3 positive odd and not divisible by 3.

This follows from the three admissible residues of 2^a*y modulo 9: exactly
one gives a predecessor divisible by 3. These predecessors exceed 2y, so
each is an actual annular exit source. A center c in C(q) would then need
3^ell dividing q+c for every ell, impossible for positive integers q,c.
The screen constructs 16 such ancestors of q=5. This obstruction is scoped
to exact closure under all pullbacks: allowing center changes with explicitly
paid costs is outside it.

## Joint-valuation repair

Put the ternary bonus on n+c instead:

    J(n)=sup_c [v2(n+c)+alpha*v3(n+c)-log2(c+1)]
        =sup_r P_r(n).

This is finite and lies between zero and log2((n+1)/2), because the product
2^v2(n+c)*3^v3(n+c) divides n+c. But for an integral matched pullback
the individual joint scores differ by only

    log2((c+1)/(c+2^(2-a))).                          (20)

It is negative at a=1 and zero at a=2. The ternary bonus exactly removes
the margin of the unnormalized transport. Concretely 2^J(3)=2 and 2^J(5)=3, so the
required exponential inequality would be 2>=6.

There is a useful uniform form of this failure. For any real theta<=alpha,
the scalar envelope sup_r[Q_r(n)+theta*r] is between Q_0(n) and J(n).
For theta>alpha it is infinite even at 1. Every finite envelope in this
linear family fails the exact return 41->31->47 in D_5: its value at 41 is
at most log2(21), while its value at 47 is at least Q_0(47)=3, so unit
descent over the return would require log2(21)>=5. An annulus-only offset
cancels on this return. In fact exact maximization gives 2^J(41)=6<8=
2^Q_0(47), so the entire family even increases there.

The maximization of J is exact and finite. For n>1 there is a candidate
with exponential score at least 2. If N=n+c>2n-2, the score is at most
N/(N-n+1)<2. Enumerate the 6-smooth part P=2^a*3^b<=2n-2, a>=1,
and choose the least unit u>=ceil((n+1)/P) coprime to 6; the candidate is
P/(P*u-n+1). This proves the finite algorithm, checked independently by
direct center enumeration for odd n<128. The same construction with prime
5 instead of 3 is used for the 5n+1 control.

J fails on 912 of the 1023 source edges below 2048. Both Q_0 and J were
also evaluated on every step through the first descent below the start
in 54 canonical chains: 2^k-1 for k=2,...,30 and 10*2^d-1 for
d=1,...,25. Of 2066 tested steps, Q_0 fails 858 and J fails 1912.

Control failures, in exponentiated form, include:

| Candidate | Control edge | Failed inequality |
| --- | --- | --- |
| Q_0 | 3n-1: 5->7 | 2>=8 |
| Q_0 | 3n-1: 17->25 | 2>=8 |
| Q_0 | 5n+1: 33->83 | 2>=128/23 |
| Q_0 | 5n+1: 17->43 | 2>=64/11 |
| Joint score, prime 3 | 3n-1: 5->7 | 3>=8 |
| Joint score, prime 3 | 3n-1: 25->37 | 4>=8 |
| Joint score, prime 5 | 5n+1: 13->33 | 4>=10 |
| Joint score, prime 5 | 5n+1: 17->43 | 5>=25/2 |

The exact transport with a growing precision index is also compatible with
the control maps; it has no uniform lower bound there either. Its validity
must never be cited as a sign-sensitive exclusion of their cycles.

## Unbounded bonuses and finite block envelopes

[[theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/_index|L5004]] proves that every unbounded bonus h(v3(c+1)) makes
the center supremum infinite at n=3. [[theory/models_computation/annular_gluing/L5005_carried_center_gluing/_index|L5005]] retains a
pointwise-finite repair that carries one negative center through the first
non-2 block. That repair still fails on 41->31->47, with the required
exponential inequality 16/13>=32.

## Arbitrary scalar precision gauges

[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/_index|L5003]] supplies the unbounded additive logarithmic delay.
The obstruction applies to every scalar precision gauge. For any
real function g on the nonnegative integers define

    H_g(n)=sup_r [Q_r(n)+g(r)].

Finiteness at 1 requires K_g=sup_r[g(r)-r*alpha]<infinity, and the bounds in L5002 then
give H_g(n)<=K_g+log2((n+1)/2). Therefore adding a globally bounded
correction to a finite H_g cannot close unit descent. A viable repair of
this family needs an unbounded address-dependent correction. The original
cardinality escrow in L5000 is outside this obstruction; replacing it
by a logarithmic center estimate discards precisely that freedom.
