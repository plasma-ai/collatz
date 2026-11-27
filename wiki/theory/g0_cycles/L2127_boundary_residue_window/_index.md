---
name: theory/g0_cycles/L2127_boundary_residue_window
desc: "Exact residue windows and finite continuation ranks for ordinary boundary pairs; the zero-defect source case remains exceptional."
tags: []
sources: []
id: L2127
statement: |
  Let t,a be positive integers, h a nonnegative integer, and e,f
  positive t-letter words of totals a+h,a-h, with D=2^a-3^t>0.
  Write p=3^t, P=2^a, M=P+p,
  rho(w)=sum_j 3^(t-1-j)*2^sum_(i<j)w_i,
  S=(rho(e)+2^h*rho(f))/D, G=2^h*rho(f)-rho(e).
  If S is an integer, positive odd integer unit-forcing paths
  x_0,...,x_t and y_0,...,y_t with exact words e,f and
  x_0+2^h*y_0=2^h*x_t+y_t are in bijection with
  integers n satisfying -S<n<S and M*n=G modulo 2^(a+h+2).
  Their starts are (S+n)/2 and (S-n)/2^(h+1).
  With U_0=n, U_t=2^h*x_t-y_t, delta=y_0-x_t and
  eta=y_t/2^h-y_0, one has P*U_t=p*n-G,
  M*n-G=-2^(a+h+1)*delta and
  U_0*U_t=2^(2h)*(delta^2-eta^2).
  The source closing case is exactly delta=0, equivalently n=G/M.
  For delta!=0, continuation across the seam with swapped words has
  exactly v3(abs(delta)) compatible backward shifts and only finitely
  many forward shifts. For initial prefixes E_j,F_j, the first j
  forward shifts are compatible exactly when
  F_j+1<=v2(abs(delta)) and E_j+1<=v2(abs(delta))+h.
  No finite continuation rank or orientation assertion is made at delta=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:50:57Z
---

# theory/g0_cycles/L2127_boundary_residue_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2127_boundary_residue_window/_proof|_proof]]: Ordinary word cylinders, explicit size bounds, closing-defect identities and the exact nonzero-defect continuation ranks.

***

The [proof](_proof.md) gives the exact ordinary residue window, a finite
size bound, and both prime-adic continuation ranks. These are arithmetic
descriptions, not exclusions of the allowed residue.

**Standing.** Author-recorded, tier 0; no independent verification.
The result isolates the zero closing defect that the open
[[theory/g0_cycles/L2126_ordinary_boundary_pair_orientation/_index|boundary orientation inequality]]
must handle. Its finite rank does not apply to an actual closed source.

The [evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
checks small complete residue windows, a five-step inverse continuation,
and a disjoint ordinary boundary pair.

## Roadmap

Exclude an ordinary point in the reversal window using additional
unit-source structure, or supply a target through the full strip.
No impossibility of either approach follows from the residue description.
