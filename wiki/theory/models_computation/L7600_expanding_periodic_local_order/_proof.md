---
name: theory/models_computation/L7600_expanding_periodic_local_order/_proof
desc: "Positive representatives near expanding periodic points force increasing accepted pairs; density excludes finitely many local centres."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L7600_expanding_periodic_local_order/_proof

Use the direction \(R(x,y)\) for an edge from \(x\) to \(y\).
The map is halted at one when taking positive-integer trajectories.

## Parity cylinders and their periodic points

Every length-\(L\) parity word \(w\) determines exactly one residue
class modulo \(2^L\). Inductively, after fixing the first \(j\) parities,
the two lifts modulo \(2^{j+1}\) differ by \(2^j\). Their \(j\)-th
iterates differ by the odd integer \(3^{k_j}\), where \(k_j\) is the
number of odd steps so far, so exactly one lift has the prescribed next
parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) On that cylinder,

\[
F(x)=T^L(x)=\frac{Ax+C}{2^L},\qquad A=3^k.
\]

An odd step adds a positive term to the numerator, so \(C>0\) whenever
\(k>0\). The unique residue making \(Ax+C\) divisible by \(2^L\)
is the parity cylinder just described. Since \(2^L-A\) is odd,

\[
\rho=\frac{C}{2^L-A}\in\mathbb Z_2
\]

belongs to that cylinder and satisfies \(F(\rho)=\rho\). Thus its
parity word repeats. If \(\lambda=A/2^L>1\), then \(\rho<0\) as
a rational number and

\[
F(x)-\rho=\lambda(x-\rho).
\]

## A positive-integer witness in every neighbourhood

Fix \(h\ge0\), and choose \(M\ge h+L\). There are arbitrarily
large positive integers \(x\equiv\rho\pmod {2^M}\); take one with
\(x>2^L\). Its first \(L\) parities are \(w\). Every source on
this path exceeds one, since \(T(n)\ge n/2\) for positive \(n\).
Edge inclusion and transitivity therefore give \(R(x,F(x))\).

Put \(y=F(x)\). Since \(x>0>\rho\) and \(\lambda>1\),
we have \(y>x\). The affine identity gives
\(v_2(y-\rho)=v_2(x-\rho)-L\ge h\), because \(A\) is odd.
Hence \(x\equiv y\equiv\rho\pmod {2^h}\), as required.
This argument uses one finite positive integer and its finite segment;
it does not continue a halted trajectory through one.

## Density

Prescribe any residue \(r\pmod {2^K}\), and let \(u\) be its
length-\(K\) parity word. Append \(j\) odd steps to form \(w=u1^j\).
For sufficiently large \(j\),

\[
3^{k(u)+j}>2^{K+j}.
\]

The corresponding periodic point follows \(u\), and hence belongs to
the prescribed residue class. This proves density.

## Finite-centre consequence and scope

Let \(S\subset\mathbb Z_2\) be finite. Consider a key determined by
the finitely many depths \(v_2(n-\sigma)\), \(\sigma\in S\),
and by \(n\bmod 2^d\) for a fixed \(d\). Allow any function of this
tuple. Suppose that when the full tuple agrees, the comparison accepts
only numerical descent. At every \(\rho\notin S\), each depth is
constant on a sufficiently small neighbourhood: take its radius deeper
than all \(v_2(\rho-\sigma)\) and at least \(d\). Such a
comparison is locally numerical at \(\rho\).

Density supplies an expanding periodic point outside the finite set
\(S\). The theorem therefore excludes a transitive all-edge comparison
of this form. Rational centres \(p_i/q_i\), with odd \(q_i\), give
the equivalent depths \(v_2(q_i n-p_i)\). Allowing infinite agreement
at a positive integer centre does not affect the argument off \(S\).

For a bounded-offset key, set

\[
s=\min(v_2(n),d),\qquad
b_d(n)=\begin{cases}v_2(n/2^s+1)&n/2^s\text{ odd},\\
0&n/2^s\text{ even}.\end{cases}
\]

It is locally constant away from \(-2^s\), \(0\le s\le d\).
Indeed it is zero on \(2^{d+1}\mathbb Z_2\); on the stratum
\(v_2(n)=s\le d\), it equals \(v_2(n+2^s)-s\). Thus the
comparison \((b_d(n),n)>_{\rm lex}\) is also excluded.

The local obstruction transports to \((3n-1)/2\) and \((5n+1)/2\)
on odd inputs. Their multipliers are again odd, and appending odd steps
again supplies density. For the minus map the rational periodic point can
be positive: choose the positive representative sufficiently large that
the affine iterate increases and every intermediate source exceeds one.
These are obstructions to classes of orders, not termination arguments
for either cousin map. No representation theorem for arbitrary automatic
relations follows from local numericality.
