---
name: research/models_computation/coupled_window_refutation/controls
title: "Rational and alternate-map controls"
desc: "The period-41 rational failure loses its hypotheses after integer lifting, while four exact alternate-map cycles fail finite-core convergence."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Rational and alternate-map controls

These are exact author-recorded controls for the
[[research/models_computation/coupled_window_refutation/definitions|coupled-window conventions]].
The rational calculation is diagnostic, not an integer counterexample.
For a positive rational \(p/q\), its height horizon is evaluated by
comparing \(p^8\) with \(q^8 2^h\) in integer arithmetic.

## Rational cycle

Let

\[
q=\frac{3^{41}-2^{41}}{2^{65}-3^{41}}
=\frac{36472994178147530851}{420491770248316829}.
\]

Exact iteration gives a period-41 cycle with valuation word
\((1^{40},25)\). Its smallest state is \(q>33\).
The least value of \(n^{10}2^{\lambda(n)}\) on the cycle occurs at
phase 7,

\[
r=\frac{629939303301171361891}{420491770248316829}.
\]

Here \(H(r)=84\), \(H(Sr)=89\), \(J(r)=60\), \(T=66\),
\(A_T=90\), \(\lambda(r)=300\), and \(x(r)=54\).
The endpoint is

\[
n_T=\frac{15917320850654694828324451}{420491770248316829},
\]

with \(H(n_T)=201\), \(J(n_T)=129\), and \(\lambda(n_T)=441\).
Its maximum has local offset \(u=129\), valuation sum \(201\).
Thus

\[
\mu_T-\mu_0=19\cdot66-10\cdot90+441-300=495>198=3T.
\]

This realizes the \(u>T\) case on rationals. It is the same control
specified in the
[[research/models_computation/annular_gluing/finite_horizon/rational_controls|finite-horizon rational analysis]],
reconstructed here with exact arithmetic.

## Integer lift

The least positive odd representative of \(r\) modulo \(2^{292}\) is

\[
3493610130408463252103052301871831872498362490744911312500957720029813489255487608193023.
\]

It shares the prescribed first \(195\) valuations, whose sum is \(291\).
On its actual integer trajectory, however,
\(H=2326\), \(\lambda=855\), \(x=0\), \(J=1204\), \(T=1207\), and
\(n_T=1\). Both positive defect and core avoidance fail.

The representative itself has bit length \(291\); the cylinder modulus
has exponent \(292\). Appending the rational endpoint's exit valuation
gives \(196\) steps, total valuation \(292\), and modulus \(2^{293}\).
Its least representative is the same integer. These are different
finite certificates of the same representative.
[[theory/models_computation/L5141_coupled_window_residue_criterion/_index|The exact residue criterion]]
rejects its frozen rational horizon configuration.

## Alternate maps

Use the odd map \((bn+c)/2^{v_2(bn+c)}\) for each indicated pair.

| Map | Cycle | Valuation word |
| --- | --- | --- |
| \(3n-1\) | \(5,7\) | \(1,2\) |
| \(3n-1\) | \(17,25,37,55,41,61,91\) | \(1,1,1,2,1,1,4\) |
| \(5n+1\) | \(13,33,83\) | \(1,1,5\) |
| \(5n+1\) | \(17,43,27\) | \(1,3,3\) |

Each list returns exactly to its start and never reaches \(1\).
The universal premise that the odd integers in the finite terminal
core at most \(31\) reach \(1\) is therefore false for these maps:
each displayed cycle has such a start. No assertion of finite-core
convergence is made for either alternate map.

The
[[research/models_computation/coupled_window_refutation/evidence/_index|fixed-fixture replay]]
recomputes all these cycles and the rational lift.
