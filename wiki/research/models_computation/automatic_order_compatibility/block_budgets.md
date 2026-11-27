---
name: research/models_computation/automatic_order_compatibility/block_budgets
title: "Distinct literal blocks and their exact budgets"
desc: "Bidirectional valuation recharge, carry-relaxation cycles, and exact composition delimit what a finite comparison must preserve."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Distinct literal blocks and their exact budgets

***

A literal parity word has affine record \((A,B,C)\), meaning
\(F(n)=(An+C)/B\), where \(A\) is odd and \(B\) a power of
two. Following it by \((D,E,F)\) gives

\[
 (DA,EB,DC+BF).
\]

Final integrality implies every intermediate parity guard. The first wrong
branch creates a rational number with negative 2-adic valuation; odd
multiplication, integer addition and division by two can never restore
nonnegative valuation. The halt guard at one must be retained separately.
These unbounded integer records compose exactly, but are not themselves
a finite comparison.

Put \(O(n)=(3n+1)/2\) on odd inputs and
\(Q(n)=(9n+10)/8\) on \(n\equiv6\pmod8\), the literal block
\(EOO\). Their repetition budgets are
\(a(n)=v_2(n+1)\) and \(b(n)=v_2(n+10)\). For \(M\ge3\),

\[
 2^{M+1}-7\ \xrightarrow{O}\ 3\cdot2^M-10,
 \qquad (a,b):(1,0)\longmapsto(0,M).
\]

Exactly \(\lfloor M/3\rfloor\) further \(Q\) blocks are legal.
In the reverse direction, for \(M\ge1\),

\[
 2^{M+3}-2\ \xrightarrow{Q}\ 9\cdot2^M-1,
 \qquad (a,b):(0,3)\longmapsto(M,0).
\]

The next \(M\) odd steps are legal. These identities use fixed ordinary
positive inputs. The path \(9\xrightarrow{O}14\xrightarrow{Q}17\)
returns to budget label \((1,0)\) while increasing numerically. No key
depending only on these two valuations with numerical tie-breaking can
orient every edge. Yet the composite \(OEOO\) has record \((27,16,29)\),
and \(v_2(11n+29)\) drops by four on its legal step. The depths at 9
and 17 are seven and three: it cannot repeat from 17, since its next
odd step gives 26, which fails the \(Q\) guard. This is why an abstract
budget-label cycle is not an integer cycle.

A finite piecewise-affine nonnegative-slope lexicographic key, followed
by the numerical tie-break, fails even without regularity assumptions on
its finite partition. Refine all coordinate partitions to \(C\) cells.
For \(M>C\) and sufficiently large odd \(u\), the \(C+1\) consecutive
odd-run values \(3^j2^{M-j}u-1\), \(0\le j\le C\), avoid every finite
cell and strictly increase. Two lie in the same cell. All coordinates
are nondecreasing between them, and the numerical tie-break increases
if they tie, contrary to descent along their orbit segment. Negative
slopes on infinite cells are incompatible with a bounded-below key.
This does not classify non-affine automatic functions.

## Carry relaxations that admit actual positive cycles

For fixed \(q\ge1\), consider the odd comparison \(x<y\) with
\(v_2(2y-3x-1)\ge v_2(y-x)+q\), and the even comparison \(x>y\)
with \(v_2(2y-x)\ge v_2(y-x)+q\), always with \(x>1\).
All literal edges are included. For \(M\ge\max(4,q+1)\), set

\[
 x=2^M-5,\quad y=3\cdot2^{M-1}-7=T(x),\quad z=2x.
\]

The cycle \(xRyRzRx\) is accepted: the middle residual is
\(-2^{M-1}\), while \(z-y\) is odd. Every fixed extra-precision
repair of this form fails. It is a cycle in the proposed comparison,
not a Collatz cycle.

Replacing the precision by \(2^{\max(L(x),L(y))}\) still admits the
spurious edge \(5\to24\), whose residual is 32. Together with literal
edges it gives \(5\to24\to12\to6\to3\to5\). Requiring one more
bit of divisibility forces the residual to be zero by its size bounds,
so it recovers exactly the halted edge relation. That relation is not
transitive, as \(4\to2\to1\) shows. The repair restores integer
legality but does not supply its finite transitive completion.

## Native controls

The full literal control records are:

| Map and source | Word | \((A,B,C)\) |
| --- | --- | --- |
| \(3x-1\), 5 | \(OOE\) | \((9,8,-5)\) |
| \(3x-1\), 17 | \(OOOOEOOOEEE\) | \((2187,2048,-2363)\) |
| \(5x+1\), 13 | \(OOOEEEE\) | \((125,128,39)\) |
| \(5x+1\), 17 | \(OOEEOEE\) | \((125,128,51)\) |

In each case the source is the positive fixed point and the repetition
depth \(v_2((B-A)n-C)\) is infinite. For a positive-offset ternary
expanding block, \(C>0\) and \(A>B\) put its centre \(C/(B-A)\)
below zero, so its depth at a positive integer is finite. Both conditions
matter: the displayed quinary cycles have \(A<B\). This sign feature
protects one block but has not supplied the missing bound across blocks.
