---
name: theory/g0_cycles/L890_dyadic_carry_address_covariance/_proof
desc: |
  Prefix reconstruction modulo powers of two and a direct orthogonal
  decomposition of the joint remainder-quotient table prove the exact
  covariance formula, including all singleton cases.
tags: []
sources: []
created: 2026-10-20T23:19:32Z
updated: 2026-10-20T23:19:32Z
---

# theory/g0_cycles/L890_dyadic_carry_address_covariance/_proof

***

This is Plasma AI's author-recorded proof of
[[theory/g0_cycles/L890_dyadic_carry_address_covariance/_index|L890]].

The integer `alpha` is odd, so its multiplication is invertible modulo
every `2^t`. At fixed length and weight, the recursion

\[
 S(bu')=b3^{j-b}+2S(u')
\]

recovers the first bit from the parity of `S`. After subtracting its
known term and dividing by two, the next bit is recovered modulo one
lower power of two. Iterating `t` times shows that the remainder
identifies the first `t` bits. For an actual prefix `p` of weight `i`,

\[
 S(pu')=3^{j-i}S(p)+2^tS(u').
\]

Every suffix of length `a-t` and weight `j-i` has this same remainder,
and the fixed-weight uniform law assigns equal mass to all of them.
This proves the conditional suffix assertion, including `t=0` and
`t=a`. At `t=a` there is exactly one left word for every supported
remainder; therefore `R` is uniform on `Nu` values.

Since `W=2^a`, direct composition gives the exact equality

\[
 S(uv)=W\left(\left\lfloor\frac{\alpha S(u)}W\right\rfloor
                       +S(v)\right)+R.                \tag{1}
\]

Conditioning on `R` fixes `u` and leaves the independent right law
unchanged. Its `Nv` carries are distinct by the same parity recursion,
so `Z|R` is uniform on `Nv` translated values. The joint table has
exactly `Nu*Nv` nonzero entries, each `1/(Nu*Nv)`. Thus

\[
 \|J\|_2^2=\frac1{N_uN_v},\quad
 \|J_0\|_2^2=\frac1{N_u}\sum_zm(z)^2,
 \quad\langle J,J_0\rangle=\frac1{N_u}\sum_zm(z)^2.
\]

Expanding the square proves

\[
 \|J-J_0\|_2^2
 =\frac1{N_uN_v}-\frac{\|m\|_2^2}{N_u}
 =\frac{1-N_v\|m\|_2^2}{N_uN_v}.                       \tag{2}
\]

The number `Nv*||m||2^2` is the squared norm ratio to the right
factor, because `m` is its convolution with the left quotient law.
Young's inequality makes it at most one. As that ratio decreases,
the covariance energy relative to `||J||2^2` increases by exactly
the complementary amount. This is a quantitative identity, not a
claim that covariance has an unfavorable sign against every mask.

For a global odd modulus `D`, (1) preserves the exact Fourier phase
`exp(2 pi i h(Wz+r)/D)`. In centered coordinates
`T=2S-3D`, the same entry has phase
`exp(2 pi i h(2Wz+2r-3D)/D)`. No half-conductor offset or
binary orientation was deleted. Replacing `J` by its product of
marginals does delete dependence on which quotient belongs to which
left word. Formula (2) supplies no permission for that replacement.
