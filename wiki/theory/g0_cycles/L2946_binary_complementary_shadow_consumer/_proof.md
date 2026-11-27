---
name: theory/g0_cycles/L2946_binary_complementary_shadow_consumer/_proof
desc: "A positive geometric filter, the binary exit recurrence, and primitive reduction establish the complementary-shadow consumer."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2946_binary_complementary_shadow_consumer/_proof

***

Use the twisted shift convention in the statement, and extend indices by
`W_(i+K)=2^A W_i`. Put

    F(Y)=sum_(j=0 to K-1) 2^(-j-1)Y^j.

Telescoping gives `(Y-2)F(Y)=2^(A-K)-1=E`, so H=FW. In particular
H is positive. In the finite weighted average defining `(YH)_i/H_i`,
each source exponent occurs with a positive weight. The mixed binary
hypothesis therefore gives `2<(YH)_i/H_i<4` at every row.

The inverse formula at two gives

    H_0 = (1/2) sum_(i=0 to K-1) 2^(B_i-i),
    H_(i+1) = 2H_i + EW_i.

Thus 2H is integral. As the source is traversed, B_i-i counts preceding
twos. At the b2 source-two positions these counts are exactly
0,1,...,b2-1, in order. Their contributions to the sum equal E, so

    V_0 = 2H_0-EW_0 = sum_(e_i=1) 2^(B_i-i) > 0.

Commuting Y and F gives, at every row including the wrap,

    YV = 2V + E(4-Y)W,
    (YV)_i = 2V_i + 2EW_i*1[e_i=1].

The second term is nonnegative, so V is a positive integer vector.
Since `(Y-3)C=bW` and `(Y-3)H=EW-H`, direct substitution gives

    (Y-3)(EC-2bH) = b(2H-EW) = bV.

The positive inverse of Y-3, whose denominator is D>0, shows
`J_V=EC-2bH>0`. The same formula proves its integrality.

For a common alpha in [1,2), let t_i=floor(log2(alpha V_i)). Extend
`t_(i+K)=t_i+A`. At an old two the exact doubling relation gives
`t_(i+1)=t_i+1`. At an old one, V_(i+1)>2V_i gives
`t_(i+1)>=t_i+1`. Hence f_i=t_(i+1)-t_i is a positive integer,
f_i=1 at all old twos, and sum f_i=A. Each coordinate has one doubling
threshold per alpha-period. Crossing all thresholds increases all t_i by
one and leaves f unchanged. Therefore at most K words occur, even when
there are K+1 intervals in a particular choice of [1,2).

More generally every positive composition with f_i=1 at old twos has
at most O exits. Since 2^A>3^K>2^(3K/2), one has O<b2. The source is
primitive, with rank (b2,b2). If f is primitive, its rank is
(b2,number of exits) and strictly decreases. If f consists of d>=2
copies of a primitive word p, then

    sum p - length p = (A-K)/d < b2.

This again strictly decreases the lexicographic rank. If the target is
integral at forcing b, its primitive word defines a positive integer
cycle at that same forcing. This proves the claimed conditional consumer.
It does not prove admission: the integral vector J_V is the cofactor of
the nonliteral V, whereas rounding changes that forcing vector.

The geometric filter also gives `J_H=FC=EC-bH`. Each J_H,i/H_i is a
strict convex average of the nonconstant source states. This nonliteral
maximum contraction uses positivity, not integer closure, and also holds
on the native changed-sign and changed-multiplier controls. It does not
imply a smaller literal maximum. The retained ten-letter V target has a
larger maximum while decreasing primitive block rank.

Binary exponents are essential for V positivity. At e=(1,1,1,4), forcing
47, the positive integer source is (65,121,205,331), but H=(2,11,36,100)
and V=(-3,8,44,144). This does not refute the binary statement or supply
an ordinary countercycle.
