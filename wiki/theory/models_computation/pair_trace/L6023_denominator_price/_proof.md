---
name: theory/models_computation/pair_trace/L6023_denominator_price/_proof
desc: "Exact denominator clearing, clock factorization and the branchless endpoint three prove the price identity and sharpness."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# theory/models_computation/pair_trace/L6023_denominator_price/_proof

***

Words are chronological, with `1` for an odd input and `0` for an
even input. Their branch composition is

\[
 F_v(y)=\frac{3^P y+C_v}{2^M},\qquad C_v\geq0.
\]

Starting backward from a positive integer `x`, both formal inverse
branches preserve the 2-adic integers. The even branch produces an
even value and the odd branch an odd value. Thus
`q=(2^M x-C_v)/3^P` has precisely the word `v` as a 2-adic integer,
even if it is not an ordinary integer.

Write `q=u/3^e` in lowest terms. While `e>0`, an even forward step
preserves this denominator exponent. An odd forward step replaces the
numerator by `u+3^(e-1)`, over `2*3^(e-1)`. For `e>1` that numerator
is a unit modulo three; when `e=1` the result is integral. The factor
two cancels because the prescribed branch has the required 2-adic
parity. Consequently the first integral state is exactly after the
`e`-th odd letter. Integrality and the actual parity word persist
thereafter. A nonpositive integer cannot reach a positive integer
under the shortcut plus map: a negative odd input is at most `-1`,
a negative even input stays negative, and zero stays zero. Every
integer state in this tail is therefore positive.

Let `h` be that first clearing time, with `h=0` when `e=0`. The
removed prefix has clock `3^e/2^h`. Hence the relative clock of the
remaining actual head is

\[
 \frac{3^P/2^M}{A}\frac{2^h}{3^e}
 =E(v)2^{h-e}\geq E(v).
\]

It uses at most the original number of symbols. Every provisional
word therefore has price no greater than some legal head with the
same length cap. Conversely every legal head is a provisional word
with `e=0` and price equal to its own relative clock. Taking suprema
proves equality, for each finite cap and in the extended reals without
a cap. No attainment theorem is needed for this equality.

More generally, if `p_h` is the number of odd letters in any prefix
through an integral cut, the relative suffix clock is
`gamma/(3^p_h/2^h)`. The complete remaining guard holds:

\[
 3^{P-p_h}\mid 2^{M-h}x-C_{v[h:]}.
\]

Thus a particular provisional word admits a gaining integral suffix
if and only if the least prefix clock after clearing is below its
formal relative clock. Clearing alone does not guarantee this strict
inequality.

Now suppose `e>0` and prepend `a`, of length `r`, count `Q` and carry
`C_a`. Its source is

\[
 \frac{2^r u-3^e C_a}{3^{e+Q}}.
\]

The numerator is a unit modulo three. The denominator defect is
exactly `e+Q`, and multiplication of clocks gives

\[
 E(av)=E(v)\frac{3^Q}{2^r}\left(\frac23\right)^Q
       =E(v)2^{Q-r}.
\]

In particular no choice of an earlier word can make a fixed failed
suffix legal. A repair must change that suffix or the endpoint.

Finally take `x=3`, `A=1` and `v=1`. The provisional source is `5/3`
and the formal clock is `3/2`. Every actual inverse-even descendant of
`3` remains divisible by three and has no integer odd predecessor.
Its only actual incoming heads are all-even, so the supremum of their
clocks is one, attained by the empty head. A price `c<3/2` would give
the positive rational test the score `(3/2)/c>1` despite the absence
of any legal strict gain. This proves sharpness.

The same algebra works with denominator five and price `5/2`. It
also works for the minus-three map; that map's positive cycle can
have an infinite legal envelope. These identities alone cannot prove
convergence of either control map.
