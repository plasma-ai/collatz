---
name: theory/g0_cycles/literal_compensation/L10627_ccb_buffered_extension/_proof
desc: "Author proof of L10627, including its exact hypotheses, controls and limitations."
tags: []
sources: []
created: 2026-10-29T10:30:40Z
updated: 2026-10-29T10:30:40Z
---

# theory/g0_cycles/literal_compensation/L10627_ccb_buffered_extension/_proof

***

## Exact identities

Use the actual paired words A,B,C of L10626, and chronological
$E_1=CB$, $E_2=CCB$. Set

$$
T_b(Y)=\frac{1118063Y+656735b}{104976},\qquad
S_b(Y)=\frac{1118063Y+1187375b}{294912}.
$$

The positive target words are

```text
P  = (1,3,1,4,1,1)
H  = (1,1,1,1,1,1,3,2,1,1,2,2)
V1 = (2,3,1,1,4,1,4,2,2,1,1,1,1,1,1)
Q1 = (1,1,1,1,1,1,1,2,2,5,2,1,1,4,2,1,1,1,1,1,1)
V2 = (2,3,1,1,4,3,1,2,1,3,2,3,2,2,1,1,1,1,1,1)
Q2 = (1,1,1,1,1,1,1,2,2,5,4,2,1,1,1,2,1,3,1,4,1,1,1,1,1,1)
```

Their counts are $(6,11),(12,17),(15,26),(21,32),(20,36),(26,42)$,
respectively. Direct affine composition, using the carry formula of
L10626, gives

$$
S_b=L_{P,b}T_b,\quad S_b A_b=L_{H,b}S_b,\quad
T_b E_{j,b}=L_{V_j,b}T_b,\quad
T_b E_{j,b}A_b=L_{Q_j,b}S_b.
$$

These six equalities are exact coefficient identities, checked from the
listed words by the retained evidence. They imply, by induction, that
$A^nE_j$ has target $V_j$ for $n=0$, and $PH^{n-1}Q_j$ for $n\ge1$.
Each target has exactly the packet's half counts. Concatenation closes
the target at the same boundary chart for any number of packets.

## Full payment and strict rank

At the actual integer light phase $Y$ of a primitive source of counts
$(2v,2a)$, the complete target word $w$ fixes $T_b(Y)$. Both chart
denominators have only the prime factors 2 and 3. The target determinant
$2^a-3^v$ is positive and coprime to six. Consequently the target start
is integral; every rotated prefix is integral by the same cyclic carry
argument, positive by the affine maps, and odd by its next edge.
This proves every exact valuation and closure. For $b=1$, a nontrivial
source has $a<2v$, so its target cannot be the fixed point 1. Its primitive
period is at most $v$, strictly below the original $2v$.

## Fixtures and scope

The exact assets contain complete original primitive source words and
target words for AACCB, AACBCCB and AACCBAACCBCCB. Their source/target
counts are $(88,140)/(44,70)$, $(118,192)/(59,96)$ and
$(216,352)/(108,176)$. AACCB is above forcing and has native conductor
195820718533800070543. The other two fixtures lie partly below forcing.
Every native phase and both seams are checked; no ordinary cycle is
inferred from these rational examples.

The native and ordinary controls have the same limitations as L10626.
The theorem supplies a conditional class descent. It does not state that
all height-three returns are A,B,C or that all mixed A/B/C words admit
this parsing. In particular, source-conditioned selection outside these
packets remains open.

## Verification record

Author-recorded full argument at tier 0. The fixed certificate checks and
finite enumerations described above are reproduced by
`wiki/research/g0_cycles/higher_support_literal_descent/closed_return_repairs/evidence/main.py`, with explicit failure checks active under
Python optimization. They do not constitute independent review or a proof
of the missing all-source implication.
