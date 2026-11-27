---
name: research/g0_cycles/nonone_returns/seed_tail_obstructions
desc: "Native unbounded debt drops, exact pure-mode restrictions and a completed ordinary mixed-mode continuation locate the unpaid arithmetic coupling."
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# research/g0_cycles/nonone_returns/seed_tail_obstructions

## Failed phase incompatibility

The [[research/g0_cycles/nonone_returns/crossing_seeds|crossing-seed construction]] leaves a uniform
arithmetic confinement step. A proposed phase-only repair would make
large suffix growth incompatible with a right word rich in twos.
[[theory/g0_cycles/L8623_uniform_paired_seed_drop/_index|L8623 refutes that repair]]:
the native circuit $\alpha=1122$, $\beta=2222$ returns to $(B,B)$
and drops debt by two. Its ordinary all-length lifts saturate the
left suffix budget while accumulating an unbounded total drop.
They retain positive debt and do not refute source-conditioned
confinement, post-free confinement, or paired order.

## Pure right modes

The following arguments start at the original positive crossing seed
$Y=2^dX+L$, $0<3L+1<2^d$. They cannot be restarted at an arbitrary
negative-carry state.

For a right prefix $2^t$ with division sum $B=2t$, native valuation
gives $Y\equiv1\pmod{2^{B+1}}$. If $B\ge d$, reducing modulo
$2^d$ forces $L=1$, and then $v_2(Y-1)=d$ because $X$ is odd, a
contradiction. Thus $B<d$, and paired left counts give
$B-A\le B/4+1<d$. No such word closes the debt.

For a prefix of repeated $122$, including internal cuts, the positive
rational orbit is $23/5\to37/5\to29/5\to23/5$. Its native
cylinder gives $5Y\equiv c\pmod{2^{B+1}}$ for
$c\in\{23,37,29\}$. Suppose $d\ge6$ and $B\ge d+3$. Then
$c<2^d$ and $5L-c=j2^d$ with $-1<j<5/3$. The case $j=0$ is
impossible since $5\nmid c$, so $j=1$. Consequently
$5X+1\equiv0\pmod{16}$ and $X\equiv3\pmod{16}$.
Writing $X=16h+3$, its first exponent is one and the next numerator
is $8(9h+2)$, whose exponent is at least three. This contradicts the
binary left word. Hence $B\le d+2$. Since
$B\le(5t+2)/3$ and $A\ge3t/2-1$,

$$
B-A\le B/10+8/5\le(d+18)/10<d.
$$

This excludes the mode for $d\ge6$; smaller debts lie in the explicit
finite seed census, not in this general argument.

For repeated $1122$, every right fragment has $B\le3t/2+1$, while
every paired left fragment has $A\ge3t/2-1$. Thus $B-A\le2<d$.
These are complete pure-mode restrictions, not coverage of mixed words.

## An ordinary completed switch

The first mode may legally exhaust its free allowance and complete a
new block. Take the actual ordinary pair

$$
X=12281345,\quad Y=25755847648875=2^{21}X+419435,
$$

with both phases $B$, left word $2222(1122)^3$ and right word
$(122)^4,1122$. The first carry numerator is $-838846$, so the
first row crosses. The first four right blocks use 20 divisions,
beyond the free allowance $21-3=18$. Both full words are native
and use 16 odd steps and 26 divisions. Their endpoints are

$$
X'=7877827,\quad Y'=16520988760291
=2^{21}X'-11888413.
$$

A further common one is native and yields carry $-18881195$.
This is a completed ordinary mode switch, not just a prefix that
fails its next forced symbol. It pays no net debt. It refutes a
prohibition on switching after the initial free allowance, not
confinement of the complete mixed return.

## Periodic shadow arithmetic

More generally let a positive right periodic point be $c/q$, with
odd $q$ coprime to three and $(c,q)=1$. A native right prefix with
division sum $B$ gives $qY\equiv c\pmod{2^{B+1}}$.
If $c<2^d$ and $B\ge d$, the seed interval implies

$$
qL-c=j2^d,\qquad 0<j<q/3,\qquad
qX+j\equiv0\pmod{2^{B+1-d}}.
$$

Indeed $-1<j<q/3$. The case $j=0$ requires $q=1$, after which the
remaining cylinder forces even $X$. Odd $X$ also makes $j$ odd.
Thus the left low bits shadow the negative rational point $-j/q$.
The $q=5$ argument above forces an early forbidden left exponent.
There is no uniform bound here for arbitrary denominators, large
$c\ge2^d$, or mode changes.

On a fixed $q$-lattice with $(q,3)=1$, binary native dynamics is
injective: a predecessor of numerator $n$ must satisfy
$2^a n\equiv q\pmod3$, and at most one of $a=1,2$ can do so.
A negative shadow that later becomes positive therefore cannot enter
a binary periodic orbit, whose predecessor is already fixed. This
does not exclude an unbounded nonperiodic binary path.

The exact first test takes every positive periodic label word of
length one through six with reduced denominator at most 3000, at
block starts. It has 28 word/point entries, including repetitions,
and 1504 odd indices $0<j<q/3$. Every tested shadow exits the paired
grammar within 12 symbols; the longest accepted prefix has length
11, at $c/q=10105/1753$, $j=167$, word $22211222212$.
This finite test is reproducible in the shared evidence. It is not
an escape bound for arbitrary $q$ or internal cuts.

## Surviving gap

At a mixed-mode change, the signed carry and its new dyadic cylinder
must be coupled with the full ternary history. Pure-mode bounds do
not reset themselves. The
[[research/g0_cycles/nonone_returns/inverse_seed_cones|debt-height and arithmetic-rank attempts]]
make this missing input precise and give one parametric inverse
exclusion. All proofs here are author-recorded, and the stated
finite tests have only their declared scopes. No complete ordinary
source or lower primitive original rank is constructed by these
open pairs.
