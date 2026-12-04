---
name: theory/g0_cycles/L10205_complete_flag_rank_minimum/_proof
desc: "Argument, exact inputs and scope for L10205."
tags: []
sources: []
created: 2026-10-28T05:30:00Z
updated: 2026-10-28T05:30:00Z
---

# theory/g0_cycles/L10205_complete_flag_rank_minimum/_proof

***

## Complete ordinary admission and two toggles

Fix positive normalized letters $\alpha$ of length $t$ and total $a$,
$H\ge1$, and a positive odd forcing $f$. Put $B=2^H$, $C=B+1$,
$c=B-1$, $X=2^a$, $Y=3^t$, $D=X-Y>0$ and $M=X+Y$.
Assume the complete unsigned equation is ordinary:
$D\mid fCR$. Eligible flag positions satisfy $\alpha_i>H$.
Only odd flag sets are considered. Their complete signed numerator $K$
uses the label convention of L10203. Define

$$q_M(f)=M/\gcd(M,fc).$$

Such a flag word is ordinary exactly when $q_M(f)\mid K$. To see
the full inverse condition, the resulting positive literal word has an
odd-denominator rational cycle. The complete $D$ and $M$ divisibilities
make $S,W$ integral. Their inverse formulas can introduce only powers
of 2; intersection with the odd-denominator condition makes every phase
integral, and its prescribed rational parity is odd. The unique positive
literal cycle checks all later phases as well as the initial pair.

Let $w_r=3^{t-1-r}2^{A_r}$, and let $\tau_r=+1$ while the label is
loud and $-1$ while silent. Toggling two eligible positions $i<j$
changes the label only on $i<r\le j$. Therefore, with
$T_{ij}=\sum_{i<r\le j}\tau_rw_r$,

$$R'=R,\qquad K'=K-2T_{ij}.$$

Since $q_M(f)$ is odd, a toggle of an ordinary source is ordinary
exactly when $q_M(f)\mid T_{ij}$. This is equality of two complete
signed prefix residues. It does not ensure a collision or a rank
decrease. The actual difference denominator is not a replacement for
this modulus.

## Global minimum from one phase

Rotate the word to a chosen phase $j$. Let its eligible positions be
$e_0<\cdots<e_{m-1}$, and split its positive weights into

$$
b_0=\sum_{0\le r\le e_0}w_r,\quad
b_k=\sum_{e_{k-1}<r\le e_k}w_r\ (1\le k<m),\quad
b_m=\sum_{e_{m-1}<r<t}w_r.
$$

All odd flag patterns correspond bijectively to independent signs
$s_1,\ldots,s_{m-1}\in\{-1,+1\}$, with

$$K_j=b_0-b_m+\sum_{1\le k<m}s_kb_k.$$

The initial label is positive and the final label negative. A flag
occurs exactly when neighboring block signs differ. If the last eligible
position is $t-1$, the empty final block still has prescribed sign -1.

For each residue modulo $q_M(f)$ retain the least integer attained
after each block. For the next block try both additions $\pm b_k$.
If two partial values have the same residue, every continuation adds
the same amount to each; the larger can never improve a final minimum.
Induction proves that the dynamic program gives the exact least
$K_{j,\min}$ divisible by the whole modulus, with an attaining word.
It uses at most $\min(q_M(f),2^{m-1})$ states. It is not asserted to
have a small state count for an actual forcing-one source.

All complete ordinary flag words therefore satisfy

$$l_j\ge L_j:=\frac{S_j+fcK_{j,\min}/M}{2}.$$

If the reconstructed word has full maximum exactly $L_j$, it minimizes
the full maximum among ALL allowed ordinary odd flag patterns. The
chosen phase need not maximize every competing word. Attainment is an
essential hypothesis; a lower bound at one phase alone is not a minimax
certificate.

If the normalized word has primitive period $t$, every such literal
word has primitive period $2t$. Indeed a literal period $d\mid2t$
would give period $\gcd(d,t)$ to the average of the two literal halves,
which is $\alpha$. Thus $t\mid d$. The case $d=t$ would make the
halves identical, contrary to a nonzero height and at least one flag.
Hence $d=2t$. The certificate then minimizes the original rank
$(\text{primitive period},\text{maximum})$.

## Exact complete controls

The first long word is the complete 652-letter normalized source of
L2373, with half-block clocks $(326,517)$ and its fixed original forcing
$f$. Its initial pair of words is

    L0=(1,1,5,2,1,3), R0=(6,2,1,1,1,2).

Append $(G N^3 G N^4 G N^4)^8$, where

    G_L=(1,1,1,1,5,1), G_R=(2,2,1,1,2,2),
    N_L=(2,1), N_R=(1,2).

The retained `dense_transport_completion.make` and `signed_dp` routines
rebuild the exact source and its 21 flags. The source's original forcing
is retained in the `active_sum_and_difference` entry of the complete
source asset used by L2373. The second word is L2379's mask183: switch
each selected G with its following first N in both halves and transport
the flags with the letters. The executable evidence resolves all these
inputs by repository paths and recomputes their arithmetic.

For both words there are 26 eligible positions and $q_M(f)=5$.
At phase 316 the exact minimum is attained by the full maximum of
the reconstructed word:

| Word | Attaining flags, zero-based | Primitive literal period | Maximum interval |
| --- | --- | ---: | --- |
| L2373 source | {2,10,316} | 1304 | $(79558f,79559f)$ |
| L2379 mask183 | {2,12,316} | 1304 | $(76295f,76296f)$ |

Each normalized word has primitive period 652. Thus these are global
original-rank minima among all $2^{25}$ odd flag choices on their
respective words at the SAME original forcing. Direct replay checks
every inverse phase, literal valuation, closing seam and primitive
period. Repeated best two-toggle descent reaches these minima in 11
and 12 decreases respectively; their global status comes from the
certificate, not from that search or from the unsuccessful four-toggle
tests.

The small control has $H=8$, normalized word $\gamma^2$ with

    gamma=(6,6,11,6,4,2,7,9,3,5,11),
    original flags={2,7,10,18,21}.

Its forcing is the least positive common denominator of all phases of
this literal rational cycle. At that same forcing $q_M(f)=1$.
All 32 admissible odd flag choices are ordinary. Flags {10} and its
half-rotation {21} minimize the rank, with primitive period 44 and
maximum approximately $0.29907564521683344f$. The maximum-sum-phase
optimizer does NOT attain its lower bound as its full maximum here;
the evidence rejects that attempted certificate. The exhaustive 32-word
comparison supplies this separate minimum.

## Unit-forcing scope

If $m$ letters are eligible, then $a\ge t+mH$. For $f=1$,

$$q_M(1)>2^{a-H}\ge2^{t+(m-1)H}>2^{m-1}.$$

The first inequality follows from $M>2^a$ and $\gcd(M,2^H-1)<2^H$.
The complete modulus exceeds even the number of odd flag patterns.
Thus their cardinality alone cannot force a second zero residue. This
does not prove that their special numerator residues are distinct.

The complete minima refute an unrestricted changed-forcing flag-only
descent assertion. They do not refute a selector restricted to actual
forcing-one E_min sources: their heights are 4 and 8, and the long
minima have only three flags. A source-dependent low-flag or collision
theorem remains possible and unproved. For multiplier $p$, replace
3 by $p$ throughout. With negative forcing one would maximize, rather
than minimize, $K_j$ in the phase bound, and must separately check
positivity. No native control cycle is excluded.
