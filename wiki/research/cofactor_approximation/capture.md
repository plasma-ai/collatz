---
name: research/cofactor_approximation/capture
title: "Literal capture, fixed-tail decisions and controls"
desc: "The index-map equivalence, exact integer witnesses, fixed-budget obstruction and native control maps."
tags: []
sources: []
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T07:09:06Z
---

# Literal capture, fixed-tail decisions and controls

## Why index capture suffices for the original conjecture

Use \(S(n)=o(n),u(n),p(n)\) on the respective odd, zero-modulo-four and
two-modulo-four branches. Associate the positive odd integer \(2n+1\), and
let \(\tau\) denote the odd accelerated Collatz map. When \(n\) is odd or
divisible by four,

\[
\tau(2n+1)=2S(n)+1.
\]

When \(n\equiv2\pmod4\), write \(n=4m+2\); then \(S(n)=m\), and

\[
3(2n+1)+1=4\bigl(3(2m+1)+1\bigr),\qquad
\tau(2n+1)=\tau(2m+1).
\]

Thus each index edge either takes an odd Collatz iterate or relates two
integers with the same odd successor. A finite index path to zero implies
Collatz convergence. Conversely, if all odd Collatz trajectories converge,
their finite stopping times decrease on each \(o\) or \(u\) index step
outside zero. On a \(p\) step the stopping time is unchanged unless it reaches
zero, and the index strictly decreases. The lexicographic pair of odd stopping
time and index therefore proves index termination. This establishes the target
equivalence without substituting a rational orbit for an integer orbit.

If every \(n>0\) has an ordinary \(0\le m<n\) and finite times with
\(S^i(n)=S^j(m)\), strong induction makes the common endpoint converge and
therefore makes \(n\) converge. The converse uses \(m=0\). This is the
unrestricted capture equivalence; existence within the special \(-3\) grammar
is not claimed necessary for convergence.

## Complete fixed queries and literal witnesses

The [[theory/models_computation/L9234_fixed_tail_capture_normal_form/_index|normal form]]
reduces eventual full heads for a fixed \(T\) to all attainable zero-head
excesses \(e\), and finitely many residual finishers. A maximum excess alone
does not decide productivity. Finite complete searches through \(e=12\) give:

| Excess \(e\) | Residual reserve \(s\) | Example finisher |
| --- | --- | --- |
| 1 | 0 | `P` |
| 2 | 0 | `UPV` |
| 3 | 0 | `PU` |
| 4 | 0 | `UVP` |
| 6 | 0 | `PVUU` |
| 7 | 0 | `PUVVVPV` |
| 9 | 1 | `PPUVVUVV` |
| 10 | 0 | `UVVUPUVV` |

There is no finisher for \(e=5,8,11,12\) in the full finite range given by
the theorem. In particular \(e=9,s=0\) fails but \(e=9,s=1\) succeeds.
These are finite results, not a predicted all-excess pattern.

Two formal tails, `uopooppuppo` and `uopopppoooop`, have zero loop excess.
Their best full-head ratio is \(1/2\) at \(h=16\), but one at \(h=18\).
Their existence refutes replacing the full compiler by its loop language
below the fixed-tail threshold. These comparisons do not assert that each
tail occurs on the special original at both values of \(h\).

The ordinary integer certificates retained in
[[research/cofactor_approximation/evidence/_index|the executable evidence]] are:

| Parameter | Unchanged original \(n\) | Smaller endpoint \(m\) | Literal equality |
| --- | --- | --- | --- |
| \(h=2\) | \(6141\) | \(125\) | \(S^{26}(6141)=S^{25}(125)=6\) |
| \(h=14,r=2^{14}-1\) | \(12\cdot8^r-3\) | \(4\cdot8^r-3\) | \(S^{2r+40}(n)=S^{2r+40}(m)\) |
| \(h=16,r=2^{16}-1\) | \(12\cdot8^r-3\) | \(4\cdot8^r-3\) | \(S^{2r+32}(n)=S^{2r+32}(m)\) |
| \(h=16,r=2^{16}-1\) | \(12\cdot8^r-3\) | \(8\cdot8^r-3\) | \(S^{2r+32}(n)=S^{2r+33}(m)\) |

The first two consume actual tail precision beyond \(h+2\). The last two
have positive-excess zero heads and different sound bottoms. All transfer
guards and final payments are replayed on ordinary integers. Long packet
segments are checked by the proved \((ou)^r\) identity, not by replacing the
original with an independently chosen residue representative.

## Exact obstructions and the remaining growing-tail problem

The [[theory/models_computation/L9235_point_separation_capture_obstruction/_index|separated-run count argument]]
excludes positive-excess loops on tails beginning `uo` with no `p` or `uu`.
The corresponding Cantor set has dimension \(d>0\) given by
\(2^{-d}+2^{-3d}=1\). Periodic members have words \(uo^j\), \(j\ge1\),
and rational states

\[
z_j=-1-\frac{3^j}{3^{j+1}-2^{j+2}}.
\]

These states and every point of their cycles are below \(-1\). For
\(1\le g\le j\), the proposed partners
\(-1-3^{j-g}/(3^{j+1}-2^{j+2})\) enter \([-1,\infty)\) on their first
native even step, by \(p\) for odd \(g\) and \(u\) for even \(g\).
That half-line is forward invariant, so they cannot meet the negative cycle.

For every fixed binary budget \(B\), infinitely many actual positive even
\(h\) have no paying \(-3\) head within that post-run budget. Indeed, prescribe
a separated-run cylinder with enough letters to cover \(B\). The similarity
\(h\mapsto3^{h+2}L-1\) on even 2-adic integers makes its inverse a nonempty
residue class. There are infinitely many large positive representatives.
For \(h+2\ge B\), the actual \(A_h\) has the same itinerary through all
complete prefixes of binary count at most \(B\). Choose \(h\) above every
fixed-tail threshold for those finitely many prefixes. The loop obstruction
and normal form then exclude every such full head. Earlier prefixes were
excluded by the same normal-form proof's initial-ray calculation.

This excludes a bounded-depth supplier. It does not exclude a finite supplier
whose depth grows with the actual original. Likewise the generic-center
construction excludes full heads only in its stated shorter linear window,
not at every depth and not for the normalized eta.

Two direct finite-cofactor repairs are false. Put \(H=h+2\). The expansion

\[
A_h=L+2^H L^2+\frac{2^{2H+1}}3L^3+O(2^{3H})
\]

places the first defect at bit \(H\) and the next at bit \(2H+1\).
At \(h=4\), the actual eight-bit tail is `uooouo`, while its limiting tail
is `uooop`; the actual full head still does not pay. Complete fixed queries
also fail at \((h,B)=(4,20),(6,19),(10,38)\). Hence neither simply including
the first defect nor including the next one forces capture. The positive
\(h=14\) beyond-window certificate leaves a cumulative actual-cofactor
mechanism open.

For this reduced compiler the minimum cost deficit of a formally unpaid query
(one with no head of cost at most c+1) is
always one: a canonical reverse prefix has cost \(c+2\), while payment
requires cost at most \(c+1\). Consequently that scalar alone cannot record
intermediate strict progress before capture. The question is a bound on
occurrence along the growing actual tail, not termination of the inner finite
decoder.

The [[theory/models_computation/L9241_normalized_companion_donors/_index|explicit normalized donor prefixes]] give a separate
consumer at arbitrary tail depth: both tail counts cancel from their reserve,
and an asynchronous actual meeting is enough. The
[[research/cofactor_approximation/companion_dynamics/_index|companion analysis]] proves density-one occurrence, records
permanent equal-clock failures, and leaves a specific arithmetic comparison
open for exceptional inputs. None of these statements asserts completeness
of the fixed-tail normal form for growing queries.

## Native controls

For the shortcut \(3x-1\) map, \(H\) odd steps from \(2^H+1\) reach
\(3^H+1\). For even \(H\), the following odd state is \((3^H+1)/2\),
and its odd-run length is \(1+v_2(H)\). For odd \(H>1\), that state is
\((3^H+1)/4\), with run length \(v_2(H-1)\). These follow from
\(v_2(3^H-1)\), respectively \(v_2(3^H-3)\), after subtracting the
odd-branch fixed point one. Rational-center control coexists with the positive
shortcut cycle \(5\to7\to10\to5\).

For \(5x+1\), set \(y=3x+1\); an odd step multiplies \(y\) by \(5/2\).
For even \(H=2^j u\), \(u\) odd, the initial \(x=(2^H-1)/3\) reaches
\((5^H-1)/3\) after \(H\) odd steps. After \(j+2\) halvings, the next
odd-run length is

\[
v_2\!\left(uM_5E(2^{j+2}uM_5)+1\right),\qquad M_5=\log(5)/4.
\]

The positive odd-accelerated cycles \(13\to33\to83\to13\) and
\(17\to43\to27\to17\) persist. Thus logarithmic-center identities and local
valuation control do not alone supply positive integer convergence. The
ordinary endpoint, literal guard budget and payment below the unchanged
original are essential additional obligations.
