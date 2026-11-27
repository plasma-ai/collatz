---
name: theory/g0_cycles/L2435_integer_cell_closure/cells
desc: "Canonical full-clock coordinates, exact rank-cell separations, and long rational anchor gaps delimit the finite closure criterion."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2435_integer_cell_closure/cells

For a positive odd-unit word set A_j=sum_(i<j)a_i and choose the
cyclic origin minimizing K A_j-jA. Put

\[
 L_j=A_j-\lfloor jA/K\rfloor,\quad
 s_j=\lfloor(j+1)A/K\rfloor-\lfloor jA/K\rfloor,\quad
 c_j=2^{L_j}x_j.
\]

All L_j are nonnegative. The exact rows are
2^(s_j)c_(j+1)=3c_j+2^(L_j); every original state and equation is
recoverable. When gcd(A,K)=1, only L_0 is zero. Write
Lambda=A log2-K log3. Positive forcing gives

\[
 \log(c_j/c_0)=\{jA/K\}\log2+E_j-j\Lambda/K,
 \quad E_j=\sum_{i<j}\log(1+1/(3x_i)),\quad E_K=\Lambda.
\]

The difference of the two error terms between any distinct phases
has absolute value less than Lambda. If 0<Lambda<=log2/K and
gcd(A,K)=1, the distinct phase grid is spaced by 1/K. Thus c_j has
strict rank order jA modulo K and lies in [C,2C), C=c_0. These
hypotheses supply a convenient domain for the closure criterion; the
criterion itself only assumes its displayed exact rows, band and order.
Outside this domain neither a K-point rank rotation nor that band
is inferred without a separate argument.

At a fixed clock, different contexts can name the same residue cell.
Count their union, merging identical residues, before testing capacity.
For a single-cut rank assignment there is a complete greedy algorithm:
in increasing rank choose the least member of the next cell strictly
above the previous choice, starting at least C. A feasible assignment
exists exactly when the final choice is below 2C. Every other feasible
assignment dominates these choices by induction. This test still omits
all relations between distinct backward cuts.

## Exact separations

The retained inputs in the shared evidence are positive rational
sources. They distinguish relaxations and supply no ordinary countercycle.

At (K,A)=(41,65), ell=4, the word

```text
3,3,2,2,1,1,1,6,1,2,2,1,2,2,1,1,2,1,2,1,1,
2,1,3,1,1,1,2,2,1,1,1,2,1,1,1,1,1,1,2,1
```

has R=7 and 38155<C<38156. Every clock class has enough distinct
integer cells; the top class has seven phases and capacity twelve.
The greedy rank assignment nevertheless fails. Independent capacities
therefore do not imply rank feasibility.

At (K,A)=(17,27), take

```text
4,2,1,1,1,2,2,1,2,1,1,2,1,2,1,2,1
```

Here C=2036307121/5077565 and
L=(0,3,3,3,2,2,2,2,2,2,2,1,1,1,1,1,1). At ell=2 the single-cut
greedy last value is 716<2C, but the simultaneous constraints force
phase 9 to at least 628 while its upper endpoint is 602. Thus B_2
is empty. At ell=1 the following vector and its predecessor both
belong to B_0:

```text
407,632,440,664,476,716,508,412,644,460,692,490,410,634,446,670,482
421,584,440,632,476,676,548,428,612,460,652,546,422,594,446,642,542
```

They differ, so finite-cut feasibility by itself does not imply
ordinary closure. No singleton anchor is asserted for this example;
it does not refute an inference with an additional anchor hypothesis.

## Long anchor gaps

For w=(A-K+1,1^(K-1)), R=A-K and
L_0=0, L_j=R-floor(jR/K) for 1<=j<K. Put B=C/2^R. At the least
ell with 2*3^ell>=B, if ell>0 then 2*3^ell<3B. Only the top
two clock levels can satisfy the modulus anchor condition. When
1/2<R/K<2/3 their phases lie in {1,2,3}, so G>=K-2.
Exact examples give:

| K | A | ell | Anchors | G |
| --- | --- | --- | --- | --- |
| 41 | 65 | 4 | 1,2,3 | 39 |
| 306 | 485 | 6 | 1,2,3 | 304 |
| 15601 | 24727 | 9 | 1 | 15601 |

This is an obstruction to a raw gap bound from real guards. It says
nothing against a bound conditioned on ordinary closure or on nonempty
strengthened finite-cut sets.
