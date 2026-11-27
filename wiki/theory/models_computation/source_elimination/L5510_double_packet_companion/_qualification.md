---
name: theory/models_computation/source_elimination/L5510_double_packet_companion/_qualification
desc: "Exact scopes of fixed-pair, same-core, cofactor and inverse-pruning failures."
tags: []
sources: []
created: 2026-10-27T22:56:33Z
updated: 2026-10-27T22:56:33Z
---

# theory/models_computation/source_elimination/L5510_double_packet_companion/_qualification

***

These qualifications use the same rank and original-label conventions as
[L5510](_index.md). The companion entry guards apply, while a failed
original need not satisfy the successful38-letter terminal guard.
All finite-orbit claims below are recomputed by the retained evidence.
They refute the stated proposed shortcuts, not convergence.

## 1. Fixed-companion synchronized coverage is false

At the head (81V-1,V-1), the native paired-state recurrence remains valid.
However, every fixed pair of parity words defining an affine merger on a
nonempty V cylinder must have the same head length. Indeed equality of the
coefficients gives 3^(4+o_S)/2^a=3^o_P/2^b, hence a=b and
o_P=o_S+4. Refining by any finite ternary guard leaves infinitely many
positive lifts and does not change this coefficient argument.

There is an actual original satisfying all entry guards:

    ell=10, h=27, K=85620559955, u=1112149778217,
    n=91934376217983057915,
    m=(n-35)/8=11491797027247882235,
    V=104701315453091420211459.

Its source and companion enter the head at clocks 58 and 55. The two
head values first hit 1 after 511 and 408 further steps, respectively.
The different parities exclude an equal-head-time meeting at any time:
an earlier meeting would give the same remaining hitting time, and after
entry into {1,2} the phases remain different. Thus no synchronized guard
return strategy using this unchanged companion can ultimately send this
original to an affine merger terminal. Its first forward rank decrease
is at 162. The first actual meeting with m is at 563/457, at 20;
that unequal-time meeting occurs after rank payment.

The retained evidence recomputes both complete finite orbits, every rank through
the stated first decrease, and both first hitting times. A second actual
original, at ell=20,h=160, has head first hitting times 1620 and 1433,
first rank decrease 770, and first meeting with its fixed m at 1773/1583.
The full labels are in the retained coverage_inputs.json asset. These are finite verified
counterexamples to the proposed fixed-companion rule, not to convergence.

## 2. Two repairs fail on these same originals

First choose any packet shortening

    m_r=8^(ell-r)*K-5, 1<=r<ell.

All are positive and have rank below the unchanged R. Every such
companion's complete orbit reaches 1 in the two examples. None meets
the original before its first rank decrease. The retained evidence reconstructs their complete orbits; these are not capped misses.
The associated rational reference at Q=3 is 3/9^r-5. At r=1 it reaches
-1 by EOOEE; at r=2 it does so by EOOOEOEE; r=3 reaches the -5 cycle,
r=4 reaches zero, and r=5 reaches the positive 1 cycle. Therefore a
universal claim that all shortenings land in the same -1 head is also
false. Reference paths are only finite symbolic devices, not originals.

Second retain the primitive core v=u/3, which is prime to six. For each
j with 2^j*v<R, take b_j=2*3^(j-1)*v-1. These are all eligible
canonical levels with that core. The two examples have J=27 and J=159
respectively, where J is the largest eligible j. Every b_j orbit was
followed to its first 1; their earliest meetings with the source are
509 and 1761, both later than the corresponding first rank decrease.

This rules out more than the chosen representatives. Every odd number
with canonical address (j,v) is

    b_(j,i)=2^i*3^(j-i)*v-1, 1<=i<=j,

and reaches 3^j*v-1 by i native odd letters. All intermediate odd points
before that endpoint still have rank 2^j*v<R. An early merger there
would itself be a forward rank decrease of the source. From the common
endpoint onward, its orbit is already present in that of b_j. Even
multiples add only prefixes of the same eligible rank. Consequently the
complete finite checks exclude early mergers with every eligible label
having this primitive core, not just the representatives b_j.

The retained evidence recomputes the finite certificate. This result is specific
to these two actual originals and their time horizons. It neither rules
out other primitive cores nor forbids a rank-paying source endpoint.
No conclusion about other cores or unlimited inverse depth follows.

## Cofactors and precision do not yet supply a global rank

A natural state for a negative-five packet is n=8^ell*K-5 with K odd.
Cofactor decrease is not equivalent to canonical-rank decrease. The positive
original

    n=12679900850444997896502569321776529014779,
    K=184516842279772360001553451319, ell=12

has no rank decrease through clock59. At that clock z+5 has binary
valuation72 and odd cofactor18876234315419159107<K, while rho(z)>rho(n).
The full native path is reconstructed directly from n by the evidence.
This is a possible second parameter, not a proof that it decreases at
all returns.

Indeed, the unconditional cofactor-descent assertion is false. At ell=10,

    K=10933626059+12884901888*t, t>=0,
    K'=(9^10*K+5)/2^31,
    n=8^10*K-5,

has native word (OOE)^10 E to 8^10*K'-5, with odd K'>K and no
rank decrease along that word. The initial ternary guard is n=0 modulo3.
At t=0 the pair of source labels is11739891587524591611 and
19061598394444152827, with ranks11739891587524591612 and
12707732262962768552. The formula and guards are exact affine identities;
8^10*K' grows faster than8^10*K. On this whole progression the final
increment has ternary valuation exactly1: its variable coefficient is
2^31*3^21, while its base increment has valuation1. Its rank is
(2/3)*(8^10*K'-4), whose slope relative to the original rank is
(2/3)*9^10/2^31>1; the base instance already has larger rank.
The preceding packet odd ranks are no smaller than the original rank.
This proves the all-t assertion, rather than extrapolating from the
finite examples.

At a fixed ell>=10 this return does spend ordinary binary precision.
Writing D_ell=9^ell-2^(3ell+1) and J_ell=D_ell*K+5 gives

    J_ell(K')=9^ell*J_ell(K)/2^(3ell+1).

Since D_ell,K>0, J_ell is a nonzero ordinary integer. Its finite binary
valuation decreases by3ell+1 at every such return, forbidding infinite
repetition at one fixed ell. An adic branch would not provide this size
argument.

Changing ell can renew the precision. For ell=10 to ell'=11, take

    K=115217832624639000899963498911619433489611,
    K'=(9^10*K+5)/2^34.

The same native word (OOE)^10 E carries the original to8^11*K'-5
without rank payment. The old precision is31 and the new precision is100.
For arbitrarily large prescribed new precision q, the congruence

    9^10*D_11*K+5*9^11 = 2^(34+q) modulo2^(35+q)

fixes K modulo2^(35+q), since its coefficient is odd. It forces
K' positive odd with v2(D_11*K'+5)=q, and an independent ternary
condition preserves3|n. For q>=1 the old precision remains31.
Thus a cross-depth charging rule is still missing. This calculation does
not prohibit a richer decreasing state.

## Canonical rank does not permit value-based inverse pruning

The pruning rule `(2/3)^d*z>=R` would reject a depth-d inverse search
before testing original canonical rank. It is false even at z=80,R=20:
the odd inverse53 has rank16<R. Its original-orbit consequence is

    n=100003559, R=66669040,
    m=10391797313, rho(m)=53395456,
    T^28(n)=T^3(m)=11690771978.

The source word is OOOEOOOEOOEEOOOOOOOOOOOOOOEE and the companion
word is OEO. Every source rank through the meeting is at least R, but
(2/3)^3*T^28(n)>R. Original rank eligibility must survive pruning.

For integer R>=3, there is a safe ordinary-value envelope for odd eligible originals:

    M_R=max_(1<=j<=floor(log2(R-1)))
          [2*3^(j-1)*floor((R-1)/2^j)-1].

To prove it, write m+1=2^i*3^(j-i)*v with1<=i<=j and gcd(v,6)=1.
Eligibility is2^j*v<R. For fixed j,v, the largest m occurs at i=1;
relaxing the restrictions on v to its integer upper bound gives M_R.
Every inverse letter has y+1>=(2/3)(x+1), so at inverse depth at
most d the inequality

    2^d*(z+1)>3^d*(M_R+1)

safely excludes every eligible odd original. For R=20 the envelope is53.
Even multiples are handled by their odd representatives and literal
prefixes; this is not a bound on the values of every even representative.

## Positive cylinder certificates and their complement

In the old family K=805175+3*2^19*j,n=2^36*K-5, put j=r+16t.
The retained exact word pairs and affine labels in coverage_inputs.json
supply all t>=0 for r in{4,5,9,11,12,13,14}; the companion slope and
intercept are smaller than the original's, so even the companion value
plus1 is below R. Every proper-prefix slope is even, proving the native
word guard for the whole t progression. The two endpoint affine maps
are identical. L5508 supplies r=3. The r=1 class already has forward
rank payment at clock57: its clock57 odd checkpoint has ternary
valuation1 and rank-minus-R slope -528625174534277496 and intercept
-49952319519691412. Thus the classes paid by these certificates are

    {1,3,4,5,9,11,12,13,14} modulo16.

The remaining classes{0,2,6,7,8,10,15} are merely unresolved by this
collection. No exhaustive-search or positive-residual-mass claim follows.
The clocks and original atoms remain those of the same n throughout.
