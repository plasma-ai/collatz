---
name: theory/g0_cycles/L2435_integer_cell_closure/_proof
desc: "Full past residues, exact inverse inequalities and anchor propagation prove the finite closure criterion."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2435_integer_cell_closure/_proof

All indices below are cyclic modulo K. The statement's positive rational
odd-unit source has odd numerators and denominators and the indicated
exact valuations. Write, for any physical word w,

\[
 2^{A(w)}x_{\rm out}=3^{|w|}x_{\rm in}+C(w),\qquad
 C(wa)=3C(w)+2^{A(w)}.
\]

For an odd middle integer x, a past u and a future v impose exactly

\[
 x\equiv C(u)2^{-A(u)}\pmod {3^{|u|}},\qquad
 x\equiv(2^{A(v)}-C(v))3^{-|v|}\pmod {2^{A(v)+1}}. \tag{1}
\]

The moduli are coprime. The past congruence ensures every predecessor
is integral; its inverse formula (2^a y-1)/3 preserves oddness whenever
integral. The future congruence ensures an odd terminal integer, and
backward induction through its a>=1 rows gives exactly each prescribed
valuation. Positivity requires the separate source intervals.

Let r_j be the odd representative modulo M=2*3^ell determined by the
past ell letters at phase j. The possible normalized integers are

\[
 \mathcal U_j=2^{L_j}r_j+2^{L_j+1}3^\ell\mathbb Z. \tag{2}
\]

Keeping these residues is a reversible integer coordinate operation:
for an actual source x_j=M z_j+r_j,

\[
 2^{a_j}z_{j+1}=3z_j+d_j,\qquad
 d_j=\frac{3r_j+1-2^{a_j}r_{j+1}}M\in\mathbb Z,
 \quad 1-2^{a_j}\le d_j\le2.                    \tag{3}
\]

Both incident rows survive. The pair (r_j,z_j), together with its
complete context, recovers the source; z_j alone may alias. Equation
(3) does not assert a new unit-offset Collatz cycle.

## All inverse constraints

The t-step predecessor represented by a center coordinate u_i is
(p_(i,t)u_i-b_(i,t))/3^t, at phase i-t. Its coefficients obey

\[
 p_{i,0}=1,\ b_{i,0}=0,\qquad
 p_{i,t+1}=2^{s_{i-t-1}}p_{i,t},\qquad
 b_{i,t+1}=2^{s_{i-t-1}}b_{i,t}+3^t2^{L_{i-t-1}}. \tag{4}
\]

Membership in (2) is equivalent to integrality through depth ell,
including the required lowbits after division by the corresponding
2^L. Each inverse band condition gives a bounded interval for u_i.
For each t, take adjacent phases in pi and the centers representing
them at that depth. Their strict integer order is exactly

\[
 p_{\rm right}u_{\rm right}\ge
 p_{\rm left}u_{\rm left}+b_{\rm right}-b_{\rm left}+3^t. \tag{5}
\]

Start each coordinate at the least element of (2) in its individual
interval. When (5) fails, raise its right coordinate to the least
permitted element meeting the inequality. Every feasible vector
dominates every iterate, by induction, because all p are positive.
An upper-endpoint violation therefore proves emptiness. Otherwise
only finitely many coordinate values are available. Repeatedly checking
all inequalities must stabilize, and the stable vector satisfies every
condition defining B_ell. This proves completeness, with no polynomial
running-time assertion in the physical height. A computational stopping
limit must return undecided, never infeasible.

## Singleton anchors and extension

The set B_ell is finite and B_(ell+1) is contained in B_ell.
If (2)'s modulus is at least C, its half-open band [C,2C) has at
most one representative. This proves the sufficient anchor condition.
Additional guarded intervals may give more anchors.

For u,v in B_(ell+G-1), the vectors T^t u and T^t v belong to B_ell
for 0<=t<G. Their coordinates at any anchor j agree. Formula (4),
whose coefficient is positive, then implies u_(j+t)=v_(j+t).
The forward arcs from successive anchors of lengths up to G cover
every phase. Hence B_(ell+G-1) has at most one element.

If u belongs to B_(ell+G), both u and Tu belong to that singleton,
so Tu=u. Its fixed-point equations are every original incident row.
Their fixed vector is unique: composing K rows has linear coefficient
2^A/3^K, different from one. The fixed vector is therefore c, and
v2(c_j)=L_j makes every x_j a positive odd integer. Conversely an
ordinary source c is fixed and lies in every B_t. This proves the
equivalence. It does not assert that a feasible vector extends by G cuts.

For a highest clock R, at least one modulus anchor is available once
2*3^ell>=C/2^R. The absolute clock range no longer appears in this
threshold; the physical gap G still does. Positive rational examples
in [cells.md](cells.md) have G almost K. Thus real closure and band
guards alone cannot supply a uniformly short extension.

These coordinate and uniqueness arguments also preserve actual
3x-1 and 5x+1 cycles after the corresponding sign and multiplier are
retained. Any eventual exclusion needs additional information special
to positive unit forcing with multiplier three.
