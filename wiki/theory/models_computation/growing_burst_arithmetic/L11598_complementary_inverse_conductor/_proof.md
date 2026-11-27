---
name: theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor/_proof
desc: "Complete author argument for complementary inverse conductor saturation."
tags: []
sources: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# theory/models_computation/growing_burst_arithmetic/L11598_complementary_inverse_conductor/_proof

The complemented source \(\widetilde y_j=-1-y_j\), with digits
\(1-e_j\), satisfies the same recurrence. Thus
\(f_0=q y_1\), \(f_1=-q(y_1+1)\), both nonzero, and
\(\gcd(|f_0|,|f_1|)=q\). The reciprocal recursion shows that every prime
in \(D_i\) divides \(f_i\); hence no prime outside \(q\) divides both
\(T_i\).

Fix a prime \(\ell\mid q\), put \(a=v_\ell(q)\), and consider either
digit stream. If its first nonzero digit after position zero is at
\(h<M\), the preceding zero transitions and the next legal digit give
\(v_\ell(f_i)=ha\): the state at time \(h\) is \(-1\) modulo \(q\),
and \(p\) is a unit at \(\ell\). In the inverse series, the coefficient
of \(X^{kh}\) contains the term \((-c/f_i)^k\), uniquely among terms
with \(k\) factors. Its valuation is \(-kha\); all other terms have
fewer factors and higher valuation. Any coefficient of degree below \(M\)
has at most \(\lfloor(M-1)/h\rfloor\) factors. Consequently
\[
 v_\ell(D_i)=ha\lfloor(M-1)/h\rfloor,\qquad
 v_\ell(T_i)=ha\lceil M/h\rceil\ge Ma.
\]
If there is no such digit, \(R_i=1\) through degree \(M-1\), and the
actual zero transitions give \(v_\ell(f_i)\ge Ma\). For \(M\ge2\), one
of the complemented streams has digit one at position one, giving equality
\(v_\ell(T_i)=Ma\). For \(M=1\), both denominators are one and the
constant gcd is already \(q\). This proves the exact gcd for every \(M\).

Choose the displayed Bezout coefficients. Modulo \(X^M\),
\(A_iF_i=T_i\). Also
\((1-X)\sum_{j<M}(1-e_j)X^j\equiv1-(1-X)E_M\).
These identities prove \(\Phi(X,E_M)\equiv0\pmod{X^M}\).
At \(\beta=q/p\), \(u_0=-p y_0/c\), the first bracketed source term
vanishes, the second equals \(-p v A_1(\beta)\), and
\(p(1-\beta)=c\). The remaining terms cancel to give
\(-c q^M/p\).

The construction uses the exact intermediate integer transitions, not
independent choices of local valuations. Full coefficient denominators,
Bezout coefficients and primitive content still carry height. If the
integer polynomial has full coefficient gcd \(g\) and degree \(d\) in
\(X\), its primitive scalar value after multiplying by \(c p^d\) is
\(-p^{d-1}c^2q^M/g\). No smallness follows. The binary map with \(q=2\)
has infinite positive integer paths and satisfies this same saturation
identity, so the identity alone cannot exclude such paths.
