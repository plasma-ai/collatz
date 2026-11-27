---
name: theory/g1_tower/L12407_positive_literal_image_certificate/_proof
desc: Literal tail orders, complete image content and positivity prove the finite supplier and preserve signed and quinary cycles.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12407_positive_literal_image_certificate/_proof

***

## Original source of one ordinary orbit

For the shortcut map put C_t=x_t+1. An odd step sends C_t to
3C_t/2 and an even step sends it to (C_t+1)/2. Induction through
a full prefix with a odd and E even steps gives

    C_0+F_prefix(2/3)=2^(a+E) C_t/3^a.

At an even step the new summand is 2^E(2/3)^a, with E the
previous even count. Summing a nonempty block of e even steps at
the same a gives its coefficient 2^E(2^e-1). This proves the
literal-source formula in the statement.

On one positive ordinary orbit the right side has binary order at
least a+E, which tends to infinity. Thus C_0=-F(2/3) in Z_2.
There are infinitely many steps of each parity: an eventual all-even
tail would make a positive integer divisible by every power of two;
an eventual all-odd tail would do the same to C_t via 3^k C_t/2^k.
Consequently every finite source threshold has a later nonzero term.
For a formal word the statement instead defines C by the convergent
binary sum; it does not infer an ordinary orbit from that definition.

## A positive original image gives a different finite supplier

Let F(z)=sum c_k z^k be the full literal source of a shortcut word.
At an even block following k odd steps and E previous even steps,

    c_k=2^E(2^e-1).

For two successive nonzero coefficients the binary orders strictly
increase. Therefore k+v2(c_k) strictly increases on their support.
Define

    kappa(u)=min_(k>=u, c_k!=0) [k+v2(c_k)].                 (1)

It is the order of the first nonzero source term at or beyond u.
Its value is certified by a finite literal prefix through that term.
The literal construction certifies that no unseen later term has a
smaller binary order. Infinite even steps guarantee that (1) exists
at every finite u; an actual positive H1 orbit has that property.

For U=(Q,R) in the COMPLETE integer K(n,N), write Q=sum q_j z^j,
and let w=2/3. Define the finite tail certificate

    T_N(Q)=min_(q_j!=0) [v2(q_j)+j+kappa(N-j)].              (2)

Here n<=N, so N-j>=0. If the same two-adic seed C satisfies
C=-F(w), then

    v2(3^n(Q(w)C+R(w))) >= T_N(Q).                         (3)

Indeed QF-R has no coefficients below N. Every term of its remaining
tail is q_j c_k w^(j+k) with j+k>=N, whose binary order is at least
the corresponding term in (2). The infinite two-adic sum converges;
3^n is a binary unit. This lower bound does not assume that a least
term is unique and does not need the value at a seed residue.

A finite refinement is available. Write e_i=[QF-R]_i. For L>=N,
the right side of (3) can be replaced by

    min({i+v2(e_i): N<=i<L, e_i!=0} union {T_L(Q)}).         (4)

This pays every cancellation in the explicitly computed residual
coefficients before L and bounds the whole remaining tail. A missing
set of nonzero e_i simply contributes no finite term to the minimum.

Now compute the ENTIRE original image and its complete content:

    (A,B)=3^n(Q(w),R(w)),       g=gcd(A,B)>0.

Suppose its primitive image, after an overall sign change, is
(a,b)=(A/g,B/g) with a,b>=0 and a+b>0. Then

    W(X)=aX+b

is a primitive integer polynomial which is nonzero at EVERY positive
real X. In particular, for the one positive ordinary integer C,

    v2(W(C)) >= T_N(Q)-v2(g),
    T_N(Q)-v2(g)-log2(a+b) <= log2 C.                       (5)

The second inequality uses the nonzero INTEGER W(C) and
W(C)<=C(a+b). Thus a cofinal family whose left side tends to
infinity would contradict the same fixed C and prove L527.

For the finite tables use the conservative integer margin

    M=T_N(Q)-v2(g)-bit_length(a+b).

Since bit_length(a+b)>log2(a+b), (5) implies M<=log2 C.

All denominators are cleared in the original image before g is taken.
Every odd and even factor of the image content is paid. The source
and R include the complete old head and all resets. No local image,
untranslated content, free restart, or image-index price is used.
The auxiliary coefficient heights can be large: (5) is a direct
certificate for the final affine polynomial, not a claim that the
weighted contact norm or the whole-class Theta is small or large.

This nonvanishing argument deliberately uses positivity. A polynomial
with positive coefficients can vanish at a negative seed, for example
X+1 at -1. It is not a formal irrationality theorem for every two-adic
seed, and it does not exclude arbitrary signed rational sources.


## A finite constructor and its remaining source estimate

One tested constructor takes only the original finite literal source:

1. Construct the FULL integer K(n,N), by direct saturated equations or
   the proved column-dual module completion.
2. Reduce a complete basis in the metric with the weighted original
   coefficients and the full original image. Retain every direction.
3. For each row compute its entire primitive original image. Keep the
   nonzero images with a,b>=0, after a possible overall sign change.
4. Compute (2), the exact v2(g), and the actual integer a+b. Select
   a largest certified margin among this finite family.

No chosen binary class or seed residue is an input. The finite family
can fail: it need not contain a positive image, and its best margin
need not be positive. The independent seed-residue tests only verify
the resulting lower bounds after construction and selection.

For the coherent nongeometric source defined in the [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/positive_images|finite selection account]], the
prefix-only margins at (n,N)=(172,331),(252,478),(346,664) are
98,210,261. For a second source with depths growing logarithmically,
they are 77,156,322 at (69,125),(138,263),(285,557). These are exact
finite witnesses, not asymptotic lower bounds. The C=28 control gives
margin 4, consistent with (5).

The signed and quinary cycle checks use the correct clock
Z=(m-2)x+s for T_(m,s). An odd step scales Z by m/2 and an even step
maps Z to (Z+s)/2. Hence their literal source has coefficients
s*2^E(2^e-1) and evaluation point 2/m. At (n,N)=(8,14), the entire
tested contact image is a root direction for each of the cycles

    3x+1: 1 -> 2 -> 1,                 C=2;
    3x-1: 5 -> 7 -> 10 -> 5,           C=4;
    5x+1: 1 -> 3 -> 8 -> 4 -> 2 -> 1, C=4.

No nonzero positive primitive image is selected. Thus these cycles
are preserved. The generic finite extraction also makes sense for
other odd multipliers; no H1 height theorem is supplied for them or
silently transferred from the multiplier-three weighted metric.

There is also a direct cycle proof. Their sources are respectively
z/(1-2z), -z^2/(1-2z^2), and 7z^2/(1-8z^2). Multiplying a contact
QF-R=0 mod z^14 by its denominator gives a numerator of degree at
most 10 when deg Q<=8 and deg R<8. It is therefore zero. Evaluation
at 2/m gives B=-CA on the entire contact module, independently of
the finite basis computation.

The remaining actual-H1 statement for this repair is precise:
select cofinal original contacts and nonzero positive primitive images
so that the left side of (5) is unbounded. The finite tail inequality,
positive nonvanishing, complete normalization, and consumer are proved.
The source-conditioned selected-image HEIGHT estimate is open. The
fixed small degree allowances fail on the tested coherent source;
neither increasing degree adaptively nor all other constructors are
refuted. This is a direct-image alternative to the complete-character height supplier. It does not prove that supplier and is not an independently certified keystone weaker than L527.
