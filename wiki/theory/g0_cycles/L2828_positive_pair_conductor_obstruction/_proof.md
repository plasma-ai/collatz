---
name: theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_proof
desc: "The minus-one dyadic logarithm obstructs positive pair cancellation, with a complete 105-seed terminal."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_proof

***

Let p=186793 and q0=13p. The multiplicative certificate in
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_proof|L2392's proof]]
gives ord_p(2)=46698 and 3=2^6228 modulo p. It also proves that a
positive rational unit cycle with denominator dividing q0 and retaining
p has odd period at least 15, and if that period is 15 its clock is 24.
These are the only consumed conclusions from that claim; its
subtraction-seed exclusion does not cover the present operation.

The additional identity is -1=2^23349 modulo p. Write x_i=n_i/q'
for a period-15 source with clock 24, q' dividing q0 and p dividing q'.
The numerator n_i is a unit modulo p. An arc of r odd steps and clock
s satisfies

    2^s n_j = 3^r n_i (mod p),
    1 <= r <= 14,    r <= s <= r+9.

Cancellation of p in 2^u x_i+2^v x_j would therefore require

    u-v = 6228r+23349-s (mod 46698).

Over all fourteen possible r and their ten possible s, the least
absolute representative of this residue has minimum 1550, attained
at (r,s)=(4,13). In particular u=v cannot cancel p.

For u!=v factor out the smaller dyadic power and put h=abs(u-v).
The numerator of 2^h x_i+x_j is odd, so taking oddpart removes no
further power of two. If the seed z is below the current maximum,
which is at most M0, positivity gives

    2^h/q0 <= 2^h x_i < z < M0,
    2^h < q0 M0 = 2188171493 < 2^32.

Thus h<32, contradicting the required 1550. When u=v, dyadic
normalization cannot change cancellation at the odd prime p.
Every allowed seed consequently retains p and has denominator dividing
q0. Literal iteration preserves that reduced denominator, since the
denominator is coprime to six. The consumed period exclusion prevents
any smaller period and forces clock 24 at period 15. A smaller maximum
permits induction with the same bound M0. This proves the assertion
for arbitrarily long transients and any finite sequence of descents.

## An exact unweighted terminal

At forcing q0 the word

    (1,1,2,1,2,1,3,1,2,1,2,1,1,4,1)

has minimum 31844251 and maximum 169026569. Its full native
conductor is q0 and its actual period is 15. Divide all its phases by
q0 to obtain the rational unit source in the statement.

The 105 choices i<j give 105 distinct seeds oddpart(n_i+n_j).
The evidence follows every seed to its first repeated state, preserving
forcing q0, and computes the target's primitive period and maximum.
Every target has period at least 15. Among period-15 targets the least
maximum is 192151025, strictly above 169026569. Hence no seed
lowers the stated lexicographic rank. All seeds close; this finite
failure is not a time-cap conclusion. Because q0 is odd, dividing the
entire calculation by q0 gives exactly the unit-forcing rational test.

The source has odd period, not equal-count halves. The argument does
not apply to an ordinary positive integer source, whose denominator
is one. It also does not prohibit more phases, subtraction, additive
reanchoring, count-changing word operations, or arbitrary non-affine
transformations outside the displayed class.
