---
name: theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction
desc: |
  A fixed nonlinear auxiliary polynomial has negative quadratic margin
  along the three-reset staircase, even after full coefficient division.
tags: []
sources: []
id: L3382
statement: |
  Set p=2/3, delta(3m+s)=3m(m+3)/2+s(m+2) for m in Z and 0<=s<3,
  H(y)=sum_(j>=0) p^delta(j)y^j, y_k=2p^k,
  D_k=3k(k+3)/2 and K_k=3k(k+5)/2.
  Compose three maps f_d(Y)=3^d(Y+1)/2^(d+1) at each d=2,...,k+1,
  writing their composition as (3^D_k Y+E_k)/2^K_k.
  Fix a nonzero P(y,w) in Z[y,w], of degrees a in y and b>=1 in w.
  Let A_k(Y)=2^(b K_k)3^(a k)P(y_k,-(3^D_k Y+E_k)/2^K_k),
  Whenever A_k is nonzero let G_k be its positive coefficient gcd and
  put Q_k=A_k/G_k. For all sufficiently large k both A_k and the value
  P(y_k,H(y_k)) are nonzero.
  Put V_k=b K_k+v2(P(y_k,H(y_k)))-v2(G_k).
  Then log2 G_k=O_P(k), log2 ||Q_k||_1=b log2(3) D_k+O_P(k),
  V_k=b K_k+O_P(k), and
  (V_k-log2 ||Q_k||_1)/b
  =-(3/2)(log2(3)-1)k^2+O_P(k).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:50:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/_proof|_proof]]: Two local series, exact reset conductors, and an invertible change of
binary-form variables control all content of a fixed auxiliary.

[[theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/evidence/_index|evidence/]]: Exact two-place valuations, full coefficient division, exceptional
zeros, and four positive-seed certificates from growing auxiliaries.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the binary and ternary valuations, ordinary height, and every prime's
contribution to coefficient content. [Exact finite evidence](evidence/_index.md)
checks the formulas and retains positive-seed certificates from growing
polynomial families. It does not prove an asymptotic rate for those families.

If one positive integer Y realizes the entire staircase, then
H(y_k)=-Y_k at its integer exits. Whenever the value is nonzero,

~~~text
v2(Q_k(Y))=V_k,
V_k<=b log2 Y+log2 ||Q_k||_1.
~~~

Thus the displayed bound obtained by shifting one fixed P eventually
becomes negative. The conclusion includes full coefficient division;
an omitted outside-prime gcd cannot repair this fixed-polynomial limit.

The quantifier fixes P, including its coefficients. It does not cover
polynomials whose coefficients or degrees vary with k, a varying
rational starting point, or every possible arithmetic certificate.
In particular, it does not disprove the growing nonlinear construction,
exclude the h=3 staircase, establish actual-chain U, or prove L527.

**Purpose.** The
[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|Thue-Morse budget]]
uses one polynomial and a squaring functional equation. Replacing that
squaring by the staircase's first-order q-difference shift does not
preserve its useful height-to-precision ratio. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|dimension-loss
argument]] therefore requires a growing family with a justified primitive
height bound, or a different actual-chain mechanism.

Finite exceptional evaluations are retained. For example,
P=(9y-8)(w-1) vanishes at y_2=8/9 for every w. The claim is eventual,
and the certificate inequality is never applied at a zero evaluation.

**Controls.** This is a limitation of a method on a specified word.
It excludes no cyclic control. The fixed original positive integer is
essential for using an unbounded family of certificate bounds. The
seed-seven affine root is retained in the evidence.

## Roadmap

The stated fixed-auxiliary shift obstruction along the three-reset staircase is closed at author standing (tier 0; no independent review or Lean formalization). Constructing a growing auxiliary family with a justified primitive height bound in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|the dimension-loss argument]] remains open.
