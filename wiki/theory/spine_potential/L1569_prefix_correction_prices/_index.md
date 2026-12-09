---
name: theory/spine_potential/L1569_prefix_correction_prices
desc: Exact denominators and full source prices for polynomial, rational-function and evaluated-residue corrections to the Rudin-Shapiro determinant.
tags: []
sources: []
id: L1569
statement: |
  Let q=2^a with integer a>=1, p>q odd, beta=q/p, c=p-q,
  t=2^n with integer n>=0, and integer
  N>=11t. Use the transport and degree-three rows P0,P1 of L1568.
  For signs s_j and E(X)=sum_(j<N)(s_j-r_j)X^j with L=deg E>=t,
  the corrected source minor Delta_E has exact reduced denominator
  p^(L+6t), for every integer source y. In particular it is nonzero.
  An integer chain q*y_(j+1)=p*y_j+c*(1+s_j)/2 therefore satisfies
  q^(11t)<=640*(abs(y_0)+1)*p^(L+6t+1).
  If integer polynomials A,B, B nonzero, satisfy A-BE=0 mod X^N,
  put H=norm1(A)+norm1(B) and
  D=max(deg A,deg B+t-1)+6t. A nonzero corrected minor with source
  row B(beta)*h+(c*A(beta),0,0) implies
  q^(11t)<=320*(abs(y_0)+1)*H*p^(D+1).
  More generally, for any integer y, put M=q^(11t) and
  rho=-p*(2*y+1)/c-sum_(j<11t)r_j*beta^j modulo M.
  Every integer pair (A,B) with A=B*rho modulo M and nonzero
  corresponding minor satisfies
  M<=320*(abs(y)+1)*(abs(A)+abs(B))*p^(7t).
  Some row of every lattice basis has nonzero minor. This final
  lattice statement needs no binary orbit from y. If such an orbit
  exists through 11t, its evaluated defect is exactly rho modulo M.
status: proved
tier: 0
depends_on:
  - L1568
created: 2026-10-29T10:22:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L1569_prefix_correction_prices

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1569_prefix_correction_prices/_proof|_proof]]: A leading coefficient fixes the literal odd conductor; rational corrections retain a complete coefficient bill, and evaluated corrections lose the binary admission information.

[[theory/spine_potential/L1569_prefix_correction_prices/evidence/_index|evidence/]]: Exact conductor, contact-module and original-source congruence checks, including positive and negative controls and inadmissible-source lattices.

***

The [proof](_proof.md) retains the full denominator, coefficient height,
source value and binary precision in three possible corrections to
[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_index|L1568]].
The literal correction cannot gain an odd-denominator cancellation
when its last defect is beyond the transport length. Rational-function
and evaluated-residue corrections are genuinely different constructions,
but their basic degree or square-root-height estimates do not close the
arbitrary-source gap. Exceptional cheap corrections are not ruled out.

The last lattice is defined for every integer source, including positive
sources that fail the first allowed binary step. It therefore carries
no binary-language admission by itself. Retaining the allowed digits,
or otherwise acquiring an exceptionally cheap useful row, remains an
additional mathematical obligation.

[[theory/spine_potential/L1570_dyadic_defect_source_exclusion/_index|L1570]]
retains a different construction for a specified infinite defect family:
it includes the correction as a fourth recurrence state and pays its
whole source minor. This does not supply an arbitrary-prefix recurrence
or remove any of the conductor bills stated here.

## Verification

Author-recorded, tier 0. No independent examination or formalization is
claimed. The dependency is the explicit polynomial certificate,
transport identity and contact orders in L1568; no external
transcendence theorem is used. The finite evidence checks exact
conductors, shifted approximation bases, source-specific minors,
whole congruence lattices and controls. Its finite profiles are not
asymptotic bounds or optimal-height theorems.

Run `uv run --no-sync python wiki/theory/spine_potential/L1569_prefix_correction_prices/evidence/main.py`.

## Consequence for the convergence sketch

This decides between repairs to the arbitrary-prefix compiler, whose
missing input is a useful original-source row after all prices. It
does not exclude a complete native binary language, prove a pillar,
or give a strictly weaker keystone classification. The full
[[research/frontiers|divergence frontier]] remains open.

## Roadmap

The stated denominator and full source-price analysis for Rudin–Shapiro prefix corrections is closed at author standing (tier 0; no independent review or Lean formalization). Acquiring an exceptionally cheap useful row that retains binary-language admission remains open on [[research/frontiers|the divergence frontier]].
