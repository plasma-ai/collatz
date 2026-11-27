---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/near_sources
desc: "Nineteen exact ordinary-sum rational controls isolate the missing unit difference coordinate and refute unconstrained primewise gluing."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/near_sources

***

## The tested relaxation

For a positive rational unit cycle of primitive word length 2t
and total 2a, write D=2^a-3^t and M=2^a+3^t. The retained
nineteen words have common reduced denominator d>1 dividing M,
gcd(d,D)=1, ordinary normalized S, and exact denominator d in
every U. They also satisfy all of these conditions:

* nonconstant H and source values at least one;
* |U_i|>=1, strengthened to |U_i|>=2 when H_i=0;
* an odd number of order crossings in one half period;
* 3|U_i|+1<2^H_i and alpha_i<H_i at every crossing.

The denominator is coprime to 6D. Thus these values are integral
at 2, at 3 and at every prime dividing D, and their exact literal
recurrences imply the inverse dyadic congruences. All these
properties coexist with nonordinary U and empty unit half cells.
They cannot replace joint ordinary closure of both source
coordinates. The statement concerns this particular relaxation,
not all possible consequences of source integrality.

The refutation of
[[theory/g0_cycles/L2132_near_source_primewise_selector/_index|L2132]]
uses a complete small example, of denominator 1753 and cell
(t,a)=(6,10). There S=(51,85,17,27,21,33), while

$$1753U=(-6235,3795,2355,4409,3745,4741).$$

The cycle is closed and its minimum exceeds one. The sole
half-period crossing has alpha=1,H=4 and
3|U|+1=20458/1753<16. Ordinary S, all these inequalities and
local inverse data therefore do not imply the missing ordinary U.

## Exact exclusion of the finite half cells

The nineteen words occupy twelve distinct half cells. Every one
is empty at forcing one. This conclusion can be checked without
enumerating all exponent compositions or importing a cycle-length
bound from the literature.

If an ordinary positive length-t unit cycle of total a has minimum
n, multiplication of its literal recurrences gives

$$2^a=\prod_{i<t}(3+1/y_i)\le(3+1/n)^t.$$

Let B be the least positive integer with

$$(3B+1)^t<2^aB^t.$$

Then n<B. Testing every odd start below B for exactly t accelerated
steps and checking both closure and total exponent excludes the
entire cell. All comparisons and orbit steps use exact integers.

| t | a | B |
|---:|---:|---:|
| 6 | 10 | 6 |
| 9 | 15 | 6 |
| 11 | 18 | 10 |
| 13 | 21 | 16 |
| 18 | 30 | 6 |
| 21 | 35 | 6 |
| 22 | 35 | 81 |
| 24 | 39 | 12 |
| 29 | 46 | 387 |
| 32 | 53 | 7 |
| 36 | 58 | 19 |
| 41 | 65 | 1193 |

Every displayed scan has no hit. For t<=11 the evidence also
enumerates all positive exponent compositions independently.
The cells (t,2t), t=1,2,3,5, retain their repeated fixed point 1
as positive calibrations. These are finite cell exclusions; no
extrapolation to an unbounded source class is made.

## Separate prime solutions need not be compatible

The denominator-1753 control has D=295=5*59 and

```text
alpha=(1,4,1,2,1,1), H=(4,4,1,1,1,1),
c=(243,162,864,576,768,512).
```

Among its 79 legal closed q there are 24 with N(q)=0 modulo 5
and four with N(q)=0 modulo 59, but none solving both. Explicit
solutions are q=(0,0,0,0,0,0), N=3125 for the first prime and
q=(1,2,0,0,0,1), N=4366 for the second. They give different
literal targets, with starts 625/59 and 37/5. The whole half-cell
exclusion proves there can be no common solution.

CRT applies to unrestricted residue choices of an integer. It
does not assert that two subsets of the finite legal-word set
intersect. L2132 refutes precisely that attempted gluing step
under the displayed relaxation. Multiplying the source by d
makes S and U ordinary at forcing d, and gcd(d,D)=1 leaves
the empty target condition unchanged. Hence allowing changed
forcing does not repair it either.

## What this failure does and does not establish

The conductors D and M are coprime, but their coprimality does
not prohibit a nonlinear arithmetic argument using the actual
ordinary unit source. Nor does a finite family establish statistical
independence of source residues. The controls lose ordinary unit
U; they cannot refute a selection theorem that consumes it.

The failed link is separate-prime legal solubility implying one
joint legal choice. A repair needs a compatibility theorem using
full ordinary unit closure, or a different direct construction.
No such theorem is established here. The exact source words and
their recomputation are retained in the [evidence](evidence/_index.md).
