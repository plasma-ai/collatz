---
name: theory/models_computation/weak_proper_interpretations/L5320_scalar_square_odd_matrix_obstruction
desc: "An odd letter matrix whose square is scalar cannot support a weak proper positive even homogeneous value."
tags: []
sources: []
id: L5320
statement: |
  Let F,T be real square matrices with T^2=delta I for a real delta, let s be an initial vector, and let R be continuous, positive away from zero, even, and positively homogeneous of degree q>0. Then V(w)=R(A_w s) cannot both be uniformly proper on binary words and weak along all positive integer shortcut Collatz steps. In particular this excludes every two-by-two T with trace zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5320_scalar_square_odd_matrix_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

Binary words omit the actual leading 1, with f for a zero bit and t for a
one bit. State vectors are columns and A_w=A_(last)...A_(first), so letters
act in reading order, with A_f=F and A_t=T. The shortcut map is
C(n)=n/2 for even n and C(n)=(3n+1)/2 for odd n.

## Proof

Properness on t^(2k) forces |delta|>1; otherwise
R(T^(2k)s)=|delta|^(qk)R(s) remains bounded. A reachable zero state is
also impossible: all of its binary extensions would have value zero.

The exact finite path is

    41,62,31,47,71,107,161,242,121,182,91,137,206,103,
    155,233,350,175,263,395,593,890,445,668,334,167.

Each adjacent pair is a shortcut step, and b(167)=b(41)tt. Therefore

    V(167)=|delta|^q V(41)>V(41),

contradicting weakness along the path. In two dimensions Cayley--Hamilton
with trace zero gives T^2=-det(T) I, proving the corollary. There is no
hypothesis on F and no required Gram expansion certificate. The path is
a finite integer witness, not a divergence statement.


## Standing and verification

Author-recorded proof, tier 0. No independent whole-statement verification is claimed.

Check the argument below and its stated boundary hypotheses. No computation is a premise.

## Roadmap

The stated result has no remaining mathematical gap. The construction of a
finite weak proper value remains open in the
[[research/models_computation/weak_proper_interpretations/_index|whole-target sketch]].
