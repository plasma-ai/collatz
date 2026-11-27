---
name: theory/g0_cycles/L2433_reset_avoiding_cut/_proof
desc: "The reset product, a cut outside all reset arcs, exact normalized clock transport, and a height comparison retaining clock range."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2433_reset_avoiding_cut/_proof

Use the [statement's](_index.md) notation. The descent-to-descent
description is the physical correspondence in
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_proof|L2917]].
All indices below are cyclic. The cycle at one is included.

## Raw resets and their product

At a descent, v_i is an odd positive multiple of three. Write

    v_i-1=2^q_i l_i, l_i+1=2^s_i t_i,

where q_i,s_i>=1 and l_i,t_i are odd positive integers. The first
ordinary landing is l_i. After the following s_i-1 exponent-one
steps, the next descent has coordinate

    v_(i+1)=3^s_i t_i.

The raw reset coordinate is

    R_i=v_i+2^q_i-1=2^(q_i+s_i)t_i.                 (1)

The physical segment has s_i odd steps and exponent sum q_i+s_i.
Thus sum s_i=K, sum(q_i+s_i)=A. Multiplying (1) around the source gives

    product_i R_i/v_i = 2^A/3^K = exp(Lambda).      (2)

Each reset increases its input, and R_i<2v_i since
v_i=2^q_i l_i+1 with l_i>=1. Consequently each projected interval
[log v_i,log R_i] on the circle of circumference log2 is an arc of
length log(R_i/v_i). The sum of their lengths is Lambda<log2.

## A single cut with no reset wrap

The finitely many closed arcs cannot cover that circle: their union
has length at most Lambda. Choose the cut in a nonempty open component
of the complement, then choose its representative B>max_i v_i by
multiplying by a sufficiently large power of two.

Let U_i=2^a_i v_i be its unique representative in [B,2B). Here a_i
is a nonnegative integer. Since the chosen cut avoids the whole reset
arc, multiplying both endpoints by the same power gives

    Y_i=2^a_i R_i=U_i+2^a_i(2^q_i-1) in [B,2B).   (3)

There is no reset wrap and every coordinate in (3) is an ordinary
integer. The cut also avoids all reset endpoints; the half-open
interval convention therefore creates no ambiguity.

Multiplication by 3 followed by reduction by powers of two into this
interval is precisely F_B. To check integrality throughout the next
s_i rows, put w_j=3^j 2^(s_i-j)t_i for 0<=j<=s_i. Each w_j is a
positive integer, increases with j, and is at most
w_(s_i)=v_(i+1)<B. The initial normalized value Y_i is the representative
of w_0 since R_i=2^q_i w_0. Applying F_B to the representative of w_j
produces the representative of w_(j+1). These representatives all use
nonnegative powers of two and hence are integers. After s_i rows
the endpoint is U_(i+1). This proves all incident affine identities,
not only the equality of the first and last vertices.

## The full clock identity

Let E_i be the sum of the denominator exponents, each one or two,
in those s_i homogeneous rows. Equating the endpoint formulas gives

    2^E_i U_(i+1)=3^s_i 2^a_i 2^(q_i+s_i)t_i,
    E_i=a_i+q_i+s_i-a_(i+1).                       (4)

Both endpoints Y_i,U_(i+1) lie in [B,2B), so their ratio lies
strictly between 1/2 and 2. Therefore

    |s_i log_2(3)-E_i|<1.

With D_i=E_i-s_i and alpha=log_2(3/2), this says

    D_i in {floor(s_i alpha),ceil(s_i alpha)},
    q_i=D_i+(a_(i+1)-a_i).                         (5)

For fixed visible s_i and clock change there are at most two q_i
choices. The formula does not bound the clock changes themselves.
Summing (4) yields sum E_i=A, as the clock differences telescope.

## Maximum height with the clock range retained

The global maximum X is a descent state. The minimum m is an old
landing: every subsequent exponent-one step strictly increases a
positive state. In its descent segment,

    m+1=2^s t, v'=3^s t, s>=1, t>=1.

Since 3^5<2^8 and t^5<=t^8,

    (v')^5 < (m+1)^8.                              (6)

Let R=max a_i-min a_i. Comparing the normalized representatives of
v_max=3(X+1)/2 and v' gives v_max/v'<2^(R+1). With (6),

    X+1=(2/3)v_max < (4/3)2^R(m+1)^(8/5).          (7)

This is the asserted comparison. It becomes a polynomial height
bound only after an additional bound on R. The hypothesis t>=1,
used in (6), comes from the one ordinary source and is not implied
by rational closure.

## Standing and the small-defect condition

This is an author proof, with no independent review claimed. The
cycle identity also gives 0<Lambda<K/(3m). Thus a source outside
the small-defect hypothesis has m<K/(3log2); it has not been
excluded here. No assumption that all possible cycles satisfy the
small-defect condition is made.

The positive raw-reset displacement and the product (2) use the
3x+1 dynamics. The 3x-1 and 5x+1 controls have their own rows and
are not excluded by this lemma. The [limits](limits.md) retain
ordinary aliases, nested returns, and the precise missing consumer.
