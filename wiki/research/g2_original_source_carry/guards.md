---
name: research/g2_original_source_carry/guards
title: The six original graph guards
desc: Complete binary lookahead for each initially paid source, with counterexamples to shorter
  guards.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# The six original graph guards

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

The six slope-43/64 tile identities are exact. Their output words
have the same length and odd count as their input words and satisfy

    (43/64) E(input)+2^L beta_next-3^O beta_start=E(output),
    beta_2=-29/16, beta_3=-15/8, beta_4=-5/4.

Here $H_j(x)=(43/64)(x+1)+\beta_j-1$. For a binary word $w$ of
length $L$ and weight $O$, the deposit is

$$E(w)=\sum_{s:w_s=0}2^s3^{\sum_{s<r<L}w_r},\qquad
z_{\mathrm{end}}=\frac{3^Oz_{\mathrm{start}}+E(w)}{2^L}.$$

Endpoint integrality forces the displayed output itinerary. The full language
provides the required endpoint guards. The literal sample check also replayed
8,803 tiles and 3,000 original source prices successfully; these samples are
checks of the identities, not their proof.

Here is an exact sufficient guard for each original source formula, without an
implicit future-language qualification. Each n is positive in the listed
residue class. The input bits are a finite guard, not a claim about its entire
future.

| Initial type | m | n residue/modulus | Input bits | Guaranteed d(m) |
| --- | --- | --- | --- | --- |
| 2,3 | (43n-137)/64 | 91 / 256 | 11011101 | 2 |
| 2,4 | (43n-137)/128 | 155 / 512 | 110111101 | 2 |
| 3,2 | (43n-141)/128 | 167 / 1024 | 1110110111 | 3 |
| 3,3,2 | (387n-821)/1024 | 14055 / 16384 | 11101110110111 | 4 |
| 4,2 | (129n-239)/256 | 111 / 2048 | 11110110111 | 3 |
| 4,3,2 | (1161n-1255)/2048 | 31215 / 32768 | 111101110110111 | 4 |

To derive a row, write `m=(an+b)/2^k`. The depth bound h is exactly
`an+b+2^k=0 mod 2^(k+h)`. Since a is odd this is one explicit binary
class. The unique residue's input bits also force the finite output cut
`H_2`, `T H_2`, `T H_3`, `T^4 H_3`, `T^2 H_4`, or `T^5 H_4` respectively.
Each formula is positive at the least residue and remains so on the whole
class; its slope is positive and less than one. Except for row five,
`m<n` and `d(m)>=d(n)` prove the price. For row five,

    J(m)/J(n) <= (1/2)*[(129n+17)/(128(n+1))]^9
                < (1/2)*(129/128)^9 < 1.

The stronger sufficient range p<=89 is exact at its stated bound:
`129^89<2*128^89`, whereas that sufficient comparison fails at p=90.

The weaker interpretation using only the listed complete depth words is
false. Examples `(n,m,d(n),d(m))` are

    2,3:     (219,145,2,1),
    3,2:     (39,12,3,0),
    3,3,2:   (3815,1441,3,1),
    4,2:     (367,184,4,0),
    4,3,2:   (2543,1441,4,1).

All these sources are unpaid. In the remaining row n=411 begins 2,4 and
the source 137 has depth one, disproving the weaker source-depth assertion;
it nevertheless pays, since the extra halving leaves ample price margin.
None of these examples refutes the full-language theorem.

The tile input/output words are $(110,110)$, $(110,011)$,
$(1110,0111)$, $(11101110,10101111)$,
$(11110,10111)$ and $(111101110,110101111)$, with next depths
$3,4,2,2,2,2$ respectively. This supplies all constants used in the
guard table without a private source. It does not extend the input
language beyond isolated twos enclosing $3,33,4,43$.
