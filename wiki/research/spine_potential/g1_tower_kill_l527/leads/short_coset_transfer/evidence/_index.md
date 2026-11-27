---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence
desc: Exact Padé, released-order residue minima, periodic residuals, local divisors, and cyclic-control tests.
tags: []
sources: []
created: 2026-10-26T14:35:58Z
updated: 2026-10-26T22:15:00Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence/main.py
```

The default run reproduces all three [2n-1/n] tables at n=1,...,8,
the alternating two-ladder construction at n=1,...,4, the first 512
determinant-defined bits and their declared word counts, and the three
constant-bank reset controls through index 16. The optional --quick
uses n=1,2, the first 100 bits, and decimation depths 1,2; it does not
verify the larger table rows.

The transport checks also reconstruct the alternating-tape counterexample
with valuation 39 and height 21; the single-bit ternary normalization at
n=2,4,6,8; the variable-window formulas; and the grid m=n+1,...,3n at
n=4,6,8. The one-bit defect ranks and central determinant gcds are checked
at these three orders. The quick mode reduces these new order lists to
n=4. Exact finite witnesses also check the sparse-support transport and
the integer comparison 2^435>3^274. They are not premises of its infinite
irrationality proof.

The bordered checks independently form rational Hankel determinants and
both evaluated borders. They check the coupled recurrence and four cross
identities at s=1,2,3 and n=1,...,6, and separate coefficient content
from full pair content at n=4,6,8. For alternating and binary tapes they
solve every window n+1<=m<=10n+4 at these three orders, checking the
original cancellation equations and exact bank errors. The quantitative
tail bound of L3435 is strictly below each reported finite maximum,
which certifies the displayed maximum over all m>=n+1 at each fixed n.
This is not a bound over all orders. Quick mode uses n=4 for the tables
and n=1,2 for the border identities.

The local-word checks compare the integer condensation recurrence with
direct rational determinants, enumerate all 2^(2n-1) adjacent words at
n=4,6,8, and test every corner word of width r<=n at those orders. They
reproduce the coprime counts and sharp lower divisors. The two endpoint
identities are checked through n=16. Quick mode uses n=4 for the word
enumerations and stops the endpoint test at n=8. These finite tests are
not premises of the symbolic proofs in L3435 or L3436.

The full run also checks ternary decimations and the six stated
polynomial-relation shapes over F_3 for both beta and b on their
512-term prefixes. Quick mode omits those relation checks. Full column
rank excludes only the stated bounded shapes, not all algebraic or
functional relations.

The released-order checks rebuild the three actual pairs of orders
n-2,n-1,n at m=4n for alternating and deterministic binary tapes, at
n=4,6,8,10,12,16. They certify exact weighted character minima with
integral Hermite and Gauss witnesses, verify the original cancellation
equations and bank congruences, and check the exact minor valuations.
The same-index controls use each actual complete (E,U,Omega), and the
four kernel-shortest cases are checked explicitly. The finite periodic
index product identities are also replayed. Quick mode uses n=4.
Both modes enumerate every nonsingular two-square matrix with entries
-2,...,2 and nonzero first-coordinate character, comparing the exact
minimum rule with all coefficient pairs in [-12,12]^2. Both also check
the m=3,n=2 nonexhaustion witness against all sixteen modified prefixes.

The periodic checks reconstruct the residual integers through n=64,
verifying J_n=1 and the adjacent cross-gcd product at each order.
Polynomial determinants and residuals are reconstructed through n=16;
their gcd, reduced resultant, and homogeneous specialization at (2,3)
are checked exactly. Direct rational coefficient cofactors verify the
V_n divisor for both parities at n=2,3,4,5,6,7,8,10,12,16. Direct
finite-field determinants verify the first joint zero at 2d+1 for
all primes 5<=ell<=71, where d is computed independently as the order
of (2/3)^8. Quick mode uses residual orders through 8, polynomial
orders through 4, cofactor orders 2,3,4, and primes through 19. These
finite coprimality tests do not establish J_n=1 for every order.

The Gaussian repair checks reconstruct the eighteen full-content cases
N=2,3,4,6,8,12, m=N+1,2N,3N. They check the original-bank errors,
the complete evaluated gcds, and the actual image character minima.
The observed five-power base is tested only on that grid. Unequal
degrees use maximum degree N=3,4,6,8, smaller degree in
{0,1,floor(N/2),N-1,N}, both orders, and m=N+1,2N,3N. All 102 cases
include exact cancellation and a bound for the complete omitted
dyadic tail. Quadratic same-bank polynomials use N=1,2,3,4,6,8 and
m=N+1,2N,3N,4N, giving 23 distinct cases. Their full primitive content,
residue-root exclusion and exact errors are checked. For each of the
three constant-bank controls, the first three canonical RREF nullspace
vectors give the nine tested nonzero polynomials; all vanish at bank
one. The control kernel has dimension six, so this is not an
enumeration of the whole kernel.

Quick mode reduces these grids to full-content N=2,3, unequal maximum
degree N=3, and quadratic N=1,2, retaining all nine controls. The
option --repairs-only runs this block separately; without it the
default includes every block. The implementation is util/repairs.py;
no scratch output is read. These tests reject specific finite
improvements and supply no asymptotic obstruction.

Arithmetic is exact: Python integers and fractions, python-flint
rational matrices and matrices over F_3, plus the shared tools.Checker.
All inputs are formulas in main.py and its helpers under util/. The
code solves the cancellation systems, removes the full integer content,
and checks each pair against the original reset recurrence at a
precision exceeding its predicted error valuation. The fixed-window
table uses 4096 bits; the two-ladder case uses its predicted valuation
plus one. Variable windows and borders use larger adaptive precisions
as needed. A nonzero error residue certifies the exact valuation, since
all omitted reset terms are divisible by the modulus. No cached file
or private path is read.

Expected runtime is a few minutes for the full check on an ordinary
development machine. Every failed obligation exits nonzero, including
under python -O. The script writes no files and ends with ALL CHECKS PASS
only after the declared checks.

These observations concern these explicit finite approximants. They
prove neither irrationality nor failure of all later approximants.
The all-order geometric, arithmetic, determinant, and character proofs
are on L3430--L3442; they do not depend on this experiment. The exact
input formulas and witnesses are reconstructed from the retained code;
no disposable output or saved success banner is required.
