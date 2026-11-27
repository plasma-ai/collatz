---
name: theory/g1_tower/L3716_pair_collision_lifetimes/source_flux
desc: The toll recovers absolute states from lag-one increments, while restoring time weights exposes the full cost of source telescoping.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3716_pair_collision_lifetimes/source_flux

The full pair graph retains the absolute states before projecting to
their differences. Write

    K_N(s,u,v)=sum_(0<=i<=j<N)s^(j-i)u^x_j v^x_i.

Let L push each spatial monomial z^x to z^T(x). For the same source
prefix, K_(N-1) uses x_0 through x_(N-2), and partitioning according to
i=0 or i>=1 gives the exact identity

    K_N=v^n F_N+(L_u L_v)K_(N-1).

After setting v=u^(-1), the diagonal satisfies
`1+K_N(s,u,u^(-1))=N+1+P_N(s,u)`, where P_N is the positive-time
part of |F_N|^2. The pair-collision counterexample in
[the proof](_proof.md) shows why applying L_u L_v requires the full
pair data before this projection. A norm on independent u,v variables
is not the common-character diagonal norm charged by the correction.

Let b=a-2 and delta_t=x_(t+1)-x_t for one positive ordinary shortcut
source n. A negative increment comes from an even state and determines
x_t=-2delta_t. A positive increment comes from an odd state and determines
x_t=(2delta_t-c)/b. The only zero increment in these parameters is the
signed fixed state a=3,c=-1,x=1, which can be separated.

Thus absolute positivity and the specified toll restrict the lag-one
correlations: on a distinct prefix each increment identifies its starting
state, and the increments are distinct. They are not arbitrary independent
characters, nor does a translation of the exponents necessarily remain an
actual orbit.

For a length-N prefix define two ordinary polynomials counting its N-1
transitions,

    A_N(z)=sum_(t<N-1, x_t odd) z^delta_t,
    B_N(z)=sum_(t<N-1, x_t even) z^(-delta_t).

Then the original source is retained in the exact identity

    A_N(z^2)-A_N(z^a)+z^c[B_N(z^(2b))-B_N(z^b)]
       =z^(bn+c)-z^(b x_(N-1)+c).                       (1)

For an odd step the two marked states are 2delta_t and a delta_t;
for an even step with x_t=2k they are 2bk+c and bk+c. Every summand
therefore equals z^(b x_t+c)-z^(b x_(t+1)+c), and telescoping proves
(1). The signed fixed state contributes zero. At a=3, b=1 this couples
the coverings 2 and 3; at a=5 the b=3 coverings remain.

The spatial squared norm in (1) is two if the endpoints differ and zero
if they agree. Restoring the actual time weights s^t in A_N and B_N
instead gives

    sum_(t<N-1)s^t[z^(b x_t+c)-z^(b x_(t+1)+c)].          (2)

Each nonfixed row consists of two orthogonal spatial monomials. The full
two-circle squared norm is exactly twice the number of nonfixed transitions.
For source 27,N=60 the spatial norm is two and the full norm is 118.
For 18 transitions of the signed cycle from 5 the norms are zero and 36;
for 21 transitions of the quinary cycle from 13 they are zero and 42.

Consequently a bounded untimed flux does not bound the full time forcing.
Dividing by the square root of the number of transitions also divides the
retained source coefficient; restoring it restores the cost. A valid mixed
correction must pay this complement. Identity (1) remains available as a
constraint on the full coefficients, not as an already bounded supplier for
[[theory/g1_tower/L3714_positive_real_graph_corrections/_index|the positive-real energy certificate]].
