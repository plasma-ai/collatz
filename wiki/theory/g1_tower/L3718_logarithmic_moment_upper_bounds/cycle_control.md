---
name: theory/g1_tower/L3718_logarithmic_moment_upper_bounds/cycle_control
desc: An actual positive signed cycle has bounded graph mass while its odd-seed two-node certificate and first scalar correction grow linearly.
tags: []
sources: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T13:25:50Z
---

# theory/g1_tower/L3718_logarithmic_moment_upper_bounds/cycle_control

The positive \(3x-1\) source \(5\) has cycle \(5,7,10\).
Its marks \(y=x-1\) are \(4,6,9\). Take \(N=3m\),
\(\rho=\chi(3/2)\), and the odd seed \(q=1-s\rho\).
The change of variables \(v=s^3\), \(z=s\rho\) gives independent
uniform circle variables: the corresponding map of tori is surjective,
so it pushes Haar measure to Haar measure. The full weight becomes

$$
W=|1-z|^2+|1-z^3|^2|D_m(v)|^2,\qquad
D_m(v)=1+v+\cdots+v^{m-1}.                          \tag{1}
$$

It follows that

$$
\mu_1=2+2m,\qquad
\mu_2=4m^3+10m+6,\qquad
\mu_3=11m^5+29m^3+52m+20.                          \tag{2}
$$

Here \(\int|D_m|^2=m\),
\(\int|D_m|^4=(2m^3+m)/3\), and
\(\int|D_m|^6=(11m^5+5m^3+4m)/20\).
The fourth moment is the sum of squared difference multiplicities.
For the sixth, the coefficient of \(v^j\) in \(D_m^3\) is

$$
\binom{j+2}{2}-3\binom{j-m+2}{2}
+3\binom{j-2m+2}{2}-\binom{j-3m+2}{2},
$$

where \(\binom{k}{2}=0\) for \(k<2\). Square and sum on
\(0\leq j<m\), \(m\leq j<2m\), and \(2m\leq j\leq3m-3\)
to obtain the stated formula. The needed \(z\) moments are
\(\int|1-z|^{2j}=2,6,20\) for \(j=1,2,3\), and the mixed
moments \(4,12,12\) for powers \((1,1),(2,1),(1,2)\) of
\(|1-z|^2,|1-z^3|^2\). Expanding (1) proves (2).

Substitution into the two-node formula in the [proof](_proof.md) gives

$$
\lambda_-=(6/11)m+O(1),\qquad
\lambda_+=(11/4)m^2+O(m),\qquad
\omega_+=64/(121m)+O(m^{-2}).
$$

Consequently \(\exp U_2\sim(6/11)m\). The bound diverges, whereas
the periodic seed \(1-s^3\) has complete energy at most eight at
every cut, and hence \(M(B_N)\leq\log8\). The moment upper bound is
valid but loose. Fixed-prefix convergence of a hierarchy cannot be
exchanged with a growing-cut limit.

For the same odd seed the scalar correction in
[[theory/g1_tower/L3717_ordered_character_corrections/_index|L3717's complete polynomial descent]]
has energy asymptotic to \((10/11)m\), by its formula in the first three
moments and (2). One scalar step also fails to recover the bounded mass.
The periodic seed repairs both tests. The quinary cycle beginning at
\(13\) similarly admits \(1-s^7\) and energy at most sixteen.

These are controls on the stated fixed levels, not counterexamples to a
growing source-conditioned correction, to the Hermite inequality, or to
positive ternary L527. All assertions on this page are author-recorded.
