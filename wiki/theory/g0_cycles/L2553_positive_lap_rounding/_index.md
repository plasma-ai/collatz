---
name: theory/g0_cycles/L2553_positive_lap_rounding
desc: "A strict inverse-matrix bound rounds arbitrary phase labels to positive source windows and repairs actual affine locality."
tags: []
sources: []
id: L2553
statement: |
  Let m>=3 be odd, b a nonzero odd integer, w a positive exponent word
  of length K and sum A, and d a positive common divisor of K,A.
  Put k=K/d, a=A/d, and
  F_(j,r)=sum_(ell=0)^(d-1) 2^(a*ell+S(j-r-ell*k)), 0<=j,r<k,
  where S is the extended source prefix. Assume F is invertible.
  Let u be a positive exponent word of length k and sum a, v=u^d,
  and assume the conductor of its actual mx+b cycle divides that
  of w. Fix any permutation p of 0,...,k-1. For a positive rational
  vector t, set Z=F*t and
  kappa=max_r sum_j abs((F^(-1))_(r,j))*Z_j/t_r,
  eta=max(2^a/m^k,m^k/2^a). If eta<(1+1/kappa)^2, there exist
  periodic integer carries c_(j+k)=c_j with j-c_j=p_j modulo k,
  and positive rational coefficients B_(r+ell*k)=2^(a*ell)*b_r,
  such that sum_s B_s 2^S(j-s)=m^c_j 2^H(j-c_j) for every j.
  A nonnegative rational split adding one positive atom at a shift
  at most 2K-1 preserves these windows and gives dyadic affine
  coefficients whose incident equations and full state close.
  No initial coefficient-local inverse image, crossing bound or
  same-period rank decrease is assumed or concluded. If w is
  primitive and d>1, the target primitive period is strictly smaller.
status: proved
tier: 0
depends_on: [L2544]
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# theory/g0_cycles/L2553_positive_lap_rounding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2553_positive_lap_rounding/_proof|_proof]]: Independent geometric rounding enters the positive cone; an admitted conductor then supplies a dyadic affine split.

***

**Standing.** Author-recorded proof, tier 0. The [_proof.md](_proof.md)
constructs the carry lifts and positive coefficients, then applies
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|the finite-lap dyadic repair]]
to the already admitted target. No uniform target-existence theorem is
claimed.

**Conventions.** The source prefix is extended by S(j+K)=S(j)+A.
The target prefix of v=u^d satisfies H(j+k)=H(j)+a. Phase labels are
residues of j-c_j. All conductors are reduced positive denominators
of the actual literal cycles with the stated forcing b. The source
may be rational or have negative phases. Invertibility of F is explicit;
it holds for the reduced fold at coprime counts, but not for every
primitive full matrix.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/main.py --only lifts`.
It rounds all35 reduced (5,8) words with two label orders on the retained
fifteen-phase source. A multiplier-five example starts with a signed,
nonlocal inverse image, yields strictly positive nonlocal coefficients,
and then closes a dyadic affine projection. Its crossing exceeds twelve,
showing why no crossing bound is concluded.

## Roadmap

The conditional construction is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps|correlated lift construction]]
also succeeds on an eight-phase matrix outside this sufficient bound.
A changed admitted target and a rank guard still have to be supplied on
a least hypothetical ordinary source.
