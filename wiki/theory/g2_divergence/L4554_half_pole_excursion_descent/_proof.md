---
name: theory/g2_divergence/L4554_half_pole_excursion_descent/_proof
title: "An original half-source descent with unbounded excursions \u2014 proof"
desc: "Exact argument and limitations of L4554."
tags: []
sources: []
created: 2026-10-26T18:40:00Z
updated: 2026-12-09T08:21:53Z
---

# An original half-source descent with unbounded excursions — proof

***

For a binary word $w$ of length $L$ and odd count $O$, write

$$2^L x'=3^O x+C(w),\qquad
2^L z'=3^O z+E(w),\quad z=x+1,\quad E=C+2^L-3^O.$$

An odd step has $z$-deposit zero; an even step has $z$-deposit one.
The exact data for the stated words are

$$L=12,\quad O=4,\quad
C(W)=5183,\ C(V)=584,\quad E(W)=9198=2E(V).$$

Consequently $y+1=(x+1)/2$ is preserved by $W\mapsto V$ and
by $1\mapsto1$. Every token boundary in the infinite input is odd,
so $y=(x-1)/2$ is integral there. Initially it is positive and smaller
than $n$. For a one-symbol token the next boundary is also odd, so the
current input has at least two consecutive odd bits. Thus its companion
is odd and the one-step identity is literal.

For a $W$ token, both endpoint companion values are integers. The
affine identity implies that the formal $V$ iterate of the integer
start has an integer endpoint. A length-$L$ parity word has exactly
one residue class modulo $2^L$, namely
$3^O m+C(V)=0\pmod{2^L}$. This condition is equivalent to every
intermediate prescribed bit being literal, as follows successively
by reducing modulo two and dividing the corresponding branch. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
The whole $V$ token is therefore the actual output. Induction over
tokens proves the entire infinite output from this same source $m$.
Positivity follows from the positive actual shortcut dynamics.

The eight corresponding zero displacements within $(W,V)$ are
$(-1,-2,-2,1,2,2,2,2)$. Tokens have equal lengths and zero counts,
and one-symbol tokens contain no zeros. Hence global ordered zero
displacement is at most two. L4552 proves both transfer conclusions.

## Expanding inputs with shallow returns and unbounded depths

The least prefix multiplier of $W$ is $9/1024$. For $r\ge12$,

$$ (3/2)^r(9/1024)\ge3^{14}/2^{22}>1.$$

During the initial common ones the multiplier increases from one.
Thus every prefix of $1^rW$ has multiplier at least one, and its full
multiplier is at least $3^{16}/2^{24}>1$. All positive real input
branch histories on this sublanguage grow without any finite forward
drop below their original value. This is a statement about the input,
not a construction of an infinite ordinary source.

Take ramps $12,13,\ldots,12+M$ of increasing finite lengths and reset
to twelve between ramps. They give unbounded depths. At a reset,
future block $j$ has $r_j\le12+j$ and starts at least $24j$ positions
later. Its initial run has length at most $r_j+1$, its internal run
has length one, and its final two ones join the next initial run of
length at most $r_{j+1}+1$. The last run starts at least
$24j+22$ positions later and has length at most $16+j$.
These bounds give a finite envelope bounded by $48$ at each reset
(the first initial run actually has score $39$). The same estimates
from any fixed time show finite attained envelopes. The attained-envelope
criterion gives formal H2. This demonstrates unbounded excursions
within the stated language, not its coverage of arbitrary H2.

## Exact failure of a second half at the same clocks

For input $1^rW$ with $r\ge1$, scaling $z$ by $1/4$ would require
an output with the same length and odd count and with deposit
$E=2^{r-1}4599$. The valuation of a nonzero $E$ equals the position
of the first zero: its earliest zero contributes an odd multiple of
that power of two, and all later zeros contribute higher powers.
The output must therefore begin with $r-1$ ones and leave a
thirteen-letter, five-one core with deposit $4599$. Its required
$x$-deposit is

$$C=4599-2^{13}+3^5=-3350,$$

impossible because all word deposits are nonnegative. For $r=0$ the
required deposit is not integral. This rules out that same-phase,
same-clock, same-count second half, not other phases or operations.

## Controls

For an affine relation $y=ax+b$, its equal-clock/equal-count word
residual for odd branch $(\alpha x+\beta)/2$ is
$a\beta C(W)+(2^L-\alpha^O)b-\beta C(V)$.
Here $a=1/2,b=-1/2$. It is zero for $3x+1$, $-4015$ for $3x-1$,
and $273$ for $5x+1$. Thus the held source identity is ternary and
signed-constant specific. The source integrality proof uses actual
integer endpoints and the entire guarded future.
