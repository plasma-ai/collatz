---
name: theory/g2_divergence/L4555_paid_pole_excursion_descent/_proof
title: "Paid B-phase entry into an unbounded 17/32-pole excursion language \u2014 proof"
desc: "Exact argument and limitations of L4555."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-10-26T18:40:00Z
---

# Paid B-phase entry into an unbounded 17/32-pole excursion language — proof

***

Use the word data $L,O,C,E$ from L4554. The closed pole words satisfy

$$L=18,\quad O=8,\qquad
E(U)=589536=32\cdot18423,\quad E(Z)=313191=17\cdot18423.$$

Thus $y+1=(17/32)(x+1)$ is preserved by $U\mapsto Z$ and
$1\mapsto1$. Every boundary in the infinite pole language has at least
five future odd steps, since $U$ begins with five ones. The ordinary
input therefore satisfies $32\mid x+1$ at every boundary. Its pole
value is integral; at the original pole source $n\ge31$, it is positive
and smaller than $n$. If the next token is one, the next boundary
again has five odd steps, so the current input has at least six;
this makes the output odd. The $U$ endpoint identity and next boundary's
integrality force the entire literal $Z$ word by the parity-residue
criterion proved in L4554. Induction supplies one actual output orbit.

The corresponding zero positions in $U,Z$ differ by at most six.
They have equal total zero counts and clocks, so L4552 transports
divergence and H2 even when the intervening common-one strings are
arbitrarily long.

## Entry preserves the original B source

The B phase graph has states $B_2=(17x-75)/32$,
$B_3=(17x-55)/32$ and edges

| Initial state | Next state | Input | Output |
| --- | --- | --- | --- |
| $B_2$ | $B_2$ | 110 | 110 |
| $B_2$ | $B_3$ | 110 | 011 |
| $B_3$ | $B_2$ | 1110 | 1110 |
| $B_3$ | $B_3$ | 1110 | 1011 |

These are the exact identities of
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]].
They may be followed by either displayed bridge:

| Initial state | Next state | Input | Output |
| --- | --- | --- | --- |
| $B_2$ | $P$ | 11011101100 | 01111010101 |
| $B_3$ | $P$ | 11101101100 | 11101010101 |

Both bridges have length eleven, seven odd bits, and satisfy the
stated affine endpoint identities by exact substitution. Each input
prefix multiplier is at least one.

At every $B_2$ boundary the actual first five input bits are 11011:
the next B block or its bridge begins with the required ones.
They force $n=27\pmod{32}$. At every $B_3$ boundary the first five
bits are 11101, forcing $n=7\pmod{32}$. These residues make the
original B source integral and positive: at the smallest representatives
the sources are respectively 12 and 2. In either phase the slope and
negative constant give a strict decrease. At the terminal pole boundary
the next five odd bits force $32\mid x+1$. All intervening output
words are literal by their affine identities and integral endpoints.
This argument uses the same smaller original integer throughout any
finite B prefix, one bridge, and the entire pole future.

Every edge has equal input and output length and zero count. Zero
matching is therefore blockwise with a uniform bound, for example
eighteen. L4552 gives both transfers. Alternatively the finite positive
affine states obtained by expanding these edges satisfy L4553.

## Unbounded excursions with all input prefixes paid

The least prefix multiplier of $U$ is $3^6/2^{16}$. Hence for
$r\ge12$, every prefix of $1^rU$ has multiplier at least one, because
$(3/2)^{12}3^6/2^{16}=3^{18}/2^{28}>1$. Its full multiplier is at
least $3^{20}/2^{30}>1$. Both B block inputs and both bridges also
have all prefix multipliers at least one. These expanding languages
cannot be discarded as an immediate forward descent of the input.

Use growing finite ramps of $r=12,13,\ldots$ with resets to twelve.
At a reset, future block $j$ has $r_j\le12+j$ and starts at least
$30j$ positions later. Its initial run has length $r_j+5$; its
internal one-run has length one; its last two ones merge with the
next initial run, giving length at most $20+j$ and starting at least
$30j+28$ positions later. Thus all future scores are bounded and
the envelope at each reset is at most $60$ (the initial score is
$51$). The same estimates ensure finite envelopes at every time.
These are formal H2 tapes of unbounded depth and positive multiplier
growth, not ordinary integer realizations and not a cover of all H2.

## Controls and the remaining link

For $a=17/32,b=-15/32$ the closed-word residual
$a\beta C(U)+(2^{18}-\alpha^8)b-\beta C(Z)$ equals zero for
$3x+1$, $-3833745/16$ for $3x-1$, and $-10798395/16$ for $5x+1$.
The source identity therefore separates both cousin controls. The
ordinary positivity and divisibility argument is essential; a formal
affine graph alone would not supply a smaller ordinary source.
No return from the pole to a B state and no all-H2 coverage is asserted.
