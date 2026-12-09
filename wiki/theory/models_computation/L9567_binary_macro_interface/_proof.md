---
name: theory/models_computation/L9567_binary_macro_interface/_proof
desc: "Exact guarded binary macro cylinders, positive-orbit growth, the source-floor equivalence and periodic-code exclusion."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L9567_binary_macro_interface/_proof

***

Compose the native maps $x/2$ and $(3x+1)/2$, retaining the input
parities. Both seven-step words have multiplier $243/128$; their carries
are respectively $287$ and $251$. A length-seven word has one source
class modulo $128$, obtained by solving $243x+b\equiv0\pmod{128}$.
These classes are $91$ and $39$. The congruence is equivalent to the
entire parity word, not merely integrality of its last image: for a parity
word with $k$ odd positions, the usual affine numerator modulo $2^m$
determines the word's unique source class inductively. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

Let $a=243/128>1$. At block anchors an infinite positive chain satisfies

$$a^j(x_0+251/115)-251/115\le x_{7j}
\le a^j(x_0+287/115)-287/115.$$

This follows by iterating the two constant-carry affine bounds. It proves
divergence and rate $(\log_2a)/7=(5\log_2 3-7)/7$ at anchors.
Each of the finitely many within-block prefixes is a positive affine map
with fixed nonzero slope, giving the same limit at all times. Infinite
divergence rules out any repeated vertex. The maximal odd run in any
concatenation is three; all blocks end in an even input. At odd $x$ the
initial odd-run length is exactly $v_2(x+1)$, so this valuation never
exceeds three; at even $x$ it is zero.

## Original-source cylinders

At depth $j$ write a cylinder as its residue $r$ modulo $M=128^j$ and
its image $z$ there, with multiplier numerator $A=243^j$. Appending symbol
$i$ with source class $r_i$ and carry $b_i$ gives

$$t=(r_i-z)A^{-1}\bmod128,\qquad
r'=r+tM,\qquad z'=\frac{243(z+tA)+b_i}{128}.$$

Here $0\le t<128$. This is one congruence on the original source;
it retains every intermediate guard. Different words give distinct source
classes modulo $128^{j+1}$, since their parity words differ. There are
exactly $2^j$ nonempty classes at depth $j$, each containing positive integers.

The sets of surviving positive sources are nested, so their minima
$\mu_{\rm bin}(j)$ are nondecreasing. If these minima stay bounded,
one member of a finite set survives arbitrarily large depths. Determinism
then makes that one source survive every depth. Conversely, any infinite
source bounds all the minima. This proves the exclusion/floor equivalence;
an exponential floor would be sufficient but is stronger than necessary.

## Periodic codes

For a fixed nonempty word $U$ of blocks, its map is $(Ax+B)/M$ with
$A>M$, $B>0$ and $\gcd(A,M)=1$. Write $z=(A-M)x+B>0$.
One legal use of $U$ sends $z$ to $Az/M$. After $j$ legal uses, integrality
forces $M^j\mid A^jz$ and hence $M^j\mid z$. This proves the source
floor and excludes infinite repetition from any positive source. Apply
the same argument after a finite transient to exclude eventual periodicity.
It does not treat arbitrary nonperiodic choices of the two carries.

The same conjugacy proves the displayed floor for any legal expansive
affine word with coprime $A,M$ and positive $B$. It does not remove the
control maps' cycles: a positive cycle cannot have this combination of
expansive slope and positive carry.
