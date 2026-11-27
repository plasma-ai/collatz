---
name: research/spine_potential/reachable_pair_potential/record_boundary
desc: "Exact source-record transfer, finite affine forests and the remaining uniform boundary estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# research/spine_potential/reachable_pair_potential/record_boundary

***

## Construction and exact open link

The target is L529. Every source in this construction is one original positive
integer with initial trace weight \(1/y^2\). First-hit clocks, complete parity
guards, affine intercepts and physical maxima remain attached to that source.

[[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_index|Odd and record clocks are coercive without assuming no divergence]].
Let \(R_x(y)\) count strict running maxima after source \(y\), let
\(m_x(y)\) be its first-hit maximum and \(h_x(y)\) its full clock.
For \(A_y=2^y\), set
\[
f_R(x)=x^{-2}\sum_{y\ {\rm hits}\ x}
h_x(y)^2\frac{A_y}{A_y+R_x(y)},\qquad\Phi_R=f_R^{-1/4}.
\]
The self-source gives \(\Phi_R(x)\le\sqrt x\), so its initial charge
is at most \(\zeta(3/2)\). The propagated measure remains the original
normalized trace, not an age-discounted measure.

At a noncyclic odd input \(x\), write \(z=Tx\), \(F_R=x^2f_R\), and
\[
D_R(x)=
\sum_{\substack{y\ {\rm hits}\ x\\m_x(y)<z}}
h_x(y)^2\frac{A_y}{(A_y+R_x(y))(A_y+R_x(y)+1)}.
\]
There is no even-edge demand. The exact full Bellman premise is
\[
D_R(x)\le\frac{x^2B_R(x)}{g(x)^2}+(1-g(x)^6)F_R(x).       \tag{RA}
\]
Here \(B_R\) counts sources hitting \(z\) but never hitting \(x\).
Only when \(z\) is noncyclic may it be replaced by
\(z^{-2}+f_R(3x+1)\). The sources \(z,2z,4z,\ldots\) give the unconditional
odd-edge supplier \(x^2B_R/g^2\ge16/27\). Thus
\[
D_R(x)\le16/27                                             \tag{RB}
\]
would suffice. Neither RA nor RB is proved globally.
[[theory/models_computation/pair_trace/L7815_record_clock_bellman/_index|L7815 records RA as the open record-clock claim]].
The
[[theory/models_computation/pair_trace/L7817_odd_clock_bellman/_index|odd-clock analogue remains a separate open supplier]].

## Complete finite first-exit demand

A source charges \(x\to z\) exactly when \(y<z\) and its first exit
from \([1,z)\) is \(z\). The only predecessor of \(z\) inside the
interval is \(x=(2z-1)/3\); its even predecessor \(2z\) lies outside.
Every source membership and its full weight is therefore decided after
at most \(z-1\) distinct internal states, ending at an exit or a repeat.
This is the entire demand, not a finite time approximation.

Exact small families include:

| Edge | Entire charged source set | Demand |
| --- | --- | --- |
| \(3\to 5\) | \(\{3\}\) | \(1/9\) |
| \(5\to 8\) | \(\{3,5,6\}\) | \(8201/34320\) |
| \(7\to 11\) | \(\{7\}\) | \(1/129\) |
| \(11\to 17\) | \(\{7,9,11,14\}\) | \(29549851751029/1466246265366480\) |
| \(27\to 41\) | \(\{27\}\) | \(1/(2^{27}+1)\) |

The complete paths from sources through 512 give 2002 active source-edge terms
on 363 odd inputs. Their largest subtotal occurs at 5 and is below \(1/4\).
The omitted-source bound is
\[
\sum_{y>Y}h_x(y)^2\Delta q_y
\le\frac{x^2\,2^{-Y}}{(Y+1)^2}.
\]
At \(Y=512\), it is at most \(1/16\) for \(x\le513\cdot2^{254}\).
Outside the completed small-source support the subtotal is zero.
This certifies RB on that finite envelope. It gives no infinite estimate.
L7808 supplies a larger finite Bellman envelope by a different sourcewise test.

Successive record demands need not decrease. The sole source 7 contribution
increases by \(144/65\) between inputs 7 and 11, and the full demand increases.
On consecutive odd record edges an inherited term changes by
\[
\frac94\frac{A_y+R}{A_y+R+2},
\]
which can exceed one. This refutes monotonicity, not the boundedness of the
complete source-dependent demand.

## Exact record forest and scalar supplier

[[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|The finite record recurrence retains every source coefficient]].
Let \(S(n)\) be the first orbit value above \(n\), or cemetery after an
internal repeat. Its full edge data are
\[
S(n)=\frac{3^{o_n}n+b_n}{2^{m_n}},\qquad
\kappa_n=\frac{3^{o_n}}{2^{m_n}}.
\]
The first-record polynomials satisfy
\[
P_z(s,t)=s^z+t\sum_{\substack{n<z\\S(n)=z}}\kappa_n^2P_n(s,t).
\]
The coefficient of \(s^yt^r\) is the full squared clock of that
original source, with its record count. An increasing-order algorithm computes
\(S\) using only finite physical intervals; cemetery keeps ordinary and
hypothetical nontrivial cycles.

Set \(J_z=P_z(1/2,1)\). Then
\[
J_z=2^{-z}+\sum_{\substack{n<z\\S(n)=z}}\kappa_n^2J_n,\qquad
D_R(x)\le\frac49(J_z-2^{-z}).
\]
The explicit open sufficient assertion is
\[
J_z\le4/3\qquad(z\ge3).                                   \tag{ES}
\]
[[theory/models_computation/pair_trace/L7810_exponential_record_boundary/_index|L7810 isolates ES]].
The exact first test through 8192 has maximum \(J_8=2977/4096\).
The ordinary cycle endpoint has \(J_2=11/8\) and is explicitly outside ES:
its odd input 1 is cyclic.

ES would imply RB and RA. Directly, a divergent fixed source contributes
\(2^{-y}z^2/L_\tau(y)^2\) at unbounded records, which contradicts ES
using L6000. The same argument bounds source maxima by
\(\sqrt{4/3}\,2^{y/2}y\exp(K/3)\). Finite source maxima and the original
tail \(1/Y\) then give tightness of the prescribed trace.

ES is a sufficient supplier. Necessity from L529 is not proved; it is not a
strictly weaker keystone. A failed ES instance would still leave the
age denominators in RB and the sibling and own-slack suppliers in RA.

## Guards that a comparison must retain

Uniform unweighted record-resolvent bounds fail on actual all-odd record
prefixes from \(2^k-1\) to \(3^k-1\), whose squared coefficient is
\((9/4)^k\). Their prescribed births \(2^{-(2^k-1)}\) suppress this
particular family, so it does not refute ES. The input source changes with \(k\).

[[theory/models_computation/pair_trace/L7816_critical_ladder_mass/_index|The auxiliary multiplicative first-ladder kernel has mass exactly one]],
not a strict contraction. It retains neither the physical residue nor the
affine carry. In particular,
[[theory/models_computation/pair_trace/L7812_carry_only_record_guard/_index|the actual record 386 to 395 has clock below one and a complete singleton guard]].
Its interval volume is below \(1/100000\), while its integer count is one.
The inherited source 171 also reaches this edge through records 257 and 386.
The source births and exact interval positions must therefore remain in any
arithmetic estimate of the recurrence.

The pair 19/56 at 11 retains separate clocks \(9/16,3/16\), maxima 44 and 56
and physical overlap \(1/48\). Both remain in \(f_R(11)\) even though
neither charges \(11\to 17\). The persistent pair \(n,3n+1\) retains
separate initial labels, clocks and record histories after its merger.

## Failed faster clock and computability boundary

[[theory/models_computation/pair_trace/L7811_record_discount_counterexamples/_index|Two constant record discounts fail full-source Bellman]].
The gap is below \(-1/500\) for \(q=4/9\) at \(11\to 17\), and below
\(-1/10000\) for \(q=7/8\) at \(161\to 242\).
Both clocks are coercive; their failure is aggregate payment.
The claims do not refute every constant discount or the source-dependent clocks.

Sourcewise self-financing is also only sufficient: setting \(A_{27}=1\)
leaves both aggregate odd- and record-clock Bellman inequalities valid at 27,
even though source 27 fails its own threshold.
[[theory/models_computation/pair_trace/L7814_computable_clock_schedules/_index|Existence of a valid finite or computable schedule is equivalent to L529]].
Under L529, simulation to the first repeated value computes the complete
source maximum, including nontrivial cycles. This does not prove validity
of the specific schedule \(2^y\) or any prescribed growth bound.

## Parallel finite-exit consumer and controls

[[theory/models_computation/pair_trace/L7813_finite_exit_trace/_index|The finite height-exit trace gives exact threshold elimination]].
It is computable as a rational correction to \(\zeta(2)\), decreases
with the threshold and bounds every original trace tail. Its limiting
boundary is precisely the divergent-source sum. Vanishing remains
target-equivalent; finite decidability and monotonicity do not prove it.

For \(3x-1\), the dyadic donor remains \(16/27\), but \(g>1\)
reverses own slack and positive-carry domination fails. Its cycle 5,7,10
is retained. For \(5x+1\), the donor is \(16/75\), the squared diagonal
is \(3/2\), and the ordinary cycle 1,3,8,4,2 remains. There is no five-map
divergence conclusion. For \(U(n)=2n+1\), source 1 alone contributes 128
at record 31 in the analogous scalar sum, and the finite-exit trace tends
to \(\zeta(2)-1>0\).

The next mathematical comparison must control the exact recurrence with
its prescribed source births, amortizing the \(9/4\) odd-parent coefficient
using the full even-record return edges and carry-only intervals. If no such
scalar comparison holds, the marked ages and full supplier in RA are retained.


## Alternative paid interval construction

The scalar and harmonic assertions above retain their exact open status.
[[theory/models_computation/pair_trace/L7824_record_height_reductions/_index|The scalar boundary has precise height implications, with no established strictness separation from L529]].
[[research/spine_potential/reachable_pair_potential/refund_boundary|Selective source-marked refunds give a distinct, fully paid construction]].
The complete interval supplier escapes a positive unaged comparison by
arbitrarily deep noncyclic resets, but its fixed-source coercivity remains
open. Its free donors later reappear as side-parent births; any proposed
cancellation must include those returns.
