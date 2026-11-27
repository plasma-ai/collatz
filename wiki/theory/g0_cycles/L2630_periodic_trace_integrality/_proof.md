---
name: theory/g0_cycles/L2630_periodic_trace_integrality/_proof
desc: "Periodic trace transport has an exact integral linear-system criterion, including singular modes and primes dividing the period. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2630_periodic_trace_integrality/_proof

***

For a word w, write E_w(i) for its first i exponent sum, and rotate e at j
to obtain e^(j). The polynomial identity

```text
2^e_j rho_(e^(j+1)) = X rho_(e^(j)) - F
```

gives rho_(e^(j))=2^(-E_e(j)) X^j rho_e modulo F. The coefficient vector
of rho_(e^(j)), in decreasing degree, is column j of M. Hence

```text
M c=d(V^p) iff g rho_e=Psi rho_V mod F,
g=sum_j c_j 2^(-E_e(j))X^j.
```

Here rho_(V^p)=Psi rho_V by block expansion. In the stated class g=Psi u,
cancellation of the polynomial factor Psi gives T u=rho_V modulo f.
No inverse of T was used. Since deg(Psi u)<K,

```text
c_((p-1-s)t+r)=2^(E_e((p-1-s)t+r)+as)u_r,
0<=s<p, 0<=r<t.
```

At an odd prime these powers of two are units. The signs may differ for
different r but are constant along each separate shift orbit. If B_T is the
integer matrix of multiplication by T in the basis 1,X,...,X^(t-1), its Smith
form reduces the equation to s_i z_i=h_i and zero=h_i. Unimodular changes of
coordinates preserve local integrality. This proves the stated criterion,
including primes dividing K and any number of nonunit modes. For a solution
over Z[1/2], require oddpart(s_i) to divide h_i and retain the zero-row
conditions. At a singular source there may be solutions of the full mass
system outside this periodic class; the assertion does not classify those.

For transfer, put Delta=2^a-3^t. Ordinary source integrality gives
2^A-3^K dividing rho_e(3). As Delta divides that determinant and
rho_e-T is a multiple of f, Delta divides T(3). For each prime power ell^v
exactly dividing Delta, evaluation at X=3 maps Z_(ell)[X]/f to Z/ell^v.
An ell-integral solution therefore gives rho_V(3)=0 modulo ell^v. Different
local solutions are sufficient: the conclusion concerns the same integer
rho_V(3) at every prime. Hence Delta divides rho_V(3).

The initial target state y_0=rho_V(3)/Delta is a positive integer. Each next
state is dyadic by the recurrence and has odd denominator by its rotated
carry formula, so it is an integer. Every carry and Delta is odd; all phases
are odd and the exponents are their actual valuations. The primitive period
is at most t. Density a/t<2 excludes the fixed odd cycle 1, whose exponent
word is all twos. This proves the consumer, not existence of an admitted V.

The construction extends the nonsingular signed transport described by
[[theory/g0_cycles/L2391_signed_transport_modes/_index|L2391's separate shift-orbit transport]].
Its derivation here is self-contained. It cannot infer any Smith divisibility
condition solely from source integrality.
