---
name: evertse_1984_sums_of_s_units/theorem_1
title: "Theorem 1: finitely many nondegenerate admissible solutions"
desc: |
  Over a number field K with a finite place set S containing the infinite
  places, and for c > 0, 0 <= d < 1, only finitely many (c, d, S)-admissible
  projective points satisfy x_0 + ... + x_n = 0 with no proper nonempty
  subsum vanishing; the S-unit case is c = 1, d = 0. Qualitative as printed (no
  count, no height bound); ineffective by its proof method, Schlickewei's p-adic
  Thue–Siegel–Roth–Schmidt theorem, which the paper names on page 225 without
  any effectivity remark.
tags: []
sources: []
created: 2026-09-09T15:11:17Z
updated: 2026-10-30T12:19:35Z
---

# Theorem 1: finitely many nondegenerate admissible solutions

[[evertse_1984_sums_of_s_units/_index|Source digest]]

***

## Statement

Setting (pages 225–227). K is an algebraic number field of degree D; a prime
on K is an equivalence class of nontrivial valuations, S_∞ the set of the
infinite ones, and ‖·‖_v the valuation at v normalized so that the product
formula ∏_v ‖α‖_v = 1 holds (display (1)). For a finite set S of primes
enclosing S_∞, an S-unit is an element α of K with ‖α‖_v = 1 and an
S-integer one with ‖α‖_v ≤ 1, for every prime v outside S (page 226 prints
"v ∈ S" in both clauses; the admissibility condition (6), the "Clearly"
sentence on page 227 and every later use run the standard v ∉ S). For
x = (x_0, ..., x_n) in K^{n+1},
‖x‖ = max_{k, j} |σ_j(x_k)| over the embeddings σ_j of K in C (display
(2)); for a projective point X = (x_0 : ... : x_n) in P^n(K),
H(X) = ∏_v max(‖x_0‖_v, ..., ‖x_n‖_v) (display (3)). X is
(c, d, S)-admissible if its homogeneous coordinates can be chosen such that

    (i)  all x_k are S-integers, and
    (ii) ∏_{v∈S} ∏_{k=0}^{n} ‖x_k‖_v ≤ c · H(X)^d.                 (6)

"Clearly, the homogeneous coordinates of (1, 0, S)-admissible projective
points can be chosen to be all S-units" (page 227).

Theorem 1 (page 227), as printed: Let c, d be constants with c > 0,
0 ≤ d < 1, let S be a finite set of primes on K enclosing S_∞ and let n be a
positive integer. Then there are only finitely many (c, d, S)-admissible
projective points X = (x_0 : x_1 : ... : x_n) in P^n(K) satisfying

    x_0 + x_1 + ... + x_n = 0                                        (7)

but

    x_{i_0} + x_{i_1} + ... + x_{i_s} ≠ 0                            (8)

for each proper, non-empty subset {i_0, i_1, ..., i_s} of {0, 1, ..., n}.

The S-unit case consumed by the corpus is c = 1, d = 0: a point whose
coordinates are all S-units is (1, 0, S)-admissible, since the product
formula gives ∏_{v∈S} ‖x_k‖_v = 1 for each S-unit coordinate (this converse
of the printed "Clearly" sentence is a one-line consequence of display (1),
not a printed clause). So only finitely many projective points with S-unit
coordinates have vanishing sum and no vanishing proper subsum.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and the
definitions it uses were read clause by clause on the page images of pages
226–227 of the Numdam copy. The printed proof (§3, pages 234–235) derives
Theorem 1 from Theorem 2 (page 228), the Roth-strength lower bound
(∏_k ∏_{v∈S} ‖x_k‖_v) ∏_{v∈T} ‖x_0 + ... + x_n‖_v ≥
C (∏_{v∈T} max_k ‖x_k‖_v) ‖x‖^{-ε} for x in O_K^{n+1} with no vanishing
subsum, whose constant C the print asserts to exist, depending only on ε, S, K,
n, with no effectivity clause; §2 (pages 230–234) derives Theorem 2 from
Schlickewei's p-adic Thue–Siegel–Roth–Schmidt theorem (Theorem 4, page 231), the
lineage that makes the finiteness ineffective — the paper declares the method on
page 225 and never prints the word. Neither derivation was checked. The
statement bounds neither the number of solutions nor their heights; the
proof ends in H(X)^{(1−d)/2} ≤ c_14/c_18 (page 235), whose constant
inherits Theorem 2's asserted one, so no explicit height bound is printed.

Cautions for a consumer. S must contain the infinite primes. The finiteness
is of projective points, so a consumer needs its own scaling pin (L580 uses
the constant coordinate −1) or a projective-invariant readout. Condition (8)
ranges over all proper nonempty subsets including singletons, so every
coordinate is nonzero. Fixed coefficients are not in the statement; a
consumer absorbs them into S, or into the group in the weighted formulation
of [[evertse_gyory_1988_weighted_unit_equations/theorem_1|Evertse–Győry
1988]], whose page 330 attributes that weighted finiteness to this paper.
The conclusion is qualitative: no count, no height bound, no onset. The
count-uniform successors are Evertse–Győry 1988 (Theorem 1, not explicit)
and [[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Evertse–Schlickewei–Schmidt
2002]] (explicit).

[[../wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]] consumes
exactly this S-unit case over K = Q, with S = {∞, 2, 3} ∪ {p : p | m·m'} for
its four-term hop sum and the place set of {2, 3, m_0, m_W} for its
endpoint-only bridge sum; its proof page audits (8) by parity and the strict
valuation ladder and pins the scaling by the coordinate −1. Its paraphrase
omits the printed requirement that S contain the infinite places; leg (a)
lists ∞, leg (b) names its place set by finite primes only, and adjoining ∞
changes nothing.

[[../wiki/theory/g1_tower/L3582_binary_cost_lookahead_barrier/_index|L3582 uses a projective-invariant ternary valuation]] on a minimal vanishing
subsum. For each fixed digit-count bound its possible projective ratios are
finite, which bounds the multiplier exponents qualitatively. The later
separated-block calculation supplies the binary-cost obstruction. No uniform
constant as the digit-count bound grows is consumed.

[[../wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|The resonant-source norm argument]]
uses this same published S-unit case over Q(sqrt(-11)). Its six-term
equation excludes every proper subsum and recovers the three integer
parameters from projective ratios. A second application uses a minimal
subsum containing both conjugate source values; a fixed number of
deposits gives bounded relation length. Both conclusions are qualitative,
and neither application requires a uniform constant as length grows.
The applications are author-recorded; the source read status above is
unchanged.

[[../wiki/theory/g1_tower/L13138_coherent_source_gain_gaps/_index|The coherent-source gain theorem]]
uses a different minimal subsum containing two nearby path endpoints.
At fixed endpoint separation its relation length and prime set are fixed;
complex convergence then forces equality of the endpoints. The conclusion
is non-syndeticity of fixed-threshold useful gains, not finiteness or a
bound for independent growing windows. It consumes the same published
premise at the read scope recorded here.
