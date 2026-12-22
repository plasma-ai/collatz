---
name: theory/g2_divergence/L13900_integral_visitor_records
desc: |
  After fixed visitors meet on a path missing one, prime
  valuations of consecutive products generate the full
  integer lattice at all sufficiently late gaps other
  than two. On escape the same holds for the individual
  factors. One onset works for all moduli.
tags: []
sources:
- de Weger, Algorithms for Diophantine Equations, CWI Tract 65 (1989), Lemma 2.6
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)
id: L13900
statement: |
  Use positive odd x_0=u with odd outputs 2^g_t x_(t+1)=3x_t+1,
  G_t=sum_(j<t) g_j and D_t(u)=2^G_t (x_t-1)-3^t u.
  Assume L591(B), L13899 part 1 and the finite-place Subspace
  Theorem over number fields. Fix a finite set S of primes
  containing 2 and 3 and k>=1 distinct starts u prime to six,
  with one visit each at odd date n_u to the same odd z missing
  one. At every sufficiently late odd date i from z with next
  gap different from two, put t=i+n_u for each u. Use as rows
  the k products D_t(u) D_(t+1)(u). For each prime outside S
  take the column of its valuations in these rows. These columns
  generate Z^k. If z escapes, using both individual factors for
  each visitor as rows gives Z^(2k). The onset may depend on
  S and the fixed visits. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on:
- L591
- L13899
created: 2026-12-15T17:01:45Z
updated: 2026-12-15T17:01:45Z
---

# theory/g2_divergence/L13900_integral_visitor_records

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13900_integral_visitor_records/_proof|_proof]]: First bound every possible odd prime divisor of the index
using a short relation and a logarithm estimate at two.
Then exclude each fixed prime by two blocks of monomials.

***

**The same late dates give independence for every modulus.**

## Statement

Use positive odd $x_0=u$, odd outputs and clocks
$$
   2^{g_t}x_{t+1}=3x_t+1,\qquad
   G_t=\sum_{j<t}g_j,\qquad D_t(u)=2^{G_t}(x_t-1)-3^t u .
$$
Assume L591(B), L13899 part 1 and the finite-place Subspace Theorem
over number fields. Fix a finite prime set $S$ containing two and
three. Fix $k\ge1$ distinct positive starts $u$ prime to six, with
one visit each at odd date $n_u$ to a common odd $z$ missing one.

At an odd date $i$ from $z$ use $t=i+n_u$ for each visitor.
Take as the list $A_1,\ldots,A_d$ either

1. the $k$ products $D_t(u)D_{t+1}(u)$, or
2. on escape, the $2k$ individual factors $D_t(u),D_{t+1}(u)$.

At every sufficiently late $i$ with next gap different from two,
the columns $(v_p(A_j))_{1\le j\le d}$ for $p\notin S$ generate
$\mathbb Z^d$. Here $v_p$ is the exponent of $p$ in the absolute
value. The onset may depend on $S$, the visitors and their visits.

## What it says

For each visitor an integer combination of the columns gives one
at its product and zero at the others. Equivalently, for every
nonzero integer vector $c$, even one chosen at the observed date,
$$
     \gcd_{p\notin S}\left|\sum_{j=1}^d c_jv_p(A_j)\right|
                  =\gcd_{1\le j\le d}|c_j|.
$$
If the entries of $c$ are relatively prime, the product
$\prod_j A_j^{c_j}$ cannot have all its outside valuations
divisible by any integer greater than one.

## What it does not give

It need not be a single column that isolates a row. No bound is
given for the coefficients of the required combinations.
No dependence is forced along a path missing one. At a gap of two
$D_{t+1}=3D_t$, so all outside valuations of a product are even.

## What was on file and what is new

[[theory/g2_divergence/L13899_fixed_visitor_records/_index|L13899, part 1]]
gives independence modulo two. That alone allows an odd index
greater than one. Here the columns span over the integers.

## Standing

Author-recorded at tier 0.

**Dependency roles.** L13899 part 1 gives full rational rank by
reduction modulo two and supplies the two-block argument and its
polynomial elimination. For the bound on possible odd primes,
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(B)]]
supplies Yu's estimate as recorded in
[[../library/de_weger_1989_algorithms_diophantine_equations/lemma_2_6|de Weger, Lemma 2.6]]
over the rationals at two with auxiliary prime three. For each
fixed prime $\ell$,
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti, equation (1.1)]]
gives the first relation over the splitting field of $X^\ell-q$
for the nonzero series constant $q$, at all places over infinity,
two and three. The remaining applications use the rationals at those
three places as in L13899. The library checked both statements.
The proofs of the external theorems were not verified.

## How to verify

Check division toward zero in both numerator and denominator,
the cube-root field degree, the order of the height parameters
and the bound on every remaining coefficient. For each fixed
prime check the selected multiplicity on a cycle and the two
blocks of monomials on escape. Check that the same finite prime
set is used for rational rank and for bounding the odd primes.

## Roadmap

- [x] Bound the primes that can divide the index.
- [x] Exclude each fixed prime at sufficiently late eligible dates.
- [ ] Independent adversarial verification for tier 1.
- [ ] Force a failure of the spanning property on a supposed miss.
