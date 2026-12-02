---
name: theory/g2_divergence/L13540_neighbouring_row_repair_criterion/evidence
desc: |
  Exact checks for the criterion of neighbouring rows: the polynomial
  of a word and the valuation of its value on real orbits, the pinning
  of pairs of given contact, the constants of the three rectangles at
  every order with integer floors, the index of the pinned lattice
  against a least common multiple on every word of length 12, and the
  control with one even letter.
tags: []
sources: []
created: 2026-12-02T11:55:00Z
updated: 2026-12-02T11:57:52Z
---

# theory/g2_divergence/L13540_neighbouring_row_repair_criterion/evidence

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|..]]

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13540_neighbouring_row_repair_criterion/evidence/main.py

Exit status 0 means every check passed. Everything is exact: integers
and fractions, with $\log_23$ replaced by the two rational bounds of
check 3. With `--quick` check 5 takes the degree $h=4$ only.

**What the run checks.**

1. **The polynomial of a word**, on 44 real orbits with clocks from 40
   to 200 and cell lengths from 2 to 11: the identity
   $F(x)=3^d\sum_j3^j(2/3)^{p_j}$; the valuation of $Z+F(x)$, which is
   the position of the first even term at or after $T$; and the sum of
   the coefficients of $F$.
2. **Pinning.** For integer pairs of degree at most $k$ and contact
   $M$ with $dM\le T$, taken as an integer basis of the contact
   conditions on those orbits, $3^{dk}(P+ZQ)(x)$ is an integer
   divisible by $2^{dM}$.
3. **The logarithm.** $2^{15849}<3^{10000}<2^{15850}$.
4. **The three rectangles, at every order.** With integer floors for
   the degrees: the lower bound for the dimension of the rows is
   positive at every order, and at the last order it is above
   $0.087m$ in rectangle I and above 248 in rectangle II; the pinning
   margin exceeds the height, the bound on $Z$ and the reserve at
   every pair of equal or consecutive orders; the comparison of
   section 4 of the proof holds; and the numbers of roots are at most
   170 and 3. The same for the guarded rows of rectangle I.
5. **The index of clause (f).** For each of the 4096 words of length
   12, with $d=2$, $M=6$ and $h=3,4,5$: the carries are integers; an
   integer basis of the pinned pairs is computed; and the gcd of the
   values $A^hQ(x)$ on it equals the least common multiple of the
   orders of the two columns of carries modulo the columns of the
   Hankel matrix, with 0 for an infinite order. The index is 0 in 3483
   of the 12288 cases, 1 in 1430 and larger in 7375.
6. **One even letter.** At $d=3$, $M=12$, $h=8$: the two pairs of the
   proof's control have contact at least 12 and degree 8, their
   determinant is $AX^{M+j}(AX-B)$ up to sign, and
   $\kappa=B^j+A^j$.

**What the run cannot show.** The claim holds for every large $T$,
with a bound that is not computed. The run checks the identities at
small sizes and the constants exactly. It does not test the open
estimate of clause (d).
