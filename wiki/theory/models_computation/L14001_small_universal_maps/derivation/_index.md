---
name: theory/models_computation/L14001_small_universal_maps/derivation
title: From a prime test to two letters
desc: |
  A base-five word needs ten rules. The same two counter moves
  also work with a base-four word at 12 and a binary word at 14.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-17T20:40:35Z
---

# From a prime test to two letters

[[theory/models_computation/L14001_small_universal_maps/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/derivation/cycle|cycle]]: One division row clears powers of 28. At a simulated halt two
ordinary exit rows return to the same value in five scalar steps.

[[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|inverse_pair]]: Two ordinary transfers undo each other at a halt. Every point
of one arithmetic progression lies on a different cycle of the
same length. The first visit recovers the answer.

[[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|reach_one]]: Row 15 both runs a loop and exits the halving control. This frees
row 1 for a reset. The first visit to that row gives the output.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset|reset]]: At moduli 35 and 36 a countdown reads the incoming instruction
and recovers its next address. A reserved row can reset, fix or
expose the final register.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|reset10/]]: One map gives complete reachability of 1 and complete divergence
even on powers of 2 alone or powers of 5 alone. Nine rules strictly
increase their inputs. The last resets to 1.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|reset12/]]: Eleven rules increase every input outside the reset class. The
remaining rule sends its class to 1. One map gives complete
reachability even on powers of 2 and on powers of 3.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|reset14/]]: One transfer loop handles halving and two floor operations. Every
input outside the reset class increases. The only cycle is 1 and its
basin is computably enumerable complete.

[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|reset15/]]: A common exit for two transfers frees the class of 1 for a reset.
Every other step strictly increases the input. Thus 1 is the only
cycle, and reaching it is complete for computably enumerable sets.

[[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|shared_row]]: Three subtraction loops can pass zero. Row 11 recovers the right
control in each case. The two rows for halving also close a cycle
on every positive integer congruent to 235 modulo 242.

[[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six_controls]]: Keeping an extra factor of five lets one loop both reload and
consume. The first visit to 131 modulo 162 recovers the output.

[[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|six_cycle]]: Both requests divide by 341. Rows 3, 6 and 9 handle several
transitions apiece. Every halt reaches a six-cycle and the first
visit to 115 modulo 162 preserves the answer.

***

For the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|ten rows]] first check the [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/word|three operations]] of the rotating word. The placement fixes the digit
counts between labels. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset10/rows|scalar table]] handles both
possible overrun ranges with a shared multiplication.

For the [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|twelve rows]] use the same virtual counters
and grid as at 14. Replace the binary word with a
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/word|base-four word]] and use one column to select the operation.
The [[theory/models_computation/L14001_small_universal_maps/derivation/reset12/powers|power inputs]] reach two different controls of
the same table.

At 14 start with the [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/word|rotating binary word]]. A failed
request changes the operation on the data and the displacement of
the marks. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|scalar construction]] implements
both floors and the terminal subtraction.

For the [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|reset at 15]],
start with its [[theory/models_computation/L14001_small_universal_maps/derivation/reset15/input|unary program]].
One or two passes implement each counter instruction. The remaining
tables use a finite guarded program as in the
[[theory/models_computation/L14001_small_universal_maps/_proof|proof of L14001]]. A row tests divisibility of $N>0$
by a prime $p\le17$. It sends $N$ to $103uN/p$ on success and $103wN$
on failure, with fixed positive integers $u,w$ and a destination for
each branch. Write $D$ for the desired scalar modulus.

At 15 the separate [[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|inverse pair]]
uses two ordinary rows to close the halt cycle. It uses the same
pass words as the 18-row constructions with a different block size.
At 18, start with the program in Section 1 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|six-cycle construction]].
The [[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control proof]] uses that same
program with simpler scalar rules. The remainder of the six-cycle
construction gives a second implementation with a short halt period.
The [[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|reset at 18]]
shares row 15 between two controls and stops on row 1.
The rest of this page covers 22, 28, 35 and 36.

## One pass

Use $(a,b)=(gN+c,0)$ at the start of a guard. Take $(g,c)$ to be
$(30,7),(60,14),(60,29),(60,9)$ at $D=22,28,35,36$ respectively.
A succeeds when $a>0$ and adds $(-1,2)$. B succeeds when $b>0$
and adds $(1,-1)$. On failure A adds $(0,3)$ and B adds $(2,0)$.

Let $d,k$ be positive multiples of $g$ and put $W=2d+k$. We construct
a pass sending $(dG+c,0)$ to $(WG+c,0)$ for every integer $G\ge1$.
Read words left to right. A successful BA leaves $a$ unchanged and
adds one to $b$.

| $D$ | Initial word | Repeated word | Drain |
| --- | --- | --- | --- |
| 22 | $A^{d+7}(BA)^{k-12}$ | $A^d(BA)^k$ | BB |
| 28 | $A^{d+13}(BA)^{k-19}A$ | $A^{d-1}(BA)^k A$ | BB |
| 35 | $A^{d+29}(BA)^{k-34}$ | $A(BA)A^{d-1}(BA)^{k-1}$ | BBBB |
| 36 | $A^{d+9}(BA)^{k-14}$ | $A(BA)A^{d-1}(BA)^{k-1}$ | BBBB |

The initial word consumes $d+c$ units of $a$. It leaves $b=W+h$
with $h=2,9,24,4$ respectively. Each complete repeated word consumes
$d$ and adds $W$. In either word the first A makes the first BA safe,
and the A within BA is funded by its B. The other A's have enough
units as long as a full group remains. After $G$ completed words the
first A of the next word fails with $b=GW+h$ and branches immediately
to the drain.

At 22 the failed A leaves $GW+5$ units of $b$. This is odd, so the
second B in the last pair fails, adding two and giving $a=GW+7$.
At 28 the failed A leaves $GW+12$ units to transfer in pairs until the first
B of a pair fails, adding two to $a$. At 35 or 36 it leaves $GW+c-2$ units, three modulo
four. The fourth B in the last group fails, adding the missing two to
$a$. This proves the pass identity. The precise values at the two
failure sites will also determine the residues in the scalar divisions.

## One guard

First take $d=k=g$. Count completed words modulo $p$ by using $p$
copies of the repeated word, starting with copy $1\bmod p$ after the
initial word. On success advance the index cyclically. The failed A
selects one of two drains according as the index is zero or nonzero.
The resulting first coordinate is $3gN+c$.

Write $(s,t)=(p,103u)$ in the zero-residue case and $(1,103w)$ in the
other. After the drain take a second pass with
$$
 d=3gs,\qquad k=gt-2d,\qquad G=N/s .
$$
Here $k\ge g$ since $t\ge103$ and $s\le17$. This pass needs just one
repeated word. After its drain we have $a=gtN/s+c$, $b=0$.
The failed B goes to the destination guard. If that destination halts,
it goes to a special halt letter for 22, 35 and 36. For 28 the program first
executes $A^5BAB$ and then goes to a special halt letter. These eight
successful letters change $(60N+14,0)$ to $(60N+10,10)$ at the final
register $N$.

## Turning a finite program into addresses

Number the individual letters of this finite directed graph from 1 to
$m$, starting with the first guard's first A. Include the halt letter. A loop
reuses the same letters. Put
$$
 v=8m+8,\qquad S=\left(\prod_{1\le r\le v,\ r\ {\rm odd}}r\right)^2,
 \qquad M=vS+\mu ,
$$
where $\mu=51,29,21,1$ for $D=22,28,35,36$ respectively. Thus $S\equiv1\bmod4$,
and $S$ is divisible by 15 and by $\mu$ since even the first word
has more than 29 letters. The addresses are $i=tS$ with
$1\le t\le v$. Use even $t$ at 22, 35 and 36. At 28 use all $t$ except
$3\bmod4$. Start at $2S$. For each letter $\ell$ allocate its two
possible outgoing addresses in the disjoint interval
$[8\ell S,(8\ell+8)S)$. Each such address holds a copy of its
destination letter with that letter's own outgoing addresses.

**At 22** the initial word starts with odd $a$ and ends with even
$a$. Each repeated word and each drain pair starts with even $a$.
Every success flips parity and every failure preserves it. Thus the
parity at each letter is fixed. For A take $\epsilon_\ell=(a+1)\bmod2$,
for B take $\epsilon_\ell=a\bmod2$, and put
$$
 j_\ell=(8\ell+2\epsilon_\ell)S.
$$
A success goes to $j_\ell$ and a failure to $j_\ell+4S$. In particular
every halt address is 2 modulo four since it comes from a failed B
at odd $a$. Give the halt letter target zero.

**At 28** the parity of $a$ starts even and flips on every success.
The initial and repeated words have even length and all failures occur with $a$ even.
Choose the success address $j_\ell=(8\ell+r)S$, $r=1$ or $2$, so
$a+j_\ell$ is even for A and odd for B. Either failure goes to $j_\ell+4S$.
Every odd address must carry an even target, as follows.
An A at odd $a$ has an odd target. It succeeds and leads to A
at even $a$, including across word boundaries. B in a BA pair
starts at odd $a$, so B at even $a$ occurs only at the first
letter of a drain pair. Success there leads to B at odd $a$,
and failure leads to A at even $a$. In the final eight letters
the target parities are $0,1,0,1,0,0,0,0$, and the halt target
is zero. In particular the halt address is even.

**At 35 and 36** the value of $a\bmod4$ is fixed at each letter.
It starts at 1, is zero at repeated-word and drain entries and returns
to 1 on leaving the drain. Within a word track the changes above.
For each nonhalt letter choose its required incoming address class
$\rho=2$ or $4$ modulo four so that
$$
 (a+\rho+2)\bmod4 \in
 \begin{cases}\{0,1\}&\text{for A},\\ \{2,3\}&\text{for B}.\end{cases}
$$
The first A and the halt letter both use 2. A letter $\ell$ with
successor $u$ has target $j_\ell=(8\ell+\rho(u))S$. A failure goes
to $j_\ell+2S$. Indeed at the first A of the repeated word, success
leads to B at $a\equiv3$ and failure to B at $a=0$, requiring 2 and 4.
At the fourth B, success leads to B at $a\equiv0$ and failure to A
or halt at $a\equiv1$, requiring 4 and 2. The halt letter has target 0.

**Congruences.** Let $j(i)$ be the success target of the letter
placed at $i$, using $2S$ for unused addresses. Take $C$ to be the
least positive solution of
$$
                 C\equiv j(i)\pmod {d_i},\qquad d_i=M+i ,
$$
requiring $C$ even at 22 and 28. All moduli and targets are divisible by $\mu$.
Write $C=\mu C'$ and divide the system through by $\mu$.
The reduced moduli $1+(v+t)S/\mu$ have no common odd prime in
pairs. Such a prime would divide a difference of two indices while
being coprime to $S/\mu$, which still contains every odd prime up
to $v$ because the product was squared. At 22, 35 and 36 the moduli
are odd, so prescribing even parity at 22 poses no restriction.
At 28 each odd index is $1\bmod4$, so the corresponding
reduced modulus is $2\bmod4$ since $S\equiv\mu\equiv1\bmod4$.
Its reduced target is even. Thus at 28 the additional requirement
that $C'$ be even is compatible with every congruence. The Chinese
remainder theorem applies in all four cases.
All targets satisfy $0\le j(i)<M$, so the remainders are exact.
The construction is effective even though the constants are large.

The [[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|22-row construction]] and
[[theory/models_computation/L14001_small_universal_maps/derivation/cycle|28-row construction]] read the letter
from its outgoing address. The [[theory/models_computation/L14001_small_universal_maps/derivation/reset|reset constructions]]
read it from the incoming address.
