---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration
desc: Binary-run ordinal ranks fail at exact selected exits, an exponential family regenerates every higher output residue, and repetition compression leaves an explicit unpaid switch.
tags: []
sources: []
created: 2026-10-21T09:20:57Z
updated: 2026-10-21T09:20:57Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|..]]

***

The target is still a uniform bounded-climb descent certificate: every
odd original floor $n\geq3$ and cap $M$ must eventually encounter a value
below $n$ or a climb greater than $M$. A cycle-specific integer restriction
with the same consequence at a global minimum would also suffice.
The local selector is total by L867, but its changes of word have no
proved budget. This account tests a binary-run ordinal and a repetition
compression repair at that exact open link. It gives neither whole-target
termination nor a whole-route obstruction.

## The digit-rank test

For each maximal binary one-run of a positive integer $x$, let $L$ be
its length and $j$ the position of its least significant bit. A candidate
ordinal is the finite sum

$$
\mathcal O(x)=\sum_{(L,j)\text{ in decreasing lexicographic order}}
\omega^{\omega L+j}. \tag{1}
$$

This is a well-founded order: compare first the longest run, then its
position, and then the remaining runs. One proposed allowance puts the
remaining climb budget $M-b$ ahead of (1), where $b$ is the largest
climb encountered, including the next exact climb known at the current
odd anchor. At fixed $b$, a strict decrease is required.

It fails on the actual selected chain

$$
827503\longmapsto9554395\longmapsto6128635.
$$

The first exit reaches observed climb five. On the second exit that
value remains five, every literal intermediate value exceeds the
original floor $827503$, and the integer decreases. Nevertheless its
maximum binary one-run grows from three to seven. The second selected
word has raw types

$$
(2,1),(3,4),(3,1),(2,1),(4,2),(2,1),
$$

length $26$, odd count $16$ and maximal copy count one. Thus (1)
increases at the proposed payment boundary.

A height compensation also fails. Order the pair

$$
\left(\max\{h(x),2\lambda(x)\},\mathcal O(x)\right), \tag{2}
$$

where $\lambda(x)$ is the maximum one-run length. At original floor
$47$ and cap four the actual selected chain is

$$
47\longmapsto91\longmapsto175\longmapsto167.
$$

The first two selected words have raw types
$((4,1),(1,1))$ and $((2,1),(3,1))$, each of length seven with one
maximal copy. All values remain above $47$ and the observed climb
stays four. In binary,

$$
47=(101111)_2,\qquad175=(10\,101111)_2.
$$

The entire original expansion survives as a suffix. In (2), the first
coordinate is eight at both $47$ and $175$, and the ordinal increases;
already the exit $91\to175$ increases both height and maximum run.
Any proposed strictly decreasing statistic that is nondecreasing under
prepending a binary prefix also fails across the first two exits. This
includes fixed nonnegative sums of unanchored substring counts.

**Post-mortem.** Multiplication and carries can regenerate a larger digit
run during a numerical contraction, or preserve an entire old suffix
during an expansion. These finite witnesses refute the stated ranks;
they alone would leave a repair by finitely many exceptional floors.
The next test must decide whether such a repair can restore the same
rank class for all large starts.

## An all-length reset at a selected exit

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|L868]],
author tier 0, gives an exact family that closes that exception for
length-priority run ranks and monotone height/run ranks. Put

$$
W=((4,1),(1,1),(2,1),(3,1)),\qquad
(P,Q,C,D)=(59049,16384,91897,42665).
$$

For $t\geq0$, let $r=74+858t$, $h=14r$ and

$$
x_t=\frac{81\,2^{h+9}-C}{D},\qquad
y_t=\frac{81\,2^9P^r-C}{D}. \tag{3}
$$

The exact height-selected word is $W^r$ with one maximal copy. Every
positive-time value exceeds $x_t$, the climb cap is four, and
$y_t>3^r x_t$. At both endpoints the next raw type is $(4,1)$ and
the coordinate $49z+65$ has valuations $(\nu_2,\nu_3)=(6,3)$.

Every zero-run and one-run of $x_t$ has length at most seventeen.
In contrast, all exits satisfy $y_t\equiv4655\pmod{8192}$ and

$$
\nu_2(y_t-y_s)=13+\nu_2(t-s)\qquad(t\ne s). \tag{4}
$$

For every $B$, the parameter classes modulo $2^B$ therefore give all
$2^B$ higher exit residues modulo $2^{13+B}$. Arbitrarily long
one-runs can be prescribed at position thirteen, for infinitely many
unbounded starts whose input runs are all bounded by seventeen.
This is an algebraic all-length result, not an extrapolation of a scan.

Thus (1) and any refinement retaining its longest-run priority fail at
arbitrarily large starts. Any rank nondecreasing in both $h(x)$ and
$\lambda(x)$ also cannot strictly decrease on every selected exit,
even after adjoining the displayed fixed raw labels. In particular,
for every fixed positive $c$, $\max\{h(x),c\lambda(x)\}$ is defeated.
The statement does not cover arbitrary nonmonotone functions of the
complete digits, additional history, or allowances that permit growth
at these boundaries. The displayed climb-credit convention starts with
the known first climb four; an alternative initial allowance must be
tested on its own terms.

The moderate parameter $t=1$ is an actual literal witness: heights
$13048\to14772$, maximum one-run lengths $10\to15$. The uniform
bound of seventeen is exceeded, for example, at the exact symbolic
parameter $t=206324$, with eighteen forced bits and starting height
$2478364924$. The formula and modular parameter are retained instead
of a multi-billion-bit binary file.

**Post-mortem.** Consuming all input bit positions does not make the
remaining precision finite. The selected word contains an unbounded
integer repetition count. Exponentiation by that count fills every
higher output residue through (4). A finite floor exception or a finite
binary lookahead cannot repair these particular monotone ranks.
The starts vary with precision; there is no infinite survivor here.

## Bounded post-exit lookahead does not force immediate rescue

The thirteen forced parity bits of an exit in (3) are the word
$V=(11110)(10)(1110)(10)$. These bits alone do not specify that its
endpoint is odd; the next parity must also be imposed. With that odd
endpoint, its exact raw types are $(4,1),(1,1),(3,1),(1,1)$.
Indeed, $F_V(z)=(19683z+27731)/8192$ and
$19683\cdot4655+27731=11188\cdot8192$; the unique integrality
class modulo $8192$ is therefore exactly the fixed exit class.
Every complete raw prefix of $V$ has slope greater than one, namely
$81/32$, $243/128$, $6561/2048$ and $19683/8192$, with positive offset.

Fix any number $R\geq1$ and append $A^R$, where $A=(2,1)$ has parity
word $110$. The word $VA^R$ with odd endpoint specifies one input
residue modulo $2^{14+3R}$. To see this directly, write its affine map
as $(pz+c)/2^a$, with $p$ odd and $a=13+3R$. The unique residue is

$$
z\equiv(2^a-c)p^{-1}\pmod{2^{a+1}}.
$$

Endpoint integrality gives its actual parities by L865. Its first
thirteen parities imply $z\equiv4655\pmod{8192}$, so the bijection
(4) supplies infinitely many family exits in that cylinder. Higher
binary positions can simultaneously be set to a one-run of any
prescribed finite length. All complete raw-prefix slopes of $VA^R$
exceed one, so every positive-time value of this continuation exceeds
$y_t>x_t$, and all climbs remain at most four.

Consequently a bounded number of post-exit raw steps cannot guarantee
descent or a cap violation before the digit-rank failure matters.
This statement is about raw steps. It gives no bound or counterexample
for a number of further height-selected renewals: their lengths grow
with the input chosen to impose the continuation.

## A repetition compression repair and its exact remaining failure

The coordinate of the primitive word in (3) is $N_W(z)=Dz+C$.
It retains a local decrease missed by the binary ranks:

$$
\operatorname{free}_3(N_W(x_t))=2^{h+9},\qquad
\operatorname{free}_3(N_W(y_t))=512. \tag{5}
$$

Here $\operatorname{free}_3$ removes all powers of three from the
absolute value of a nonzero integer. This suggests a definite selector:
read raw-boundary prefixes only through the first height boundary;
choose the shortest expanding prefix $u$ whose maximal complete copies
have total length at least $h(x)$, and traverse all those copies. If
there is no such prefix, use the height-selected word and its maximal
copies. Expanding coordinates cannot vanish at positive anchors;
the fallback zero case is closed by L867. L865 supplies finite exact
copy counts. Thus this is a total local operation on odd $x\geq3$.
Every traversed value and climb is still tested against the original
floor and cap; neither is reset when the word changes.

It chooses $W$ and its $r$ copies on (3). For the earlier three
raw-boundary prefixes, of lengths $5,7,10$, the coordinate valuations
are $6,9,13$, respectively, so each has only one copy. The fourth
prefix $W$ is the first whose maximal copies reach $h$. The compression
therefore accounts for this entire family without increasing the
selected primitive word length.
Indeed, $\nu_2(x_t-47)=21$ follows from (3) and $D\cdot47+C=2^{21}$.
The three prefix coordinates at $47$ are $2368=37\cdot2^6$,
$5632=11\cdot2^9$ and $57344=7\cdot2^{13}$; their odd linear
coefficients preserve those valuations at every $x_t$.

It still does not give a global rank. The moving 3-free coordinate and
its residual after the selected copies retain the exact failures

| Anchor | Compressed exit | Coordinate rank | Residual rank |
| --- | --- | --- | --- |
| $31$ | $121$ | $640$ | $10$ |
| $121$ | $175$ | $1024$ | $2$ |
| $175$ | $167$ | $2048$ | $8$ |

These are the actual compressed selections, with original floor $31$
and cap five. The first statistic increases immediately; the second
increases on the next exit. Keeping a frozen $W$ coordinate instead
also fails: on the selected transition $175\to167$ following
$47\to91\to175$, its 3-free magnitude rises from $128$ to $7216952$.

The all-length switch cost is explicit as well. After $y_t$, the next
raw type is $\sigma=(4,1)$; put $z_t=F_\sigma(y_t)$. Then

$$
N_W(z_t)=54\left(8\,3^{10r+5}-1001\right),
\qquad
\operatorname{free}_3(N_W(z_t))
=2\left(8\,3^{10r+5}-1001\right)>512. \tag{6}
$$

This follows by substituting (3) in
$32N_W(F_\sigma(y))=81N_W(y)-27\cdot64\cdot1001$.
The parenthesis is prime to three. This raw switch remains above the
original floor at cap four. Equation (6) is a cost at a raw boundary;
it does not assert the value of the rank at the next height-selected
endpoint, so an amortized payment remains possible.

**Post-mortem.** Primitive-word compression repairs the local treatment
of repetitions. Erasing the accumulated power of three then loses the
integer exponent that creates the next reset. Freezing the old word,
reselecting a new word, or taking the residual magnitude all have actual
failures. An increasing dictionary of words is not itself well-founded.
The revised local construction retains the primitive word, its full
repetition exponent and the full integer endpoint. It still owes an
inequality paying for a word change, or an integer restriction on a
closed chain. Naming those state variables is not a proof of that gap.

## Standing and next deciding condition

L868 and the derivations here are author-recorded work of Plasma AI.
The exact accelerator L865 is author tier 0. General fallback totality
uses L867 at author tier 0 and inherits its qualified L328 source
dependence. The explicit family and its continuation need only L865,
not the fallback theorem or an external source estimate.

The supported route choice is to abandon the specified monotone digit
ranks and retain full repetition and quotient data when testing a switch
payment. The trajectory link remains open. A next candidate must state
a well-founded payment, specify where it can increase and how
that increase is paid, and survive (3)--(6) with the original floor kept.
A cycle-specific alternative must explain where positive integer closure
enters beyond the known telescoping switch identity. No such complete
argument is supplied here.

The [L868 evidence](../../../../../theory/g0_cycles/L868_selected_exit_digit_regeneration/evidence/main.py)
reconstructs the finite witnesses, compression choices, literal family
members and modular continuations. Its finite passing controls certify
their declared inputs only; they are not a descent certificate for all
starts, all caps or all cycles.
