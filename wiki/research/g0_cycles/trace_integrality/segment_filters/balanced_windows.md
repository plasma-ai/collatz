---
name: research/g0_cycles/trace_integrality/segment_filters/balanced_windows
desc: "Balanced zero windows supply admitted binomials, exclude paired tails two through four for a least ordinary source, and permit period decrease."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/balanced_windows

***

## A source-derived binomial supplier

For an integer n, let c_i count virtual zeros in the n positions starting
at i, with cyclic wrap. Suppose:

```text
c_i is r or r+1 for every i;
there are no two zeros separated by n modulo K.
```

Set `j=2n-2r-1` and take, up to powers-of-two normalization and a cyclic
shift,

```text
F(Y)=(Y^n+2^j)/3.
```

Since each virtual letter is 0 or 2,

```text
U_(i+n)/U_i = 2^(2(n-c_i)).
```

The two summands in FU differ by one power of two. Their sum is three times
a power of two, so division by three gives powers at every coordinate.
At a virtual zero, the count must drop from r+1 to r unless another zero
enters at distance n. The distance exclusion prevents the latter case and
gives target letter one. At a virtual two, the count changes by at most one
and the target letter is positive. Thus the construction is literal.

If five divides D, the sufficient admission condition is

```text
(-2)^n+2^j = 0 mod 5,
equivalently n+2r = 1 mod 4.
```

If five does not divide D, no such condition is needed. The denominator
three is always a unit modulo D. These facts prove full prime-power
admission from the source; they are not a target test imposed afterward.
The positive-filter rank theorem gives strict rank when n is not plus or minus one modulo K.

For a positive source the window counts cannot be constant at an integer r
in this construction: the underlying nonempty proper zero set would then
be invariant under the shift n, contradicting the no-distance-n condition.
Thus the use of both counts above causes no omitted constant-count case.

### The tails-{2,3,4} theorem

For tails 2,3,4, the zero gaps are 4,5,6. Every seven-position window has
one or two zeros, and there is no zero distance seven. Choose `n=7,r=1`;
the admission congruence is satisfied. With a shift and power normalization
this is exactly

```text
Gamma=(Y^7+2048)/(64Y^2(Y+2)),
1122 -> 1221,   11222 -> 21212,   112222 -> 221122.
```

The only positive primitive source in this shape for which the shift is
adjacent modulo K is K=6, the single tail-four block. Its target is a
rotation, so do not assert strict descent there for arbitrary forcing.
At ordinary forcing that source would start at `221/59`, and is not an
integer source. The possible single tail-three block K=5 starts at
`283/13`, also noninteger at ordinary forcing. A tail-two block and the
two-block K=8 case have negative D; K=7 is not a sum of allowed block
lengths. Larger positive primitive cases have nonadjacent shift seven.

Therefore a least nontrivial positive ordinary source cannot have only
tails {2,3,4}. The proof is independent of count gcd and retains full
singular support. It is stronger than the tail-{2,3} exclusion for two tail types,
while arbitrary shape and longer-tail coverage remain open.

### Exact first tests, including a genuine primitive-period decrease

`evidence/util/virtual_binomial.py` verifies the virtual forcing and cofactor identities,
every binomial forcing row, literalness, actual admission and original rank.
It searches all n=2,...,K-2 on twelve fixed primitive positive-density
fixtures. No separate-mode calculation replaces these full-vector checks.

For the retained E=25 source with tails `(2,3,3,4,4)`, the full-safe choices
include:

| n | r | j | Target rank |
| ---: | ---: | ---: | --- |
| 7 | 1 | 11 | (26,1932658114991) |
| 13 | 2 | 21 | (13,1752036199439) |
| 19 | 3 | 31 | (26,1932658114991) |

The original rank is `(26,2186371203503)`. At n=13 the native 26-letter
target repeats the primitive word

```text
(2,1,1,2,2,1,2,2,1,2,1,2,2).
```

This is an actual period-13 integer cycle at the same forcing, not a
repetition of the source used to manufacture rank decrease. The binomial
`Y^13+2^21` supplies a full-algebra half-period projection, with every
source mode acted on by the stated multiplier. Its fifth vanishes before target
integrality is assumed.

The longer-tail sources `(2,2,2,2,2,5,5)` and `(2,3,4,5,6)` have legal
nonadjacent binomial windows but none satisfying the sufficient fifth
condition. In these genuinely obstructed fixtures the virtual states have
denominator five. The full positive-cone test below shows that more positive
terms cannot repair them either. The source `(2,6)` illustrates the
distinction between the certificate and actual cancellation: some filters
outside the sufficient certificate are integral there; no false exclusion
is inferred from that certificate alone.
