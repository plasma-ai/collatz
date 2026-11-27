---
name: theory/g2_divergence/L10271_fullpd_conductor_price_barrier/_proof
title: Full-pd conductor collapse without logarithmic price gain — proof
desc: |
  Complete author proof with original-source accounting and explicit controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Full-pd conductor collapse without logarithmic price gain — proof

[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268 supplies the complete coupled conductor and least scalar]],
and [[theory/g2_divergence/L10269_changing_paid_tail_envelope/_index|L10269 supplies the all-column positive-cone price bound]].
The family below pays the whole original, not just the state at its cut.

## A finite original with a certified infinite full-pd label

For odd K>=3 put `e=2K`, `H=3e+2K+10`, and prescribe
`E^e C^K E C^H`, of length `J=e+K+1+H`. Write `(a_word,E_word)`
for its literal affine coefficients and `g=2^K-1`. Choose the unique
representative `0<z<g 2^J` satisfying

```
z = -E_word/a_word mod 2^J,
z = 2^e (4*3^(e-1))^(-1) mod g.
```

The first congruence fixes the entire parity word and v2(z)=e.
Because K is odd, g is coprime to 3, and the CRT inverses all exist.
At `T=e-1`, write `z_T=2v`, where `v=3^(e-1)(z/2^e)` is odd.
The actual first return is N=e+K, and `v2(3v-1)=K`.
The CRT congruence gives `4v=1 mod g`; hence
`gcd(4v-1,2^K-1)=g`, the maximal conductor of L10268.

The original floor holds through N+1. Along the initial E run the
multiplicative factor is at least 1; during the C run its smallest
factor is `3^e/2^(e+K)=(9/8)^K>1`. All additive deposits are
positive, and the next E also preserves the floor. Thus every one
of these prefixes is at least the same original z.

The full-pd label means
`3v2(z_(T+r))-2r <= 3v2(z_T)=3` for every r>=0.
Within the specified suffix, all depths are zero or one except
possibly its endpoint J. The formal offset satisfies
`E_word/2^J<2`: after the first C run a formal start at zero is
below 1, after E below 3/2, and further C steps keep it below 2.
Since z<g 2^J and a_word=3^(e+1),

```
z_J < g 3^(e+1)+2 < 2^K 3^(e+2).
```

For any future shifted three-map state from Y>=2,
`y_r<=(3/2)^rY`, whence

```
3v2(y_r)-2r <= 3log2(Y)+r log2(27/32) <= 3log2(Y).
```

At T the whole unspecified future from J is therefore bounded above by
`3K+5(e+2)-2(J-T)<=0`, using `3 log2(3)<5`.
This also covers the endpoint J. Thus T is truly full pd, independently
of the source's ultimate orbit. The specifically-three inequality
`27<32` certifies this counterexample family; it is not a divergence
exclusion and its five-map analogue is not asserted.

The fixed depth is one while `g=2^K-1` is unbounded. The construction
refutes only a depth-only bound with the stated finite floor. It does
not give a divergent source or a source with a permanent floor.

## Least scalar retirement and fully paid prices

Keep the original coordinate ray `(1,0)` before and after the return.
Its primitive precision is e, core is `z/2^e`, height is 1, and
Q=2^e. Set `m=3^e`, `D1=4v-1`, `rho=2^e/m=(4/9)^K`.
For its negative use p=-1, d=z/2^e in L10268. The gcd in the
earliest scalar is `gcd(D1,md-v)=gcd(D1,2v)=1`, and the full
return uses `gcd(g,2v)=1`. Thus the complete least scalars are
exactly mD1 and mg. Their ratio D1/g tends to infinity because
`v>=3^(2K-1)`.

The unique normalized row on `(T,e,e+1)` has exact endpoint and
column prices

```
(1+3rho)(10v-1)/(4v-1),
(10v-1+6rho v)/(4v-1),
```

respectively. These follow either from the row equations of L10268
or from the row below at j=1. Both tend to 5/2.

For any `1<=j<K`, use support `(T,e,e+j)` and coefficients

```
((6v-1)(2^j-1), -v(2^(j+1)-1), v).
```

Literal substitution gives F_0(z)=0 and
`F_1=mD1(2^j-1)(1,0)`. The output content is the whole scalar
`mD1(2^j-1)`; the coefficient-row gcd is `gcd(v,2^j-1)`.
Their simultaneous division leaves the normalized cost unchanged.
The last coefficient v is nonzero, so the actual endpoint e+j is paid.
Its exact normalized endpoint price is

```
(1+rho(2^(j+1)-1))
 *[(6v-1)(2^j-1)+2^(j+1)v]/[(4v-1)(2^j-1)].
```

With `j=floor(K/2)`, one has j tending to infinity and rho*2^j
tending to zero. This price tends to 2. Column price is no greater.
On the other hand, L10269 with C_T=0 gives
`|F_1(z)|<=z sum K_t|c_t|/2`. For F_1=sigma(1,0)
this says every normalized column price is at least 2; endpoint
price is at least column price. Both full-return odd-scalar infima
are thus squeezed to 2. No unproved assertion that a least-scalar
row is price-optimal is used.

Therefore both improvement ratios tend to 5/4, while D1/g tends
to infinity. A uniform inequality
`log(price improvement)>=c log(D1/g)-O(depth)`, c>0, is false.
Source-dependent constants and global DIV+H2 hypotheses remain
outside this refutation.

## Exact finite instances and controls

At K=3 the source is z=19176850265152, T=5, N=9, floor end 10,
word horizon 44 and terminal state 2385. Its surviving conductor is 7.
The coordinate ray's exact endpoint optimum continues using `(5,6,7)`
after column 9 is added: the gain is exactly 1, although the complete
scalar drops by 41606916200285. Column payment gains about 1.26051257.
These are finite exact optimizations, not the proof of the limiting claim.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|evidence reconstructs K=3,5,7,15,31,63, all source-floor and future-pd charges, both contents and the attaining finite rows]].
It enumerates full-window rational optima through K=31 and checks the
explicit K=63 row without a large enumeration. Every example keeps one
original throughout its calculation; the examples change originals
between K. Signed-three cycles and native-five comparisons survive.
