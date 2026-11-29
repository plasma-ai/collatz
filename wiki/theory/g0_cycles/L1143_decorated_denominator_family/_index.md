---
name: theory/g0_cycles/L1143_decorated_denominator_family
desc: "A primitive two-period decoration gives nonintegral rational cycles with large numerator divisors and sublinear forcing-height cost."
tags: []
sources: []
id: L1143
statement: |
  Let a base odd-gap word e=(e_0,...,e_(b-1)) have positive entries,
  sum a, e_(b-1)>=2 and X=2^a>Y=3^b. Write c for its numerator.
  For coprime p,s>=2 set d=2ps, mark beta_(2j)=1 iff p divides j
  and beta_(2j+1)=1 iff s divides j, and replace the last gap
  in base block j by e_(b-1)+beta_(j+1)-beta_j.
  The resulting binary word W is primitive of type (ad,bd).
  With F_j=X^j-Y^j and L=lcm(F_(2p),F_(2s)), its reduced
  denominator q_W satisfies 1<q_W and q_W divides L, while
  G=F_d/L divides rho(W) and G>F_d X^(-2p-2s).
  For fixed base, scaling its rational cycle by q_W yields
  an integer 3x+q_W cycle of binary height at most
  2a(p+s)+O_base(1), whereas its odd count is 2bps.
status: proved
tier: 0
lean: Collatz.L1143.claim
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L1143_decorated_denominator_family

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1143_decorated_denominator_family/_proof|_proof]]: A primitive two-period decoration gives nonintegral rational cycles with large numerator divisors and sublinear forcing-height cost.

[[theory/g0_cycles/L1143_decorated_denominator_family/evidence/_index|evidence/]]: Exact executable checks for L1143, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
The exact argument is in [_proof.md](_proof.md). The declaration named in
the `lean:` field, `Collatz.L1143.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent mathematical review is claimed, so the tier stays as recorded.



## Evidence

Exact checks cover all 820 permitted small base/decorating choices with 2<=a<=9 and (p,s) in {(2,3),(3,2),(3,4),(4,3)}, and the bases (5,3), (8,5), (65,41), (485,306) at (2,3). The infinite conclusions use the proof. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1143_decorated_denominator_family/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
