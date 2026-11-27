---
name: theory/models_computation/L5221_row_rebasing_congruence/_proof
title: "L5221: proof"
desc: "The full integer row-rebasing congruence."
tags: []
sources: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:11:46Z
---

# L5221: proof

***

Let $A_i=1+2q_i$. Since $D=2^p-3^k$ is coprime to both $2$ and $3$,
the residue weights are units. The recurrence closes because
$\prod_i A_i 2^{-p}=3^k2^{-p}=1\pmod D$.

The $i$th column of $R=2P-I-2Q$ has entries $-A_i$ in row $i$ and
$2$ in row $i+1$. Hence its weighted residue is
$-A_iw_i+2w_{i+1}=0$. Thus $R\mathbb Z^p\subseteq\ker\tau$.
Direct cyclic determinant expansion gives $|\det R|=D$, so the first
lattice has index $D$. The homomorphism $\tau$ is onto because
$w_0=1$, so its kernel also has index $D$. The lattices are equal:

$$\delta\in R\mathbb Z^p\quad\Longleftrightarrow\quad
  \tau(\delta)=0\pmod D.$$

This is the whole modulus, not a collection of separate prime tests.
For $D=1$ the quotient is trivial and $R$ is unimodular.

## Literal source relations

[[theory/models_computation/L5219_source_multirow_transport/_index|L5219's source-row pairing identity]]
gives $n^tR=s q^t$. Therefore every integer $\eta$ gives an exact
label-preserving rewrite

$$(v,c)\longmapsto(v+R\eta,c-q^t\eta).$$

Conversely, if two integer representations of the same actual label
have the same residue class, their vector difference is $R\eta$ for
an integer $\eta$. Since $s\ne0$, equality of their represented
labels forces exactly the displayed scalar adjustment.

From $2B=R+I$, and invertibility of $2$ modulo $D$,

$$\tau((B+eI)v)=(1+2e)2^{-1}\tau(v).$$

After a word of length $\ell$ and odd count $o$, the class is multiplied
by $3^o2^{-\ell}$. A one-traversal return requires
$(2^\ell-3^o)\tau=0\pmod D$. For an initial class $\tau$, put
$h=D/\gcd(D,\tau)$, using $h=1$ for the zero class. The least positive
number of traversals returning that class is the multiplicative order
of $3^o2^{-\ell}$ modulo $h$, with order one for $h=1$.

## Unit canonical lift and its precise limit

Suppose the source is an actual unit integer cycle. For every integer
$y$ and every class $0\le\tau<D$, set

$$v=\tau e_0,\qquad c=y-n_0\tau.$$

This is an integer representation of $y$. Advance $y$ by its literal
shortcut and $\tau$ by the residue law. L5219 gives an integral raw
successor representation. The canonical representation of the new
label has the same class as that raw successor, so the lattice theorem
gives an exact integer row rewrite between them.

Restrict to $1\le y<M$, where $M$ is the source maximum, and retain an
edge only when the successor also obeys this cap. The graph just
constructed is the finite extension of the entire bounded literal graph
whose states are $(y,\tau)$ and whose transitions are

$$(y,\tau)\longmapsto(T_1(y),(1+2(y\bmod2))2^{-1}\tau).$$

Its vectors have coordinates below $D$, and $|c|<M+D n_0$. Every
projected cycle is an actual integer cycle. Conversely every actual
cycle lifts after the order computed above, with the final $y,v,c$
all returning. For $D>1$, keeping only nonzero classes does not
change this existence equivalence: multiplication by units preserves
nonzero classes and every $y$ still has such representations.

Thus bounded canonical coefficients do not select a smaller cycle;
they encode one if it is already supplied. A finite forward-invariant
set excluding the terminal cycle would suffice, but no such set is
forced here.

## Native finite constructions

At offset $s>1$, the canonical scalar is $(y-n_0\tau)/s$ and must be
checked for integrality. The proof above does not substitute the unit
formula at a native offset. The retained evidence checks two complete
native lifts, solving $R\eta$ exactly at every step:

| Offset and source to output | D | Winding | Steps | Maximum absolute scalar |
| --- | ---: | ---: | ---: | ---: |
| 13, 131 to 227 | 2428309 | 3 | 24 | 24032276 |
| 119, 125 to 161 | 28771463 | 3685 | 114235 | 30221405 |

Every represented label is a positive integer below the complete
source maximum, every scalar adjustment is $-q^t\eta$, and the
certificate closes. The largest row-rewrite coefficients have absolute
values $8388608$ and $16777216$. These conditional successes show why a
bounded-raw-coefficient obstruction is not a prohibition on changed-type
row constructions. Their missing input is selection of the output.
