---
name: theory/models_computation/pair_trace/L6073_stopped_source_atlas/companion_limits
desc: "Adjacent-source transport is exact, but neither raw nor normalized paired carry is bounded by the original completion excess alone."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6073_stopped_source_atlas/companion_limits

These are limits of a proposed way to construct the gains sought by
[the atlas criterion](_proof.md). They do not refute a construction
using the fixed total source height.

## Exact transport after changing the first bit

Follow original \(n\) and companion \(n+1\) for equal elapsed time.
Write their current states as \(x,y\), their odd counts as \(O,P\), and

\[
d=O-P,\qquad h=3^d y-x\in\mathbb Z[1/3].
\]

For a rational with odd denominator, parity means numerator parity.
If the original next bit is \(b\), then the companion bit is
\(c\equiv b+\operatorname{parity}(h)\pmod2\), and direct substitution
in the two affine maps gives

\[
d'=d+b-c,\qquad
h'=\frac{3^b h+3^{d'}c-b}{2}.
\]

Initially \(d=0,h=1\). The first complete blocks give

| Original block | Companion bits | Final \(d\) | Final \(h\) |
|---|---|---:|---:|
| \(1101110\) | \(0011100\) | 2 | 5 |
| \(1110110\) | \(0001000\) | 4 | 5 |

These identities hold throughout their positive binary cylinders. If
\(n=91+128u\), \(u\ge0\), its smaller companion odd part
\(a=(n+1)/4=23+32u\) follows 11100 to \(20+27u<a\), with clock
\(27/32\). Its first coefficient contraction is at step 5. If
\(n=39+128u\), its odd part \(a=(n+1)/8=5+16u\) follows 10 to
\(4+12u<a\), with first coefficient contraction \(3/4\) at step 2.
The complete equations are

\[
32(20+27u)-19=27(23+32u),\qquad
4(4+12u)-1=3(5+16u).
\]

These companion descents imply neither a meeting with nor descent of
the original orbit. After the indicated contraction the companion
cannot itself be a maximizing incoming head: restarting at its
contraction endpoint would increase the remaining clock. This is why
the stopped atlas retains all eligible sources and discards contracted
heads, rather than following one companion indefinitely.

## Two failed carry bounds

For one GE block with carry \(C_i\in\{287,251\}\), let the companion
seven-symbol word have count \(P_v\) and carry \(C_v\ge0\). Then

\[
d'=d+5-P_v,\qquad
h'=\frac{243h+3^{d'}C_v-C_i}{128}
\ge\frac{243}{128}h-\frac{287}{128}.
\]

Since \(h=5\) after the first block, at block time \(k\ge1\),

\[
h_k\ge\frac{287}{115}
  +\frac{288}{115}\left(\frac{243}{128}\right)^{k-1}.
\]

Thus the original bound \(L_{7k}-n<287/115\) cannot put the raw
comparison carry in a uniform finite set. Normalizing by the original
clock does not repair a bound that depends only on this excess.

For constant block \(M_i\), take its rational fixed point
\(x=-C_i/115\). Its companion \(x+1\) reaches \(77/115\) after the
respective transient words

```text
0011100000001101100
0001000001101100
```

of lengths 19 and 16, then follows the rational cycle

```text
111111000101000110100010001
```

The cycle has length 27, count 13, and carry 88800019. Its full
equation is

\[
2^{27}(77/115)-88800019=3^{13}(77/115),
\]

and its clock is \(1594323/134217728<1\). These claims are checked by
exact rational replay, including the parities. At block times \(k\ge3\),
27 further GE blocks advance seven whole companion cycles. Consequently

\[
d_{k+27}=d_k+44,\qquad
h_{k+27}-C_i/115=3^{44}(h_k-C_i/115).
\]

After dividing by the original clock \((243/128)^k\), the centered
quantity grows every such increment by \(2^{189}/3^{91}>1\).
It follows that \(h_k/(243/128)^k\) is unbounded.

The rational originals are not positive integer examples. To obtain
positive finite witnesses, let \(n_k\) be the least positive binary
realizer of \(M_i^k\). It has the same first \(7k\) original parities
as the rational fixed point; the paired recurrence then forces the
same companion parities, \(d_k\), and \(h_k\) from \(n_k+1\).
Both positive heads satisfy their complete source equations. Also
\(L_{7k}(n_k)-n_k<287/115\) for every \(k\), by the block carry sum.
Thus there is no uniform bound on either paired quantity using only
this original excess.

The sources \(n_k\) vary. They are nondecreasing as least positive
realizers of nested binary cylinders, and unbounded: a bounded sequence
would stabilize at a positive integer equal in the 2-adic integers to
the negative rational fixed point. This is impossible. Hence the
counterfamily does not disprove a rank depending on one fixed total
physical height \(L\), and does not produce a positive infinite GE
orbit. The remaining fixed-integer coverage or exit assertion is unknown.
