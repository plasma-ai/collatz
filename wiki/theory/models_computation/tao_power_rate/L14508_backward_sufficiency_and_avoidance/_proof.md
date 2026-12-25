---
name: theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_proof
desc: |
  A cycle of doublings supplies the missing ternary digits. Without
  a return by an odd edge, take the least site on a tail. A finite
  set of classes gives paths avoiding 4 modulo 13.
tags: []
sources:
  - "K. Monks, K. G. Monks, K. M. Monks and M. Monks, Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Math. 313 (2013), 468–489, arXiv:1204.3904v2, Sections 5 and 6 (uniqueness and backward sufficiency)"
  - "R. B. Banerji, Some properties of the 3n+1 function, Cybernetics and Systems 27 (1996), 473–486, pp. 480 and 483 (least odd predecessor)"
created: 2026-12-23T21:17:53Z
updated: 2026-12-23T21:17:53Z
---

# theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_proof

***

For [[theory/models_computation/tao_power_rate/L14508_backward_sufficiency_and_avoidance/_index|L14508]]
use $T(x)=x/2$ on even sites and $T(x)=(3x+1)/2$ on odd sites.
Define the graph as in the statement. For $m\ge1$ we have

$$
\nu_3(4^m-1)=1+\nu_3(m)
$$

by successive cubing from $m$ prime to three. Since $q\mid4^P-1$,
it follows that $\nu_3(M)=c$.

## Integer roots of a finite walk

Fix a walk $r_0,\ldots,r_n$ in the graph, including its edge
labels $D$ or $O$. Put
$\epsilon_i=1$ for an odd step and $\epsilon_i=0$ for a doubling.
Starting with $k_0=C_0=0$, set

$$
k_i=k_{i-1}+\epsilon_i,\qquad
 C_i=2C_{i-1}+\epsilon_i3^{k_{i-1}}.
$$

For every integer walk with these steps and $x_i\equiv r_i\bmod M$,

$$
3^{k_i}x_i=2^i x_0-C_i .
\tag{1}
$$

The possible roots form one residue class modulo $M3^{k_n}$.
Indeed, in the ternary coordinate read the steps backwards from
$r_n\bmod 3^c$ by $z\mapsto(3^{\epsilon_i}z+\epsilon_i)/2$.
This determines the root modulo $3^{c+k_n}$, adding one digit at
each odd step. The edge equations ensure that the intermediate
classes agree with the $r_i$ modulo $3^c$. In the other coordinate
fix $x_0\equiv r_0\bmod M/3^c$. Three is invertible there, so the
edges determine all subsequent classes. Every positive lift gives
the required walk, since an integral odd step from a positive
integer is positive and odd.

For $b_n$ omit words containing $h$ successive doublings. By
(1) we also omit any word with
$2^i\le3^{k_i}$ for some $1\le i\le n$. For each remaining walk
take the least positive root in its class exceeding

$$
\max_{1\le i\le n}\frac{C_i}{2^i-3^{k_i}}.
$$

Minimizing gives $b_n$. Truncation proves monotonicity.

A word with infinitely many odd steps determines at most one
integer root. Indeed (1) determines it
modulo arbitrarily high powers of three. If a tail of the word
repeats, equality of the words a period apart forces equality of
the corresponding sites. See also Monks et al.,
Corollary 5.2 and Theorem 5.3.

## Two returns to the same vertex

Suppose $r$ satisfies the first condition. Fix a closed walk $W$
from $r$ of length $n$ with $j=k_n\ge1$ odd steps. We may precede
$W$ by $2Pt$ doublings for any $t\ge0$. In fact $2^a\mid r$ since
$r$ lies on a doubling cycle, and $4^P\equiv1\bmod q$.
Also $\nu_3(4^P-1)=c$,
so the extra doublings return to $r$ modulo $M$.
Modulo $3^{c+j}$ the powers of $4^P$ run through all $3^j$ classes
congruent to one modulo $3^c$, by the same valuation formula.
For any $x\equiv r\bmod M$ we can consequently put $4^{Pt}x$
in the root class of $W$ by choosing $t$ modulo $3^j$.

Choose an integer $t_0$ so large that

$$
2^{2Pt_0+n}>3^j+C_n .
$$

For each positive $x\equiv r\bmod M$, exactly two integers
$t\in[t_0,t_0+2\cdot3^j)$ put $4^{Pt}x$ in the root class
of $W$. By (1) both choices return to
$r\bmod M$ at a larger integer. Choosing independently at each
return gives distinct infinite words, since the first odd step
of the block occurs at different positions.
Every block has bounded length and contains an odd step. The sites
are unbounded, so all these words are aperiodic.

## When there are no such returns

After $a$ doublings a residue is zero modulo $2^a$. The next
$P-1$ doublings, together with that site, cover all its future
doubling residues modulo $d$. Thus at the end of any allowed run
of $h$ doublings the vertex lies on an allowed doubling cycle
modulo $M$. Indeed $2^{2P}$ fixes it. If infinitely many such
runs occur on an aperiodic walk, one such vertex occurs
infinitely often. Since the walk has infinitely many odd
steps, we can choose two occurrences separated by an odd step.
This gives the excluded closed walk.

An aperiodic walk avoiding $A$ therefore has a tail with no
such run. It also has a tail of distinct sites. A repeated site
is periodic under $T$. Once the walk leaves a cycle, it cannot
reenter it, since $T$ maps the cycle onto itself. Remaining on
the cycle would give periodic steps. Start the tail at its least
site. This site bounds $b_n$ for all $n$.

Conversely, if the $b_n$ stay bounded, some fixed root admits
arbitrarily long walks satisfying the two conditions. There
are at most two choices at each step. Successively choosing an
extension that admits arbitrarily long continuations gives an
infinite walk. It has infinitely many odd steps, and no site can
repeat. Indeed, $x_i=x_j$ for $i<j$ would give $x_0=x_{j-i}$
on applying $T^i$. The word is therefore aperiodic.

The same proof gives an aperiodic avoiding walk with bounded
runs of doublings whenever avoidance is possible. If $d$ is odd
and $2A=A$, doubling permutes the vertices. Every vertex then
lies on a doubling cycle, so a cycle containing an odd step
suffices for avoidance. Conversely, an aperiodic walk repeats
some odd edge infinitely often. The two occurrences give a
closed walk containing it and thus a cycle through that edge.

## Powers of two

For each $k\ge1$ the following five classes are either all
backward sufficient or all avoidable by aperiodic walks.

$$
\begin{gathered}
  0\bmod 2^k,\qquad 2^k\bmod 2^{k+1},\qquad -1/3\bmod 2^{k+1},
  \\
  \{x:2^{k-1}\mid x,\ x\equiv1\bmod3\},\qquad
  \{x:2^k\mid x,\ x\equiv2\bmod3\}.
 \end{gathered}
$$

They are backward sufficient for $k=1$ and avoidable for $k\ge4$.

Discard the initial segment through the first odd step. Consider
the runs of doublings between successive odd steps.
A run of length at least $k$ visits the first class. Its $k$th
doubling gives exact $2$-adic valuation $k$. The last doubling gives
a multiple of $2^k$ congruent to two modulo three, since the next
step is odd. The preceding site is its half. The next odd site
is congruent to $-1/3\bmod 2^{k+1}$.

Conversely, every subsequent visit to one of these classes
entails such a run. In the fourth class the next step
must be a doubling. In the third class the preceding site is
$(3x+1)/2$, a multiple of $2^k$. Thus visiting any one class
infinitely often is equivalent to visiting each of them infinitely
often.

For $k=1$ every aperiodic word has infinitely many doublings,
so the walk visits the first class infinitely often. For $k\ge4$
start at $5$ and take the odd step whenever possible.
Doubling permutes the units modulo nine in the order
$1,2,4,8,7,5$, and the odd step is available at two and eight.
Hence at most three doublings occur in succession. Since $5$
is not periodic under $T$, the word is aperiodic.

For $k=2$ the first class is avoidable exactly when the map

$$
B(x)=
 \begin{cases}
    (4x-1)/3,& x\equiv1\bmod3,\\
    (2x-1)/3,& x\equiv2\bmod3
 \end{cases}
$$

has an unbounded orbit on the positive odd integers, stopping
at multiples of three. This is Banerji's least odd predecessor
(pp. 480 and 483). To avoid multiples of four a walk may double
at most once between odd sites. At $x\equiv1\bmod3$ it must double,
whereas at $x\equiv2\bmod3$ doubling would force a second doubling.
This gives $B$. An aperiodic walk has a tail of distinct sites,
so its odd sites are unbounded. Conversely, inserting the required
doublings in an unbounded orbit yields an avoiding walk.
Its unbounded sites and infinitely many odd steps preclude eventual
periodicity. The fixed point $B(1)=1$ shows why an infinite
orbit alone does not suffice.

## Avoiding four modulo thirteen

Let $\mathcal B$ consist of the positive integers from which an aperiodic
walk in $U_3$ avoids $4\bmod13$. Then $5\in\mathcal B$ and

$$
\liminf_{X\to\infty}\frac{\#(\mathcal B\cap[1,X])}{X}
        \ge\frac{2\,340\,691}{13\cdot3^{12}}>\frac13 .
$$

Along every such walk at most ten doublings occur in succession.

Since two has order twelve modulo thirteen, a nonzero class
and its first eleven doubles exhaust the nonzero classes.
From a multiple of thirteen the first odd step reaches
$4\bmod13$. Such a step is available within three doublings
by the proof for powers of two. Thus every root in $U_3$ can reach
$4\bmod13$. An aperiodic walk avoiding this class must also
avoid zero, so it cannot double eleven times in succession.

Put $R=13\cdot3^{12}$. The finite check
[in the evidence folder](evidence/_index.md) gives a set $S$ of $2\,340\,691$ residues
modulo $R$, including $5$, that are prime to three and avoid
zero and four modulo thirteen. For each $x\in S$ with
$2x\bmod R\notin S$, we have

$$
x\equiv2\bmod3,\qquad
 \frac{2(x+jR)-1}{3}\bmod R\in S\qquad(j=0,1,2).
$$

The three tests cover every lift of $x$. Starting with all
eligible classes, the program deletes any class with neither
move left. It checks the displayed conditions on the final
set and counts $345\,572$ classes where doubling leaves $S$.

Each positive lift of $S$ therefore starts an avoiding walk with infinitely
many odd steps. By the uniqueness argument above, eventual
periodicity of its word forces the root to lie on a cycle of $T$.
This is impossible for $5$, whose orbit begins
$5,8,4,2,1,2$. It remains to discard the periodic roots.

Take $m=\lfloor(\log_2 X)/2\rfloor$. The first $m$ parities are
in bijection with residues modulo $2^m$. Indeed, adding $2^j$ to
a start preserves its first $j$ parities and changes the site at
step $j$ by a power of three, so the next parity flips. Of the
starts up to $X$, at most $o(X)$ have more than $3m/5$ odd steps.
This follows by Chebyshev's inequality for $m$ fair bits on each
complete period and a remainder of length $O(2^m)$. The remaining
starts satisfy

$$
T^m x\le X(3^{3/5}/2)^m+(3/2)^m=o(X).
$$

Indeed each addition of $1/2$ is multiplied by at most $3/2$ per
remaining step, and $3^3<2^5$. Since $T^m$ is injective on the union
of the cycles, at most $o(X)$ periodic starts are left. Thus removing
the periodic sites from the classes in $S$ preserves the density
$2\,340\,691/(13\cdot3^{12})$, giving the lower bound.
