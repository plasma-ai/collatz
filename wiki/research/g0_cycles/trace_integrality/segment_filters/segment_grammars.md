---
name: research/g0_cycles/trace_integrality/segment_filters/segment_grammars
desc: "Uniform cores admit full-mode descent; mixed cores and background grammars retain their exact scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/segment_grammars

***

## Uniform and mixed segment constructions

### Uniform cores: full support repaired, rank retained

Work with polynomial defects

```text
F_P(Y)=(4-Y)rho_P(Y)-(2^s-Y^l).
```

They obey the same concatenation law with powers of Y replacing powers of
3, and `F_2=0`. For `P=1^r 2^4`,

```text
F_P(Y)=2Y^4 (Y^r-2^r)/(Y-2).
```

For `K<A<2K`, every factor in this denominator is a unit in B: its nonzero
roots have modulus two, whereas roots of `Y^K-2^A` have modulus
`2^(A/K)>2`. Also `4-Y` is a unit because `A<2K`.

If each identical core P is replaced by Q and remaining letters 2 are left
free, set `Gamma=F_Q/F_P`. The cyclic cocycle gives

```text
rho_v = Gamma rho_e,
V = Gamma W,
H = Gamma C
```

in the full algebra. The last equality follows because `Y-3` is a unit over
Q when D is nonzero. This is valid even when rho_e is a zero divisor.

The moves are:

| r | Q | Gamma(3) |
| --- | --- | --- |
| 3 | 1311311 | 175/81 |
| 4 | 11131311 | 121/81 |
| 5 | 111214111 | 121/81 |

Their scalar denominators are powers of three, so the centered substitution theorem transfers every
target prime power from the actual integer source. Exact coefficient
domination in `u=x-b>=0` proves strict maximum decrease, including the free
tail positions. The target is nonfixed and has primitive period at most the
original K. Consequently the uniform-core descent has an explicit
full-algebra support proof. It excludes these words for a *least* ordinary
source; it does not assert that the class contains no positive rational or
changed-forcing cycles.

`evidence/util/segment_checks.py` recomputes the three rational functions and all
coefficient inequalities, then checks twelve positive-density fixtures at
their least integer forcing. Every literal state, rank and support check
passes. The proof, not that finite sample, covers singular source modes.

### Mixed cores: scalar descent proved; general support open

For `P_r=2^7 1^r`, r=4,5,6, use respectively

```text
Q_4=11131311222,
Q_5=111214111222,
Q_6=1112222111222.
```

All have the common centered ratio `3267/16384`. Exact domination proves
maximum decrease for the local moves and free twos; The scalar theorem gives integer
admission. The whole-word replay passes on thirty
positive-density mixed fixtures: literal integrality, original rank and
rational support all hold. All thirty sources happen to be regular.

The rational functions `F_Q/F_P` for the different cores need not coincide
merely because they coincide at Y=3. No universal singular-support theorem
for this mixed family is proved here. It is a scalar descent family and a
finite signed-support success, with that missing input explicitly retained.

### Background centers: the named first tests and full-mode denominators

For the mechanical backgrounds B of count pairs
`(2,3),(5,8),(12,19),(41,65)`, use

```text
c=rho_B(3)/(2^sum(B)-3^len(B)).
```

The first test uses cores C in `{2,22,3}`, P=CB, and source word
`P B P B B`. Enumerate every Q obtained from P by moving one unit of
exponent from one position to another, and replace both copies of P.
The denominator certificate includes the center denominator, not just the
ratio denominator. One negative-density fixture is omitted. All eleven
positive fixtures have descending admitted candidates, and the best in each
passes full support. Candidate/descent counts are:

| Background | Core | Candidates | Descents |
| --- | --- | ---: | ---: |
| (2,3) | 22 | 9 | 1 |
| (2,3) | 3 | 4 | 2 |
| (5,8) | 2 | 20 | 1 |
| (5,8) | 22 | 30 | 4 |
| (5,8) | 3 | 20 | 7 |
| (12,19) | 2 | 96 | 3 |
| (12,19) | 22 | 117 | 11 |
| (12,19) | 3 | 96 | 37 |
| (41,65) | 2 | 1025 | 11 |
| (41,65) | 22 | 1092 | 34 |
| (41,65) | 3 | 1025 | 376 |

There is a symbolic support certificate for these identical-core grammars.
Put `Delta_B=2^a-Y^k`, `R_B=rho_B(Y)`, and

```text
Phi_C = Delta_B rho_C - R_B(2^sum(C)-Y^len(C)).
```

The background B is free. The denominator for P=CB differs from Phi_C
only by a power of Y. If a primitive irreducible factor f divides
`Y^K-2^A`, then f must be monic and
`|f(0)|=2^(A deg(f)/K)`. Hence its constant term is a power of two and its
degree fixes the only possible density. Zero roots cannot occur.

Exact factorization of the twelve Phi_C gives:

* For C=2, the relevant nonzero factors have constant-term densities
  `3/2,14/9,30/19`, all below `log_2 3`; the (2,3) case has no such factor.
* C=22 adds only `Y+4`, whose possible density is two.
* For C=3 the remaining primitive factors have leading coefficient three,
  so cannot divide a monic integer binomial.

Thus each Phi_C is a unit throughout the ordinary strip
`log_2 3<A/K<2`. Delta_B is also a unit when the total density differs
from B, as it does with these inserted cores. The same full cocycle argument
gives `Gamma=Phi_Q/Phi_P` for identical P blocks and free B blocks.

This proves support availability for that grammar; it does not prove that a
descending Q with safe scalar denominators exists for every source or every
arrangement. The finite rank checks above are not replaced by the support
lemma. Replays: `evidence/util/backgrounds.py`, `evidence/util/background_support.py`.
