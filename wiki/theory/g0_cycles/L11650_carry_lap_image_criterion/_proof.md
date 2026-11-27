---
name: theory/g0_cycles/L11650_carry_lap_image_criterion/_proof
desc: "Exact argument and scope of L11650."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11650_carry_lap_image_criterion/_proof

***

All congruences use rational numbers with denominators coprime to the
stated odd modulus. Since D=abs(2^A-3^K), neither 2 nor 3 divides D.
Put lambda=3^K/2^A. A whole lap c_j -> c_j+K ell_j multiplies exactly
the j-th right-hand row by lambda^ell_j, and preserves its target label.
As lambda=1 modulo D, any such row has the same residue modulo N.
Thus a coefficient vector with D-unit denominators reduces to an image
witness modulo N. This proves necessity, including negative laps.

For sufficiency choose an integer representative beta0 of an image
witness, and put B=M beta0. For each prime p dividing D write
v=v_p(L) and s=v_p(D). The input gives b=B modulo p^min(v,s).
If v<=s no adjustment is needed at that prime. If v>s, every b_j is a
p-adic unit, B_j/b_j=1 modulo p^s, and v_p(lambda-1)=s.

For an odd prime p, an element lambda with v_p(lambda-1)=s>=1
generates the principal units modulo p^v. Here is the finite construction
needed, without a density or infinite p-adic orbit premise. If an exponent
ell has fixed the ratio through p^a, changing it by h*p^(a-s),
0<=h<p, changes the next digit by a nonzero multiple of h. Indeed

\[
 v_p(\lambda^{p^{a-s}}-1)=a,
\]

which follows by successive binomial expansion (the first term has
valuation a+1 after each p-th power, and all later terms have larger
valuation). Exactly one h fixes the next digit. Starting with ell=0
modulo p^0 constructs a solution
lambda^ell_j b_j=B_j modulo p^v, with ell_j determined modulo p^(v-s).
Combine these independent prime-power exponent moduli by CRT, separately
for each row j. There is no exponent restriction at primes with v<=s.

For the resulting vector b', every coordinate of b'-B is divisible by
p^v at each p dividing D. Entries of M^(-1) have p-valuation at least
-v, so

\[
 M^{-1}b'=\beta_0+M^{-1}(b'-B)
\]

is p-integral for every p dividing D. Its rational denominators are
therefore coprime to D. Adding the same sufficiently large integer to all
ell_j makes all final carries nonnegative. It multiplies the whole
coefficient vector by a power of lambda, a D-unit, and leaves the conclusion
intact. It need not preserve coefficient nonnegativity because none was
asserted to begin with; multiplication by the common positive factor itself
does preserve whatever signs the constructed vector has.

For the ordinary limitation let vrow=(3^(K-1),...,1). Reindexing prefixes
modulo D yields

\[
 (vrow\,M)_t\equiv3^{-t}C(w)\pmod D.
\]

If D divides C(w), write vrow M=D z with p-integral z at every p|D.
If v_p(L)<s=v_p(D), multiplication by M^(-1) would make all entries
of vrow=D z M^(-1) divisible by p, contradicting its unit entries.
Thus v_p(L)>=s for every p|D, and N=D. Furthermore, for permuting labels,

\[
 \sum_j3^{K-1-j}b_j
 =\sum_j3^{K-1-(j-c_j)}2^{H_{j-c_j}}
 \equiv C(f)\pmod D.
\]

An image witness then gives C(f)=vrow M beta0=0 modulo D. This is a
necessary implication, not a converse claiming that target admission alone
supplies an image witness. The theorem constructs unbounded carry laps
after a full image witness; it does not choose that witness or target.

The exact replay includes a source with v5(L)=2>v5(D)=1, for which a
mod-5-compatible base row really fails at the next digit, and a two-prime
image witness modulo 65. The native forcing-11 word (1,5) with target
(3,3) fails both possible label permutations modulo 5, so no larger laps
can repair that target. Singular M is outside the theorem.
