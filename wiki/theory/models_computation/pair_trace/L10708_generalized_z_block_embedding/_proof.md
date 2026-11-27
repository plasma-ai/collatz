---
name: theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_proof
desc: "A two-digit integer-part recurrence gives the explicit positive shortcut embeddings."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_proof

Suppose $\xi>0$ and $0\le\{\xi(P/Q)^k\}<1/Q$ for all $k\ge0$.
Write $\xi(P/Q)^k=g_k+f_k$. Then

$$
d_k=Qg_{k+1}-Pg_k=Pf_k-Qf_{k+1}\in(-1,P/Q)\cap\mathbb Z=\{0,1\}.
$$

Consequently $g_{k+1}=(Pg_k+d_k)/Q$. Since $P/Q>1$, the integers $g_k$
tend to infinity, allowing a finite initial shift that makes the substitutions
below positive. Their affine recurrences are exact.

| Ratio and substitution | Digit | Endpoint | Source residue | Actual parity block |
| --- | --- | --- | --- | --- |
| $9/8$, $x=2g-5$ | $0$ | $(9x+5)/8$ | $3\pmod8$ | $110$ |
| $9/8$, $x=2g-5$ | $1$ | $(9x+7)/8$ | $1\pmod8$ | $101$ |
| $2187/2048$, $x=128g-17$ | $0$ | $(2187x+2363)/2048$ | $2031\pmod{2048}$ | $11110111000$ |
| $2187/2048$, $x=128g-17$ | $1$ | $(2187x+2491)/2048$ | $1647\pmod{2048}$ | $11110110100$ |

For the first ratio, the integer recurrence gives $g\equiv-d\pmod8$,
which yields the displayed residues for $x$. For the second, reduction modulo
16 gives $11g+d\equiv0\pmod{16}$, so $g\equiv0$ or $13\pmod{16}$.
Successive parity equations give exactly the listed words and endpoints;
these residues specify their entire dyadic cylinders, not just an initial bit.
The additive constants also follow directly from the substitutions:
$5(P-Q)+2d$ and $17(P-Q)+128d$, respectively.

Each block expands its positive input by at least $P/Q>1$. The block
endpoints therefore tend to infinity. Intermediate values do too, since
each block has fixed finite length and every shortcut step is at least
division by 2. The concatenation is the orbit of one fixed positive integer.
This proves each implication to divergence and its contraposition from L529.

The proof does not construct a band realizer. Finite congruence solutions
chosen separately for each block length validate the interface but cannot
supply an infinite ordinary source or an infinite real band realizer.
