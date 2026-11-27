---
name: theory/g0_cycles/L2662_cyclic_cofactor_projection
desc: "Cyclic forcing projection is idempotent over rational words; integrality and a one-phase repair require the full determinant residual."
tags: []
sources: []
id: L2662
statement: |
  Let m>=3 be an odd integer, b an odd integer, K,A positive integers, D=2^A-m^K
  nonzero and b/D>0. On positive rational vectors H with H_K=2^A*H_0,
  define (LH)_i=H_(i+1)-m*H_i, q_i=nu_2(H_i), and suppose
  q_0<q_1<...<q_(K-1)<q_0+A. Then T(H)=L^(-1)(b*(2^q_i)_i)
  is positive, has the same valuations and satisfies T(T(H))=T(H).
  With h_i=q_i-q_0, R=sum_i m^(K-1-i)*2^h_i and
  E=abs(D)/gcd(abs(D),abs(b)), its positive literal word has integral
  odd states exactly when E divides R, equivalently when T(H) is
  dyadic. Changing a single h_i by an integer z gives admission
  exactly when 2^z=1-R*(m^(K-1-i)*2^h_i)^(-1) modulo E; the positive
  letters impose the adjacent-height bounds stated in the proof.
  If additionally H is dyadic, b=1, D>0 and LH is positive, then
  T(H)<=H coordinatewise, strictly everywhere unless LH=(2^q_i)_i.
  No successful profile or lower-rank target is asserted to exist.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:55:09Z
---

# theory/g0_cycles/L2662_cyclic_cofactor_projection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2662_cyclic_cofactor_projection/_proof|_proof]]: The cyclic inverse selects one rational word, preserves its valuations, and exposes the exact residual required for an integer repair.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
verification or Lean warrant is claimed. The exact argument is in
[_proof.md](_proof.md).

**Conventions.** nu_2 is the rational two-adic valuation; dyadic means an
element of Z[1/2]. The last row of L uses H_K=2^A H_0. Modulo E=1 the
admission condition is automatic. Negative powers of two use their modular
inverse. A common dyadic normalization of all heights changes no word.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-source target-selection problem]].
The [[research/g0_cycles/trace_integrality/cofactor_slices/projection|source-dependent projection construction]]
uses the theorem as a consumer, and retains the failed automatic-integrality
implication and a repaired multilevel control. The
[[research/g0_cycles/trace_integrality/cofactor_slices/algebra|full source-cofactor identity]]
explains where actual ordinary integrality enters that application.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence contract]]
states the finite arithmetic and signed-transport checks separately from
the written general proof.

## Roadmap

The stated projection and repair criteria are complete at author standing.
Forcing a successful ordinary-source profile in the required rank region
remains open in the linked research.
