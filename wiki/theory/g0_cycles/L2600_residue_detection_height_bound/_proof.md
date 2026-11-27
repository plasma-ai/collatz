---
name: theory/g0_cycles/L2600_residue_detection_height_bound/_proof
desc: A residue row is a multiple of the modulus above its negative range, and positivity of the inverse forces every surviving residue to be the actual integer value.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# theory/g0_cycles/L2600_residue_detection_height_bound/_proof

***

Put (A v)_i=2^e_i*v_(i+1)-m*v_i. For any right side b,
unrolling A v=b from index i around the cycle gives

    D*v_i=sum_(j=0)^(K-1) m^(K-1-j)*2^S_j*b_(i+j),
    S_j=sum_(a=0)^(j-1) e_(i+a),
    D=2^E-m^K.

Every coefficient in the sum is positive. Since D>0, A is
nonsingular and all entries of A^(-1) are strictly positive.
This is the precise sign condition used below.

Let r_i be the least nonnegative residue of y_i modulo M, and
suppose r_i<=y_i for every i. The common reduced denominator is
prime to M, so reducing A y=c*1 gives A r=c*1 modulo M.
Each integer residual is therefore a multiple of M. It also satisfies

    2^e_i*r_(i+1)-m*r_i-c >= -m*r_i-c >= -m*H-c > -M.

A multiple of M strictly greater than -M is nonnegative. Hence
A(r-y)=A r-c*1 is coordinatewise nonnegative. Positivity of
A^(-1) gives r-y>=0. The assumed r-y<=0 then gives r=y,
which is an integer vector.

If q>1, this conclusion is impossible, so some r_i>y_i. A single
integer lower bound with any specified lower cutoff L is at least
r_i, and consequently also fails at that coordinate. For a positive
integer source with minimum at least L, the single and pair residue
bounds always hold. Thus growing admissible moduli give a complete
per-source detector of nonintegrality, with a sufficient height
bound independent of the denominator. They do not establish which
words have nonintegral sources.

All coordinates r_i are shared in both incident rows. Replacing
them by unrelated incoming and outgoing choices would invalidate
A(r-y)>=0 for a single vector. The proof nevertheless holds for
positive multiplier-five sources: it allows their actual integer
cycles. For the negative-unit controls, positive closure has D<0;
the inverse used here has the wrong sign. Offset-q clearings change
c from one to q and become integral. No excluded control is hidden
in the height bound.
