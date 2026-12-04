---
name: theory/models_computation/annular_gluing/L9327_native_nearest_integer_equivalence/_proof
title: "Native paths as strict nearest-integer windows"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Native paths as strict nearest-integer windows

***

## From a native path to a real window

An infinite positive native path has no eventually constant digit tail.
An all-zero tail would make its initial state divisible by Q^k for every
k; an all-one tail does the same to that state plus 1. Coprimality with
P then forces respectively 0 or -1, contrary to positivity.

Let u=Q/P and tau_n=(R/P)sum_(j>=0)e_(n+j)u^j. Then
0<tau_n<1, tau_n=(R/P)e_n+u tau_(n+1), and

```text
(y_n+tau_n)/Q = xi(P/Q)^n,
m_n=(y_n+e_n)/Q,
delta_n=xi(P/Q)^n-m_n=(tau_(n+1)-e_n)/P.
```

Here m_n is integral because y_n=-e_n modulo Q, a consequence of
the native recurrence and coprimality. Thus |delta_n|<1/P<1/2,
its sign determines e_n, and m_n is the unique nearest integer.
Positive y_n implies m_n>=1.

## From the real window to one integer path

Write delta_n=xi(P/Q)^n-m_n. The integer
z_n=P delta_n-Q delta_(n+1)=Qm_(n+1)-Pm_n is 0,0,1,-1 in the
four strict sign cases (++),(--),(+-),(-+). Indeed the first two
lie in (-Q/P,1) or (-1,Q/P); the last two lie in (0,1+Q/P)
or (-1-Q/P,0). Their only possible integers are the asserted values.

A zero delta_n forces delta_(n+1)=0: then |z_n|<Q/P<1.
It would force all future errors to vanish and Q^k to divide m_n for
every k, hence m_n=0. This contradicts m_0>=1, since xi>0 and nearest
integers of the increasing real sequence are nondecreasing. There are
therefore no zero-error boundaries. Set e_n=[delta_n<0]. The four
cases give z_n=e_(n+1)-e_n and hence, for y_n=Qm_n-e_n,
Qy_(n+1)=Py_n+(P-Q)e_n. All y_n are positive. The two constructions
are inverse by the displayed identities and boundedness of tau_n.

## Native restrictions and logical scope

The binary dictionary is n=36(y+9)/115-5 with y=106 modulo 115.
The 9/8 dictionary is n=2g-5 with y=g; a positive legal source has
g>=7. The last dictionary is n=128g-17 with y=139g and
2048g'=2187g+e. Its legal g residues are 0 and 221 modulo 2048;
the additive coefficient in g is 1. These dictionaries and their
one-way broader floor-window implications are derived in
[[research/models_computation/annular_gluing/coupled_payment/original_bank/native_languages|the native-language account]].

Only the restricted nearest-integer window is equivalent here. No
exclusion theorem for an unrestricted distance or floor-window problem
is invoked. The result is a reformulation, not a solution of any native
exclusion. Positivity excludes the constant-tail control coordinates.
