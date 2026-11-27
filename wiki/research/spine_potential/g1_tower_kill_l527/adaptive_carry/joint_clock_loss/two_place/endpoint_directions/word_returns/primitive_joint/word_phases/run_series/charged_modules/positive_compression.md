---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_compression
desc: "Positive compressed pencils avoid source roots; radical and isotropic selection pay their full binary price, and one-volume bounds have a determinant ceiling."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:41:08Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_compression

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

The single-volume ceiling and positive-pencil consumer are [[theory/g1_tower/L12066_single_volume_compression_ceiling/_index|L12066]].

To avoid selecting polynomials that vanish at the source, take a common
sparse Hankel section whose two coefficient matrices are positive definite.
After one positive common power of two clears every denominator, write

    H(M)=M A+B,             A,B positive definite integer matrices.

For every full-row-rank integer matrix C with k rows,

    P_C(M)=det(C H(M) C^t)

has degree k and strictly positive coefficients. Both compressed
coefficient matrices are positive definite; diagonalizing their positive
generalized eigenvalues gives det(CBC^t) product_i(1+lambda_i M),
with all lambda_i>0. Thus P_C cannot vanish at any positive source.
For k<n this is a genuine new determinant, unlike the square row
operations rejected in the square-operation argument in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/polynomial_modules|the operator analysis]]. Divide its full coefficient gcd
and reprice its original-source fixed divisor as before.

The first real-place selector reduces the Gram matrix A+B, then
retains one or two reduced rows, also testing pairwise row sums and
differences. Exact Gram congruences and positivity are checked after
reduction. No numerical LLL quality guarantee is consumed.

| word | ambient size | full positive determinant bound | best compressed bound |
|---|---:|---:|---:|
| ladder | 6 | 14.636 | 5.889 |
| ladder | 10 | 42.792 | 5.889 |
| Thue--Morse error | 6 | -18.829 | 2.304 |
| Thue--Morse error | 10 | -67.769 | 2.304 |
| square root | 6 | -40.221 | -0.358 |

The square-root size-10 common section is not found within the supplied
51-run prefix; this is a finite search limitation, not an asymptotic
nonexistence claim. The selected size-6 indices are [0,2,5,8,13,21].
The displayed compression gives valid source-positive polynomials but
no growing margin on either irregular input.

### First binary repair: the full radical pays too much

Let the full source class be rho modulo 2^K. A lattice Lambda of
row vectors can force every compressed entry to be 2^V-divisible
by imposing

    c H(rho) == 0 (mod 2^V),
    c (2^K A) == 0 (mod 2^V).                            (19)

Compute its complete integer kernel by Hermite normal form, checking
the unimodular transformation and both congruences. Reduce its real
Gram matrix and compress by one or two rows. All entries are divisible
on the entire source class, so a k-row determinant keeps kV before
its full coefficient content is removed.

Five levels were tested on each size-6 ladder, Thue--Morse and
square-root section. Every paid selected bound is negative. The least
negative are about -15.276, -6.358 and -6.358 respectively. The lattice
eventually gains n index bits for one extra valuation bit: once the
finite 2-primary invariants of this fixed full-rank linear system are
passed, Lambda_(V+1)=2 Lambda_V. Its real squared norm then costs two
bits per bit of promised valuation. Increasing V alone cannot repair
that regime; scalar multiplication also disappears in primitive reduction.

### Second binary repair: isotropic sublattices

The radical condition (19) is stronger than needed. Instead require
only that the pairings of retained vectors vanish. Starting at the
common entry valuation, at each bit choose a totally isotropic binary
subspace for BOTH scaled pairings H(rho) and 2^K A. Its integer
preimage has index 2^(n-d), where d is the chosen subspace dimension.
The new Gram matrices are checked to acquire the next binary bit.
Real Gram reduction changes only the integer basis of this lattice.

This more economical repair was executed, not merely proposed. Its
size-6 tests perform 78, 94 and 145 successive binary lifts on the ladder, Thue--Morse and
square-root inputs. Most later steps retain dimension 3 rather than
the radical's dimension 0, paying about three index bits per new
valuation bit. Three levels per word were fully repriced:

- Ladder: best paid bounds 11.749, 11.749 and 12.034, with nonzero
  linear polynomials; an extra exact-divisor bit is recorded separately.
- Thue--Morse: 1.804, 0.804 and 1.804, with degree 2. The exact
  bound of the selected polynomials is 2.304, not a growing gain.
- Square root: -1.535, -0.535 and -1.358. None closes even this
  finite positive-margin objective.

The selection of isotropic subspaces is greedy, not a proved optimum.
These results refute a free saving from this tested implementation;
they do not refute all choices of isotropic subspaces or compressions.

### A precise limit of the single-covolume argument

There is a proved obstruction to replacing the missing shape estimate
by an averaged lattice-volume bound. Let J be an integer basis for
any full-rank row lattice, and assume every entry of
J H(M) J^t is divisible by 2^V throughout the source class. Put
G=A+B and D=abs(det J). Minkowski's cube argument gives a nonzero
c in that lattice with

    c G c^t <= n (det G)^(1/n) D^(2/n).

Because cAc^t and cBc^t are positive, their sum is exactly the raw
linear coefficient height. This would give the margin

    Delta = V - [log2 det G+2 log2 D]/n - log2 n.          (20)

Let P=det H, let g be its full content, and let nu(P/g) be its exact
source-class divisor. Entrywise divisibility and the determinant identity
give

    2^(nV) divides D^2 P(M) on the whole class.

All coefficients of P are positive, so H(P)=P(1)=det G. It follows,
with the odd content included rather than discarded, that

    Delta <= [nu(P/g)-log2 H(P/g)]/n - log2 n.             (21)

For example, the exact integer check is

    2^(nV) H(P/g) <= 2^nu(P/g) det(G) D^2.

It passed at all fifteen radical-test levels. The derivation applies
also to every isotropic lattice satisfying the same pairwise divisibility,
not only to the stronger radical construction.

**Standing:** the positive-compression consumer, (19), the isotropic
lift, and (20)-(21) are proved. The hypothesis that the single-volume
Minkowski consumer can improve the original positive determinant's
margin is false by (21). This does not bound individual short vectors
or the shapes of lower-dimensional compressions; the observed modest
improvements in the irregular finite tests are consistent with it.
The remaining input would have to control this shape from the actual
word, not infer it from rank or determinant alone.


A further comparison applies to every positive compressed polynomial,
including individually selected minors: [[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070]]
bounds its price by the best positive affine source-class price plus
less than two bits per degree. It does not forbid an actual-word
estimate for either family. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/compression_tests|bounded exhaustive and growing-coordinate tests]]
record their complete charges and finite scope. Signed polynomials
with justified integer-only nonvanishing lie outside this comparison.
