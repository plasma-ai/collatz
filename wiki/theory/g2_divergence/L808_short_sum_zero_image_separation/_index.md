---
name: theory/g2_divergence/L808_short_sum_zero_image_separation
title: A short modular selector beyond the short sum-zero space
desc: |
  L808: at one actual low-collision r=8191 jump, the entire short
  sum-zero family has a deficient divided image and no full span
  below 2^(5r), although the whole kernel has an integral basis
  below 2^(3r), including two explicit escapes modulo23.
tags: []
sources: []
id: L808
statement: |
  Take the literal L803 signs a_0,...,a_24573, with r=8191, and
  change only a_24573 to its negative. Let F be this finite sign
  polynomial, M[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
  Lambda=ker_Z M and S0={Q in ker_Q M:Q(1)=0}. The modified
  prefix has the actual F_23 difference-complexity jump at
  N_1=16380 from8190 to8191, ranks rank_23 M=8191 and
  rank_23[M;ones]=8192, and complete signed score
  E_r<14630/250<r/10. Put
  G=(1-X^8144)(1+X^16+X^32+X^48). The parameter pairs retained
  in evidence/assets/parameters.json and the exact formula in the
  proof construct two integral Q_0,Q_1 of degree at most8192,
  each of height with20514bits, with Q_0(1)=7 modulo23 and
  Q_1(1)=21 modulo23. Together with XG,...,X^(r-1)G they are
  an integral basis of Lambda, of height below2^(3r). In contrast,
  S0 cap Z[X] has constant-coefficient image D Z, where the exact
  positive D retained in that asset has41016bits and exceeds2^(5r).
  The rational span of the entire sum-zero box of height2^(5r) is
  exactly XG Q[X]_(degree<=r-2), of dimension r-1, whereas S0
  has dimension r and is not K Q[X]_(degree<=r-1) for any K.
  For every q=XG S in this box, p=q/(1-X) is integral and
  ([pF]_(2r),p(1))=(558S(1),32576S(1)). Every exact combination
  of these divided inputs cancelling the first coordinate has
  zero evaluation at1. Thus the whole-box two-image construction
  cannot escape, while the displayed direct selectors do. This is
  a finite-window separation, not an unbounded source assertion.
status: proved
tier: 0
depends_on: [L803]
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T09:20:34Z
---

# A short modular selector beyond the short sum-zero space

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L808_short_sum_zero_image_separation/_proof|_proof]]: A last-symbol change leaves two integral quotient parameters.
Their complete congruence lattice has a short basis, although
its sum-zero line has a large first constant coefficient.

[[theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/_index|evidence/]]: Exact reconstruction of a complete quotient-plane lattice, its
two short escaping lifts, and the much larger sum-zero line.
The modified literal window's actual jump and complete signed
scan are checked, with small exhaustive and corruption controls.

***

**Standing.** Exact finite construction and author proof by Plasma AI,
tier0. The proof is in [_proof.md](_proof.md); the complete rerunnable
check is in [evidence/main.py](evidence/main.py). No independent
verification is recorded.

**Dependency roles.**
[[theory/g2_divergence/L803_actual_jump_height_separation/_index|L803
supplies the literal base word and its unchanged actual jump]]. The
present word changes its last base-window symbol, at24573. It is
different from L803's later first-failure continuation, whose change
is at24574. The new kernel, integral basis, sum-zero obstruction
and signed scan are checked on the modified word itself.

The signed score uses every i,k,R>=1 and sigma in{-1,1} with
a_(i+k+j)=sigma a_(i+j) for0<=j<R and i+k+R-1<=3r, with
E_r=max(7R-log_2(243/128)(i+k)). No formal degree jump replaces
the stated difference-complexity jump.

The construction meets height, full/untrapped rank and prime escape
at the same level. It also shows that a complete short sum-zero
space is a stronger supplier than the whole-kernel SM consumer
needs. Failure of a proposed sum-zero supplier can occur where
direct modular selection succeeds.

**How to verify.** From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L808_short_sum_zero_image_separation/evidence/main.py
```

The default checks the whole finite statement, including all kernel
equations and the exact two-dimensional parameter lattice. The
optional quick mode checks small algebraic controls and the actual
window qualifications, and expressly omits both height conclusions.

## Roadmap

The finite separation and same-level selector are complete at author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/short_image_selection/_index|short-image
sketch]] retains the source-uniform unbounded-level obligation. No
eventual counterexample, positive realizer exclusion, P5 or L528
solution follows from this one window.
