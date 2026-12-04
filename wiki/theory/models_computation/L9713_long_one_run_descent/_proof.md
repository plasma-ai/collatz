---
name: theory/models_computation/L9713_long_one_run_descent/_proof
title: "Proof of L9713"
desc: "Ordinary descent for two longer one-run alphabets."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Proof of L9713

***

For each row in the following table, define the source words A,B and
the affine states H,G as displayed. All compositions use application order.

| A | B | H(x) | G(x) | Entry C | Loop L | Exit D |
|---|---|---|---|---|---|---|
| 112 | 1126 | $(409x-133)/486$ | $(3272x-101)/729$ | 114 | 1243 | 1241 |
| 1112 | 11126 | $(113x-65)/162$ | $(1808x-77)/243$ | 1113 | 23213 | 23212 |

Direct affine composition gives, for each row,

$$
F_AH=HF_A,\qquad F_CH=GF_B,\qquad
F_LG=GF_B,\qquad F_DG=HF_A.
$$

A increases every positive cut. B decreases each cut at least one;
its fixed point is $73/943$ in the first row and $227/1805$ in the
second. Pure A has a negative fixed point; pure B is nonintegral.
An ordinary source therefore uses both and decomposes cyclically into
$B^qA^s$ with $q,s\geq1$. Replace each by
$CL^{q-1}DA^{s-1}$. The entry loses one odd step and the exit
restores it; their exponent deficits are four and five, respectively,
also restored at the exit. Each loop has the same type as B.
The identities give closed targets with the original total type.

## Positive ordinary closure

The actual native A prefix forces every macro input to be 7 modulo 32
or 47 modulo 64, respectively. Both H and G are positive at these
least positive representatives and have positive slopes. Every produced
target phase is positive. The coefficients of H and G have only two
and three in their denominators. At an integral source cut, the closed
H target cut thus has denominator dividing a power of six and also
$D=2^E-3^n$, which is coprime to six. It is integral.

Each later target cut has denominator dividing a power of two from
the forward equations and a power of three from the remaining equations
back to that closed integer cut. Hence all labels are integers.
Every equation $3y_j+1=2^{e_j}y_{j+1}$ forces $y_j$ odd, and
oddness of $y_{j+1}$ makes the valuation exactly $e_j$.
Nonterminal ordinary sources have all labels greater than one, so
$2^E=\prod_j(3+1/x_j)<4^n$. Count preservation excludes the
terminal target, whose type would satisfy $E=2n$.

## Full production envelopes

Let X be the largest source macro cut. It follows A and precedes B.
The last production of the A prefix of B is largest; the extra B
production is smaller. Thus the exact source height is

$$
T_2(X)=\frac{27X+19}{4}\quad\hbox{or}\quad
T_3(X)=\frac{81X+65}{8}.
$$

Combining the outgoing B cylinder with incoming exponent two gives
the necessary floors 391 and 7087. The following bounds already hold
at the weaker respective floors 7 and 47. A B-run starts at some
$X_0\leq X$. After its first B, all remaining B cuts and the A-exit
input are at most $F_B(X_0)$. A neutral A input is at most
$F_A^{-1}(X)$. Expanding every unhalved target production at these
inputs gives:

| Stage | A=112 | A=1112 |
|---|---|---|
| Entry | $(409X+209)/72$ | $(113X+65)/16$ |
| Any loop or exit | $(409X+849)/256$ | $(339X+323)/128$ |
| Neutral A | $(818X-266)/243$ | $(226X-130)/81$ |

For every row, each displayed affine bound dominates each individual
production by its slope and by its value at the stated floor. The
entry bound dominates the other stages by the same two tests. It is
attained at the entry from the source's greatest cut. Substituting the
source height therefore gives the exact maxima

$$
M'=\frac{409M-532}{486}<M,\qquad
M'=\frac{113M-260}{162}<M.
$$

The finite coefficient comparisons in `long_runs.py` reconstruct every
form in this table. Their monotone use bounds arbitrarily long runs.
The rational native fixtures $B^3A^{14}$ and $B^8A^{18}$ have types
$(54,86)$ and $(112,178)$; the checker reconstructs their complete
traces and exact equalities, with faithful denominator recovery.
Neither fixture is asserted ordinary.

These fixed rows fail their neutral identity if three is replaced by
five, or if the unchanged rows are applied to $3x-1$.
The proof uses the actual ordinary source and $\gcd(D,6)=1$;
it is not a general assertion about rational or signed cycles.
Its least-maximum consequence excludes these alphabets from a globally
least hypothetical nonterminal ordinary cycle. It does not say an
arbitrary cycle in an alphabet is impossible because its smaller target
may leave that alphabet.


[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|Executable evidence]] reconstructs the finite exact calculations used here.
