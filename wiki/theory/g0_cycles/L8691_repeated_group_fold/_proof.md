---
name: theory/g0_cycles/L8691_repeated_group_fold/_proof
desc: "Seven repeat certificates and a compatible mixed transition extend the 4031-component padding language."
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:04:57Z
---

# theory/g0_cycles/L8691_repeated_group_fold/_proof

Write $T_e(x)=(3x+1)/2^e$, with $e\geq1$. Words are read in temporal
order. Padding labels are nonnegative integers; a zero label is never a
literal exponent. Put

$$P_a(X)=\frac{3^{a+4}(X+1)+2^{a+1}}{2^{a+8}},$$

and let $\Phi_s$ apply the listed $P_a$ in temporal order. For a padding
word with $N$ labels and sum $A$, write $k=4N+A$ and $e=8N+A$.
The actual source hypothesis is one positive unit integer cycle, of least
odd period $2k$ and minimum at least five, with its actual matched
$R_B$ half traversal given by this word and with $N$ odd. The two physical
paths of an unpadded return are $(3,1,2,1)$ and $(1,2,1,5)$; they exchange
the low/high sheets, whose values are $X$ and $2X+1$.

A closed joined literal word of length $k$ and sum $e$, with a localized
anchor greater than one, gives the ordinary integer target by
[[theory/g0_cycles/L8678_localized_return_descent/_index|L8678's denominator-intersection argument]].
Its least odd period is at most $k<2k$. Thus it contradicts a source
chosen once to have globally least nontrivial odd period. This source
hypothesis is conditional; an arbitrary rational word does not supply it.


## A finite certificate for every repeat count

Put $H=(4031X+911)/1536$. An entry/repeat/exit certificate consists of
source words $F,V,S$, an intermediate chart $h$, and literal words $A,U,C$
such that

$$h\Phi_F=T_AH,\qquad h\Phi_V=T_Uh,\qquad H\Phi_S=T_Ch.$$

Composition gives $H\Phi_{FV^nS}=T_{AU^nC}H$ for every $n\geq0$.
Each repeat preserves both totals; the combined entry and exit do too.
The following seven rows give all three identities explicitly.

| Source entry F | Source repeat V | Source exit S | Intermediate chart | Literal entry A | Literal repeat U | Literal exit C |
|---|---|---|---|---|---|---|
| $(3,0)$ | $(0,0,0)$ | $(4)$ | $(4031/81)X+(-1804/81)$ | $(1,1,1,1,2,1,2,1)$ | $(1,1,2,1,1,3,3,5,1,3,2,1)$ | $(4,5,1,1,1,2,2,1,1,1,2)$ |
| $(3,0,0,0)$ | $(0,0,0)$ | $(4)$ | $(64496/243)X+(-30241/243)$ | $(1,1,1,1,2,1,2,1,1,1,2,1,1,3,3)$ | $(5,1,3,2,1,1,1,2,1,1,3,3)$ | $(6,2,5,1,1,1,2,2,1,1,1,2)$ |
| $(3,1,1)$ | $(1)$ | empty | $(8062/729)X+(-2717/729)$ | $(1,1,2,2,3,1,2,2,2,1,1,1)$ | $(4,2,1,1,1)$ | $(3,3,1,1,2)$ |
| $(3,1,1)$ | $(1)$ | $(2)$ | $(8062/729)X+(-2717/729)$ | $(1,1,2,2,3,1,2,2,2,1,1,1)$ | $(4,2,1,1,1)$ | $(3,1,1,1,1,6,2,1,1,1,2)$ |
| $(3,1,1)$ | $(1)$ | $(4)$ | $(8062/729)X+(-2717/729)$ | $(1,1,2,2,3,1,2,2,2,1,1,1)$ | $(4,2,1,1,1)$ | $(3,2,3,1,1,1,1,1,4,1,1,1,2)$ |
| $(3,2)$ | $(2)$ | empty | $(4031/2916)X+(-3181/2916)$ | $(1,1,3,1,1,1,2,4)$ | $(1,1,1,1,2,4)$ | $(2,1,1,1,2)$ |
| $(3,0,0,0)$ | $(0,0,0)$ | $(1)$ | $(64496/243)X+(-30241/243)$ | $(1,1,1,1,2,1,2,1,1,1,2,1,1,3,3)$ | $(5,1,3,2,1,1,1,2,1,1,3,3)$ | $(8,3,1,2,1,3,1,1,2)$ |

Each identity is verified by comparing its slope and constant term.
Empty source or target pieces are allowed; only the complete output
word must be nonempty. The short cases omitted by the entries are:

| Source group | Literal target |
|---|---|
| $(3)$ | $(1,1,4,1,1,1,2)$ |
| $(3,1)$ | $(1,1,2,2,3,1,2,1,3,1,1,2)$ |
| $(3,2)$ | $(1,1,3,1,1,1,2,4,2,1,1,1,2)$ |
| $(3,1,2)$ | $(1,1,2,2,3,1,2,1,1,1,1,1,6,2,1,1,1,2)$ |
| $(3,1,4)$ | $(1,1,2,2,3,1,2,1,2,3,1,1,1,1,1,4,1,1,1,2)$ |

Thus the first three families have the stated ranges, the two-run
family includes $r=0$, and the three zero-run families have the stated
residue classes. These are sufficient families, not a classification
of all H-foldable groups. They extend
[[theory/g0_cycles/L8686_grouped_padding_fold/_index|the four basic H-boundary groups]].

## A compatible switch between two repeat charts

Let $h_1=(8062X-2717)/729$ and $h_2=(4031X-3181)/2916$.
In addition to the displayed entry for $311$ and $h_1$'s one-loop,
the exact identities are

$$h_2P_2=T_{(3,1,1,1,1,6)}h_1,
\qquad h_2P_2=T_{(1,1,1,1,2,4)}h_2,
\qquad H=T_{(2,1,1,1,2)}h_2.$$

For $r\geq2,s\geq1$, concatenate the entry for $311$, $r-2$ one-loops,
the switch, $s-1$ two-loops and the exit. The resulting target for
$3\,1^r2^s$ has the exact source totals. All common H anchors exceed
one at $X\geq5$, so closed concatenations satisfy the conditional
ordinary-integral descent.

The proposed additional closing-four family fails already at $3124$:
its forced numerator is 46054630730209, length 26 and sum 42, and has
no positive-exponent literal decode. This is an H-boundary failure;
it does not rule out another chart or different actual successors.
The [[theory/g0_cycles/L8693_virtual_repeat_obstructions/_index|virtual-repeat obstruction]]
also explains why a pure run of fours cannot repair the specified
$h_2$ boundary by an entry/repeat certificate.
