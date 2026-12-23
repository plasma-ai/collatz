---
name: theory/models_computation/L14477_class_transposition_generator_bounds/_proof
desc: |
  Simulate a shifted binary mask by valuation changes, then by
  a two-counter machine. Connect all terminating computations
  for transitivity or bound all backward paths with a valuation
  clock for the finite-orbit problem.
tags: []
sources: []
created: 2026-12-23T04:45:48Z
updated: 2026-12-23T04:45:48Z
---

# theory/models_computation/L14477_class_transposition_generator_bounds/_proof

***

Use the [definitions and counts](_index.md). Transitivity
requires that for each supported nonnegative input a finite
word sends it to one fixed such input. Support membership
is decidable by testing the generators. Finiteness of every
orbit requires for each signed integer a finite set containing
it closed under every generator. Both certificates are
decidable given the witness, yielding the two upper bounds.

## 1. Source and common conventions

Use the reduction in Sections 1 through 6 of the
[[research/models_computation/ct_finite_orbits/eight_generators|eight-generator argument]]
of [[theory/models_computation/L13480_eight_transposition_finite_orbit_completeness/_index|L13480]].
From a uniform FRACTRAN halting instance it computes an even
$M\ge2$ and $d\ge2$. At a pair $(A,N)$ with $A$ even,
$A\ge M$ and $N\ge1$, find the least $r\ge1$ with
$\lfloor A/2^r\rfloor$ odd and $d\mid rN$. Stop if none
exists. Otherwise replace the pair by
$$
 \left(M+\lfloor A/2^r\rfloor-1,\ N+rN/d\right).
$$
Section 5 applies to any infinite sequence of such restarts,
including an arbitrary initial mask. It yields a nonhalting
source computation. Section 6 supplies an infinite sequence
starting at $A=M$ if uniform halting fails. This is the
only hardness input.

In every construction include $J=\tau_{0(2),1(2)}$.
Contract its edges, identifying $2i$ and $2i+1$ with
$i$. Each further row joins an even class to an odd class.
A formula taking $i=a+mt$ to $j=b+nt$ with canonical
residues means the transposition between $2a$ modulo $2m$
and $2b+1$ modulo $2n$. The contracted orbit graph has
these undirected edges. Statements about nonnegative inputs
use $i\ge0$. For finite orbits we use signed $i$.

To increase the count by one, split any bridge row into the
two rows obtained by taking even and odd parameters $t$.
The edge union and hence the orbit relation stay the same.
This operation need not preserve the generated group. The
pieces always join $2i$ to $2i+1$ and have power-of-two
moduli. Distinctness from the other rows is checked below.

Both simulations scan the binary digits of $A$ from low
to high. To advance one digit they run the following update
$N$ times, starting initially at $U=Q=0$. At $U>0$
subtract one. At $U=0$ set $U=d-1$ and increase $Q$ by
one. After $rN$ updates,
$$
 U=d\lceil rN/d\rceil-rN,\qquad Q=\lceil rN/d\rceil .
$$
A set bit with $U=0$ accepts. Add $Q$ to $N$, clear $Q$
and restart. Bit zero is clear at every restart.

## 2. Fourteen generators

Write $x=i+1>0$. Two rows multiply $x$ by 5 and 7
respectively. A third row $\tau_{2(24),1(4)}$ joins
$6y-4$ to $y$ for every positive odd $y$.
Use the six valuations of $x$ at
$2,11,3,113,163,13$ respectively as
$Y,U,Z,D,W,Q$. The following table specifies the remaining ten rows.
A plus sign in a guard means positive. An arrow between
registers transfers one unit.

| Row | Guard | Change |
| --- | --- | --- |
| 1 | $Y\ge3,D+,W=0$ | $Y-2,Z+1$ |
| 2 | $Y=2,U+,D+,W=0$ | $Y-1$ |
| 3 | $Y=2,U=0,D+,Q+$ | $Q\to D$ |
| 4 | $Y=2,U=0,D+,Q=0$ | $Y+(M-1)$ |
| 5 | $Y=1,U=0,Z+,D+$ | $U+(d-1),D\to W,Q+1$ |
| 6 | $Y=1,U+,Z+,D+$ | $U-1,D\to W$ |
| 7 | $Y+,Z+,D=0$ | $Z\to Y$ |
| 8 | $Y\ge2,Z=0,W+$ | $W\to D$ |
| 9 | $Y+,D=0,W=0$ | $Y-1$ |
| 10 | $Y\ge2,Z+,D+,W+$ | $W\to D$ |

Each row needs only **one** transposition. Multiply the
prime powers for all the indicated lower bounds, including
the exponents in equalities, to obtain $h$. Let $l$ be the
product of the primes tested for exact equality. Use the
progression $x=h(1+lt)$ and multiply it by the rational
$\lambda$ obtained by exponentiating the change column at
the six primes. The guards give $\lambda h$ integral.
The two contracted indices have residues $h-1,\lambda h-1$
and moduli $hl,\lambda hl$, respectively. These are
canonical even if $l=1$. Every edge realizes the stated
change. Conversely a guarded $x$ has $x/h$ a unit modulo
$l$. Multiplications by 5 and 7 realize its inverse there,
without changing any register. Indeed the odd part of $l$
divides one of $3,11\cdot13,113\cdot163$ and its even
part divides two. The [unit checks](evidence/_index.md)
verify generation at all three odd moduli. This proves
existence of a path realizing the row at every guarded
input. The ten pairs $(h,l)$ are distinct by their guards
and $h>1$. The two pure multipliers start at $h=1$.
The extra row $6y-4\mapsto y$ has slope $1/6$, different
from every other slope. None has slope one.

### The connected terminal set

Every odd $y$ belongs to one component. Here are the
reversible moves on odd arguments used for this assertion.
The first four letters have lowercase inverses.

| Letter | Image |
| --- | --- |
| $F$ | $5y$ |
| $G$ | $7y$ |
| $S$ | $7y-4$ |
| $Q$ | $25y-16$ |
| $U$ | $3y-2$ |
| $D$ | $(y+2)/3$ |

Use only positive integral results. The last two letters
are mutual inverses and require the output of $U$, or
the input of $D$, to be coprime to $113\cdot163$.
These letters denote moves here only. For $S,Q$ go to
$6y-4$, multiply by 7 or 25, then undo the affine move.
For $U$ go to $2(3y-2)$ and use row 9 to halve.
The preliminary multiplications by 5 and 7 can be undone
after halving since the halving commutes with them.

The [certificate](evidence/_index.md) proves the following
finite facts. The 71 rows $(m,r)$ in the data partition
all integers $y=mt+r$ by residues modulo 18375. In each
row the listed words read left to right have positive odd
intermediates for every odd $y>2598$, ignoring only the
coprimality tests. Their final values are smaller than $y$.
For this check propagate the two coefficients of $at+b$
through every move. All divisions are exact on both
coefficients. Positivity and strict decrease follow by
checking the first $t$ above the cutoff and the slopes.
For each word and each prime $113,163$, record the roots
of the tested forms modulo that prime. For every residue
modulo 113, among the words still available the intersection
of their blocked sets modulo 163 is empty, with at least
one word available. Thus at least one descent works for
each argument. Finally a search from one restricted to
arguments at most $2^{17}$ reaches all 1299 odd arguments
through 2598. Induction proves the assertion.

In addition $Y=1,Z=0$ means $x$ is 2 or 10 modulo 12.
In the latter case multiply by 5 to reach 2 modulo 12.
The affine move now reaches an odd argument. When
$D=W=0$ repeated row 9 also reaches an odd argument.
Thus all states with $Y=0$, with $Y=1,Z=0$, or with
$D=W=0$ belong to one component. Collapse these states
to a terminal symbol.

### Correctness in both directions

On the remaining states choose rows 8 and 10 in preference
to 3 and 4 when both are available. The table now defines
a deterministic successor. Indeed at $Y=1$ we have $Z>0$
and rows 5 through 7 apply according to $D,U$.
At $Y\ge2$ restore $W$ to $D$ whenever $W>0$ and
either $Z=0$ or $D>0$. For $D=0,Z>0$ use row 7.
Otherwise $W=0,D>0$ and rows 1 through 4 decide.

Every edge preserves whether this successor reaches the
terminal. For the only competing choices $Y=2,U=0,D>0$
and $W>0$. Doing one step of 3 or 4 before restoring all
$W$ gives the same result as doing it just afterwards.
After row 4 the new $Y=M+1\ge3$ still permits restoration.
The multiplier edges preserve all registers and the
affine edge stays inside the terminal. For rows originating
in the terminal, the only possible nontrivial case is
$D=W=0$, preserved by 7 and 9. This checks also the use
of any edge backward.

Start with
$$
 (Y,U,Z,D,W,Q)=(M+1,0,(A-M)/2,N,0,0).
$$
At the beginning of each bit test $Y+2Z-1$ is the
remaining mask, $D=N$, $W=0$. Row 1 leaves this mask
unchanged until $Y=1$ or $2$, according as its low bit
is zero or one. On acceptance rows 3 and 4 realize the
required restart because $2Z$ is the remaining mask
minus one. On rejection row 2 clears a set bit if needed.
If $Z=0$ this ends in the terminal. Otherwise rows 5
and 6 perform the $N$ updates from Section 1, row 7 moves
all $Z$ into $Y$, and row 8 restores $D$. The remaining
mask has been divided by two with rounding down.

Arbitrary initial states also reach a test or the terminal.
At $Y=1$ finish the scan, then transfer $Z$ and restore.
At $Y\ge2$ restore if possible, or finish the transfer
when $D=0,Z>0$ and then restore. Each operation exhausts
one finite register. Tests without acceptance strictly
reduce a positive remaining mask until termination.
Any acceptance produces a start of the displayed form
with $A=M+2Z$ and positive data. Uniform halting therefore
connects every point to the terminal. A nonhalting
computation instead supplies a state which cannot connect
to it, by the edge invariant. Including $J$ there are
$1+2+1+10=14$ generators.

## 3. A common two-prime table

For the next two constructions write $i=24(y-1)+q$ with
$0\le q<24$. For transitivity $y\ge1$. For finite orbits
allow $y\in\mathbb Z$. For $y\ne0$ put $a=v_2(y)$,
$b=v_3(y)$. The sign and cofactor of $y$ prime to six
are preserved on all simulation steps. At ordinary entries
$b=0,a>0$ the five registers $Y,Z,U,D,Q$ are the
valuations of **$a$** at $2,3,5,7,11$. Large constants in
these registers affect exponents only. Put $C=11\cdot5^{d-1}$
and use parameters
$$
 (T,R)=(1,2^M)\quad\text{for transitivity},\qquad
 (T,R)=(13,13\cdot2^M)\quad\text{for finite orbits}.
$$

In states 1 through 9 an entry with $a\ge p$ loops by
$(a,b)\mapsto(a-p,b+m)$. Otherwise $r=a<p$ selects
an exit $(r',q')$ replacing $a$ by $r'$ and moving to
$q'$ with $b$ unchanged. A star means that the step goes
to state 0 with $r'=0$ for transitivity and is absent
for finite orbits.

| State | $p$ | $m$ | $r=0$ | Other remainders |
| --- | --- | --- | --- | --- |
| 1 | 4 | 1 | $(0,10)$ | $1,3\to(r,11)$ and $2\to(1,12)$ |
| 2 | 7 | 1 | $(0,13)$ | $(Tr,14)$ |
| 3 | 5 | 1 | $(0,15)$ | $(Cr,16)$ |
| 4 | 2 | 1 | $(0,17)$ | star |
| 5 | 2 | 1 | $(0,17)$ | $(1,18)$ |
| 6 | 3 | 1 | $(0,19)$ | star |
| 7 | 3 | 1 | $(0,19)$ | $(r,10)$ |
| 8 | 5 | 5 | $(0,15)$ | $(r,20)$ |
| 9 | 11 | 1 | $(0,21)$ | $(Rr,22)$ |

In states 10 through 22, while $b>0$ loop by
$(a,b)\mapsto(a+l,b-1)$. At $b=0$ move to $q'$.
The last column changes this destination to 0 at
$a=b=0$ in the transitivity construction only.

| State | $l$ | $q'$ | Divert at zero |
| --- | --- | --- | --- |
| 10 | 3 | 1 | yes |
| 11 | 4 | 2 | |
| 12 | 2 | 8 | |
| 13 | 2 | 3 | |
| 14 | $7T$ | 4 | |
| 15 | 1 | 2 | yes |
| 16 | $5C$ | 2 | |
| 17 | 7 | 5 | yes |
| 18 | 2 | 6 | |
| 19 | 2 | 7 | yes |
| 20 | 1 | 9 | |
| 21 | 7 | 9 | yes |
| 22 | $11R$ | 1 | |

### Realization and counts

For each source and target index use the even and odd
copies as in Section 1. The first loop takes
$y=2^p t$ to $3^m t$ and the second takes $3t$ to
$2^l t$. A remainder exit takes $2^r(2t+1)$ to
$2^{r'}(2t+1)$. A zero exit of the second table uses
the two classes $y=3t+1,3t+2$ unchanged. When diverting
at zero split these into four classes modulo six,
diverting the odd classes. For a formula $y=kt+s$
use $1\le s\le k$ by shifting the common parameter
if both sides have zero residue. Then $24(s-1)+q$
is canonical modulo $24k$. Every modulus uses only
2 and 3. The source classes are disjoint. Loops change
the modulus, and all other rows change state, ensuring
distinctness from bridge pieces.

For transitivity, state 23 goes to state 0 preserving
$y$, and state 0 joins $y=2t+1,2t+2$ separately to
$t+1$, connecting every positive $y$ there by descent.
The counts are
$$
 1+51+3\cdot13+2\cdot5+1+2=104 .
$$
For finite orbits states 0 and 23 are unused, the three
star exits are omitted and no zero exit is diverted.
The count is $1+48+3\cdot13=88$.

### Forward behavior

A pair of table visits starting with $b=0$ returns to
$b=0$ with $a$ changed to
$r'+lm\lfloor a/p\rfloor$, unless it stops.
This verifies the following register operations.

- State 1 converts pairs of units of $Y$ into units of
  $Z$ by factors $3/4$ until $Y=0$ or $1$. At zero go
  to 2. At one divide $a$ by two, clearing $Y$, and go
  to 8. State 8 goes to 2 if $U>0$ and to 9 otherwise.
- State 2 at $D>0$ transfers a unit of $D$ to $Y$ and
  goes to 3. State 3 applies one update of Section 1
  and returns to 2. At $D=0$ state 2 multiplies $a$
  by $T$ and goes to 4. The factor 13 has no effect on
  the five registers.
- State 4 requires $Y>0$ or stops. It transfers one
  unit of $Y$ to $D$ and 5 repeats until $Y=0$, then
  goes to 6. State 6 requires $Z>0$ or stops. It
  transfers a unit of $Z$ to $Y$ and 7 finishes the
  transfer, then returns to 1.
- State 9 transfers all $Q$ to $D$ by factors $7/11$.
  Then it multiplies $a$ by $R$ and returns to 1.

At state 1 start with $a=2^M3^{(A-M)/2}7^N$, $b=0$.
The effective mask is $Y+2Z$. State 1 reads its low
bit and leaves $Z$ equal to the quotient on division
by two. A set bit accepts exactly when $U=0$.
At acceptance state 9 restores $Y=M$ with this quotient
still in $Z$, giving the required new mask. On rejection
$Y$ temporarily counts the scanned units of $D$.
The check at 4 requires a nonempty scan and the check
at 6 requires a remaining digit. Returning to 1 after
7 gives the shifted mask. This simulates Section 1.

Any initial positive $a+b$ stays positive up to a stop.
Within one visit to the second table it synchronizes
to $a>0,b=0$. The inner transfers all terminate by
decreasing the register consumed. An infinite run must
therefore visit state 1 infinitely often. From a synchronized
entry to 1, each two-step return $1\to10\to1$ preserves
$Y+2Z$ but decreases $Y$ by two. Thus each digit test finishes. A
rejection returning through 7 halves the mask with rounding
down, with zero causing a stop. An infinite run therefore
has infinitely many acceptances through $8,20,9$. Ignore any
initial fragment entering 9 elsewhere. Between consecutive
acceptances at least one scan occurs since the restored
$Y=M$ is even. A completed scan ensures $D>0$.
At the next acceptance $U=0$ and state 9 clears $Q$.
Thus from the second such restart on, the five registers
encode a genuine source run, regardless of extra factors
of $a$. This rules out infinite computations in this
sector under uniform halting.

For transitivity, at $a=b=0$ the first table always takes
its zero exit, and the five diversions in the second table
send every such path to state 0 by inspection. All points
then connect under uniform halting. Conversely a nonhalting
source gives a path missing state 0 forever. Whether
state 0 is reached is constant on undirected components
because outside 0 every vertex has exactly one successor
and both rows from 0 remain in 0. This proves the second
transitivity assertion.

### Backward behavior for finite orbits

The unused states are isolated after contraction. At
$y=0$ only the unchanged-state loop rows apply in either
direction, fixing the contracted vertex. For $y\ne0$
the sector $a=b=0$ is finite at fixed cofactor and
separate since neither crossing direction is possible.
Consider positive $a+b$. Assign the positive integer
$$
 H=5(a+(p/m)b)\quad\text{in the first table},\qquad
 H=5(a+lb)\quad\text{in the second}.
$$
Loops and second-table exits preserve $H$. At a first-table
exit to a state with increment $l$, the ratio is $lm/p$,
since $r'=(lm/p)r$ for every retained exit. Thus $v_{13}(H)$
never decreases and increases by one at exits $2\to14$
and $9\to22$. These are the only factors of 13 in the
ratios. A nonhalting source path uses infinitely many
such exits and gives an infinite orbit. The required
initial $a$ is realized by $y=2^a$.

On any infinite backward path these two exits would
eventually be absent. There cannot be infinitely many
consecutive reversed loop steps since $H$ stays fixed
and one coordinate decreases. Contracting the visits
to each pair of tables, the only remaining directed
cycles of first-table labels are the self loops at
$1,5,7,9$ and the pair $2,3$. This follows by following
the listed destinations after removing the two exits.
On these cycles each forward lap increases respectively
$v_3(H),v_7(H),v_2(H),v_7(H),v_2(H)$ by one. For the pair
the product is $(2/7)(1/5)$ or $(2/7)C$, both with
2-adic valuation one. A backward path eventually confined
to any such cycle is impossible. Thus every ancestor tree
is finite by finite branching. Under uniform halting each
forward path in this sector ends at a missing exit, so
its entire undirected component belongs to the finite
ancestor tree of that terminal vertex. This proves the
finite-orbit assertion for both signs.
