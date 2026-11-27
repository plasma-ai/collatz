---
name: theory/g0_cycles/L2545_small_carry_ordinary_descent/_proof
desc: "Crossing distances bound the additive error; integer maximum spacing and three forbidden backward residues exclude every possible increase."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2545_small_carry_ordinary_descent/_proof

All standing here is author-recorded. Let M and Y be the source and
target odd-phase maxima, and let $h=\max c_j-\min c_j$.

## Crossing bound at the target maximum

The periodic carries make sigma a bijection of the integers: its
residue map is bijective and $\sigma(j+K)=\sigma(j)+K$.
At a row j with k=sigma(j), a positive crossing i>j with sigma(i)<k
has distance

$$
1\le d=k-\sigma(i)=j-i+c_i-c_j\le h-1.
$$

Distinct crossings give distinct d. Write $a_1,a_2,\ldots$ for the
target exponents immediately preceding k, in backward order. The
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|finite crossing identity]]
has positive term $3^{d-1}2^{H(k-d)-H(k)}$ at such a crossing.
Ignoring its negative terms gives

$$
E_j\le\sum_{d=1}^{h-1}
\frac{3^{d-1}}{2^{a_1+\cdots+a_d}}.
$$

The sum is empty for h<=1. All exponents are at least one. Thus h<=9
implies

$$
E_j\le\sum_{d=1}^{8}\frac{3^{d-1}}{2^d}
=\frac{6305}{256}<36.                                      \tag{1}
$$

The other term in the identity is a convex average of actual source
phases, at most M. At the preimage of the target maximum it follows
that $Y\le M+E_j$. Unit forcing is used in this coefficient one on E_j.

## Restrictions on an ordinary maximum

In a nontrivial positive ordinary cycle the maximum M is greater than
one. Its incoming exponent is one: an exponent at least two would
require predecessor $(2^a M-1)/3>M$. Hence M=2 modulo 3. Its outgoing
exponent is at least two, because $(3M+1)/2>M$, so M=1 modulo 4.
Consequently M=5 modulo 12. Also no phase is divisible by three,
since it is the output of an edge with forcing one.

The target is nontrivial. Multiplying the source edge ratios gives
$1<A/K<2$: every source phase exceeds one, so each factor $3+1/x_i$
is strictly between 3 and 4. A positive ordinary period-one target
would be the phase one with exponent two, incompatible with these
common counts. Thus Y is likewise 5 modulo 12.

The following maximum residue classes are impossible.

**M=5 modulo 9.** The forced predecessor $(2M-1)/3$ is divisible
by three.

**M=2 modulo 27.** A positive odd such M is at least 29. Its
predecessor P=(2M-1)/3 is 1 modulo 3. An integral predecessor of P
therefore requires an even exponent. Exponent at least four would
give a phase at least $(32M-19)/9>M$. Thus the exponent is two and
$Q=(8M-7)/9$ is again 1 modulo 3. Its preceding exponent is at
least two, giving a phase at least $(32M-37)/27>M$ for M>=29.

**M=8 modulo 27.** The predecessor P=(2M-1)/3 is 5 modulo 9.
Its integral predecessor requires an odd exponent. Exponent one
gives $(4M-5)/9$, divisible by three. Exponent at least three gives
a phase at least $(16M-11)/9>M$.

## Excluding increases of 12 and 24

If Y>M, (1) and the common residue modulo 12 leave only Y-M=12
or 24. At the target maximum a_1=1. Monotonicity in each exponent
gives these bounds, setting every unlisted exponent to one:

| Backward restriction | Upper bound on E_j |
| --- | ---: |
| a_1=1, a_2>=2 | 6433/512 < 24 |
| a_1=a_2=1, a_3>=2 | 6625/512 < 24 |
| a_1=1, a_2>=3 | 6689/1024 < 12 |
| a_1=1, a_2=2, a_3>=2 | 6881/1024 < 12 |

For Y-M=24 the first two bounds force a_1=a_2=a_3=1. The three
incoming edges give $8Y=27z+19$, hence Y=26 modulo 27 and M=2
modulo 27, which is impossible.

For Y-M=12, if a_2=1 then $4Y=9z+5$, so Y=8 modulo 9 and M=5
modulo 9, impossible. Thus a_2>=2. The final two bounds force
a_2=2 and a_3=1. Those incoming edges give $16Y=27z+23$, so
Y=20 modulo 27 and M=8 modulo 27, again impossible.

Therefore Y<=M. If equality held, the two cycles would contain the
same positive integer. Determinism makes them the same cycle. The
source is primitive and both words have length K, so the target would
be a source rotation. Excluding rotations yields Y<M. The target's
primitive period is at most K, giving strict original-rank descent.

If the rank uses the full shortcut-cycle maximum instead of its odd
phases, that maximum is $(3M+1)/2$ and is strictly increasing in M.
Finite nonnegative shift support also satisfies the theorem after
lap reduction, which preserves the convex average and carries.

The argument uses actual positive integer maxima, not rational or
2-adic phases or a distribution of words. It does not supply target
integrality. The rational and offset counterexamples in the
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/bounded_carries|control calculations]]
show exactly where these hypotheses are needed.
