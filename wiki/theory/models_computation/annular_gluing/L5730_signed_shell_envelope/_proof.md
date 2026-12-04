---
name: theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_proof
title: "A signed reverse-shell envelope for original source cells \u2014 proof"
desc: "The literal signed reverse shell and actual anchor profile give a sound forward interval guard on unchanged source cells."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T18:14:49Z
---

# A signed reverse-shell envelope for original source cells — proof

Use [[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|the critical-support notation]].
Every hypothetical failure supplies a literal reverse suffix from \(z\)
ending at its first \(B\ge11\); at most eleven letters are needed.
Enumerate all such suffixes with positive odd predecessors at least 33
and every credit \(c_i=19i-10B_i>0\). Write their prefix data as
\(\rho=((B_i,c_i))\).

The actual overshoot \(h=A_s-H(m)\) belongs to \(\{1,\ldots,11\}\).
For each pair \((\rho,h)\), define
\[
G_{\rho,h}=\min(G,\min_{B_i\ge h}c_i).
\]
Every state with \(B_i\ge h\) lies in the original source window, so
the same \(g\) satisfies \(4\le g\le G_{\rho,h}\).
Discard options below four. If none remain, the anchor is excluded.

Let \(F_z(q)=\max_{A_u(z)\le q}(19u-10A_u(z))\) for \(q\ge0\),
using the actual finite profile. Put
\[
E_{\rho,h}(d)=
\begin{cases}
0,&d\le0,\\
\max(\{0\}\cup\{G_{\rho,h}-c_i:h-d\le B_i<h\}),&0<d<h,\\
G_{\rho,h}+F_z(d-h),&d\ge h.
\end{cases}
\]
Set \(E_z(d)=\max(\{0\}\cup\{E_{\rho,h}(d)\})\).
Each function is nondecreasing. For \(t\le s\), the shifted boundary
includes only original-window weights at most \(\mu_0\), shell
weights \(w_s-c_i\), and weights after the anchor \(w_s+w_u(z)\).
The displayed cases include all of them. Including weights before
\(t\) can only enlarge the maximum, so
\[
\mu_t-\mu_0\le E_z(K_t-H(m)).
\]
The suffix records refer to the original source window throughout.

Now use [[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|the exact source cell]]
at time \(t\): \(2^A n_t=Pm+C\), \(P=3^t\), \(C\ge0\), with
occupied sources in \([l,u]\). Since \(P+C/m\le P+C/l\),
\[
K_t-H(m)\le
\lfloor\log_2((P+C/l)^{16})\rfloor-15A+1=d_{\max}.
\]
This follows from
\(\lfloor x+y\rfloor-\lfloor x\rfloor\le\lfloor y\rfloor+1\).
The exact rank ratio is
\[
\frac{R(n_t)}{R(m)}
  =(P+C/m)^{10}2^{\mu_t-\mu_0-19t},
\]
which proves the guard. Strict comparisons use integer powers and
cross multiplication.

Before applying a pre-support guard, check the actual equation
\(Pm+C=2^A z\). A source reaching the anchor is checked with its own
complete P16 window. On a path that has not hit \(z\), every source
whose designated critical support is \(z\) still has \(t<s\).
This prevents applying the theorem past its range.

The exact extension is \(P'=3P,C'=3C+2^A,A'=A+a\), with source class
\[
m\equiv(2^{A'}-C')(P')^{-1}\pmod{2^{A'+1}}.
\]
All feasible valuations partition the parent cell. Neither a scaled
carry nor an independently chosen endpoint replaces the source.

**Controls and scope.** The envelope proof applies in native arithmetic
with its native suffix set and profile when its hypotheses hold.
Native \(3n-1\) cycle failures are not cut. The \(5n+1\) cycles fail
the literal drift/shell hypotheses; their actual singleton source
cells remain occupied. An arbitrary \(F_z\) is a finite profile,
not an assumed trajectory to 1. The
[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|finite valuation-budget construction]]
implements every required query without following an unknown orbit to 1.

**Verification.** Author proof. Finite evidence checks the bound on
actual source trajectories, native envelopes, exact singleton
occupancy and the paired profile evaluator. It does not establish an
all-anchor induction.
