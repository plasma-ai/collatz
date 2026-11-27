---
name: theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent
desc: "Exact packet recursion can expand a fixed free quotient and recharge the dyadic fuel that decreases on repetitions."
tags: []
sources: []
id: L5259
statement: >-
  Use the positive guarded packet and original rank R of L5258. At an exit with e=1, write A=3^(2r+1)w and Z=2A-5. Its complete burst has endpoint m=(3A-7)/2^k, where k=v2(3A-7), and rank rho(pi(m))=2^s(3A-7+2^k)/(3^s2^k), where s=v3(3A-7+2^k). On k=1, set h=v2(A+1)>=2, w'=(A+1)/2^h, r'=floor((h-2)/3), and e'=h-1-3r'. The literal word OE(OOE)^r' reaches Z'=2^e'3^(2r'+1)w'-5. On transitions with e=e'=1 and r,r'>=3, put a_r=3^(2r+1), b_r=2^(3r+2), D_r=a_r-b_r and F_r(w)=v2(D_r w+1); then a_r w+1=b_(r')w'. If r'=r, w'>w, Z'>Z, and F_r(w')=F_r(w)-(3r+2), so one positive integer cannot repeat that same branch forever. If r' differs from r, F_r(w)=min(3r+2,3r'+2). For every ell>=3, d>=1 and v0 in {3,6}, positive original integers with v3(n)=d and 4^(d+2)(n/3^d)+5=v0 mod9 admit arbitrarily long finite constant-r repetitions for each fixed r>=3, and also transitions r=3 to r'=4 with F_3(w)=11 and F_4(w')=J for arbitrarily large J. All these transitions preserve the original integer's label and its rank R. Consequently no function alpha*log(w)+beta*r+gamma*F_r(w), with fixed real alpha>0, beta and gamma, strictly decreases on every transition of this recursion, even when initial states are restricted to those guarded positive originals. This refutes only the stated class of scalar measures, not all arithmetic descent functions or termination.
status: proved
tier: 0
depends_on: [L5258]
created: 2026-10-26T20:01:38Z
updated: 2026-10-26T20:14:32Z
---

# theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5259_packet_recursion_no_scalar_descent/_proof|_proof]]: The same original integer can expand under packet recursion, lose fuel on repetitions and gain arbitrarily much fuel at a switch.

***

The [proof](_proof.md) is author-recorded, tier 0. It gives the exact
recursion at an unforced meeting, proves the finite loss of dyadic fuel
on a repeated branch, and constructs switches that restore arbitrarily
much of that fuel while the original rank remains unpaid.

**Dependency role.**
[[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 supplies the exact exit coordinates and the comparison with the original rank]].
The counterfamilies below obey an explicit ternary condition on their
initial free quotient. This condition is not reimposed on a different
integer while following a trajectory.

## Roadmap

The exact recursion and the obstruction to the stated additive scalar
measures are proved. They leave other measures and attachments available.
The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|source-elimination argument retains the unresolved requirement to pay the rank of each original source]].

## Evidence

The shared checks replay the displayed positive witnesses, the recursion
identities and the native control cycles. From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/fractional/main.py
