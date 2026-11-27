---
name: theory/g0_cycles/L2370_harmonic_mass_event_charge/_proof
desc: "Exact argument and scope for L2370."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# theory/g0_cycles/L2370_harmonic_mass_event_charge/_proof

***

At any cyclic cut, the signed numerator is a signed sum of the same
positive terms as the unsigned numerator R. Hence |J|<=R, and with
c=B-1,C=B+1,D=2^a-3^t,M=2^a+3^t,

    |W_i| M <= fc R < fC R = S_i D.

Dividing gives c|w_i|<C u_i (Q-1)/(Q+1). Multiplying the complete sum
relations 2^alpha u_next=3u+1 around the word gives

    Q=product_i (1+1/(3u_i)).

Positivity and log(1+x)<x imply log Q<L/3. Since Q>1,
(Q-1)/(Q+1)=tanh(log Q/2)<log Q/2<L/6. Substitution proves
u_i L>6c|w_i|/C.

At the eligible reversal, 2^ell w_(i+1)=1-3w_i and
w_(i+1)>=1/3. Therefore |w_i|>=(2^ell-3)/9. Substitution proves
the stated charge, and ell>=H+1 gives its last inequality.

The estimate alone supplies no upper bound for u_i L. Actual ordinary
sum and difference cancellation, absent from this proof, remain needed
for any E_min consequence. Replacing multiplier three by p changes the
product to product_i(1+1/(p u_i)), the mass coefficient six to 2p,
and the eligible numerator bound to (2^ell-p)/p^2. This does not
exclude multiplier-five controls.
