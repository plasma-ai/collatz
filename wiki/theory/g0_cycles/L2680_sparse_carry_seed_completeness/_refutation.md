---
name: theory/g0_cycles/L2680_sparse_carry_seed_completeness/_refutation
desc: "A complete 27-target counterexample to the stated seed union, with an explicit three-term repair and exact seam."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2680_sparse_carry_seed_completeness/_refutation

***

Take

```text
w=(1,1,1,2,2,1,1,2,1,2,2,1,1,1,2,1,1,4,2,3),
d=62167915=499*124585,
t=10, a=16, D=6487=13*499, M=124585.
```

For a positive word v put rho(v)=sum_j 3^(len(v)-1-j)2^(sum_(i<j)v_i).
The source values are x_i=d*rho(rotation_i(w))/(D*M). Direct exact
substitution gives 20 distinct ordinary positive odd values, all source
transitions, and closure. Their minimum is 600776357>9d. The height is
nonconstant and gcd(d,x_0,...,x_19)=1. At cut zero,

```text
S=4899554295, U=-93343439,
P=2403105428, Q=2496448867.
```

Target integrality is 13 dividing N(q), since D/gcd(D,d)=13. The retained
finite check constructs every target in two ways. First it enumerates every
legal periodic q in the strip. Second it enumerates all binomial(15,9)=5005
positive half words v of total 16, retains D dividing d*rho(v), and lifts
each word by q_i=q_0+sum_(j<i)(v_j-alpha_j), with every allowed q_0. The two
sets of normalized initial values and heights agree and have cardinality 27.
The latter enumeration proves no target is omitted by height pruning.

At each of the ten cuts, take the actual phase of each of these 27 targets.
No value lies in the translated-fold or ternary-split sets. For the remaining
family, put T={0} union {plus or minus 2^b*3^c: 2^b*3^c<S}. For each source
endpoint V and target value R, test V-R in T+T. All tests fail. An independent
enumeration forms the complete pair-sum set and checks its intersection with
the required corrections; it is empty at every cut. Fold enumeration needs
only b<=bit_length(S)+1: since |U|<S, larger moduli have z_b(U)=|U| and
nonzero translates lie outside the interior. Ternary enumeration is finite
because 3 is coprime to every 2^b, so an integral split requires 3^c|S.

These exhaustive finite sets and their comparison are essential computational
premises, checked by the shared
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|exact evidence entry point]].
The input word and witness are retained in its assets; no discovery log is
used. The all-zero and all-H height words also fail the conductor test.

The three-term repair is

```text
k_0=2^10*3^10-2^9*3^3-2*3^15=31754538,
R_0=P-k_0=2371350890,
q=(1,0,0,0,0,2,2,2,0,1),
v=(1,1,1,1,4,1,1,2,2,2),
R=(2371350890,1809597125,2745479645,4149303425,6255039095,
   4706821300,7184567780,10901187500,2059514635,3120355910,
   2371350890).
```

Here N(q)=247442, D*R_0=d*N(q), and every phase has valuation q_i. All three
monomials have size below S. The exact carry from the oriented source path
satisfies

```text
2^alpha_i*k_(i+1)=3*k_i+d*(2^ell_i-2^q_i),
k_t=k_0-U_0=125097977.
```

Thus the target closes while the oriented source exchanges its endpoints.
Within the stated monomial bound, three is the minimum number of such
summands needed by this architecture, allowing either source path and all
cuts. This proves no uniform three-term coverage theorem. Even increasing
each summand bound to 2^j*S for j=1,4,16,64 gives no two-term hit; this
finite extension is not an unbounded S-unit exclusion.

Finally the unit-normalized coordinates are S/d=39327/499 and
U/d=-187061/124585, and N(q) mod D=936. Neither ordinary unit conductor
premise holds and this target is not a unit target. The example cannot
refute the full ordinary unit-source implication. It is also not least at
forcing d, since the shorter targets just exhibited exist.
