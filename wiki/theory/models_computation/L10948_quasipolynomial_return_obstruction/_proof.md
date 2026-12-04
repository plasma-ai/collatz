---
name: theory/models_computation/L10948_quasipolynomial_return_obstruction/_proof
desc: "One positive source realizes arbitrarily large increasing return paths within one quasipolynomial branch."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10948_quasipolynomial_return_obstruction/_proof

***

Use [[theory/models_computation/L10946_guarded_event_compression/_index|L10946's complete returns with their original-integer guards]].
Fix a modulus M=2^b M_odd and sign s. Two successive j=0 returns act by

    F(mu)=(243^2 mu+115s)/128^2,

returning to the same sign. Modulo L=lcm(M_odd,115), this is a well-defined
finite self-map of the nonempty set 256mu+s=98 mod 115, since 128 is
invertible modulo the odd number L. Choose a cycle of length ell in this
finite set and let k=2ell. Impose on one initial mu both the chosen residue
modulo L and

    mu=-s/371 mod 2^(b+7k+6).

The denominators 371 and 128 are used only where invertible. CRT gives an
infinite arithmetic progression of positive ordinary sources. The binary
congruence forces k literal j=0 returns. To see this, the recurrence
mu_(i+1)=(243mu_i+s_i)/128, s_(i+1)=-s_i, has the identity

    mu_i+s_i/371=(243/128)^i (mu_0+s/371).

After i steps the remaining binary congruence has at least b+7(k-i)+6
bits. Before each of the k steps it therefore makes 243mu_i+s_i have
exact valuation 7; at the final endpoint it still gives the next-flip
guard modulo 64. The odd congruence supplies the original E_0 lattice at
every step. No infinite rational or 2-adic orbit is substituted for these
finite ordinary paths.

The endpoint has the original sign and residue modulo M: the odd part
follows the selected finite cycle, and the remaining b bits give equality
modulo 2^b. Its value is mu_k=(243/128)^k mu+constant, strictly larger
than mu for all sufficiently large members of the progression.

If the proposed rank is eventually a polynomial P_(s,r)(mu) on this sign
and residue branch, both endpoints use that same polynomial. A nonconstant
polynomial that is eventually nonnegative has positive leading coefficient,
so P(mu_k)>P(mu) for sufficiently large members. A constant polynomial
ties. Either conclusion contradicts strict decrease over the complete
k-return path. For a finite lexicographic tuple take a common modulus and
the first nonconstant coordinate on this branch. Earlier coordinates tie;
the first nonconstant increases. If every coordinate is constant, the
whole tuple ties. This proves the claim.

The construction is a necessary obstruction to a universal boundary rank,
not an ordinary infinite survivor. Arbitrary binary matrix readouts need
not be quasipolynomial, so they remain outside its scope. The finite evidence
replays 28 single-source examples for both signs and moduli
1,2,3,4,5,7,8,9,16,23,53,64,115,371. The longest has 742 returns, and every
intermediate original seven-step shortcut block is checked.
