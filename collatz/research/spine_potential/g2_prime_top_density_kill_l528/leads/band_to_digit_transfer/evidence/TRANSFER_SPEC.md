---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/evidence/TRANSFER_SPEC
title: Band-to-digit transfer specification
desc: |
  Specification of the band-to-digit transfer instrument — its
  adaptive-corner domain and quantifiers, the two completions
  (bounded Archimedean carry sum in, exact 2-adic digit extraction
  out), the conductor form and L568 weld, the anchored-floor
  quantitative engine interface, the sign-site and twin control, and
  the ghost answer with single divergence consumption. A constructed
  interface with candidate-proof components; the uniform anchored
  floor is open, so no L528 conclusion.
tags: []
sources: []
created: 2026-07-30T18:38:25Z
updated: 2026-07-30T18:38:25Z
---

# Band-to-digit transfer specification

***

**Ladder label: designed instrument with candidate-proof components awaiting
adversarial audit.  The arithmetic engine hypothesis remains open.**

## Domain and quantifiers

The transfer acts on every infinite adaptive word \(w\) in the aperiodic
gap-one depth-\(\{1,2\}\) NT \(\wedge\) H2 corner for which the filed
post-FLOOR package supplies:

1. the exact positive carry recurrence and nested cylinders;
2. convergence in \(\mathbb R\) of the positive carry series
   \(S_N=C_N/3^{D_N}\), hence a finite word-dependent bound
   \(B(w)=\sup_NS_N\);
3. the word's Archimedean growth calibration (quadratic for the greedy
   witness).

No finite-profile or almost-everywhere substitute is allowed.  A uniform
class theorem must give one engine bound \(L_N\) over the adaptively chosen
class; the finite constant \(B(w)\) may vary with \(w\), changing only the
onset of the conclusion.

Eventually periodic arithmetic words are removed before this domain by the
filed L268(a)/L440(c) closure.  The transfer does not re-prove it.

## The two completions

With \(P_N=3^{D_N}\) and \(Q_N=2^{H_N}\), the same rational partial sum is
read in two fields.

- **Archimedean input.**  \(S_N\to S_{\mathbb R}>0\), and the band controls
  \(P_N/Q_N\).  This supplies boundedness of \(S_N\), not a digit law.
- **2-adic output.**  The series converges independently to
  \(S_2\in\mathbb Z_2\), and the seed point is \(m_*=-S_2\).  The exact
  extraction lemma gives
  \[
  [m_*]_{Q_N}=\bar r_N=[-C_NP_N^{-1}]_{Q_N}.
  \]
  The full odd cylinder representative is
  \(r_N=[(Q_N-C_N)P_N^{-1}]_{2Q_N}\).

The filed seed-floor/lane-closure result is consumed, not re-derived:

\[
(r_N)\text{ bounded}\iff(\bar r_N)\text{ bounded}
\iff m_*\in\mathbb Z_{>0}.
\]

Thus unbounded \(\bar r_N\) is exactly the stabilization datum the door
consumes.

## Conductor form and L568 weld

Define the lifted endpoint

\[
a_N=(P_N\bar r_N+C_N)/Q_N.
\]

Then \(a_N\equiv C_NQ_N^{-1}\pmod {P_N}\).  On high lift
\(a_N\ge P_N\), bounded \(S_N\) itself gives
\(\bar r_N\ge Q_N-B(w)\), already killing realization.  On low lift,
\[
a_N=[C_NQ_N^{-1}]_{P_N}\in C_N\langle2\rangle,
\]
so L568 applies with its correct sign, anchor, and integer lift.

Only the first \(H_N\) digits of \(-C_N/P_N\) are identified with the
infinite seed.  The continuation state \(a_N\) is used solely through the
exact affine identity for that finite rational; no post-\(H_N\) digit
agreement between the two \(2\)-adic numbers is assumed.

The zero-run bridge is:

\[
\text{\(\ell\) zero digits of \(-C_N/P_N\) from canonical offset \(i\)}
\iff
b_i=2^\ell b_{i+\ell},\quad
b_{i+\ell}/P_N<2^{-\ell},
\]

where \(b_j=[+C_N2^{-j}]_{P_N}\).  The hugging point is at \(i+\ell\);
using \(-C_N\) computes the twin orientation.  A full-period minimum
locates some run but does not supply the prescribed anchor.

The conductor-completion form is theorem-equal to the 2-adic demand through
the filed `dual_completion_demand_law`: conditional on the growth band, its
\((C\!-\!\Delta)\) demand is equivalent to unbounded \(\bar r_N\).
This specification does not claim a new coordinate reduction.

## Quantitative engine interface

An engine passes the transfer if, at every sufficiently large low-lift
index and uniformly over the adaptive class, it proves either the anchored
floor

\[
a_N\ge P_N2^{-L_N}
\]

or the stronger full-coset floor

\[
m(C_N\langle2\rangle)\ge P_N2^{-L_N},
\]

with \(H_N-L_N\to\infty\).  The quantitative criterion then gives

\[
\bar r_N\ge2^{H_N-L_N}-B(w),
\]

so the recurrence frontier of one-digits tends to infinity and
\((r_N)\) is unbounded.

At the actual prime-power conductors the full-coset option is dead, not a
promising shortcut: L582(ii) makes \(2\) a primitive root modulo
\(3^{D_N}\), so \(C_N\langle2\rangle\) is the full unit group and its
minimum is \(1\).  Only an **anchored/windowed** bound at \(H_N\) can carry
content here.

This is a checkable interface to the Stewart/Yu/Bugeaud family: insert the
engine's explicit lower bound \(M_N\) and test whether
\(M_N/P_N\ge2^{-H_N+f(N)}\) for some \(f(N)\to\infty\).
No current cited row supplies that inequality for adaptive many-term
\(C_N\); the missing ST-ALIGN/ST-LOCALIZE/ST-SCALE or many-log control is
the remaining arithmetic obligation.

## The sign-site

The \(+1\) enters at the positive Mersenne carry \(2^{g_j}-1\).  It makes
the plus seed the **negative** \(2\)-adic sum and makes the correct L568
state \(+C_N\).  On \(3x-1\), the carry reverses, the seed becomes \(+S_2\),
and the coset is negated.

The constant \(d=2,g=1\) control is mandatory:

\[
8m'=9m+1\quad\Rightarrow\quad m_*=-1
\]

on the plus lane, while

\[
8m'=9m-1\quad\Rightarrow\quad m_*^-=+1
\]

on the twin, realized by \(5\to7\to10\to5\).  L683 has no twin
counterpart, so a plus-lane conclusion cannot be transported into a twin
kill.

## Ghost answer and single divergence consumption

The L34 constant-stride ghost fails at the instrument's input: it has an
abstract itinerary but no exact integer carry recurrence, no \(C_N\), and
no nested fixed-integer cylinder.  Numerically its first marked odd
transition already violates \(2x'=3x+1\):
\(2\cdot6\ne3\cdot4+1\).  Replacing the ghost by the constant arithmetic
word reaches the filed periodic closure and the plus/twin control above.

Divergence is consumed once, upstream: L683 plus L325(e) supplies the
post-FLOOR NT/convergent-ledger package.  The transfer thereafter assumes
that package and does not invoke divergence a second time.

## Exact status

The digit extraction, lifted zero-run bridge, and conditional quantitative
criterion have candidate proofs and executed finite drivers.  The uniform
adaptive coset/anchored floor is open.  Therefore this specification is a
constructed interface, not a proof of L528.

Separately, `DIAGONAL_ESCAPE_CLASS.md` proves the interface's conclusion on
a continuum-sized, deliberately cylinder-diagonal \(\{P,Q\}\) subclass.
That stretch theorem does not supply the missing anchored estimate for an
externally given adaptive word.
