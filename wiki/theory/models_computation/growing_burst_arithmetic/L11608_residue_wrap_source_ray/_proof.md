---
name: theory/models_computation/growing_burst_arithmetic/L11608_residue_wrap_source_ray/_proof
title: "Proof of L11608"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11608

***

Iterating the actual chart equation for h steps yields

    q^h y_(j+h)=p^h y_j+c sum_(u<h) p^(h-1-u)q^u e_(j+u).

Invert p^h modulo q^h. Its least residue is rho_h(j)=[sum alpha_u e_(j+u)]_(q^h). Each alpha lies in [0,q^h), so the sum of h selected coefficients is below h q^h. This proves 0<=W_h<=h-1 and the exact decomposition

    y_j=q^h(Q_h(j)-W_h(j))+sum_(u<h)alpha_u e_(j+u).

For a in K every digit term annihilates after summing over i whenever h+t<=L. If z_t=sum a_i y_(b+t-i), the actual recurrence gives q z_(t+1)=p z_t for all charged windows. Coprimality and endpoint integrality imply q^L|z_0, so f is integral and z_t=p^t q^(L-t)f. Divide the decomposition by q^h to prove the asserted identity at every depth and shift.

At a high window Q_h=0 coordinatewise. The wrap row then restricts to -p^t q^(L-h-t)f on K. Every such row has the same ray of restrictions; row-space duality proves the combined-rank bound and its equality case. This argument covers all charged depths together, not only one residue row.

The path envelope is y_j<=(y0+1)(p/q)^j. If log_q(p/q)<3/4, high windows with t=0 and h<=L are available eventually for each fixed source. The source-dependent transient cannot be discarded. High precision alone creates neither a second source direction nor cheap spanning of the original kernel: adjoining these annihilators just imposes f=0. Cheap spanning of ker f leaves one original direction unpaid.

Write y_j=q^h Q_h(j)+rho_h(j) in the original recurrence. This gives the displayed quotient carry, whose integrality follows from the original equation. Since 0<=rho<q^h and 0<=e<=1, its numerator is greater than -q q^h and at most p(q^h-1)+c=p q^h-q. Thus -q<a_h<p. At h=1, legality is y_j=-e_j mod q, so rho_1=(q-1)e_j. Substitution gives

    a_1=(p-1)e_j-(q-1)e_(j+1).

Its four potential values are 0,p-1,-(q-1),p-q. Each finite literal word has a legal source residue, and can be lifted positively by adding a large modulus. Hence the two-symbol carry alphabet is not closed under quotienting.

For the stated GE witness, y0=106 mod115 and

    x0=13248218055250566385088058841919001691,
    115x0+251=36y0.

The 20 digits are 10110001001001011101. Digit 0 means block 1110110 and digit 1 means block 1101110. The checker reconstructs all 140 ordinary parities, each original bank coefficient and each normalized endpoint. At h18 it computes Q0,Q1,Q2=0,0,1 and the two carries 0,128; 128 is outside {0,115}. This refutes importing the original zero-source binary dynamics after division. It is a finite witness, not an infinite escape claim.

Keeping W_h fixes the quotient identity but divides the source value and its guaranteed conductor by exactly the same factor q^h. There is no free height gain from this operation. At low precision Q_h cannot be deleted; it carries precisely the part missing from the high-precision source-ray description.

The checker enumerates every (h+1)-bit word for h=1 through 6 in the three required charts 9/8,243/128,2187/2048 and the genuine ceiling chart 3/2. It verifies every charged depth and shift on three guarded 20-block sources. Those finite sources are still before the high-precision transient. On the fixed ceiling source 2 at N24, high pairs (h,t)=(16,0),(17,0),(17,1),(18,0) are available and add exactly one rank. This genuine infinite control confirms that the collapse is not itself an exclusion theorem.
