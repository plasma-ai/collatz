---
name: theory/models_computation/L7735_suffix_closed_compressed_basins/_proof
title: "Suffix-closed compressed raw-exit basins: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Suffix-closed compressed raw-exit basins: proof

***

This proves [[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

## Compression and its boundary bit

At an enabled odd top, compute its maximal phase by

\[
r=\left\lfloor v_2(17A+65)/6\right\rfloor,\quad
B=g^r(A),\quad s=v_2(B),\quad C=B/2^s.
\]

If $s=0$, the phase ends at a raw exit. Otherwise put

\[
a=81^r,\quad d=2^{6r+s},\quad
c=65(81^r-64^r)/17,\quad D=a-d,\quad L=6r+s.
\]

When $D>0$, $Z(A)=DA+c>0$ satisfies $Z(C)=aZ(A)/d$.
The largest number of complete copies of this maximal phase is

\[
j=\left\lfloor\frac{v_2(Z(A))-1}{L}\right\rfloor,\qquad
C_j=\frac{a^j(Z(A)/d^j)-c}{D}.
\]

The one reserved bit forces the final top odd, since $D$ and $c$ are
odd. Backwards integrality and oddness then force every phase endpoint
odd, exactly $r$ consecutive $g$ moves, and exactly $s$ halvings.
Thus the formula compresses actual maximal phases. Positivity makes its
budget finite. For $D\le0$ or $s=0$, process just one phase.

## Suffix repair and decidability

A chunk is a maximal constant run of expanding phases, or one other phase.
The first chunk may begin inside its first phase. Strip all leading
halvings. Besides the ordinary chunk parse, allow an initial phase
$(r_0,s_0)$ followed by an expanding phase $(r_1,s_1)$ to join that
next chunk when $s_0=s_1$ and $r_0\le r_1$. Its word is a suffix of
$g^{r_1}h^{s_1}$ followed by repetitions. Define $B_k$ by reaching a
raw exit using at most $k$ chunks under either first-chunk parse.
Each parse uses finitely many exact phase/chunk evaluations, so membership
and the actual remaining macro clock $\tau$ are computable.

A forward step shortens the first phase, removes a leading halving,
leaves the same constant run, or removes a completed chunk. The suffix
allowance covers the shortened first phase. Hence $B_k$ is forward
closed, closed under all incoming halvings, and contains every phase
whose odd endpoint is a raw exit. On any admitted edge its clock drops
by exactly one.

The suffix allowance is necessary. The source $33884033962703$ executes
$H^2$ to the raw exit $34814918785537$. Its first $g$ target is
$42884480484047$. The naive whole-phase parser counts one chunk at
the source and two at the target; its depth-one patch loses this edge.
The repaired first chunk counts the shortened phase with the following $H$.

## Rank patch and its exact scope

Let $R_0$ be the rank of
[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]],
and define $R_B(A)=(0,\tau(A))$ on $B_k$, $R_0(A)$ elsewhere.
Lexicographic comparison of these natural pairs is irreflexive,
transitive and well founded. Edges inside $B_k$ lower the exact clock.
An old paid source outside $B_k$ has positive first coordinate if its
edge enters $B_k$: an old paid source with first coordinate zero already
exits within its current phase and lies in $B_1$. Thus all old paid
edges survive, including every halving. Arbitrary comparisons between
unrelated tops need not survive this patch.

Every enabled $H^j g^r h^s$ ending at a raw exit needs at most two
chunks. These families have ordinary sources: for the whole word's
triple choose $b\equiv1\pmod{64}$ and $db\equiv c\pmod a$, then
choose it large enough that $A=(db-c)/a>0$. The moduli are coprime.
This fixes the source before any letter is executed.

In contrast, $(HJ)^j$ has $2j$ alternating complete phases. The
initial suffix allowance removes at most one of their chunk boundaries.
For $j\ge2$, $B_{2j-2}$ omits both the source and its first $g$
target. The old source rank is $(0,0)$, whereas the target's remaining
two-$g$ phase contracts and has rank $(H(A),3)>0$. The same CRT
construction supplies these sources for arbitrary $j$. This only
excludes fixed chunk depth, not the full comparison sought.
