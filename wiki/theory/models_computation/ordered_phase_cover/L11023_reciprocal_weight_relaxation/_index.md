---
name: theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation
desc: "Exact reciprocal weights with native valuations and arbitrarily close real values can still have polynomially crowded joined windows."
tags: []
sources: []
id: L11023
statement: |
  Let 3/2<A/r<7/4, gcd(r,A)=1, t=A-r, j_l=ceil(lr/t),
  p_l=j_l+l-1, u_l=2^p_l/3^(j_l+1), v_l=-3^(j_l-2)/2^(p_l+1).
  For W>=2^16 let k=floor(log_2(W)/8), and suppose t-1>=2k.
  With native powers 2^P,3^Q>W, these first k weight pairs admit rational
  perturbations arbitrarily close in real relative size, with unchanged
  native valuations and product -1/54, whose binary/ternary subset
  residue intersection contains at least 2^k>=W^(1/8)/2 integers in
  one W-window. The perturbations may introduce primes other than 2,3
  and are not the original integer full-word coefficients. Hence these
  relaxed invariants do not imply a uniform O(W^(1/16)) count.
status: proved
tier: 0
depends_on: ["L11020"]
created: 2026-10-29T10:52:00Z
updated: 2026-10-29T11:06:37Z
---

# theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_proof|_proof]]: Scalable CRT perturbations isolate the exact pure-prime coefficients omitted by a relaxed intersection argument.

***

Let 3/2<A/r<7/4, gcd(r,A)=1, t=A-r, j_l=ceil(lr/t),
p_l=j_l+l-1, u_l=2^p_l/3^(j_l+1), v_l=-3^(j_l-2)/2^(p_l+1).
For W>=2^16 let k=floor(log_2(W)/8), and suppose t-1>=2k.
With native powers 2^P,3^Q>W, these first k weight pairs admit rational
perturbations arbitrarily close in real relative size, with unchanged
native valuations and product -1/54, whose binary/ternary subset
residue intersection contains at least 2^k>=W^(1/8)/2 integers in
one W-window. The perturbations may introduce primes other than 2,3
and are not the original integer full-word coefficients. Hence these
relaxed invariants do not imply a uniform O(W^(1/16)) count.

**Standing:** Proved, tier 0 (author-recorded). No independent examination or kernel proof is claimed.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]] supplies the native reflected weights being compared. The countermodel changes those weights and does not refute its full-word cover.

The [proof](_proof.md) names the omitted prime-support constraint and supplies exact CRT countermodels. The positive odd anchored variants do not satisfy an asserted original unit equation.

The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] checks the stated
finite domains and controls. From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/native_windows.py
```

Its `--quick` mode omits the largest cells. Finite tests do not establish
uniform exclusion or promote verification standing.

## Roadmap

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains the
uniform native-count, arbitrary-height, noncoprime, nonidentity-order and
strict ordinary-descent obligations. No whole-cycle or divergence result
is asserted here.
