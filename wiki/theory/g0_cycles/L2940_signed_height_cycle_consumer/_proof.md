---
name: theory/g0_cycles/L2940_signed_height_cycle_consumer/_proof
desc: "Telescoping prefixes, full conductor containment and positive forcing splits for literal cyclic height changes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2940_signed_height_cycle_consumer/_proof

***

The cycle of a word e starts at x_0=c*rho_e/Delta. At every rotation
the numerator is a positive odd integer. Its sign is therefore the
sign of c/Delta, and each prescribed valuation is exact on odd
rationals with odd denominator.

The prefixes of f satisfy B'_i=B_i+H_i-H_0, while their full sums
are equal. Consequently

    2^H_0 rho_f=sum_i W_i 2^H_i,
    2^H_0(rho_f-rho_e)=C_H.                       (1)

The reduced source denominator is abs(Delta)/G. The reduced target
denominator divides it if and only if G divides rho_f. This follows
prime by prime, including the full prime-power multiplicities. As G
is odd and divides rho_e, (1) makes that condition equivalent to
G|C_H. The value difference is c*C_H/(2^H_0 Delta), so its sign is
exactly that of C_H.

Conversely, if e and f have the same length and sum, set H_i to the
cumulative difference of their exponents and subtract the minimum
of those cumulative differences. It is a nonnegative cyclic profile
with the required rows. Its maximum is at most

    sum_(i:e_i>f_i)(e_i-f_i) <= sum_i(e_i-1)=A-K.

This finite representation at each word supplies no existence theorem
for a strict target.

For binary H, cyclic composition of the forced linear rows gives

    u_0=c*(sum_i W_i H_i)/Delta.

The same expression holds at every rotated cut. Since H contains
both a zero and a one, its positive weighted sum lies strictly between
zero and rho_e at every cut. Thus 0<u_i<x_i. Set
y_i=(x_i+u_i)/2^H_i. Substitution using the two source recurrences gives

    2^f_i y_(i+1)
      =(g(x_i+u_i)+c(1+H_i))/2^H_i
      =g*y_i+c,

because 1+H_i=2^H_i for binary H. Hence y is the complete positive
cycle of f. The identity

    2^H_0 rho_f=rho_e+sum_i W_i H_i

proves its stated full-G admission condition. At a minimum phase
with H_i=1, y_i=(x_i+u_i)/2<x_i.

If the source is ordinary, G=abs(Delta). Admission makes the full
target denominator one. The rotated numerator identities propagate
divisibility through every phase, so every y_i is a positive odd
integer and the f_i are its exact valuations. This is stronger than
an integer initial offset or separate residue conditions at selected
primes. In the 3x+1 case any nontrivial ordinary source has every
x_i>=3, and multiplication of its rows gives

    2^A=product_i(3+1/x_i)<4^K.

Thus A<2K. A presentation of the trivial odd cycle has every letter
equal to two and A=2K, so the same-count target is nontrivial.

For c=-1 or g=5 the algebra remains valid, including its conditional
admission. The native cycles need not supply any nonconstant admitted
binary profile at their minimum. Excluding them from a universal
selection assertion would be a further, unproved premise. The theorem
does not make that assertion.
