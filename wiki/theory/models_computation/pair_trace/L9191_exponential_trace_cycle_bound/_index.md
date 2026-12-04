---
name: theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound
desc: "An exponential trace rate bounds positive cycle minima; the matched-power rate would prove the whole conjecture."
tags: []
sources: []
id: L9191
statement: |
  For p>1 let H_(p,k)=sum_(positive odd y)L_k(y)^(-p), with L_k the
  positive odd-shortcut completion defined in L9188.
  If H_(p,k)<=C*r^k for all k with C finite and 0<r<1,
  every positive cycle has minimum z<=1/[3*(r^(-1/p)-1)].
  For p_*=log_2(5/2) and Z_*=3^(p_*-1)/(2^p_*-1), a uniform bound
  on H_(p_*,k)/Z_*^k implies both L529 and absence of nontrivial cycles,
  at L9188 scope. A general r<1 only bounds cycle minima unless the
  corresponding finite range is separately excluded.
  For S={1,3,...,63}, the actual remainder Q_k=sum_(odd y not in S)L_k(y)^(-p_*)
  does not satisfy Q_(k+1)<=Z_* Q_k: already Q_1/Q_0>Z_*.
status: proved
tier: 0
depends_on: [L9188]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:16:18Z
---

# theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound/_proof|_proof]]: Complete argument and scope for L9191.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency role.** [[theory/models_computation/pair_trace/L9188_source_exhaustion_balance/_index|L9188 supplies only the no-divergence consequence of vanishing trace]]. The cycle minimum and finite-atom inequalities are direct.

## Verification

The [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|shared executable evidence checks the full guards, exact identities and stated finite witnesses]].
Run its documented `main.py` from the repository root. Finite checks support
the algebraic interfaces; the proof supplies the infinite statements.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/reachable_pair_potential/source_banks/_index|source-bank construction retains the unpaid cumulative cofactor term and the actual aggregate excursion alternative]].
No bound proving L529 is asserted.
