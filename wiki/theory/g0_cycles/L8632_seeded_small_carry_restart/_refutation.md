---
name: theory/g0_cycles/L8632_seeded_small_carry_restart/_refutation
desc: "An ordinary seeded continuation leaves the strong carry subcone at its first buffered precision release while staying far inside the required cone."
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T10:40:00Z
---

# theory/g0_cycles/L8632_seeded_small_carry_restart/_refutation

***

Take $m=2$, $e=51$ and both negative-entry phases $T$. Set

    X=4772441958067558273,
    Y=10746583912000187867124963495317257,
    M0=(2*2^51+103)/17.

Then $Y=2^{51}X-M_0$. Its positive ordinary crossing seed is

    Xseed=6363255944090077697,
    Lseed=397376437709153,
    Yseed=2^51*Xseed+Lseed.

Both seed phases are $B$. Direct substitution gives
$0<3L_{\rm seed}+1<2^{51}$, and both native exponents are two.
That simultaneous row reaches $(X,Y)$ with phases $(T,T)$.

The first left one follows $j=3$ twos. In particular
$v=(X-1)/128$ is a positive odd multiple of three, so this is the
actual first-one cancellation interface, including its crossing past.
The next 39 native rows are

    left:  222122112211221122112211221122112211221
    right: 211221122112211221122112211221122222211.

Every row belongs to the paired grammar. Their division sums are
$A=B=60$. At their endpoint,

    X'=16775282768488137047,
    Y'=37774578612598938151827055399128293,
    d'=51,
    M'=109866875747054363.

The buffered price is $Q=60-51-6=3$, whereas every preceding cut has
$Q\le2$. But

$$\frac{M'}{2^{51}}=
\frac{109866875747054363}{2251799813685248}>48.$$

Thus the asserted restart fails. Every accepted cut still has
$0<M<4^d$, and the next right exponent is forbidden. This example
does not refute the seeded cone bound or a hypothesis restricted to a
closed source. It is an ordinary open pair and closes no conductor.

The evidence reconstructs each numerator, native exponent, phase, count,
carry and endpoint from these integers, including the first-release
condition. It also finds nine such releases in the stated finite cover
sample, all outside the strong subcone. The single explicit witness
already suffices for the refutation.

The repair is to keep the actual normalized height. The
[[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|height-priced division budget]]
does that; its cumulative supply after arbitrary mixed releases remains open.
