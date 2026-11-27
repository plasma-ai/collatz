---
name: theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction
desc: "Fixed leading and trailing windows and finitely many initial parity runs cannot determine a proper weak value."
tags: []
sources: []
id: L5323
statement: |
  Fix integers K,k>=1. No real function W on the positive integers that factors through the binary length, the first K binary digits, the residue modulo 2^K, and the first k complete odd/even parity-run pairs (including the initial even run) is both proper and weak under every shortcut Collatz step from n>=2. Short leading windows may be padded by a fixed convention; only sufficiently large n are used.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction/evidence/_index|evidence/]]: Exact deterministic finite checks supporting L5323; no numerical solver or cached success is used.

***

## Observables and statement

Let C(n)=n/2 for even n and (3n+1)/2 for odd n. Proper means
W(n) tends to positive infinity as n tends to infinity. The run observable
is (E_0,R_1,E_1,...,R_k,E_k), where E_0 is the initial run of even steps,
R_i is the next complete run of odd steps, and E_i the following complete
run of even steps. These runs exist for every positive starting integer:
an endless odd run would require n+1 divisible by arbitrarily large powers
of two, and an endless even run would require n=0.

## Proof

Choose sigma>=max(K,4) and the parity word

    (1^sigma 0)^(k+1) 1,

of length Q. Each binary parity word of length Q determines exactly one
residue modulo 2^Q. To see this inductively, changing a starting integer
by 2^j changes its j-th iterate by an odd multiple of one, after the
preceding j parities have been fixed. It therefore toggles precisely the
next parity choice. This proves existence and uniqueness without an
equidistribution or density premise.

Take a sufficiently large m in this residue class. Then m=2^sigma j-1
for a positive integer j. After the first sigma odd steps and one even
step its actual integer orbit reaches

    m'=(3^sigma j-1)/2 > 2m.

Both m and m' have initial even run zero, their first k run pairs equal
to (sigma,1), and low K bits all one. Choose a fresh integer in the same
original residue class, with the bit length and top K bits of m'. Once
the length is at least Q+K, its disjoint high and low blocks can be fixed
independently. Its entire observable tuple agrees with that of m', so
its W value equals W(m').

Repeat. Each genuine finite orbit segment weakly decreases W, and each
replacement preserves W exactly. The resulting starting integers have
strictly increasing binary length, while their W values stay bounded
above by the first one. This contradicts properness.

The replacement integers do not form one orbit. The proof excludes a
value class, not boundedness. For the 3x-1 control the same argument uses
m=2^sigma j+1 and m'=(3^sigma j+1)/2; sigma>=4 suffices. Its bounded
cycles are compatible with the conclusion.

## Scope and evidence

An exact power n^c is not determined by these observables. Nor does this
theorem exclude every finite-dimensional weighted automaton: its state may
take infinitely many values. It does not prove that a certificate must
explicitly predict arbitrarily many future parity runs.

The evidence constructs the residue bit by bit and checks forty replacement
stages for each of four specified parameter choices, including all actual
intermediate orbit steps. The universal construction above supplies the
quantifiers that a finite computation cannot.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction/evidence/main.py`
for the exact finite evidence described below. The executable checks
do not replace the universal parts of the proof.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
