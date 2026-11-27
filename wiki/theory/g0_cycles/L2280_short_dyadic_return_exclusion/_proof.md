---
name: theory/g0_cycles/L2280_short_dyadic_return_exclusion/_proof
desc: "Integer separation forces a mechanical return word; its adjacent-swap carry forces a conductor incompatible with reduction modulo eight."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2280_short_dyadic_return_exclusion/_proof

Use the definitions on the [claim card](_index.md). Write P for the
exponent word (1,2), and Q for (1,1,3). Their literal affine maps are

\[
 P(h)=\frac{9h+5}{8},\qquad Q(h)=\frac{27h+19}{32}.                 \tag{1}
\]

Suppose a directed cycle of the stated graph exists. Take its primitive
cycle, so its n hole values are distinct. Write a for their minimum and
z for their maximum.

## The hole geometry and integer separation

Every hole satisfies h>=(4b-1)/3. A P edge has target below 2b, and
therefore 9h+5<16b. A Q edge has second intermediate state
(9h+5)/4 below 4b, giving exactly the same strict upper bound.
Consequently every cycle hole satisfies

\[
 \frac{4b-1}{3}\le h<\frac{16b-5}{9},
 \qquad z<\frac43a.                                             \tag{2}
\]

Both a and z are integers congruent to 3 modulo 4. Hence

\[
 4a-3z>0,\qquad 4a-3z\equiv3\pmod4,
 \qquad 4a-3z\ge3.                                              \tag{3}
\]

Because the target of every edge belongs to [a,z], each P input is at
most (8z-5)/9, whereas each Q input is at least (32a-19)/27.
The latter lower bound exceeds the former upper bound by

\[
 \frac{4(8a-6z-1)}{27}>0.                                       \tag{4}
\]

Thus every P input precedes every Q input. Their images are separated
in the opposite order: every P image is at least P(a), every Q image
is at most Q(z), and

\[
 P(a)-Q(z)=\frac{9(4a-3z)+1}{32}>0.                              \tag{5}
\]

Both branches are strictly increasing. A P-only cycle would be a
periodic orbit of the affine map P, whose only fixed point is -5;
a Q-only cycle would have the fixed point 19/5. An affine map with
positive slope different from one has no other periodic points.
Neither is a positive integer cycle. Hence both letters occur.

## The return word is mechanical

Let t be the number of Q inputs, with 1<=t<n. In increasing hole
rank, P occupies ranks 0 through n-t-1 and Q the remaining ranks.
Equations (4)--(5) and monotonicity show that successor rank is
j+t modulo n. Primitivity gives gcd(n,t)=1. The block word read from
rank r therefore has Q at position i exactly when

\[
 (r+it)\bmod n\ge n-t.                                         \tag{6}
\]

All intercept readings are rotations of this one block word.
Compare intercepts r=n-t-1 and r+1. Increasing the intercept changes
the letter only at residues n-t-1 and n-1. For this r those residues
occur at positions 0 and 1, respectively. Thus the two readings are
PQW and QPW for the same suffix W. This includes n=2, when W is empty.

## The adjacent swap and the whole conductor

For an exponent word w, write k(w) for its length, e(w) for its sum,
and rho(w) for the positive integer in

\[
 S_w(x)=\frac{3^{k(w)}x+\rho(w)}{2^{e(w)}}.
\]

Direct composition gives

\[
 \rho(uv)=3^{k(v)}\rho(u)+2^{e(u)}\rho(v).
\]

In particular, rho(P)=5, rho(Q)=19, and

\[
 \rho(PQ)=287,\qquad\rho(QP)=331,
 \qquad\rho(QPW)-\rho(PQW)=44\,3^{k(W)}.                        \tag{7}
\]

Let p and q count P and Q in the cycle. Its expanded totals and
conductor are

\[
 K=2p+3q,\qquad E=3p+5q,\qquad D=2^E-3^K.
\]

At every block start h, closure gives hD=rho(w). Both factors on
the right and h are positive, so D>0. Every h is an ordinary
integer, so D divides the carry of every cyclic block reading.
In particular it divides both carries in (7). Since D is coprime
to six, this implies D divides 11. Thus D is 1 or 11.

But E>=3, so D modulo eight is 7 when K is even and 5 when K is
odd. Neither 1 nor 11 has either residue. This contradiction
proves the claim.

## Exact scope of the arithmetic inputs

Ordinary integrality is used twice: (3) upgrades a strict real
inequality to a separated pair of input ranges, and integer hole
closure gives divisibility by the whole D. A rational version of
(2) alone does not imply the rank rotation. For example PPQQ has
the positive rational hole values

\[
 \frac1{6487}(133709,154477,177841,153905).
\]

They have z/a<4/3, but 4a-3z=101/499<1/2. Their successor is not
the asserted rank rotation. These are an affine-word control, not
literal integer holes of a stated scale.

The sign and magnitude of the forcing are retained. For 3x+c, the
swap in (7) is 44c times a power of three, so the divisor conclusion
becomes D dividing 11c when integer closure holds. For negative c,
the sign conclusion is D<0. Neither replacement gives the final
contradiction above. The 5x+1 map has different affine slopes and
does not satisfy (1)--(5). The full literal maps retain the known
control cycles, as the accompanying evidence checks.
