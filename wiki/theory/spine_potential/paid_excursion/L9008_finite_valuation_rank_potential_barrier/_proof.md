---
name: theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier/_proof
desc: "Proof of L9008."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier/_proof

***

The words 1 and 110 are primitive. Their forward maps are
g1(x)=(3x+1)/2 and g110(x)=(9x+5)/8; their inverses are
f1(x)=(2x-1)/3 and f110(x)=(8x-5)/9.

Suppose a in A but gW(a) is absent from A for W in {1,110}.
Choose positive integers n tending to a at arbitrarily high ternary
precision. CRT simultaneously puts n in W's literal binary cylinder
and in a fixed finer binary cylinder avoiding every binary center at
n and at gW(n). Such a choice exists: finitely many rational points
cannot exhaust an open binary cylinder. As n tends to infinity in
ordinary height, all the irrelevant valuations remain bounded while
the ternary contribution to F(gW(n))-F(n) tends to minus infinity.
The logarithmic increment tends to log_q(lambda_W), and h has a
bounded difference. This contradicts the one-edge requirement.
Consequently A must be forward invariant under both g1 and g110.
Every finite invariant set of the injective real affine map g1 is
a set of periodic points, and its only periodic point is -1.
But g110(-1)=-1/2. Therefore A is empty.

Suppose b in B but fW(b) is absent from B. Choose positive integers
n approaching fW(b) at arbitrarily high binary precision. This
automatically keeps W literal; its inverse has coefficient 2^k/3^o.
The endpoint gW(n) approaches b with binary valuation equal to the
input precision minus k. The new negative fuel term tends to minus
infinity and the old fuel terms stay bounded. Again the height and h
differences are bounded. Thus B must be invariant under both f1 and
f110. The only periodic point of f1 is -1, but f110(-1)=-13/9.
So B is also empty.

It remains to rule out F(x)=log_q(x+1)+h(x). For every r>=1,
n_r=8^r-5 literally follows (110)^r to z_r=9^r-5. Each group is
primitive, and all its actual positive intermediate states are retained.
Also (z_r+1)/(n_r+1)<=2(9/8)^r. If |h|<=K, summation over these
r edges gives r<=r log_q(9/8)+log_q2+2K, impossible for large r
when q>9/8.

The original-source endpoint price passes on this family. The result
only rules out the stated global one-edge certificate class: it does
not rule out other signed arrangements, an infinite normalized bank,
history-dependent charges or a charge asserted only along one fixed
original's actual orbit.
