---
name: research/g0_cycles/nonone_returns/inverse_excursions
desc: "Exact paired debt rows, finite inverse components and ternary refinement isolate the unproved zero-refinement sign step."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# research/g0_cycles/nonone_returns/inverse_excursions

***

This is a proposed proof mechanism for
[[theory/g0_cycles/L8622_paired_fragment_return_order/_index|paired return order]].
The [[research/g0_cycles/nonone_returns/paired_return_order|balanced-source consumer]]
explains its relevance to an ordinary paired cycle. Every formula below
is exact; the uniform sign induction remains open.

## Native debt rows

For two synchronous odd paths let $d=A_X-A_Y$ and
$Y=2^dX+L$. In a positive-debt excursion $d\ge0$. For native exponents
$\alpha,\beta\in\{1,2\}$,

$$d'=d+\alpha-\beta,\qquad
L'=\frac{3L+1-2^d}{2^\beta}.$$

At $d=0$ the carry is even, and at $d>0$ it is odd. A proposed row is
native exactly when an odd left residue modulo eight gives both
exponents: residue $1$ gives exponent two, residues $3,7$ give one,
and residue $5$ is outside this binary domain. Transport both grammar
states from the four-state automaton, including internal cuts.

These rows describe finite ordinary paths. To lift a compatible finite
path, the already imposed history constrains the current left state
modulo a power of three; an allowed next native residue constrains a
power of two. Their coprimality supplies a compatible choice, and
sufficiently large translations give positive ordinary states. Equivalently,
the full word's native cylinder reconstructs the ordinary input directly.
A finite lift says nothing about cyclic ordinary closure.

Cut an equal-count path at every occurrence of $d=0$. A negative-debt
excursion has every left prefix division total at most the corresponding
right total. Term by term in the affine numerator this gives
$\rho(\alpha)\le\rho(\beta)$, so an initially ordered pair cannot
reverse there. Thus the first reversal occurs over a positive-debt
excursion, starting with $(\alpha,\beta)=(2,1)$ and ending with $(1,2)$.
This reduction uses no contraction assumption. Its final phase pairs
are left $O1$ or $O2$, right $B$ or $T$.

## Local sign preservation fails

Both $X=19,Y=307$ have native paired past `22`, from $33,545$.
At debt four their carry is $3$. A common native exponent one gives
$29,461$, with carry $-3$. The next right exponent is three, so this
example then leaves the grammar.

The defect persists through a complete paired block. The ordinary inputs
$289,74017$ have native `22` pasts from $513,131585$. At debt eight
their carry is $33$. A common `22` sends them to $163,41635$ with
carry $-93$. Debt eight is still unpaid. Neither example has been
connected from an ordered zero-debt start through a complete reversing
excursion. The missing condition is global reachability, not local
integrality or existence of a paired past.

There is a small sign restriction: positive carry cannot first change
sign at debt one or two. The numerators are $3L-1$ and $3L-3$.
In the latter case $L=1$ would give $Y=4X+1\equiv5\pmod8$,
outside the binary native domain. Larger debt needs another invariant.

## Exhausted components for bounded terminal gap

From a negative zero-debt endpoint $(0,-2n,p,q)$, an inverse row has

$$d_0=d-\alpha+\beta,\qquad
L_0=\frac{2^\beta L-1+2^{d_0}}3.$$

Keep the row only when $d_0\ge0$, the carry is integral with the
correct parity, the forward row is native, and the inverse grammar
states exist. Stop each branch at its next zero-debt boundary. Repeated
states are visited once; a finite exhausted component certifies all
path lengths in that component.

For every $1\le n\le100$ and all four endpoint phase pairs, the exact
inverse component is finite and contains no positive zero-debt boundary.
All $400$ components are exhausted, the largest containing $50$ states.
No node, carry or debt limit discards an edge. This excludes first
reversing positive excursions whose terminal gap is at most $200$, at
all lengths. It does not bound the gap of a possible reversal.

The retained checker treats any remaining queue or dropped edge as a
failure of the finite certificate. Its numerical search limits are
termination guards, not premises of the exclusion.

## Ternary refinement for all terminal gaps

After $t$ inverse rows, let $A,B$ be their left and right division
totals. Encode all remaining gaps by

$$n=n_0+Mz,\quad z\ge0,\quad M=3^t,\quad1\le n_0\le M,$$

with debt $d=B-A$ and carry $L-cz$, where $c=2^{B+1}$.
Initially $(d,L,n_0,M,c)=(0,-2,1,1,2)$. For a proposed inverse row
$(\alpha,\beta)$ set $d_0=d-\alpha+\beta$. There is one
$z_0\in\{0,1,2\}$ satisfying

$$2^\beta(L-cz_0)-1+2^{d_0}\equiv0\pmod3.$$

Substitute $z=z_0+3z'$ and update

$$n_0'=n_0+Mz_0,\quad M'=3M,\quad
L'=\frac{2^\beta(L-cz_0)-1+2^{d_0}}3,\quad c'=2^\beta c.$$

The first inverse row has $(\alpha,\beta)=(1,2)$, so $c'$ is
divisible by eight thereafter. Unresolved parameter choices cannot
alter the native dyadic branch test. Both inverse grammar states are
retained. This is an exact parameter refinement with no upper bound
on input height, terminal gap or carry.

At a zero-debt boundary, $L'>0$ would give an ordinary open reversal
at the canonical endpoint parameter $n_0'$. Along the known unrestricted
$(27,43)$ reversal, this construction returns exactly to
$(d,L,n_0)=(0,26,11)$, so it does not silently discard ordinary reversals.

The complete paired first test through inverse depth $16$ has $117514$
symbolic nodes and $4932$ zero-debt boundary cases, with maximum debt
eight. It has no positive interior carry or reversing boundary and
does not reach its node cap. This treats all endpoint gaps, but only
the stated inverse depth. A capped deeper exploration supplies no
additional exhaustive claim.

## The exact remaining sign step

Suppose the canonical carry is negative. If $z_0\ge1$, its inverse
successor remains negative, because

$$\frac{2^\beta c}{2^{d_0}}=2^{A+\alpha+1}\ge4.$$

The negative reset term dominates the positive $2^{d_0}$ term.
Thus a first positive carry can arise only on a zero refinement,
$z_0=0$, with

$$2^\beta|L|<2^{d_0}-1.$$

**Open link.** Exclude that crossing on every inverse path beginning
at a negative zero-debt endpoint and obeying the paired grammar.
The proof must retain the ternary refinement history, actual native
residues, both internal phases and the debt. Local carry sign or a
local paired past cannot suffice, by the ordinary counterexamples above.
Exclusion of every positive interior carry is a sufficient stronger
invariant; paired order itself needs only absence of a positive
zero-debt return.

The next attack is a parameter rule for runs of zero refinements between
the proved sign-preserving resets. The completed finite components and
parameter tree test this construction but do not establish its uniform
induction. The alternative cylinder-spacing estimate is developed in the
linked paired-order account. Neither route calls for a larger fixed
carry box.
