---
name: theory/g2_divergence/L11818_complete_affine_return_languages/identity_edges
title: "Finite identity edges and output envelopes"
desc: "Exact positive finite identity blocks show why arbitrary recodings cannot inherit the special complete-language envelope bound; pure output bursts retain their finite scope."
tags: []
sources: []
created: 2026-10-29T18:41:09Z
updated: 2026-10-29T18:41:09Z
---

# Finite identity edges and output envelopes

***

The complete-language bound nine in L11818 does not extend to an arbitrary
half-affine identity block. Write $h_c(x)=(x-c)/2$ and
$F_w(x)=(3^{A_w}x+C_w)/2^L$. Equal-length, equal-odd-count words
$u,v$ give $F_v\circ h_c=h_{c'}\circ F_u$ precisely when
$$2C_v=C_u+3^A c-2^L c'.$$
This identity supplies neither a complete input language nor a bound on
the output's entire future.

The following exact positive ordinary fixtures use one unchanged source
in each row. The two words are literal, $0<m=(n-5)/2<n$, and their
endpoints satisfy $T^L(n)-2T^L(m)=c'$. The envelope is
$D(z)=\sup_{h\ge0}(3v_2(T^h(z)+1)-2h)$.

| $n$ | $m$ | $L$ | $A$ | $c'$ | $T^L(n)$ | $T^L(m)$ | $D(n),D(m)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 673539 | 336767 | 17 | 10 | 5 | 303439 | 151717 | 6, 21 |
| 1109763 | 554879 | 18 | 9 | 1 | 83327 | 41663 | 6, 21 |
| 13302178496118787 | 6651089248059391 | 51 | 26 | 5 | 15015701109901 | 7507850554948 | 6, 78 |
| 23880117755314179 | 11940058877657087 | 52 | 27 | 5 | 40434359393191 | 20217179696593 | 6, 81 |

The first row has
$$u=11000101101101110,\qquad v=11111110011000010,$$
with $C_u=552197$, $C_v=96041$. Its input odd runs have length at most
three, while the output begins with seven odd steps. The second row has
$$u=110001011010110100,\qquad v=111111100101000000,$$
with $C_u=207959$, $C_v=22115$, and input odd runs at most two.
All four full envelopes are checked by following each literal positive
orbit to one; the remaining cycle is $1,2,1,2,\ldots$. These are
convergent examples, not counterexamples to divergent H2 transfer or
to every possible envelope bound.

## Pure output-burst first test

For a proposed output word $1^r0^{L-r}$ returning to offset five,
consider the rational shadow
$$z_r=3+\frac{2^{r+1}}{3^r}.$$
The formal output $(z_r-5)/2$ reaches zero after its $r$ odd steps.
The input's rational parity is well defined because its denominator is
odd. Each odd division removes one factor three; after the $r$th odd
division it is a positive integer. A finite even-only continuation of
that integer reaches five exactly when its odd part is five. This is
the precise criterion for the tested pure-burst identity construction.
The rational shadow is used only to construct finite words, not as an
ordinary output.

For $1\le r\le200$ the criterion succeeds exactly at $r=2,26,27$.
The last two inputs are respectively

```text
110001010101010101010101010001110000111100011101110
1100010101010101010101010101100110000111100011101110
```

Their outputs are $1^{26}0^{25}$ and $1^{27}0^{25}$, and both input
words have maximum odd run four. The last two rows of the table are
positive finite lifts of these identities. Both multipliers
$3^{26}/2^{51}$ and $3^{27}/2^{52}$ are below one, so repetition of
either block supplies no divergent ordinary source. The test asserts
no all-$r$ classification, infinite ordinary realizer, or full-output
H2 obstruction.

## Standing and verification

These are author-recorded finite examples supporting the limitation of
the complete-language claim. No independent review or new claim tier is
asserted. The input words, sources, endpoints and envelopes are retained
in `evidence/assets/identity_edges.json`. The local `evidence/main.py`
checks them and the entire stated pure-burst domain using integer and
rational arithmetic. Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11818_complete_affine_return_languages/evidence/main.py
```

The unchanged-source incidence, complete output H2 and arbitrary-H2
coverage obligations remain separate. No common future with a divergent
input is asserted by these finite recodings.
