---
name: research/g2_original_source_carry/primitive_carry_bank/binary_lifts
title: "Three binary block exclusions with both coordinates retained"
desc: "Exact full-endpoint lifts test three necessary exclusions; finite zero-lift runs, periodic codes and one-state filters do not settle their aperiodic ordinary realizations."
tags: []
sources: []
created: 2026-10-28T18:25:55Z
updated: 2026-10-29T09:58:33Z
---

# Three binary block exclusions with both coordinates retained

***

Let $P=243$, $Q=128$, and $c\in\{172,136\}$. The two block maps are
$(Pz+c)/Q$. If $r_k$ is the canonical original residue modulo $Q^k$
and $z_k$ its integral endpoint, appending digit $c$ gives

$$
b_k=-(Pz_k+c)P^{-(k+1)}\pmod Q,\qquad
r_{k+1}=r_k+Q^k b_k,
$$

$$
z_{k+1}=\frac{Pz_k+c+P^{k+1}b_k}{Q},\qquad 0\le b_k<Q.
$$

This follows by substituting the increased original into the previous
$k$-block affine map. An ordinary fixed positive origin eventually equals
its canonical residue, so every subsequent lift digit must be zero.
Changing the canonical origin at later stages is not continuation of that
one positive orbit.

## Exact witnesses and finite scope

Code 011110 gives

$$
r_6=61570880604,\qquad z_6=2882392962395.
$$

The two seventh choices have $b_6=9,53$, hence new originals
39643989480540 and 233158035969116. Neither continues that fixed origin.
A finite binary-cylinder enumeration through eighteen blocks gives a
three-successive-zero witness at block sixteen:

$$
r=1990154519345679494715849384,
$$

$$
\text{code}=1001101011000100,\qquad
z_{16}=56653619365893201649853102199959.
$$

This witness refutes cutoffs of one or two consecutive zero lifts. The evidence
checks all eighteen-block cylinders and then each held leaf origin's
unique actual zero-lift continuation, where it exists, through block
thirty. Its observed maximum remains three.
[[theory/g2_divergence/L11549_unbounded_finite_zero_lifts/_index|The all-length finite zero-lift family]]
proves that no universal finite cutoff exists: it supplies arbitrarily long
zero runs in all three alphabets while retaining each positive original.
The original varies between witnesses, so this does not refute an
original-dependent bound or supply an infinite realization.

Replacing a general endpoint $z_k$ by $z_k+Q^h$ leaves $b_k$ unchanged
but changes the next endpoint by $PQ^{h-1}$, which is nonzero modulo $Q^h$.
Thus a fixed endpoint truncation does not define the universal update;
one base-Q digit of precision is lost at every step. This does not refute
a projection on a further proved reachable subset. Such a subset theorem
has not been supplied.

## Periodic codes and the remaining aperiodic gap

For a repeated block of $\ell$ labels write its affine map as
$(P^\ell z+E)/Q^\ell$, $E>0$. Its fixed point is the negative rational
$-E/(P^\ell-Q^\ell)$. A canonical positive original surviving $k$ labels
at a completed repetition satisfies

$$
(P^\ell-Q^\ell)r_k+E\ge Q^k.
$$

Indeed the infinite periodic parity word has that rational 2-adic origin,
so the left side is divisible by $Q^k$; it is a positive ordinary integer.
Equivalently one can expand the repeated affine map and use coprimality
of $P$ and $Q$. This rules out a fixed positive origin for an infinite
periodic code. The constants depend on the period and give no bound for
an arbitrary aperiodic code. The evidence replays five declared periodic
codes through sixty periods; the algebra supplies their unlimited scope.

The held
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|rational-base source comparison]]
already identifies the applicable ranges and limitations. The fractional-part
bands of width $1/115$ or $2/243$ exceed the $1/243$ exclusion threshold,
the relevant normality assertion is not proved, and the $p\ge2q-1$ range
does not include $p/q=243/128$. None supplies an aperiodic exclusion here.

[[theory/g2_divergence/L4921_binary_graph_minimum_acquisition/_index|The original GE acquisition]]
excludes this word at a global J9 minimum, but its smaller source leaves
the binary language. It therefore does not settle GE_bin. The missing
input is an all-length original-lift rank or a source-conditioned arithmetic
obstruction retaining the full endpoint.
[[research/g2_original_source_carry/original_arithmetic/switches|The primitive switch recurrence]]
has been tested on the three-zero witness and the endpoint-precision witness.
It retains the positive odd cofactor and run exponent; a decreasing rank on
that full state remains open. The current valuation alone increases on the
prescribed original and is not such a rank.

## Two further necessary exclusions

The same recurrence applies to all three alphabets below; the two labels
are listed in the order used for the displayed codes.

| Name | Blocks | P | Q | Deposits c_0,c_1 | Largest odd run across seams |
| --- | --- | ---: | ---: | --- | ---: |
| GE_bin | 1101110, 1110110 | 243 | 128 | 172,136 | 3 |
| B_9_8 | 110, 101 | 9 | 8 | 4,6 | 3 |
| B_2187_2048 | 11110111000, 11110110100 | 2187 | 2048 | 2224,2352 | 4 |

For each alphabet $P>Q$ and both deposits are positive.
A single positive ordinary infinite realization would therefore diverge,
while its bounded odd runs give bounded full D and hence H2.
Each exclusion is a necessary consequence of L528. None is supplied by
the local original-graph or anchor statements.

The retained first test enumerates all sixteen-block cylinders of each
alphabet, then follows each unchanged leaf original's available
zero-lift continuation through block forty. Besides the GE witness above,
it gives:

| Alphabet | Consecutive zero lifts | Code | Original z residue | Endpoint z |
| --- | ---: | --- | ---: | ---: |
| B_9_8 | 8 | 0000100010010101000 | 1783422972 | 16716766793 |
| B_2187_2048 | 1 | 011101000 | 169271320786954777840582640 | 305670029959920044412744491 |

These are finite witnesses, not universal maxima. In particular the
eight-zero example rejects a short-run cutoff as a common repair.
For all three alphabets, the endpoint-precision loss
$z\mapsto z+Q^h$ changes the next endpoint by $PQ^{h-1}$, and periodic
codes have negative rational origins by the preceding proof. Arbitrary
aperiodic ordinary realizations remain unexcluded.

There is also a precise one-state filter obstruction. Suppose
$H(z)=az+b$, $a>0$, intertwines both input blocks with output blocks from
the same pair at the same clock. If their deposits are $c_0\ne c_1$,
the two identities give

$$
a(c_1-c_0)=c_{\sigma(1)}-c_{\sigma(0)}.
$$

A constant output choice forces $a=0$, and swapping the labels forces
$a=-1$. The only positive choice is the identity permutation, with
$a=1$ and then $b=0$. This rules out only that closed one-state,
same-clock repair. Multiple states, different clocks, other output
blocks and original-conditioned arithmetic remain outside its hypotheses.

The next all-length test must retain both $(r,z)$ and distinguish a
fixed ordinary origin's eventually zero lift digits from endlessly
changing finite realizers. A rank depending on $z\bmod Q^h$ alone
cannot perform the universal update. No unexamined local bridge or
normality assertion is used as a premise.

## Guarded exclusions and the continuation still owed

[[theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion/_index|L4932]]
pays a positive divergent H2 original for every whole 2187/2048 input path,
so a global J9 minimum cannot lie in that language. Its output leaves the
input alphabet, just as in the global-minimum GE acquisition. The unrestricted
exclusions for all three alphabets therefore remain open. The
[count and guard analysis](count_and_guard_limits.md) records exact finite
atlas scopes and the identity obstruction for same-count one-state closed
chains; it does not exclude genuinely changing-count or changing-clock states.
