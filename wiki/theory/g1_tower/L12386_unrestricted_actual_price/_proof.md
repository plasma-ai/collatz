---
name: theory/g1_tower/L12386_unrestricted_actual_price/_proof
desc: Scalar invariance, a division algorithm and a finite pigeonhole argument give the price classification.
tags: []
sources: []
created: '2026-10-29T19:50:00Z'
updated: '2026-10-29T19:50:00Z'
---

# theory/g1_tower/L12386_unrestricted_actual_price/_proof

***

Let bit_length(h)=floor(log2 h)+1 for a positive integer h. Multiplying
(a,b) by a nonzero integer multiplies its gcd by the absolute value of
that integer and changes the value valuation by the same binary amount.
The primitive height and m_xi therefore remain unchanged. If d is the
index of L in Z^2, the finite quotient Z^2/L has order d, so d Z^2 is
contained in L. Every primitive integer direction has a nonzero multiple
in L. This proves the assertion about directions and attainable margins.

For xi=p/q with q positive odd, put a'=a/g and b'=b/g. Its primitive
value has valuation v2(a'p+b'q). If nonzero, that integer satisfies

    2^v2(a'p+b'q) <= |a'p+b'q| <= H max(|p|,q).

Subtracting bit_length(H)>log2 H proves the strict rational bound.
For C a positive integer, integrality of m gives
m<=ceil(log2 C)-1.

If C=2^h, the pair (1,0) gives m=h-1, including C=1. Otherwise let
h=floor(log2 C), so 2^h<C<2^(h+1). For sufficiently large integer v,
write 2^v=aC+b with a>=0 and 0<=b<C. Since 1/C<1/2^h, we may ensure

    a+b <= 2^v/C+C < 2^(v-h).

Thus bit_length(a+b)<=v-h. The gcd of a,b divides 2^v and is a power
of two. Dividing by it decreases value valuation and height bit length
by exactly the same integer. Hence m>=h, attaining the upper bound.
Scaling the pair by the index places it in any specified rank-two L.

For irrational xi in Z_2, fix v>=1 and put M=ceil(sqrt(2^v)). Among
the (M+1)^2 pairs (a,b) with 0<=a,b<=M, two have the same value of
a xi+b modulo 2^v. Their nonzero difference has |a|,|b|<=M and
v2(a xi+b)>=v. It is not an exact root, since xi is irrational.
Write its gcd as 2^e g_o with g_o odd, and let H_raw=|a|+|b|. Then

    m_xi(a,b) = v2(a xi+b)-bit_length(H_raw/g_o)
              >= v-bit_length(2M) >= v/2-3.

The last bound tends to infinity. Multiplication by the fixed index of
L preserves this margin. The argument is a finite pigeonhole proof;
it supplies neither coefficient lifts nor an irrationality premise for
the Collatz source.

For an explicit distinction from a bounded image search, take

    C=7328629106985377705949,
    a=12171850900340626686479, b=1620085811759747758093.

Then aC+b=2^146, gcd(a,b)=1 and bit_length(a+b)=74, giving margin72.
This pair belongs to every residue lattice of precision at most146.
A search confined to a small box of reduced-basis coordinates cannot
certify the unrestricted optimum.

Replacing the actual valuation by a common floor V defines a different
quantity: multiplying the vector by two spends one bit of that floor.
The finite-index invariance above therefore does not classify common-floor
pricing. Nor does it control the cost of lifting an image into a contact
lattice, where all old polynomial coefficients must still be paid.
