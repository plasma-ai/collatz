---
name: theory/g2_divergence/L4414_secondary_depth_pd_failure/_proof
title: Completing prescribed prefixes with power-of-two tails
desc: The primitive root 2 modulo powers of 3 gives actual bounded completions, and the 110 affine coordinate has arbitrarily large depth four steps after a primary pd time.
tags: []
sources: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:40:00Z
---

# Completing prescribed prefixes with power-of-two tails

We prove [[theory/g2_divergence/L4414_secondary_depth_pd_failure/_index|the
secondary-depth counterexample]]. For a word w of length ell
with o>=1 odd steps, prescribed branch iteration gives

$$
2^\ell x_\ell=3^o n+B_w.
\tag{1}
$$

The last odd step contributes a power of two to B_w modulo
three; all previous contributions are divisible by three.
Thus B_w is a unit modulo 3^o.

## A complete positive orbit for every such prefix

Binomial induction gives v_3(4^(3^j)-1)=j+1. Reduction modulo
three also shows that an exponent m with 2^m=1 modulo 3^o
must be even. It follows that 2 has order 2*3^(o-1) modulo
3^o, and therefore generates all its units. Choose r>=1 with

$$
2^{\ell+r}\equiv B_w\pmod{3^o},\qquad
n=\frac{2^{\ell+r}-B_w}{3^o}>0.
\tag{2}
$$

Adding a multiple of the order to r preserves divisibility
and makes every prescribed state positive. To check integrality
at every intermediate state, forward iteration of the prescribed
affine branches from the integer n gives only powers of two
as denominators. Backward iteration from x_ell=2^r gives only
odd powers of three as denominators. These are the same rational
states by (1), so each is an integer. Each branch equation then
forces the claimed parity: x=2y is even, and 3x+1=2y makes x
odd. The actual orbit follows w, then halves to 1 and repeats
the parity word 10.

## Primary and secondary depths

Take w=1100(110)^k. Its complete word contains no run of three
ones. For the shortcut map, d(x)=v_2(x+1) is the number of
initial consecutive odd steps, since on an odd step
T(x)+1=3(x+1)/2. Thus every d_t<=2 and d_0=2. In particular
time zero is pd against the whole infinite future.

Three prescribed steps 110 give

$$
T^3(x)+5=\frac98(x+5).
\tag{3}
$$

The word begins 110 precisely when x is 3 modulo 8, or
v_2(x+5)>=3. Each such block lowers that valuation by three.
Consequently e(x)=floor(v_2(x+5)/3) counts the initial
consecutive 110 blocks. At time zero there is exactly one:
the next bit after 110 is zero. At time four there are exactly
k, followed by a zero. Hence e(x_0)=1 and e(x_4)=k.

For k=4 an explicit witness is

$$
n=\frac{2^{13404}-230005}{59049}.
$$

Its sixteen-bit prefix is 1100(110)^4 and ends at 2^13388.
The proposed slope-2/3 bound at time four is 1+floor(8/3)=3,
whereas the actual secondary depth is four. Allowing arbitrary
k disproves every fixed finite bound at that offset with the
same initial primary and secondary depths.

The seeds vary with k. These completions test the proposed
inequality on actual bounded orbits; they do not replace the
one original source in a divergent-orbit estimate.
