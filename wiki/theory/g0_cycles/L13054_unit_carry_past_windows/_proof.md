---
name: theory/g0_cycles/L13054_unit_carry_past_windows/_proof
desc: "Ordinary image cylinders and a ternary unit group give the window construction; exhaustive finite pasts give the source-height filter."
tags: []
sources: []
created: 2026-10-30T03:34:19Z
updated: 2026-10-30T03:34:19Z
---

# theory/g0_cycles/L13054_unit_carry_past_windows/_proof

***

Write $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers. A word is
literal when each prescribed exponent is the exact valuation. For a
positive exponent word $w$ of length $N$, let $A=A(w)$ and

$$\rho(w)=\sum_{i=0}^{N-1}3^{N-1-i}2^{\sum_{j<i}w_j}.$$

## Exact ordinary past images

Composition gives $2^A X=3^N x+\rho(w)$. Hence the current value $X$
has a past $w$ only if

$$X\equiv r_w:=\rho(w)2^{-A}\pmod{3^N}.\tag{1}$$

Conversely, every sufficiently large odd $X$ satisfying (1) has such a
positive literal past. To verify every intermediate division, write
$w=v e$, where $v$ has mass $A-e$. Since
$\rho(w)=3\rho(v)+2^{A-e}$, congruence (1) implies
$2^eX-1\equiv0\pmod3$. The preceding value
$Z=(2^eX-1)/3$ is an odd integer and satisfies the analogous congruence
for $v$ modulo $3^{N-1}$. Continue backwards. The earliest value is
$(2^AX-\rho(w))/3^N$, positive for sufficiently large $X$; all its
forward values are then positive. Odd outputs make every exponent exact.
This proves sufficiency, not merely a necessary local congruence.

If the last letter of $w$ is one, its last row gives $r_w\equiv2\pmod3$.
For the two words in the statement, condition $Y=2^hX+1$ therefore admits
both complete pasts precisely when

$$2^hr_a+1\equiv r_b\pmod{3^N}.\tag{2}$$

The unit $q=(r_b-1)r_a^{-1}$ is two modulo three.

## Unique height class and literal futures

For any positive integer $k$,

$$v_3(16^k-1)=1+v_3(k).\tag{3}$$

Indeed, if $3\nmid k$, the binomial expansion of $(1+15)^k$ has leading
term of valuation one and all other terms of valuation at least two.
Multiplication of the exponent by three increases the valuation exactly
once: when $z\equiv1\pmod3$, the factor $z^2+z+1$ in $z^3-1$ has
valuation one. This proves (3) by induction on $v_3(k)$.

Thus 16 has order $3^{N-1}$ modulo $3^N$. There are exactly $3^{N-1}$
units one modulo three, so its powers exhaust that subgroup. On writing
$h=1+4s$, equation (2) becomes $16^s\equiv q/2\pmod{3^N}$, which
has exactly one solution $s$ modulo $3^{N-1}$. This proves the claimed
height class, including $N=1$.

Fix $J\ge1$ and any representative $h>\max(N,2J)$. Choose $X$ by

$$X\equiv r_a\pmod{3^N},\qquad X\equiv1\pmod{2^{2J+1}}.\tag{4}$$

Coprimality gives arbitrarily large positive solutions. Put $Y=2^hX+1$.
Equations (2) and (4) give the two current image residues. The preceding
argument therefore pays both whole positive ordinary pasts once $X$ is
large enough. Both current values are one modulo $2^{2J+1}$.
For $Z=1+2^{2J+1}t$, successive exponent-two rows are

$$Z_i=1+2^{2J+1-2i}3^i t,\qquad0\le i\le J.$$

They are positive odd integers, and $3Z_i+1=4Z_{i+1}$, so both futures
are literally $J$ twos. Appending twos to a paired past ending in one
preserves its finite paired-fragment membership. The height bound $h>N$
also keeps the height positive at every backward prefix, if the paths
are represented by the carry equations: a row changes it by at most one.
No cyclic closing equation has been imposed.

## The sharp common-history price

For $w=2^{2n}1$, $N=2n+1$ and $A=4n+1$. Its affine expression is

$$S_w(z)=2+\frac{3^{2n+1}(z-1)}{2\cdot4^{2n}},$$

so $r_w\equiv2\pmod{3^{2n+1}}$. Consequently (2) is
$2^{h+1}\equiv1\pmod{3^{2n+1}}$. The same valuation proof as (3),
with base four, gives

$$v_3(2^{h+1}-1)=1+v_3((h+1)/2)$$

for odd $h$. This is equivalent to $2\cdot3^{2n}\mid h+1$.
The least positive solution is $h=2\cdot3^{2n}-1$, which is one
modulo four. Adding the required future length selects sufficiently
large representatives; it does not change the congruence or the sharp
past-only lower bound.

An explicit family uses odd $m\ge1$ with
$h=2\cdot3^{2n}m-1\ge4j+1$, puts $D=3^{2n+1}$, and chooses positive
odd $t$ so that $X=2+Dt\equiv1\pmod{2^{4j+1}}$. Both $X$ and
$Y=2^hX+1$ have past $2^{2n}1$ and future $2^{2j}$. For either current
value $Z$, the earliest input is

$$Z_{\mathrm{old}}=1+2\cdot4^{2n}(Z-2)/D.$$

At $n=j=1$ one witness is $h=17$, $X=353$, $Y=46268417$, with first
antecedent 417. Both pasts are 221 and both futures are 22. These are
finite ordinary paths, not a countercycle.

## Actual cyclic phases and the finite height filter

Every state of an ordinary positive odd cycle is nonzero modulo three,
because it has a preceding unit-forcing row. If $h$ is odd and
$Y=2^hX+1$, then $X\equiv Y\equiv2\pmod3$. On a paired source every
exponent is one or two, so the two preceding exponents must be one.
The relevant current phases are therefore after one or two consecutive
ones, not arbitrary formal grammar labels.

The other height classes have direct future exclusions. For $h=2t\ge2$,
$Y=2^hX+1$ has $t-1$ initial exponent-two rows. The next numerator is
$4(3^tX+1)$, of valuation at least three, contradicting the binary word.
For $h=2t+1$, its first $t$ exponents are two and the next is one:
after $t$ rows the value is $2\cdot3^tX+1$. If $h\equiv3\pmod4$,
then $t$ is odd. Together with the actual preceding exponent one,
this produces a forbidden internal odd run of twos. Therefore only
$h\equiv1\pmod4$ remains.

The paired-fragment automaton has four states $B,T,O_1,O_2$, with rows

$$B\xrightarrow{1}O_1,\quad B\xrightarrow{2}T,\quad
T\xrightarrow{2}B,\quad O_1\xrightarrow{1}O_2,\quad
O_1\xrightarrow{2}T,\quad O_2\xrightarrow{2}T.$$

Both current phase masks are $\{O_1,O_2\}$. Enumerating all backward
paths of length 14 produces 148 distinct words, hence 21904 ordered
word pairs. The evidence solves (2) exactly for every pair by ternary
lifting of the height. For a backward pair $a_i,b_i$, put
$d_j=\sum_{i\le j}(b_i-a_i)$. It retains the smallest positive height
representative satisfying $h+d_j\ge1$ for every prefix. The exact
minimum over all pairs is 777; there are 17345 distinct height classes.
A least-height witness has backward words

$$11222212211222,\qquad12211222222222.$$

The code independently composes the ordinary image residues and the
inverse-carry polynomials, checks their agreement for every class, and
rejects the other final ternary digits. The complete word domain is
specified by the automaton, with a separate whole-fragment predicate
checked through length ten. Every word and modulus is regenerated;
there is no dependence on a cached list or a search cutoff.

For $14<h<777$ the backward height remains positive through 14 rows,
since each row changes it by at most one. A cyclic source provides
those actual past rows, contradicting the exhaustive minimum. The
remaining heights one modulo four are $1,5,9,13$. For these, the
complete inverse carry graph uses

$$h'=h-a+b,\qquad L'=(2^bL-1+2^{h'})/3,$$

retaining both inverse phase masks, integral division and the necessary
parity of $L'$: odd for $h'>0$, even for $h'=0$. Starting at
$(h,L)=(h,1)$, stop at a first zero-debt boundary. The four graphs have
respectively $3,3,4,3$ states, no boundary, and no directed cycle.
No height, carry or state guard is reached; reaching one would fail
the checker. Every actual cyclic past belongs to this graph. Since
there is no boundary it would have to remain in a finite acyclic graph
for arbitrarily many rows, which is impossible.

This proves precisely the below-777 source filter. It neither bounds
all possible source heights nor forces a source to have carry one.
The retained larger inverse terminal-gap censuses concern a different
parameter. They are not premises of this proof.

## Verification and controls

The argument and its exact finite reduction are author-recorded. The
[evidence account](evidence/_index.md) states all computed domains and
reproduction instructions; no independent review is asserted. The window
construction uses positive integer lifts and exact valuations, while
the source filter additionally uses actual cyclic predecessors. Negative
or multiplier-five cycles do not acquire these hypotheses by substitution.
The evidence replays the positive $3x-1$ cycles through 5 and 17, positive
$5x+1$ cycles through 13 and 17, negative $3x+1$ cycles through
$-1,-5,-17$, and the positive base. Each retains its own recurrence.
