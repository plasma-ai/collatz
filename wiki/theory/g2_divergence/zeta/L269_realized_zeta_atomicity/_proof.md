---
name: theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_proof
title: Proof of L269 (realized-zeta atomicity with determinant packaging)
desc: |
  Proof of L269: rotation and power stability of realization from
  the L268 criterion (via R(V^m) d(V) = R(V) d(V^m)), the log-zeta
  word count and Mobius recovery of the atoms (corrected display),
  the depth-certified products, the cycle-half reformulation, and
  the determinant identity det(I - B_c) = truncated zeta^{-1} by
  the cycle-block Leibniz route and by exp-log (Bowen-Lanford).
tags: []
sources: []
created: 2026-07-23T23:12:15Z
updated: 2026-10-07T20:12:43Z
---

# Proof of L269 (realized-zeta atomicity with determinant packaging)

***

Throughout, conventions are those of
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]], whose
chi-completeness theorem is the input this proof consumes: fix an odd
integer c != 0 and the Syracuse-form map
T_c(x) = (3x + c)/2^{v2(3x + c)} on odd integers. A word
W = (a_1, ..., a_r) of positive integers has shape (r, E) with
E = a_1 + ... + a_r, partial sums A_0 = 0, A_i = a_1 + ... + a_i,

    d(W) = 2^E - 3^r,
    R(W) = SUM_{i=0}^{r-1} 3^{r-1-i} 2^{A_i},

and W is *realized* iff some positive odd x traces a T_c-cycle with
exact per-step valuations a_1, ..., a_r. By L268(a) this holds iff
sign(d(W)) = sign(c) and |d(W)| divides |c| R(W) -- equivalently iff
x(W) := c R(W)/d(W) is a (positive odd) integer, and then x(W) is
the realizing value at the marked position. L268(a) also proves the
rotation identity 2^{a_1} R(sigma W) = 3 R(W) + d(W), where sigma
rotates the first letter to the back.

## 1. Atomicity: realization lives on primitive necklaces

**Lemma 1 (rotation stability).** W is realized iff sigma W is
realized, and the realizing values are the successive elements of
one orbit.

*Proof.* This is part of L268(a): under the divisibility, every
rotation value x_j = c R(sigma^j W)/d(W) is a positive odd integer
and T_c steps x_j to x_{j+1} with valuation a_{j+1}, closing after r
steps. Note d(sigma W) = d(W) (shape is rotation-invariant), and the
rotation identity gives 2^{a_1} R(sigma W) = 3 R(W) + d(W), so
c R(sigma W)/d(W) = (3 x(W) + c)/2^{a_1} is an integer iff x(W) is
(2^{a_1} and 3 are units for the divisibility by the odd |d|, and
the sector sign is shape-invariant). QED.

**Lemma 2 (power stability).** For any word V of shape (r0, E0) and
any m >= 1,

    R(V^m) d(V) = R(V) d(V^m).

Consequently V^m is realized iff V is realized, and then
x(V^m) = x(V): powers of a word are realized by the *same* orbit.

*Proof.* Write A_i for the partial sums of V. The partial sums of
V^m are A_{i + t r0} = A_i + t E0 for 0 <= i < r0, 0 <= t < m.
Grouping the defining sum of R(V^m) by t:

    R(V^m) = SUM_{t=0}^{m-1} SUM_{i=0}^{r0-1}
             3^{m r0 - 1 - i - t r0} 2^{A_i + t E0}
           = SUM_{t=0}^{m-1} 3^{(m-1-t) r0} 2^{t E0}
             SUM_{i=0}^{r0-1} 3^{r0-1-i} 2^{A_i}
           = R(V) * (2^{m E0} - 3^{m r0}) / (2^{E0} - 3^{r0})

by the geometric sum SUM_t x^t y^{m-1-t} = (x^m - y^m)/(x - y) with
x = 2^{E0}, y = 3^{r0}. That is the displayed identity. It gives
c R(V^m)/d(V^m) = c R(V)/d(V) as rational numbers, so one is an
integer iff the other is; and sign(d(V^m)) = sign(d(V)) since
2^{E0} > 3^{r0} iff 2^{m E0} > 3^{m r0}. By L268(a), realization of
each is equivalent to integrality of that common value in the right
sector. QED.

By Lemmas 1 and 2, realization is a property of the *primitive
necklace*: the rotation class of the primitive root (every word is
V^m for a unique primitive V, up to rotation of V, with
m | gcd(r, E)). Call the primitive realized necklaces the **atoms**;
each atom N has a well-defined shape (r(N), E(N)). The realization
zeta

    zeta_c^real(u, z) = PROD_{N atom} (1 - u^{r(N)} z^{E(N)})^{-1}

is therefore a well-defined formal product: its index set depends
only on the realized census, and each realized word contributes to
exactly one factor's ray.

## 2. Census bookkeeping: log-zeta and Mobius recovery

**Lemma 3 (word count along rays).** For every (r, E),

    N_words(r, E) = SUM_{N atom, (r, E) = m (r(N), E(N))} r(N).

*Proof.* A realized word of shape (r, E) is V^m for a unique
primitive realized V of shape (r/m, E/m) with m | gcd(r, E) (unique
factorization of words into primitive roots, plus Lemmas 1-2 to see
that V ranges exactly over atom representatives). Fixing the atom of
V, the distinct words V^m obtained from the r0 = r/m rotations of V
are pairwise distinct -- V^m has least period r0, so two rotations
of V^m agree iff the rotation amount agrees mod r0. So each atom on
the ray contributes exactly r0 words. QED.

**Part (a), log-zeta form.** Expanding -log(1 - u^{r0} z^{E0}) as
SUM_{m >= 1} u^{m r0} z^{m E0} / m,

    [u^r z^E] log zeta_c^real
      = SUM_{N on the ray, m (r0, E0) = (r, E)} 1/m
      = SUM_{N on the ray} r0 / r = N_words(r, E)/r

by Lemma 3. So N_words(r, E) = r [u^r z^E] log zeta_c^real.

**Part (a), Mobius inversion.** Fix a ray: a primitive vector
(a, b) = (r, E)/gcd(r, E) -- all shapes on the ray are (na, nb),
n >= 1. Put g(n) = na * prim(na, nb) and f(n) = N_words(na, nb). An
atom of shape (n0 a, n0 b) contributes r0 = n0 a to f(n) for every
multiple n = m n0, and there are prim(n0 a, n0 b) such atoms, so
Lemma 3 reads f(n) = SUM_{n0 | n} g(n0). One-variable Mobius
inversion on the divisor lattice gives
g(n) = SUM_{m | n} mu(m) f(n/m). At the shape (r, E) = (na, nb) the
divisors m of n are exactly the common divisors of r and E, so this
is, for every (r, E),

    r * prim(r, E) = SUM_{m | gcd(r, E)} mu(m) N_words(r/m, E/m).

This is the corrected display; the spurious variant with an extra
factor (r/m) inside the sum is false already at (r, E) = (2, 2),
c = -1, where it yields 1 instead of 0 (the evidence carries this
mutation check).

**Determination both ways.** The zeta determines all N_words (via
log), hence all prim(r, E) (via Mobius), hence the atom multiset
(prim(r, E) is exactly the number of atoms at shape (r, E));
conversely the atom multiset is the index set of the defining
product. So distinct atom multisets give distinct zetas and the
census and the zeta determine each other. This proves part (a).

## 3. Part (b): the depth-certified products

The census recorded on
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]] (its
"what the census certifies" section; certified data, re-derived at
reduced depth by the evidence here) states: for c = -1 the atoms
with r <= 26 are exactly (1), (1, 2), (1, 1, 1, 2, 1, 1, 4); for
c = +1 the only atom with r <= 26 is (2); for c = +5 the atoms with
r <= 8 are exactly (2), (3), (1, 1, 3), (1, 2, 2) -- note TWO atoms
of shape (3, 5), whence the square in the product. By part (a) the
zeta restricted to cells with r <= depth equals the product over the
atoms seen to that depth:

    zeta_{-1}^real = [(1 - u z)(1 - u^2 z^3)(1 - u^7 z^{11})]^{-1}
                                                  (cells r <= 26),
    zeta_{+1}^real = (1 - u z^2)^{-1}             (cells r <= 26),
    zeta_{+5}^real = [(1 - u z^2)(1 - u z^3)(1 - u^3 z^5)^2]^{-1}
                                                  (cells r <= 8).

These displays are exact identities of the recorded data -- and
nothing more: atoms of larger depth would add factors invisible at
these cells (truncation error is structural, L268(b)(i)).

## 4. Part (c): the cycle half as a zeta identity

The trivial positive cycle of T_{+1} is {1} with word (2) (from 1:
3 + 1 = 4 = 2^2, back to 1), an atom of shape (1, 2). Suppose
zeta_{+1}^real = (1 - u z^2)^{-1} identically. By part (a) the atom
multiset is then exactly {(2)}, so by Lemmas 1-2 every realized word
is a rotation of a power of (2) = the word (2)^m itself, realized by
x((2)^m) = x((2)) = 1 * R((2))/d((2)) = 1/1 = 1: the only positive
cycle is the trivial one, since by L268(a) every positive cycle
realizes its word and is the orbit of that word's realizing value.
Conversely, if the trivial cycle is the only positive cycle, the
realized words are exactly the words it traces -- the powers (2)^m
-- so the atom multiset is {(2)} and the identity holds on every
cell. This proves part (c) in the Syracuse frame; restriction to odd
values is a bijection between cycles of the standard (or shortcut)
Collatz map on positive integers and Syracuse cycles, so the left
side is the usual cycle half of the conjecture.

## 5. Part (d): determinant packaging

Fix a depth R* and let A* be the set of atoms with r(N) <= R*. The
automaton B_c has, for each atom N of shape (r0, E0), the r0 states
(N, 0), ..., (N, r0 - 1), and the single edge
(N, i) -> (N, i + 1 mod r0) with weight u z^{letter_i(N)} (letters
read around a fixed representative; a different representative
relabels states and permutes nothing that follows). B_c is a direct
sum of weighted cycles, one per atom.

**Route 1 (cycle-block Leibniz).** det(I - B_c) factors over the
blocks. For one cycle block of length n with edge weights
w_1, ..., w_n: if n = 1 the edge is a self-loop on the diagonal,
I - C is the 1 x 1 matrix (1 - w_1), and det(I - C) = 1 - w_1; if
n >= 2 the Leibniz expansion of det(I - C) has exactly two
nonvanishing permutations -- the identity (product of diagonal 1s)
and the full n-cycle (sign (-1)^{n-1}, entries -w_i) -- giving
1 + (-1)^{n-1} PROD (-w_i) = 1 - w_1 ... w_n. The block of atom N
has weight product u^{r0} z^{E0}, so

    det(I - B_c) = PROD_{N in A*} (1 - u^{r(N)} z^{E(N)}),

which is exactly the inverse of the zeta truncated to the atoms of
depth <= R*. Exact, for any atom set.

**Trace identity.** A closed walk of length n from a state on the
cycle of atom N exists iff r0 | n (the unique outgoing edge forces
the walk around the cycle), and its weight is
(u^{r0} z^{E0})^{n/r0}. Each of the r0 states of N contributes one
such walk, so

    tr(B_c^n) = SUM_{N in A*, r(N) | n} r(N) *
                u^n z^{n E(N)/r(N)}.

For n <= R* every atom on a ray through (n, E) has r0 <= n <= R*,
so by Lemma 3 the z-coefficients are exactly the census counts:
[u^n z^E] tr(B_c^n) = N_words(n, E) for all E. (For n > R* the
trace misses precisely the atoms deeper than R* -- structural
truncation again.)

**Route 2 (exp-log / Bowen-Lanford).** As formal power series,

    -log det(I - B_c) = SUM_{N in A*} -log(1 - u^{r0} z^{E0})
      = SUM_{N} SUM_{m >= 1} (u^{r0} z^{E0})^m / m
      = SUM_{n >= 1} tr(B_c^n)/n,

regrouping by n = m r0 and using the trace formula. Exponentiating,
exp(-SUM_n tr(B_c^n)/n) = det(I - B_c) coefficientwise -- the finite
Bowen-Lanford identity. The evidence additionally recomputes
det(I - B_c) by a third, algebraically independent route (Newton's
identities: power sums p_i = tr(B_c^i) to elementary symmetric
functions e_k in exact rationals, det(I - B_c) =
SUM_k (-1)^k e_k), and checks all three against the part-(b)
products at the certified depths. This proves part (d); the
instantiated displays at depths 26/26/8 inherit exactly the census
certification of part (b).

## 6. Fences

- Parts (a), (c), (d) are proved for all shapes, all depths, and all
  odd c != 0. Part (b) and its determinant instantiations are
  depth-certified identities of recorded census data (r <= 26 twins,
  r <= 8 control) -- base-case coverage, never evidence toward an
  infinite statement.
- Nothing here excludes any cycle: part (c) is an exact
  reformulation of the cycle half, not progress on its truth; part
  (d) is finite exact linear algebra over the recorded atoms -- no
  operator, infinite or analytic, is constructed (the prospect of
  one is assessed, and priced, on the door page).
