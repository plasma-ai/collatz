---
name: research/g0_cycles/shared_integer_values/residual_shadows/rotation_and_zeros
desc: >-
  In-domain ramified rotation surplus, a complete zero-block multiplicity classification and the limits of normalization repairs.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# research/g0_cycles/shared_integer_values/residual_shadows/rotation_and_zeros

***

These arguments retain two failed stronger premises of the
[strict certificate sketch](_index.md). They do not refute either
strict supplier. The rotation counterexample is
[[theory/g0_cycles/L2516_rotated_upper_content_equality/_index|L2516]];
the zero-block classification is
[[theory/g0_cycles/L2517_zero_block_multiplicity/_index|L2517]].
Both have author standing.

## Rotating every phase does not remove ramified surplus

For the literal polynomial at phase r, direct cyclic transport gives

```text
2^e_r P_(r+1)=X P_r-F_0.
```

Over a field of characteristic prime to six, a common root of two
successive phase polynomials and F_+ must be three. This is a
same-root statement over a field. It does not identify the full
integer gcd of their resultants.

Take length 49 and exponent two everywhere except at zero-based
positions

```text
3,6,9,13,16,19,23,26,29,32,35,39,42,45,48,
```

where the exponent is one. This primitive word is already at a
permitted minimum-discrepancy cut, has total 83, and satisfies

```text
D=9432107227686415868059325,
min N_i=28323976263550147696125695,
min N_i-3D=27654580490900091947720>0,
g=5, v_5(D)=2,
gcd_r core Res(F_+,P_r)=25,
gcd_r core Res(F_-,P_r)=5,
C_pm=C_pm0=C_2=5.
```

All 49 phase resultants and the three repaired certificates are
recomputed exactly. The possible proper periods divide 49; neither
one nor seven is a period. The numerator recurrence retains
valuation one at five at every phase.

There is a structural reason for the excess. For monic integral F,P,
if a prime p satisfies p^2|F(a), p|F'(a) and p|P(a), then
p^2|Res(F,P). If P'(a) is a unit modulo p, lift a to b=a+pt with
P(b)=0 modulo p^2. Taylor's formula gives F(b)=0 modulo p^2;
division by X-b and resultant multiplicativity prove the claim.
If P'(a)=0 modulo p, both reductions share (X-a)^2. Sylvester
nullity at least two then gives the same determinant divisibility.

Here a=3,p=5, F_+ has degree fifty, and F_+(3)=-3D is divisible
by 25. Every phase therefore retains 25. The opposite anchor has
degree forty-eight and removes this particular surplus. Equality
using both rotated anchor families is not refuted by this example,
and no universal equality for that stronger observation is proved.

## Exact multiplicity for two zero blocks

Let A=(3,1,1) and B=(2,1). Their literal polynomials are
P_A=(X+4)^2 and P_B=X+4. Every concatenation therefore vanishes
at minus four. Number blocks j=0,...,s-1. Each block has exponent
sum twice its length minus one, so before block j the prefix
exponent sum minus twice its length is -j.

Differentiate the concatenation identity. Only B blocks contribute
at minus four. Their terms have two-adic valuations

```text
2K-j-4.
```

The last B block has uniquely least valuation. Thus, whenever a B
occurs, P'(-4) is nonzero and its valuation is
2K-j_last_B-4. The root is simple. If only A occurs, the root has
multiplicity exactly two: the remaining geometric factor at minus
four has ratio minus one half and is nonzero.

Every minimum-discrepancy cut lies at a block boundary. The mean
exponent lies between three halves and five thirds, whereas every
proper internal prefix of either block is strictly above the line
of that slope. No internal point can minimize the discrepancy.
Consequently the classification survives every permitted rotation.

The derivative identity is checked on all 510 binary block lists of
lengths one through eight. A separate near-critical test places
a A blocks and b B blocks by

```text
bit_j=floor((j+1)a/(a+b))-floor(ja/(a+b)),
(a,b)=(7+9t,10+13t), t=0,...,5,
```

and then performs actual normalization. Full integer certificates give:

| K | E | Floor of minimum y | g | C_pm | C_pm0 | C_2 |
| --- | --- | --- | --- | --- | --- | --- |
| 41 | 65 | 674 | 1 | 361 | 1 | 1 |
| 94 | 149 | 1882 | 7 | 7 | 7 | 7 |
| 147 | 233 | 3781 | 1 | 1 | 1 | 1 |
| 200 | 317 | 7207 | 1 | 1 | 1 | 1 |
| 253 | 401 | 15232 | 1 | 1 | 1 | 1 |
| 306 | 485 | 56045 | 1 | 1 | 1 | 1 |

Thus a simple exact dyadic root does not imply absence of finite-prime
surplus: the 41-state source retains 19^2 in C_pm. Its neutral
observation removes that surplus. No bound for the full paired
divisor follows just from the multiplicity classification.

## The broader normalization question

It remains open whether the only primitive normalized minimum-three
word with a double root at minus four is (3,1,1). The optional exact
search examines every permitted root of all 12625 primitive
minimum-three necklaces through length thirteen. It finds 62 rooted
zeros; only (3,1,1) is multiple. This is a finite statement.

A different constructor splices arbitrary simple zero blocks U,V,
solving the exact derivative cancellation

```text
(-4)^len(V) P_U'(-4)+2^E_U P_V'(-4)=0.
```

Equal odd derivative parts determine the required closing exponent.
With block length at most ten and the specified prefix-sum window
in the retained constructor, 9008 prefixes give 2521 raw constructed
words in the admissible total-count range. Forty-eight constructions
are primitive with minimum at least three. None retains its double
root at a permitted normalized cut. These count constructions,
not distinct cycles or independent trials.

For example, (2,1,3,1,2,2,1,1,1,4,1,2,1,1) is primitive with
minimum 15123965/3605639>3 and a double root at its displayed cut.
Its unique permitted cut starts at the exponent four, where P(-4)
equals 130023424. The direct witness is checked by the main entry
point; the optional producer replays the full search.

The unique-lowest-valuation argument for A/B does not extend to
general zero blocks solely from equality of their odd derivative
parts. A theorem coupling the closing exponents to normalization is
missing. Even such a theorem would address only this exact-root
mechanism; the finite-prime examples retain the separate divisor gap.
