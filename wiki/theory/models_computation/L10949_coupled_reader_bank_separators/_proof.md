---
name: theory/models_computation/L10949_coupled_reader_bank_separators/_proof
desc: "Finite exact duals exclude three named extensions and every clock repair that preserves a specified boundary cone."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10949_coupled_reader_bank_separators/_proof

***

The source relation is
[[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500's ordinary G relation]],
and the retained rows are obtained from the first `mixed_height` record in
`L9501_gated_reader_cone_obstructions/evidence/assets/branching_cores.json`.
It has 339 sources. Replaying its exact nonnegative-column pruning deletes
original indices 1,4,5,9,32,36,87,90 and leaves 331. The checker retains
the original indices, not a replacement sample. The event flag, delay and Q
are those of
[[theory/models_computation/L10946_guarded_event_compression/_index|L10946's exact event compression]].

## Exact feature convention

Every affine two-register reader starts at (x,y)=(1,0) and a digit map with
six coefficients (a,b,c,d,e,f) sends (x,y) to (ax+by+e,cx+dy+f).
Coefficients are the low-to-high digits of the map code in radix 2 or 3.
Read canonical finite binary words, including their final high 1.

The full F1 bank has 8196 features per sign channel. For k=1,...,8192,
write k-1=2pair+out and pair=64c_0+c_1. Decode c_0,c_1 in radix 2 and
return coordinate out after reading u=floor(nu/128) LSB first. The other
four features, indexed 0,8193,8194,8195, are bitlength(u), 1,
v2(nu-s), and floor(v2(nu-s)/7). The channel gate is 1 on its own sign
and zero on the other. The global F1 index is 8196channel+k.

For a coefficient-two index J, write
J=channel*(2*729^2)+out*729^2+729c_0+c_1. Decode maps in radix 3.
L reads u LSB first; M reads u MSB first. LM(J,K) means L(J)M(K),
and MM(J,K) means M(J)M(K), with all channel gates retained.

For boundary bodies, replace u by oddpart(m) in this same definition.
F1 body identifiers 8193,8194,8195 all mean the channel constant 1;
they do not mean the old valuation functions. This normalization is part
of the definition. `util/event_model.py` is a scalar implementation.

The four specified cones are:

| Cone | Exact feature list | Domain |
| --- | --- | --- |
| A | All 16392 F1 features, plus the 5524 L indices in `assets/augmented_dual.json` | Original 331 rows |
| P | The 29338 names in `assets/product_data.json`, plus E and (1-E)(j+1) | Original 331 rows |
| E | The 4084 names in `assets/event_data.json` | Original 331 rows |
| B | The 528 body names in `assets/return_data.json` | The 117 complete Q returns in that file |

The E names encode E, (1-E)(j+1), E(j+1), or
E*2^(a*j)*body(u), a=0,...,14, for the specified 316 body identifiers.
They are finite natural readouts: count zero groups of seven, multiply a
scalar by 2^a at each group, then run the body and apply the regular gate.
MSB readers have LSB matrix representations by transposition and exchanging
the initial and final vectors. Products use tensor products.

## Exact certificates and mathematical implication

For rows i and columns f let Delta_(i,f)=f(source_i)-f(target_i).
Each retained dual has integer w_i>=0, at least one positive, and
sum_i w_i Delta_(i,f)<=0 for every listed column. Exact replays give:

| Cone | Positive support | Strictly negative / zero column prices |
| --- | --- | --- |
| A | 294 original rows | 10509 / 5883 for F1, 5524 / 0 for the additions |
| P | 137 original rows | 22228 / 7110 for the named bank; both extra gates price zero |
| E | 141 original rows | 3986 / 98 |
| B | 80 complete return paths | 345 / 183 |

The respective largest weight lengths are 502,633,402,210 decimal digits.
The P certificate is supported inside the 195 event-mode rows, but extends
by zeros to exactly the original 331-row subject. All 117 B rows are
complete literal paths: 99 originate at core flip sources; 18 are the
two-sign, j=0,...,8 whole-source families of L10946. The positive support
uses 67 of the first set and 13 of the second. Each row is one ordinary
positive path. The weighted union of paths is not asserted to be an orbit.

Any nonnegative combination of the columns has nonpositive weighted drop,
contradicting strict positivity on all rows. For a finite lexicographic
tuple its first coordinate has nonnegative drop on every row. The dual
forces it to tie on the positive support. The second coordinate is then
nonnegative on that support and also forced to tie. Induction over all
coordinates contradicts strictness on any supported row.

For the B consequence, strict lexicographic decrease on every D edge
implies strict decrease on every complete Q return. The preceding argument
depends only on the endpoint restrictions. It is therefore unaffected by
any clocks, delays or other choices away from Q. In particular, a clock
C^j initialized with the same seed at j=0 cannot repair a rank whose Q
restriction remains in this cone. New boundary bodies or new boundary
seeds changing that cone are not excluded.

## Original-bank scope control and full guards

The checker also replays the original 125-support dual for all 16392 F1
columns and the same-source negative-channel coefficient-two escape
0:(x+y+1,x+y+1), 1:(2x+y+1,x+y+1), output x. Its dual pairing is
strictly positive, yet it has 122 negative,127 positive,82 zero core drops.
At original row 314 it loses 157239691348807804 on
3660167731168513 -> 6948599677140223. Thus the F1 obstruction must not be
promoted to a coefficient-two obstruction. The added A bank is also only
the listed 5524 additions, not all 2125764 coefficient-two indices.

Every core source is checked against its actual seven shortcut steps,
the original lattice, canonical end and carry flush. The four paired
prefixes (B,R,C,t) are
(1,1,0,38),(1281,127,18,108),(15103,1,224,65),(16383,127,242,20),
with nu=16384v+B, G(nu)=128(243v+C)+R and positive canonical v=t mod 115.
The full arithmetic product has 28062 states,56124 digit edges and122
terminals; all are enumerated. This complete relation does not supply
paying invariant cones. No 639-row promotion, unrestricted binary-reader
barrier, or full native control conclusion follows from these partial-block
certificates. L10950 runs the complete native cycles for its whole-rank tests.
