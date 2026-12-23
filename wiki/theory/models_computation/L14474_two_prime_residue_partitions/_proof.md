---
name: theory/models_computation/L14474_two_prime_residue_partitions/_proof
desc: |
  Simulate an injective computation on two counters. A return expands
  an entire class. Without a return, splitting one
  orbit of classes gives a partition of all signed integers.
tags: []
sources: []
created: 2026-12-23T04:44:04Z
updated: 2026-12-23T04:47:04Z
---

# theory/models_computation/L14474_two_prime_residue_partitions/_proof

***

We prove the [claim](_index.md) by reducing nonhalting. Fix two
distinct primes $p,q$ with $p$ odd. Only moduli supported on
$\{p,q\}$ will occur in the word. Candidate partitions can use
arbitrary positive moduli.

## 1. A computation with two distinguished ends

We need a finite control with two nonnegative counters, a partial
injective step, and states $S,H$ with no incoming and no outgoing
step respectively. Each rule tests the state and counter zero
flags and changes at most one counter by one. From $(S,0,0)$ the
run reaches $(H,0,0)$ if the input computation halts. Otherwise it
continues forever in states disjoint from its reflected copy, with
$H$ in that copy. We give the construction to specify the behavior
required of the machine away from its intended input.

Start with any deterministic computation from a fixed input.
Its halting test can be implemented on finitely many counters
initially zero, with increments, positive decrements branching
separately on zero, and changes of state. Indeed, a Turing tape
uses two stacks around a current symbol in the control. A stack
stores nonzero digits in a fixed base with top digit least
significant and empty stack zero. A push multiplies by the base
and adds the digit. A pop divides with remainder, reading blank
on the empty stack. Transfer to an empty temporary counter,
adding a base at each decrement for multiplication or counting
complete groups in the control for division, then transfer back.
A finite preamble writes the input. Use a fresh initial state
without incoming rules and a single stopping state. This also
works for a search for a counterexample to any computable
universal predicate, giving the required many-one source for
$\Pi^0_1$ hardness.

### Recording the incoming branch

Add a history counter $h$ and a temporary counter $w$, initially
zero. For each control state with $K-1>0$ incoming branches number
them $1,\ldots,K-1$, counting the two outcomes of a conditional
separately. After the ordinary operation on branch $r$ enter its
private transfer, requiring $w=0$ at entry. Transfer $h$ to $w$
one unit at a time. When $h=0$, enter position $r$ of a ring
shared by the branches into this target. Even a target with
a single incoming branch gets a ring, with $K=2$.

At each position $j>0$ increment $h$ and go to $j-1$. At position
zero, if $w>0$ decrement it and go to a separate state which
increments $h$ and enters $K-1$. If $w=0$ go to the target.
The net replacement is $h\mapsto Kh+r$, restoring $w=0$.
Both history loops terminate at each simulated step.

For clarity, implement the private transfer by a test state
entered by a guarded unchanged step with $w=0$. A positive $h$
is decremented into a fresh state whose unconditional increment
of $w$ returns to the test. Use a separate entry state after the
ordinary operation. The two images entering the test are
distinguished by $w=0$ versus $w>0$. At a positive ring position
the two images are distinguished by $h=0$ versus $h>0$. All
other targets have at most one incoming operation. In particular
the step is injective on all configurations. At each target the
new zero flags determine the incoming operation if one exists.
Here an increment is one operation regardless of the previous
flag of the incremented counter.

### Encoding the counters in two

Encode the whole counter vector $c$ by
$X=\prod_i l_i^{c_i}$ for distinct primes $l_i$ outside $\{p,q\}$, with
a second counter $Y=0$. These primes are constants in a finite
program. They will not enter any class modulus.

The following reversible division with remainder by a fixed
integer $b\ge1$ uses states $R_0,\ldots,R_{b-1}$. Enter $R_0$
with $Y=0$. While $X>0$, decrement $X$ and advance one
position, going from the last position to a separate state
where an unconditional increment of $Y$ returns to $R_0$.
At $X=0$ leave $R_j$ at its own output $j$. This sends $(X,0)$
to $(0,\lfloor X/b\rfloor)$ at output $X\bmod b$. Each step
has an exact reverse with zero tests. In particular the two
incoming images at $R_0$ have $Y=0$ and $Y>0$, and a decrement
of positive $X$ has the unrestricted reverse increment. Use
fresh entry and exit states and reverse every arrow including
its image guard when reversing a program.

Division by $b$ followed on output zero by reversed division by
one performs exact division, leaving other outputs disconnected.
Division by one followed by reversed division by $b$ from output
zero multiplies by $b$. To test divisibility without changing
the input, divide by $b$ and run a reversed copy from the
indicated output, with a separate copy for each of the two
answers. Within each copy the different remainder outputs
are distinct states. These tests arranged in a binary tree
dispatch a positive $X$ to a leaf labeled by all old zero flags,
restoring $(X,0)$. A reversed tree merges those leaves.

For every old state use an incoming reversed tree, a main state
and an outgoing dispatch tree. Connect these to one another only at $X>0,Y=0$.
From each outgoing leaf with a defined operation perform its
multiplication, exact division or identity in private states.
Dispatch again on the new zero flags, connecting each possible
result to the corresponding incoming leaf at the target.
Only connect patterns possible for the old operation and its
source flags. There is at most one wire to any such leaf.
Indeed the new flags identify the operation, and the source
flags follow except possibly before an increment. To handle
that exception, **before** performing an increment merge its
two source leaves by a reversed divisibility test on that
counter's prime, keeping all other flags fixed. Use just the
corresponding arm when only one flag was possible. Thus only
one copy of the increment feeds a given target pattern.
Every other wire is between private ports, with unused ports
left open. Local injectivity holds even at configurations
unreachable from the intended input. The arithmetic just proved
gives the simulation from every encoded main configuration.

Omit the incoming tree at the fresh initial state. Enter its
main state from $S$ by incrementing $X$ with $Y=0$, allowing
all $X\ge0$. Omit the outgoing tree at the stopping state.
Take a disjoint copy with every arrow reversed and connect the
stopping main state to its copy by an unchanged step. Call the
copy of $S$ the state $H$. The reversed programs use only zero
tests by construction. There is no competing edge at the join.
A halting computation retraces exactly to $(H,0,0)$. Otherwise
the forward path from $(S,0,0)$ and the backward path from
$(H,0,0)$ are disjoint infinite rays. Neither can repeat, by
injectivity and the missing incoming or outgoing edge at its
end. Nothing is required of other components.

## 2. One residue class for each counter label

Take $B=pq+1$ and choose positive powers $P$ of $p$ and $Q$
of $q$ both congruent to one modulo $B$, possible since $p,q$
are units modulo $B$. Write $D=PQ$. In each state an integer
coordinate $x$ represents counters $a,b$ by removing the
maximal powers of $P,Q$ from the nonzero integer $Bx+1$.
Write $E=P^aQ^b$. Fix the remaining quotient modulo $BD$,
using its representative $w$ with
$$
 0<w<BD,\qquad w\equiv1\pmod B,\qquad P\nmid w,\quad Q\nmid w.
$$
The coordinate classes are precisely
$$
 x=(Ew-1)/B+DEk,\qquad k\in\mathbb Z.
$$
The displayed constant is canonical, meaning in $[0,DE)$.
These classes cover all signed integers disjointly. A step
multiplies $Bx+1$ by $P,Q$, their reciprocals or one, leaving
$w,k$ unchanged. This defines a partial injection by the
machine property.

There are only finitely many letters needed to describe these
edges. The zero tests depend on $x\bmod D$. On a source
$r+Dk$, $0\le r<D$, with multiplier $\lambda$, the target is
$$
 r'+D'k,\qquad D'=\lambda D,\qquad
 r'=(\lambda(Br+1)-1)/B.
$$
The guards make $\lambda(Br+1)$ integral and it is one
modulo $B$. The inequalities $0<\lambda(Br+1)<BD'$
give $0\le r'<D'$. All moduli here divide powers of $pq$.

## 3. The permutation

Choose $M=p^u$ large enough to label both copies $+,-$ of
each state by distinct residues below $M/p$. Use $0,1$ for
$H^+,H^-$ and $2,3$ for $S^+,S^-$. A label $i$ and coordinate
$x$ mean the integer $i+Mx$. In the first group of letters
swap each source class in its plus copy with its target class
in the minus copy, using the finite description in §2.
The moduli are $MD,MD'$ and the representatives are canonical.
These swaps have disjoint supports by injectivity and separation
of the copies.

Include two further disjoint swaps in this group. With $r(m)$
denoting the class $r+m\mathbb Z$, they are
$$
 0(MD)\ \longleftrightarrow\ 3(pMD),\qquad
 (2M/p)(M)\ \longleftrightarrow\ (2M/p+1)(M).
$$
Take $M/p>4$. The first swap uses the absent outgoing side
at $H$ and incoming side at $S$. The second uses spare labels.
Finally swap the plus and minus classes modulo $M$ of each
machine state, preserving the coordinate. Leave all spare
labels alone at this last step. Call the result $g$.

Without the first extra swap, a plus copy follows a forward
edge if present and changes copy otherwise. A minus copy
follows a reverse edge if present and changes copy otherwise.
On the partition of §2 this preserves the class index $k$
even where a path reverses. Each spare label is a class
modulo $M$.

## 4. Nonhalting gives a partition

For counters zero and $w=1$, the coordinate class is $Dk$.
Before inserting the first extra swap, the class orbits of
$S^-$ and $H^+$ with these data are disjoint. Indeed each
consists of both copies of its ray in §1 with $w=1$.
Split every class on the $S$ orbit according to $k\bmod p$,
giving $p$ residue classes in place of each. The permutation
without the extra swap respects this refinement.

Write $g_0$ for the permutation before insertion. The extra
swap has support disjoint from the other swaps in its group,
so $g$ is $g_0$ composed on the right with that swap. It
exchanges two blocks of the refinement, the whole $H^+$
class with these data and the $k\equiv0\bmod p$ part of $S^-$.
This gives a partition of all of $\mathbb Z$
permuted by $g$.

## 5. Any witness must track the computation

Let $0(m)$ be the block containing zero. If $M\nmid m$ then
$\gcd(m,M)$ divides $M/p$. The block meets the fixed class
$(M/p)(M)$, so is invariant. It also meets $(2M/p)(M)$, where
$g$ adds one. It would contain consecutive integers, contrary
to nontriviality. Hence $M\mid m$.

On $0(M)$ the image label is $2$ on $0(MD)$ and $1$ elsewhere.
Since $0(m)\subseteq0(M)$, these are the only possible labels.
If $MD\nmid m$, both occur in the image of $0(m)$.
A class of modulus $n$ meets exactly $M/\gcd(n,M)$
labels modulo $M$, a power of the odd prime $p$ and hence
never two. Thus $MD\mid m$.

The first step takes $MDk$ to $2+pMDk$. From there the entire
class follows the intended computation, with coordinate index
$pk$ and $w=1$. If it halts, a common iterate takes $MDk$
to $pMDk$ at $H^+$ for every signed $k$. This iterate fixes
zero but sends its block to $0(pm)$, a contradiction.

If it does not halt, along this same computation the block
starting at $0(m)$ has successive moduli $pmE$ by §2. The
counter pairs cannot stay bounded on the nonrepeating ray
with finite control. Thus the moduli are unbounded in any
witness. In particular none of the constructed words admits
a nontrivial finite partition. Together with §4 this proves
the reduction. $\square$
