---
name: theory/g0_cycles/L2709_twisted_u_carry_remainders
desc: "An integer half-target carry has periodic Euclidean remainders and odd antiperiodic centered U coefficients, with an explicit S-reset term for local lifts."
tags: []
sources: []
id: L2709
statement: |
  Use the source coordinates below for a primitive positive rational unit
  cycle of totals (2t,2a), D>0, with every U_i a nonzero integer. Let f be a
  positive odd integer for which all f*x_i are integers. For every integer
  t-periodic target R satisfying 2^alpha_i R_(i+1)=3R_i+f*2^q_i with q
  legal, write k_i=R_i-f*P_i=A_i*U_i+eta_i uniquely with A_i integral
  and 0<=eta_i<abs(U_i). Then eta_t=eta_0, A_t=-A_0-f,
  and f*(2^q_i-2^ell_i)=A_i*(2^ell_i-2^r_i)
  +2^alpha_i*U_(i+1)*(A_(i+1)-A_i)+2^alpha_i*eta_(i+1)-3*eta_i.
  Thus C_i=2A_i+f is odd and antiperiodic and
  2R_i=f*S_i+C_i*U_i+2eta_i. Periodic integer A is impossible.
  For a local paired source with the same U seam but S_t=S_0+Delta,
  the seam instead obeys (A_t+A_0+f)*U_0=eta_t-eta_0+f*Delta/2.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:26:11Z
---

# theory/g0_cycles/L2709_twisted_u_carry_remainders

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2709_twisted_u_carry_remainders/_proof|_proof]]: An integer half-target carry has periodic Euclidean remainders and odd antiperiodic centered U coefficients, with an explicit S-reset term for local lifts.

***

The [proof](_proof.md) is an exact change of integer carry coordinates,
including the source reset. It supplies no target existence theorem.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/u_carries|carry-selection analysis]] tests the complete operation
and explains why the remainder term cannot generally be set to zero.

**Coordinates.** Indices of the source are modulo 2t. Put
h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
H_i=abs(h_i), alpha_i=e_i-ell_(i+1)+ell_i,
P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i and U_i=P_i-Q_i.
Then S and alpha are t-periodic and U is antiperiodic. Write
D=2^a-3^t, M=2^a+3^t and
N(q)=sum_(j<t)3^(t-1-j)*2^(alpha_0+...+alpha_(j-1)+q_j).
A legal half word satisfies q_t=q_0, 0<=q_i<=H_i and
alpha_i+q_(i+1)-q_i>=1. For an exponent word A of length l,
rho(A)=sum_(j<l)3^(l-1-j)*2^(A_0+...+A_(j-1)).

**Standing:** author-recorded proof, tier 0.
No independent verification or solution of the ordinary-unit half-target
implication is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|shared finite evidence]] reconstructs the
exact inputs and checks the finite clauses, including under Python
optimization. Its page gives the complete command and scope.

## Roadmap

The coordinate and reset identities are proved. Selecting their legal
data from an admitted ordinary unit least source remains open.
