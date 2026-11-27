---
name: theory/g1_tower/L10751_thue_quadratic_decimation
desc: "The complete Thue-Morse quadratic series has an exact three-function dyadic system, while its two direct monomial argument maps have an exponentially growing orbit."
tags: []
sources: []
id: L10751
statement: |
  Let epsilon_k=popcount(k) mod2, E_k=sum_(j=0..k)epsilon_j,
  r=2/3, and define formal series
  F(Q,Z)=sum r^E_k Q^binom(k,2) Z^k,
  Theta(Q,Z)=sum Q^binom(k,2) Z^k,
  D(Q,Z)=sum (-1)^epsilon_k Q^binom(k,2) Z^k.
  Then Theta(Q,Z)=Theta(Q^4,QZ^2)+Z Theta(Q^4,Q^3Z^2),
  D(Q,Z)=D(Q^4,QZ^2)-Z D(Q^4,Q^3Z^2), and
  F(Q,Z)=((1+r)/2)Theta(Q^4,rQZ^2)
  +((1-r)/2)D(Q^4,rQZ^2)+rZ Theta(Q^4,rQ^3Z^2).
  Composing the two maps(Q,Z)->(Q^4,QZ^2),(Q^4,Q^3Z^2)
  exactly ell>=1 times yields the 2^ell distinct monomial points
  (Q^(4^ell),Q^[2^(ell-1)(2^ell-1+2j)]Z^(2^ell)),
  0<=j<2^ell. They remain distinct at nonzero Q and Z when Q is not
  a root of unity. This rules out only finite closure of that direct
  evaluated orbit, not a stronger functional relation or independence theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:23:41Z
updated: 2026-10-28T20:28:52Z
---

# theory/g1_tower/L10751_thue_quadratic_decimation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10751_thue_quadratic_decimation/_proof|_proof]]: Complete author argument with exact source, content, parameter and scope conditions.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|original-source construction sketch]]
uses the result at exactly its stated scope. It does not close the
cofinal source/content/height estimate or the arbitrary-H1 selector.

**Integrality and controls.** The integer-polynomial consumer requires one
fixed positive ordinary source. Finite realizers and 2-adic words do not
supply that hypothesis. These algebraic constructions provide no cofinal
supplier for signed or quinary controls. The source-seven affine zero is
not discarded.

**How to verify.** Read the proof and the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/_index|exact evidence scope and finite certificate reduction]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/evidence/main.py
```

The general analytic and algebraic statements rely on the written proof;
the explicitly bounded-order claims use the complete exact certificate
reduction. Exploratory positive lifts are not an all-parameter optimum.

## Roadmap

The stated proposition is closed at author standing. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/tail_parameters/_index|cofinal original-height estimate and actual-H1 construction]] remain open.
