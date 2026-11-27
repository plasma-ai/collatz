---
name: theory/g0_cycles/L2111_half_cell_target_equivalence/_proof
desc: "Determinism gives disjoint values and strict primitive-period decrease; word repetition gives the divisor-level equivalence."
tags: []
sources: []
created: 2026-10-26T12:54:00Z
updated: 2026-10-26T12:54:00Z
---

# theory/g0_cycles/L2111_half_cell_target_equivalence/_proof

***

For the source values x_i and exact odd exponents e_i, multiplication of
2^e_i*x_(i+1)=3*x_i+1 gives

$$2^{2a}=\prod_{i<2t}(3+1/x_i).$$

The odd map fixes 1. A nontrivial cycle therefore contains no 1; every
x_i>1 and every factor above is less than 4. Thus a<2t. Positivity also
gives 2^a>3^t, so D=2^a-3^t>0.

Suppose a positive integer odd target has a presentation of length t and
total a. Its primitive period p divides t, and hence p<=t<2t. If it shared
any value with the source, the deterministic forward orbit from that value
would give the same primitive cycle, contradicting p<2t. If it contained 1,
its word would be t copies of exponent 2 and would have total 2t, contrary
to a<2t. These prove all the stated target consequences.

For completeness, occupancy has a finite arithmetic test. For a positive
word v=(v_0,...,v_(t-1)) of total a, let V_j be its prefix sum and put

$$\rho(v)=\sum_{j<t}3^{t-1-j}2^{V_j}.$$

The affine word has unique positive fixed point rho(v)/D. Its numerator
and D are odd, so an integral fixed point is odd. At every rotation the
fixed point has denominator dividing the same odd D. Applying the next
affine step gives a denominator dividing a power of two. If one phase
is integral, the next phase is therefore integral; induction gives the
whole cycle. Every rotated numerator is odd, so all values are odd and
the prescribed positive exponents are their exact valuations. Thus
occupancy is exactly D dividing rho(v) for at least one of the finitely
many positive compositions of a into t parts. Enumeration, with a fixed
lexicographic order, selects a target whenever occupancy holds.

Now put g=gcd(2t,2a), which is even. If the half cell is occupied, choose
j=g/2. Conversely, suppose j divides g/2 and a word in the integral cell
(2tj/g,2aj/g) represents a positive integer cycle. Repeat its word
(g/2)/j times. The actual orbit values repeat with it, giving a word in
(t,a). This proves the asserted equivalence. It says nothing about a
shorter same-slope cell at a level j not dividing g/2.
