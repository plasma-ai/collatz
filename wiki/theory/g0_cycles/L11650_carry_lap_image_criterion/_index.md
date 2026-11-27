---
name: theory/g0_cycles/L11650_carry_lap_image_criterion
desc: "A full modular image condition is equivalent to the existence of conductor-unit coefficients after arbitrary whole-lap carry adjustments."
tags: []
sources: []
id: L11650
statement: |
  Let w and f be positive exponent words with the same length K and total A. Set D=abs(2^A-3^K), let S,H be their extended prefixes normalized by S_0=H_0=0, and suppose the rational matrix M_(j,t)=2^S_(j-t), 0<=j,t<K, is nonsingular. Let L be the least common multiple of denominators of entries of M^(-1), and N=gcd(L,D). Fix integer carries c_j whose labels j-c_j permute the residues modulo K, and put b_j=3^c_j 2^H_(j-c_j). There are integer laps ell_j for which beta=M^(-1)(b_j(3^K/2^A)^ell_j)_j has every denominator coprime to D if and only if b modulo N belongs to the image of M modulo N. Reduction is defined since N is odd and M,b are dyadic with powers of three allowed in b. The laps can be chosen with every c_j+K ell_j nonnegative. No coefficient-sign claim is made. If the source is ordinarily admitted, D divides C(w), then N=D; the image condition necessarily implies D divides C(f).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:57:18Z
---

# theory/g0_cycles/L11650_carry_lap_image_criterion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11650_carry_lap_image_criterion/_proof|_proof]]: Exact argument and scope of L11650.

***

**Statement.** Let w and f be positive exponent words with the same length K and total A. Set D=abs(2^A-3^K), let S,H be their extended prefixes normalized by S_0=H_0=0, and suppose the rational matrix M_(j,t)=2^S_(j-t), 0<=j,t<K, is nonsingular. Let L be the least common multiple of denominators of entries of M^(-1), and N=gcd(L,D). Fix integer carries c_j whose labels j-c_j permute the residues modulo K, and put b_j=3^c_j 2^H_(j-c_j). There are integer laps ell_j for which beta=M^(-1)(b_j(3^K/2^A)^ell_j)_j has every denominator coprime to D if and only if b modulo N belongs to the image of M modulo N. Reduction is defined since N is odd and M,b are dyadic with powers of three allowed in b. The laps can be chosen with every c_j+K ell_j nonnegative. No coefficient-sign claim is made. If the source is ordinarily admitted, D divides C(w), then N=D; the image condition necessarily implies D divides C(f).

**Standing.** Author-recorded proof, tier 0.
The [[theory/g0_cycles/L11650_carry_lap_image_criterion/_proof|complete argument]] carries the stated scope.
No independent verification or Lean warrant is claimed.

**Scope.** This eliminates an unbounded exponent search after a modular phase witness. It supplies neither the target, the phase witness, coefficient positivity, nor ordinary coverage.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/evidence/_index|evidence contract]] separates exact certificate
replay from bounded discovery. It reads no scratch file or cached success.

## Roadmap

The statement is proved at author standing.
The [[research/g0_cycles/nonaffine_words/residue_lag_transport/_index|ordinary-source sketch]] records the remaining target
selection and original-rank obligations; it supplies no uniform coverage.
