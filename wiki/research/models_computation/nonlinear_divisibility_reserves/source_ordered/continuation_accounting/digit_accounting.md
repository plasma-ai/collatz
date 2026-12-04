---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/digit_accounting
title: "Digit compatibility and partial GE payment"
desc: "Exact digit dictionaries expose redundant endpoint congruences while a partial alternating-run floor leaves every bare exclusion open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Digit compatibility and partial GE payment

***

For qx'=px+e, gcd(p,q)=1, p>q, and e in {e_lo,e_hi}, let
delta=e_hi-e_lo with 0<delta<q and m=(p-q)x+e_hi. Write r=e_hi-e.
Then exactly

    m=qa+r -> m'=pa+r,  r in {0,delta}.

Indeed q m'=p m-(p-q)r, and gcd(p-q,q)=1 makes quotient
integrality equivalent to m=r mod q. The class m=e_hi mod (p-q)
is invariant. For integer m>delta, a>=1 and m'-m=(p-q)a>0.

The native dictionaries are:

| Language | (p,q,delta) | Coordinate and native domain |
| --- | --- | --- |
| GE | (243,128,1) | m=115t-8, t>=1, m=107 mod 115 |
| 110/101 | (9,8,2) | m=u+1, u=n+6>=8 |
| Eleven | (2187,2048,128) | m=139u+128, u=n+17>=18, m=128 mod 139 |

For these odd p and power-of-two q, iteration gives the exact 2-adic
series characterization

    m_0=((p-q)/p) sum_(j>=0) r_j(q/p)^j.

An integer m_0>delta satisfying this identity yields the successive
integer quotients with those digits; conversely every infinite native
chain gives the series. The invariant class and native lower cutoff
must also be imposed. This encodes each bare exclusion and does not
prove that its self-similar set contains no such ordinary integer.

## Joint residues do not supply a second size estimate


Write beta=p/q and, for one actual digit word of length B,

    C_B=(p-q) sum_(j=0)^(B-1) r_j p^(B-1-j) q^j,
    q^B m_B = p^B m_0-C_B.                              (P1)

Since 0<=r_j<=delta,

    beta^B(m_0-delta)+delta <= m_B <= beta^B m_0.       (P2)

Consequently the diagnostic
log2(m_B)-B log2(beta)-log2(m_0) lies between
log2(1-delta/m_0) and 0 on EVERY such path. Its boundedness is automatic,
including arbitrarily long hypothetical paths; it cannot certify exit.

Moreover

    m_B = -C_B*(q^B)^(-1) mod p^B                     (P3)

is just P1 reduced modulo p^B. The 2-adic start cylinder and the
3-adic endpoint residue carry the same transfer identity. Testing them
both is necessary for literal compatibility but supplies no independent
probability or additional size factor. A product-formula argument would
need a genuinely new size estimate for this structured C_B, not merely
the two reductions of P1. No such estimate is obtained here.

The incoming-root guard is retained: m_0 has no predecessor precisely
when m_0 mod p is outside {0,1} for GE, since a predecessor otherwise
lies in the same native class and is positive and smaller. It filters
which histories count as intrinsic histories; it does not make P3 an
independent constraint. Every tested root below uses this guard.


## Partial floor and remaining exact target

[[theory/models_computation/L12017_alternating_run_clock_floor/_index|L12017 proves R_*>=-4608 when B-r<=29]].
Its proof permits unbounded switch count but does not cover general histories.


Let gamma=200-100log2(243/128), approximately 107.51875. The preceding
affine estimates and 0<bitlen(z)-log2(z)<=1 give

    R_* = 100log2(t_*)-gamma B+105r+epsilon,
    -12 < epsilon <= 1.                              (W1)

Thus a common floor is equivalent to an upper bound, uniform over
actual rooted histories, on

    gamma B-105r-100log2(t_*).                        (W2)

This switch-sensitive target is weaker than discarding the positive
105r term. The bound B<=0.93log2(t_*)+C is sufficient but unproved. It is not shown necessary
for a general common floor: it discards the positive switch credit once
r varies. The least-root calculation implements the finite version of
W2: at each fixed word the terminal t_B, hence R_*, is increasing in
the compatible initial t_*, so its least native incoming root is the
worst case. This is a computational reduction, not a proof of W2.
L12017 supplies W2 on s=B-r<=29; unbounded s and r remain the exact gap.


## Finite scope and a real-window counterexample

At m_0<2^84 in class 107 mod 115, complete enumeration of the 2^12
and 2^13 binary cylinders finds 24 starts surviving 12 GE steps and
none surviving 13. The least depth-12 start is
335884062876954230381952. Since q^k>=2^84 at these depths, each
cylinder contains at most one tested start. No infinite exclusion follows.
For k with q^k below a size cutoff, testing only a cylinder's least
representative misses its other representatives: native root 19->36
has m_0=2177=1 mod 128 and R_*=317. The minimum 317 is also obtained
when testing the least compatible incoming root for each of the 8190
words through length 12; this is a word-length restriction, not an
all-root size census. No nine or eleven size census is asserted here.

The real GE window alone does not reconstruct its two allowed forcing
digits. For xi=8961/115=77+106/115,

    (243/128)xi=2177523/14720=147+13683/14720.

Both fractional parts lie in [106/115,107/115], but
128*147-243*77=105 is outside {106,107}. This finite counterexample
refutes the local forcing inference; it is not an infinite real-window
counterexample. The [real-window reductions](../../inverse_history/real_windows.md)
remain one-way, with their global converses unproved.

## Separate obligations and evidence

[The three block interfaces](../block_interfaces.md) retain GE, 110/101
and eleven as distinct C-implied bare exclusions. All-history GE floors,
nine L9914/MF/NF, and eleven L9915/MF/NF/current-size/HA remain open.
No necessity from C of these quantitative floors is proved. Even the
three bare exclusions together do not construct a full-unit natural rank.

The [exact evidence](evidence/main.py) uses integers and Fraction, with
explicit failure under python -O. Default and quick modes share the
same declared scope and take under a minute. Its witnesses include both
retained GE chains, all 8190 short words at their least roots, alternating
words of lengths 29,64,128,512, and words of lengths 64,128,512 with
28 equal adjacent pairs. Four literal signed/quinary cycles retain costs
3,11,7,7. These are author checks, not independent verification.
