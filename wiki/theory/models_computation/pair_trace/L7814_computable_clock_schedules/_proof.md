---
name: theory/models_computation/pair_trace/L7814_computable_clock_schedules/_proof
desc: "Proof of L7814 at author standing, with the stated hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7814_computable_clock_schedules/_proof

***

## Valid schedules imply boundedness

For either clock L7808 gives coercivity and \(\Phi=f^{-1/4}\le\sqrt x\).
Bellman is \(g^2\Phi(Tx)\le\Phi(x)\).
On a divergent source \(y\), every input is noncyclic and telescoping gives
\[
\Phi(T^M y)\le\Phi(y)(L_M(y)/y)^2
\le\sqrt y\exp(2K/3).
\]
L6000 applies to the distinct prefix. Coercivity contradicts unbounded
endpoints. This uses actual aggregate Bellman, not a sourcewise surrogate.

## Boundedness constructs a total computable schedule

Assume L529. Simulate from \(y\) until a value repeats. Boundedness and
integrality ensure termination regardless of which cycle is reached.
The maximum \(H(y)\) seen bounds the whole orbit, and the program is total.

Set \(A_y=1+H(y)\). At a reached noncyclic odd input,
\(A_y+a+1\ge x+2>\theta(x)\), so every active source self-finances
by L7808. Inactive terms and even edges have no demand.
The nonnegative dyadic supplier completes Bellman.
A computable positive integer schedule is a finite positive schedule,
proving both equivalences.

The sourcewise threshold does not characterize a least aggregate schedule.
L7808's input 27 refutes local necessity. Conditionally on L529, make
every source other than 3 self-financing and take \(A_3>0\) arbitrarily small.
Source 3 has only noncyclic odd visits 3 and 5. At 3 its residual is at most
\((9/10)^6=531441/1000000<16/27\); at 5 its entire demand is
\[
\frac94\frac{A_3}{(A_3+1)(A_3+2)}
\le\frac9{16}<\frac{16}{27}.
\]
All other residuals are nonpositive, so the dyadic supplier pays both.
This is a conditional counterexample to a least-schedule formula,
not an unconditional construction.

## A safe explicit consequence for the prescribed schedule

Put \(b=\log_{3/2}(x+1)\ge16\) and
\(Y=\lfloor(\log_2 b)/2\rfloor\ge2\).
For \(y\le Y\), \(\log_{3/2}(y+1)\le2Y\le b/2\) and
\(2^y\le\sqrt b\). Either age is at least \(b/2\), giving
\[
f(x)\le\frac{2\zeta(2)}{\sqrt b}+\frac1Y.                 \tag{C}
\]
The first comparison uses \(y+1\le(3/2)^{2y}\), valid for \(y\ge1\).

Global Bellman also gives \(f(x)\ge y^{-2}\exp(-8K/3)\) on a distinct
noncyclic prefix. Put \(t=y^2\exp(8K/3)\ge1\).
If \(b\ge2^{4t+4}\), then \(Y\ge2t+1\) and
\[
2\zeta(2)/\sqrt b<2^{-2t}\le1/(4t).
\]
The right side of (C) is below \(1/t\), a contradiction.
This proves the claimed height bound with an explicit floor margin.
One may replace \(t\) by the integer \(2^{2048}y^2\):
\(60^{40}<2\cdot59^{40}\) gives \(K<480\), and
\(e<3,\ 3^5<2^8\) give \(\exp(8K/3)<2^{2048}\).

The argument establishes neither validity of the prescribed schedule nor
a primitive-recursive growth bound from the simulation equivalence alone.
