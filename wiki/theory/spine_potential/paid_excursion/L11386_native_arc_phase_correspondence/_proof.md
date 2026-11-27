---
name: theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence/_proof
desc: "The infinite-tail boundary lemma and the forward and converse phase reconstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence/_proof

***

Write rho=p/q and d=p-q. First, no nonzero integer A has
||A rho^j||<=1/p for every j>=0. At j=1, a nonzero residue with
denominator q has distance at least 1/q>1/p from an integer. Thus
q divides A, and the next value is an integer. Repeating and using
coprimality forces q^k to divide A for every k, a contradiction.

Consequently a positive full arc tail has no zero centered error.
Nor can its error equal either endpoint +/-1/p: the next value has
denominator q, so the arc condition makes it a positive integer,
contradicting the preceding lemma. All its errors are therefore
strictly between -1/p and 1/p and nonzero. This uses the infinite
future, not just two adjacent points.

## From the integer orbit to the arc

Suppose q v_(n+1)=p v_n+r+e_n throughout a positive integer orbit.
Define convergent real sums

    S_n=(1/p) sum_(j>=0) e_(n+j) rho^(-j),
    xi=v_0+r/d+S_0,                 eta=d xi/q.

They satisfy 0<=S_n<=1/d and pS_n=e_n+qS_(n+1).
Induction in the recurrence gives

    v_n=xi rho^n-r/d-S_n.

Put z_n=dv_n+r. Its recurrence is

    qz_(n+1)=pz_n+d e_n.

Reduction modulo q gives z_n=-e_n modulo q. Hence
a_n=(z_n+e_n)/q is an integer and

    eta rho^n-a_n
      = (dS_n-e_n)/q
      = (dS_(n+1)-e_n)/p.

The error is in [-1/p,1/p]. Since p>=3, a_n is the unique nearest
integer. The full-tail lemma removes zero and both endpoints; its
sign recovers e_n. Thus q a_n-e_n=z_n=r modulo d. At the actual
original, 0<=dS_0<=1 proves

    (dv_0+r)/q <= eta <= (dv_0+r+1)/q.

No source is replaced in this forward construction.

## From the arc to the integer orbit

Choose one fixed shift so that the arc condition holds from index
zero. Write eta rho^n=a_n+y_n. By the first lemma,
0<|y_n|<1/p. Define

    e_n=1_(y_n<0),  z_n=q a_n-e_n,  h_n=q y_n+e_n.

Then 0<h_n<1, z_n=q eta rho^n-h_n, and the integer

    D_n=qz_(n+1)-pz_n=ph_n-qh_(n+1)

is congruent to p e_n modulo q. If e_n=0, then
0<h_n<q/p, so -q<D_n<q and D_n=0. If e_n=1, then
d/p<h_n<1, so p-2q<D_n<p and the unique integer in this
interval congruent to p modulo q is p-q=d. Therefore

    qz_(n+1)=pz_n+d e_n.

Since p=q modulo d and gcd(q,d)=1, the residue z_n modulo d is
constant. Under the specified phase condition write z_n=dv_n+r;
substitution gives qv_(n+1)=pv_n+r+e_n. Since
z_n=q eta rho^n-h_n tends to infinity, v_n is positive after one
fixed further shift. This proves the existential converse. Also
r+e_n<=d<q, so these orbits obey v_(n+1)=ceil(pv_n/q).

## Boundary and scope

For p=9,q=8, eta=64/9 has errors 1/9,0,0 at indices 0,1,2.
The reconstruction gives z=56,64,72; its first carry is 8, outside
{0,1}. At index 3 the error is 1/8 and leaves the arc. The full
infinite-tail hypothesis is essential to this converse.

When d=1 the phase is automatic. For d>1 the unqualified symmetric
arc may have another phase and is not identified with the chosen
native block language. A fixed existential shift in this theorem
does not authorize a different original at each finite horizon of
an asymptotic source-price assertion.
