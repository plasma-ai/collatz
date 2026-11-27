---
name: theory/g0_cycles/L2630_periodic_trace_integrality
desc: "Periodic trace transport has an exact integral linear-system criterion, including singular modes and primes dividing the period."
tags: []
sources: []
id: L2630
statement: |
  Let e,V be positive exponent words of counts (K,A)=(pt,pa) and (t,a),
  with integer p>=2. Set f=X^t-2^a, F=X^K-2^A, Psi=F/f, and
  T=rho_e mod f, where rho_w=sum_i 2^E_w(i) X^(len(w)-1-i).
  The periodic amplitude class g=Psi*u, deg u<t, solves the mass system
  M c=d(V^p) exactly when T*u=rho_V mod f, with
  c_j=2^E_e(j)[X^j]g. At every odd prime ell, c is ell-integral iff u is.
  If P B_T Q=diag(s_1,...,s_r,0,...,0) is an integral Smith form of
  multiplication by T modulo f and h=P coeff(rho_V), such an ell-integral
  solution exists iff h_i=0 for i>r and v_ell(h_i)>=v_ell(s_i) for i<=r.
  If e is an ordinary positive integer 3x+1 cycle and 2^a>3^t, solving
  this system locally at every prime dividing 2^a-3^t implies that V is
  a positive literal integer 3x+1 cycle. When a<2t it is nontrivial and
  its primitive odd period is at most t<K.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# theory/g0_cycles/L2630_periodic_trace_integrality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2630_periodic_trace_integrality/_proof|_proof]]: Periodic trace transport has an exact integral linear-system criterion, including singular modes and primes dividing the period. Argument and scope.

***

The criterion treats all prime powers and singular modes. It supplies no target selector.

**Standing.** Author-recorded proof, tier 0.
No independent examination or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/evidence/_index|shared evidence specifies the exact finite checks and inputs]].
Run `uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py` from the repository root.
The written argument, not its finite checks, carries any universal quantifier.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/trace_integrality/_index|ordinary-source descent sketch]] still needs a
nontrivial literal integer target of smaller original rank.
