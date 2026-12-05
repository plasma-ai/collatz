---
name: theory/g0_cycles/L13573_closing_count_pinning_law/_proof
desc: |
  The proof of L13573. The product of the ratios round the cycle of a
  closing word bounds its least element by M, for both signs;
  distinct cycles have distinct least elements, which bounds the
  closing count; an elementary inequality bounds D M; the size of a
  cell gives clause (e); and clause (f) has the first reader's
  proof, which replaces a step of the closing text that fails. From
  the foundations on the proof page of L13571.
tags: []
sources: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:30:06Z
---

# theory/g0_cycles/L13573_closing_count_pinning_law/_proof

[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|..]]

***

This page proves
[[theory/g0_cycles/L13573_closing_count_pinning_law/_index|L13573]]. It
is author-recorded and uses no claim of the corpus and no published
theorem. It cites four items of the foundations on the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]]:
F4 (closing words are the traversals of integer cycles, for both
signs), F7 (the size of a cell), F8 and F9 (the identity
$1+R=DH/N$), and the remark of its section 2 (the least element of a
cycle is odd). It does not use the statement of L13571.

**Where the argument comes from.** Clauses (a) to (e) and their
proofs are those of the closing text of working notes of October
2026, its item J8 (lines 174 to 195 of the snapshot
`evidence/assets/focused_readings/judge_proofs.txt` in the folder of
L13571, cited below as P), which a first reader found correct (first
report, lines 95 to 97). The closed form of $M$ and the whole of
section 7, clause (f) with its proof, are the first reader's (first
report, lines 86 and 99); a second reader confirmed them (second
report, section 3). Both reports are in the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]].
The clause (f) that the closing text printed is false, and
[its refutation](_refutation.md) is filed beside this page.

## 0. Conventions

Those of section 0 of the proof page of L13571. $1\le K\le A$ are
integers, $W(A,K)$ is the cell, $S(w)$ the carry, $\Delta=2^A-3^K$,
$D=|\Delta|$, $N=\binom AK$; $w$ closes when $D\mid S(w)$, $H$ is the
number of closing words, and $1+R=DH/N$ by F8. $T$ is the shortcut
map and $T'(y)=y/2$ for even $y$, $(3y-1)/2$ for odd $y$. A cycle is
a periodic orbit in the positive integers. Put

$$
M=\Bigl\lfloor\frac1{|2^{A/K}-3|}\Bigr\rfloor .
$$

## 1. The number M

**Lemma 1.1.** $2^{A/K}\ne3$. For a positive integer $m$: when
$\Delta>0$, $2^Am^K\le(3m+1)^K$ if and only if $m\le M$; when
$\Delta<0$, $(3m-1)^K\le2^Am^K$ if and only if $m\le M$. And $M=0$
exactly when $A>2K$.

*Proof.* $2^A\ne3^K$ because $A\ge1$. Taking positive $K$-th roots,
the first inequality reads $2^{A/K}m\le3m+1$, that is
$m\,(2^{A/K}-3)\le1$, with $2^{A/K}>3$; the second reads
$3m-1\le2^{A/K}m$, that is $m\,(3-2^{A/K})\le1$, with
$2^{A/K}<3$. In both cases the condition is
$m\le1/|2^{A/K}-3|$. Since $2^{A/K}\ge2$, the number
$|2^{A/K}-3|$ exceeds 1 exactly when $2^{A/K}>4$. ∎

The closing text defines $M$ as the largest $m\ge1$ in each of the
two sets, and as 0 when the set is empty (P 174-176). By the lemma
that is the number above, the first reader's closed form. At $A=2K$
and at $K=A$ it is 1.

## 2. Clause (a)

Let $w$ close.

*The case $\Delta>0$.* By F4(a) the integers
$x_t=S(\operatorname{rot}^tw)/\Delta$ are a traversal of a cycle of
$T$ over $A$ steps, and $w$ is the word of their parities. The ratio
$x_{t+1}/x_t$ is $(3/2)\bigl(1+1/(3x_t)\bigr)$ at an odd $x_t$ and
$1/2$ at an even one, and the product of the $A$ ratios is 1. So

$$
\prod_{t:\ b_t=1}\Bigl(1+\frac1{3x_t}\Bigr)=\frac{2^A}{3^K}.
                                                              \tag{2.1}
$$

The least element $m$ of the cycle is odd. Each of the $K$ factors is
at most $1+1/(3m)$, so $2^A/3^K\le\bigl((3m+1)/(3m)\bigr)^K$, that
is $2^Am^K\le(3m+1)^K$, and $m\le M$ by Lemma 1.1.

*The case $\Delta<0$.* By F4(a) the integers
$y_t=S(\operatorname{rot}^tw)/D$ are a traversal of a cycle of $T'$.
An odd step is $y\mapsto(3/2)\,y\,\bigl(1-1/(3y)\bigr)$, so

$$
\prod_{t:\ b_t=1}\Bigl(1-\frac1{3y_t}\Bigr)=\frac{2^A}{3^K}.
                                                              \tag{2.2}
$$

Every factor is positive, the least element $m$ is odd, and each
factor is at least $1-1/(3m)$. So
$2^A/3^K\ge\bigl((3m-1)/(3m)\bigr)^K$, that is
$(3m-1)^K\le2^Am^K$, and $m\le M$. ∎

## 3. Clause (b)

By F4(c) the closing words of the cell correspond to the points of
the cycles that are met, and $H$ is the sum of their least periods.
A least period divides $A$, so it is at most $A$. Distinct cycles
are disjoint, so they have distinct least elements, and by clause
(a) these lie between 1 and $M$. Hence $H\le AM$.

Now let $\Delta>0$ and $A\ne2K$, let $X_0\ge0$ be an integer, and
suppose that every positive integer up to $X_0$ reaches 1 under $T$.
A cycle of $T$ with an element at most $X_0$ then contains 1, so it
is the cycle $\{1,2\}$, whose traversals have $K/A=1/2$. As
$A\ne2K$, no cycle that is met is that one, so every least element
is above $X_0$ and at most $M$. There are at most $\max(0,M-X_0)$
such integers, and $H\le A\max(0,M-X_0)$. For a real cutoff the
integers up to it are those up to its integer part. ∎

The hypothesis on $X_0$ is used as stated and is not proved here.

## 4. Clause (c)

Put $z=2^{A/K}/3$, and let $M\ge1$; for $M=0$ there is nothing to
prove. By Lemma 1.1 at $m=M$, $3M\,|z-1|\le1$.

If $\Delta>0$ then $z>1$, and

$$
\frac{\Delta}{2^A}=1-z^{-K}\le K\Bigl(1-\frac1z\Bigr)\le K\,(z-1),
$$

by $1-u^K\le K(1-u)$ for $0\le u\le1$. So
$3\Delta M\le K\,2^A\cdot3M(z-1)\le K\,2^A$.

If $\Delta<0$ then $0<z<1$, and $D/3^K=1-z^K\le K(1-z)$. So
$3DM\le K\,3^K\cdot3M(1-z)\le K\,3^K$. ∎

*Remark (first report, line 97).* Equality holds at the cell $(1,1)$
only: for $\Delta>0$ the step $1-1/z<z-1$ is strict, and for
$\Delta<0$ and $K>1$ the step $1-z^K<K(1-z)$ is strict, while
$\Delta<0$ and $K=1$ force $A=1$.

## 5. Clause (d)

By F8 and clauses (b) and (c),

$$
1+R=\frac{DH}N\le\frac{A\,DM}{N}\le\frac{A\,K\max(2^A,3^K)}{3N}.
$$

If $H\ge1$ then $1+R\ge D/N$, by F9. ∎

## 6. Clause (e)

Let $\Delta>0$ and $2K\ge A$. Then $1/2\le K/A<\log_32$, and
$\log_32<63093/100000$ because $2^{100000}<3^{63093}$. By F7, $h$
decreases on $[1/2,1]$, so $h(K/A)>h(63093/100000)$, and

$$
h\Bigl(\frac{63093}{100000}\Bigr)>\frac{9499}{10000}
\quad\text{because}\quad
100000^{100000}>2^{94990}\cdot63093^{63093}\cdot36907^{36907}.
$$

By clause (d) with $\max(2^A,3^K)=2^A$ and by the lower bound of F7,
$2^A/N\le(A+1)\,2^{(1-h(K/A))A}$, so

$$
1+R\le\frac{(A+1)\,A\,K}{3}\,2^{(1-h(K/A))A}
<\frac{(A+K)^3}{3}\,2^{0.0501\,A},
$$

the last step because $A+1$, $A$ and $K$ are each at most $A+K$ and
$1-h(K/A)<501/10000$. ∎

The two comparisons of integers are the closing text's certificates
K3 and K4; both readers made them again.

## 7. Clause (f)

**Clause (f).** If $D\ge2^{A-1}$ and $(A,K)\ne(1,1)$, then
$H\le2AK/3$; so $1+R$ is 0 or lies between $D/N$ and
$(2/3)\,AKD/N$. At the cell $(1,1)$, $1+R=1$.

*Proof (the first reader's; first report, line 99).* Let
$\Delta>0$. Then $2^A\le2\Delta$, and clause (c) gives
$3\Delta M\le K\,2^A\le2K\Delta$, so $3M\le2K$ and, by clause (b),
$H\le AM\le2AK/3$.

Let $\Delta<0$. Then $2^A\le2D$, so $3^K=2^A+D\le3D$, and clause (c)
gives $3DM\le K\,3^K\le3KD$, so $M\le K$. The least elements of the
cycles that are met are distinct odd integers between 1 and $M$, so
there are at most $\lceil M/2\rceil\le\lceil K/2\rceil$ cycles and
$H\le A\lceil K/2\rceil$. For even $K$ this is $AK/2\le2AK/3$. For
odd $K\ge3$ it is $A(K+1)/2\le2AK/3$. For $K=1$, $\Delta<0$ forces
$3>2^A$, so $A=1$, the cell that is set aside.

The bounds for $1+R$ follow from $1+R=DH/N$ and F9. At $(1,1)$ the
one word is 1, with carry 1, $\Delta=-1$ and $D=N=H=1$; it is the
word of the fixed point 1 of $T'$. ∎

The second reader checked that this proof uses of clauses (a) to (e)
only the least element of clause (a), the count of clause (b), clause
(c) and the identity $1+R=DH/N$, and that the cells $K=1$, $K=A$ and
$A=2K$ are covered: for $K=A$ the one closing word is the word of
all letters 1 and $M=H=1$; for $A=2K$, $M=1$ and $H=2$, from the
trivial cycle.

**Repair: what the closing text printed, and why it fails.** The
closing text has, at P 182, "(f) If $D\ge2^{A-1}$: $1+R$ lies in
$\{0\}\cup[D/N,(2/3)AKD/N]$, i.e. $H\le(2/3)AK$", and its proof, at
P 196, is the one line "$2^A\le2D$".

- *The statement is false at the cell $(1,1)$,* where
  $D=1\ge2^0$ and $1+R=1$, while the clause asks for $1\le2/3$.
- *The proof does not give the bound elsewhere.* The inequality
  $2^A\le2D$ is true under the hypothesis. But clause (d) bounds
  $1+R$ by $AK\max(2^A,3^K)/(3N)$, and for $\Delta<0$ the maximum is
  $3^K$, which $2D$ does not bound. The first reader's example is the
  cell $(12,8)$: $D=6561-4096=2465\ge2048$, and
  $2D=4930<6561=3^8$.

[The refutation page](_refutation.md) records this with both
readers' reasons.

## 8. Where this page departs from the closing text

- **$M$** is given in closed form (section 1).
- **Clause (f)** has the exception $(1,1)$ and a new proof (section
  7).
- **Clause (b)** states its second sentence with the hypothesis
  written out, for an integer cutoff, as both readers do.
- The closing text's note at P 197-200 reports, from its own
  programs, that clause (c) holds with equality at $(1,1)$ and that
  the largest ratio $3DM/(K\max(2^A,3^K))$ over the other cells with
  $A\le300$ is 0.998896, at $(84,53)$. That note already names the
  cell where its clause (f) fails.

## 9. What the proof does not give

No closing word is excluded on a strip cell: the bounds allow $H$ up
to $2AK/3$ there. The exponent $0.0501$ of clause (e) is above the
range $\eta\le1-h(4/7)=0.0147\ldots$ in which L13571 shows a bound of
that form to be equivalent to L526, so clause (e) gives nothing
toward L526. The second sentence of clause (b) is conditional on its
hypothesis.
