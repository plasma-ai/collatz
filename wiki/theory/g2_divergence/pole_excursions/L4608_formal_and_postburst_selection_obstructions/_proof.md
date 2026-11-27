---
name: theory/g2_divergence/pole_excursions/L4608_formal_and_postburst_selection_obstructions/_proof
title: Exact pole returns do not supply formal or post-burst depth selection — argument
desc: Exact argument and scope of L4608.
tags: []
sources: []
created: 2026-10-27T00:38:47Z
updated: 2026-10-27T00:38:47Z
---

# Exact pole returns do not supply formal or post-burst depth selection — argument

***

Let $T(x)=(3x+1)/2$ on odd inputs and $x/2$ on even inputs.
For a parity tape $w$, write $d_w(t)$ for its remaining run of ones and
$D_w(t)=\sup_{s\ge0}(3d_w(t+s)-2s)$. A pd time attains this envelope
at its starting point; H2 means cofinal pd times of bounded depth.
The following construction has finite envelopes. Formal sources are
defined by the compatible residues of their finite parity prefixes,
not asserted to be positive ordinary integers.


## 1. Blocks and their exact scope

Use the ternary shortcut map, the pole
P(x)=(17x-15)/32, and the canonical closed pairs (U_r,Z_r) of L4605.
For every r>=2 they start and end at P, have equal length L_r and weight,
start with input 111110 and output 0 1^(6r) 0, and end with input 01 and
output 0. They are literal finite ordinary pairs whenever their actual
terminal five-one input guard holds and their original pole source is
positive. L4604 supplies the finite closure for every r; no uniform linear
length estimate for that closure is assumed.

Let G_R=(1^R U18,1^R Z18), where R>=12 and the two 18-letter words are
those of L4600. Its multiplier is

    M_G=3^(R+8)/2^(R+18)>1.

The following block facts are used:

* E(U_r 111110)=15, where E(W)=max_s(3 d_W(s)-2s).
* Every output run outside the displayed length-6r burst has length <=12.
* The output of G_R starts with exactly R ones and ends in zero.
* A boundary from U_r into G_R has a run of R+6 input ones starting
  at the final one of U_r. A boundary between two G_R blocks has R+7
  input ones, starting at the last two ones of the earlier G_R.

The first fact is L4605, including its specified terminal guard. For use
inside an infinite concatenation, retain the last one separately: all
other runs of U_r are unchanged by a continuation starting in ones. The
longer last run is the next selected cut, not an uncharged application of
the five-one guard.

the shared evidence module `util/formal_guards.py` replays the exact carry recurrence and checks
these boundary and envelope facts for r=2,...,100,150,250,500 and R=12,20,40.
This is a check on the general derivation, not the all-r proof.

## 2. A specified recursion makes the formal output envelopes finite

Concatenate G_R^(p_k) (U_(r_k),Z_(r_k)). Fix r_1>=2 and p_1>=1.
Suppose the previous block is fixed. Choose an integer p_k>=1 such that

    M_(U_(r_(k-1))) M_G^(p_k) >= 2.

It exists because M_G>1, and is selected by an exact rational comparison.
Define

    g_k = L_(r_(k-1)) - 6 r_(k-1) + p_k (R+18),
    r_k = ceil((g_k+k)/9),
    K_k = 18 r_k - 2 g_k.

Here g_k does not depend on r_k. It is at least 42, so r_k>=2. Moreover

    2k <= K_k < 2k+18,       r_k >= k/9.

The upper bound on K_k is essential to the following finiteness proof.
Using only an unspecified larger r_k would not prove it.

Let b_k be the beginning of the output burst of length 6r_k. Then

    b_k=b_(k-1)+6r_(k-1)+g_k.

On [b_(k-1),b_k], put i=b_(k-1)+6r_(k-1)-t when t is inside the
earlier burst. Its remaining run and the next burst give

    D_v(t) >= max(3i,K_k-2i) >= 3K_k/5.

After the earlier burst ends, the next burst alone gives D_v(t)>=K_k.
Consequently D_v(t)->infinity as t->infinity.

This conclusion concerns finite maxima, not the degenerate case D_v=+infinity.
At the start of the kth burst its absolute score satisfies

    18r_k-2b_k
       = K_k-2b_(k-1)-12r_(k-1)
       < 2k+18-2b_(k-1)-12r_(k-1) -> -infinity.

Indeed b_(k-1) grows by at least 30 at each stage. Within the burst the
absolute score drops by five per step. Outside bursts, the output run
length is at most max(R,12), so its absolute score also tends to minus
infinity. Thus 3d_v(s)-2s tends to minus infinity, every D_v(t) is finite
and attained, and the usual maximizing-time argument supplies cofinal pd
times. Their depths tend to infinity: the output is formally H1 in the
same envelope sense, with no missing finiteness assumption.

## 3. Input H2 and guarded pole identities

Let c_k be the final one of U_(r_(k-1)), just before the kth padding
group. Its input depth is R+6. The next G_R-to-G_R boundary starts at
distance R+17 from c_k and has depth R+7; its score is R-13, below
3(R+6). Later such boundaries are farther away. This uses the exact
offset: G_R begins one step after c_k and its final two ones start at
offset R+16 inside that block.

At a G_R-to-U_r boundary the run has length seven, starting two steps
before U_r; its score relative to the start of U_r is 25. The remaining
nonterminal U_r runs obey the envelope 15. Finally, the last one of U_r
starts the next c cut, of the same depth R+6 and at positive distance.
Applying these bounds block by block proves

    D_w(c_k)=3(R+6).

Thus the input is formally H2. Every boundary starts with at least five
input ones. At each finite boundary the exact edge criterion R1 of L4600
therefore proves the prescribed output word. Passing through arbitrary
finite prefixes gives the two-adic relation y=P(x) for the unique parity
source x=Q^(-1)(w), and exact pole returns at every block boundary.

If A_k is the log2 input multiplier at the end of padding group k, the
choice of p_k gives A_k>=A_(k-1)+1. Both multipliers agree at these pole
boundaries, because every block has equal weight. They have an unbounded
growing subsequence.

The argument does not prove that the multipliers tend to infinity at all
times, that they have a uniform positive lower bound on every prefix, or
that the real inverse-multiplier series converges. An infinite real-completion conclusion would require additional
normalization bounds; it does not follow from a finite test.
In particular the formal chain does not meet, by this proof alone, all
the completion hypotheses of a capped-window consumer.

The conclusion actually proved is enough to refute formal H2 transfer
from cofinal exact pole returns, input H2, all finite binary guards and
subsequential homogeneous growth alone. No selection of output cuts,
synchronous or asynchronous with cofinal output clocks, can have bounded
D_v on this particular formal tape. It does not refute such an assertion
conditioned on a fixed positive divergent ordinary input and companion.

## 4. The first post-burst cut fails for ordinary positive histories

This strengthens the finite guard test and does not need an infinite tape.
Fix the canonical U_6 of length 85 and G_12 of length 30. For r>=2 take

    U_6 G_12 U_r

with an initial common-one ramp of length R0 large enough that every input
prefix multiplier is at least one. Keep the original sources

    n>0,       m=(17n-15)/32,       0<m<n.

The first post-burst cut is q=R0+37. The second output burst starts at
R0+116, exactly 79 steps later. A finite check of the fixed prefix
U_6 G_12 followed by the five-one guard gives input envelope 12 at q
and depth four. The variable U_r starts 78 steps after q; its nonterminal
envelope contributes at most 15-2*78<12. Its final one and the terminal
guard have the L4605 bound. Therefore

    d_x(q)=4,       D_x(q)=12,       D_y(q)>=18r-158.       (1)

For an ordinary realization, append five input ones, getting a word W
of length L, weight O and carry C. Since W ends in one, 3 does not divide
C. Choose J>=1 with 2^(L+J)=C modulo 3^O, and set

    n=(2^(L+J)-C)/3^O.

The order of two modulo 3^O, as derived in L4605, permits arbitrarily
large such positive lifts. The terminal state is 2^J, followed by even
steps and the 1,2 cycle. This certifies the complete input future in
(1); the later output burst supplies its output lower bound regardless
of the rest of the output future. The initial ramp pays the original
input prefix. All divisions belong to the one literal ordinary pair.

There are also explicit, much smaller binary-lift fixtures with r equal
to 10,20,40,80,160. On each entire ordinary history the exact future
cutoff H=13*bitlength(value+1), using 8*27^13<32^13, gives

| r | source bits | D_x(q) | D_y(q) |
|---|---:|---:|---:|
| 10 | 287 | 12 | 22 |
| 20 | 477 | 12 | 202 |
| 40 | 596 | 12 | 562 |
| 80 | 1035 | 12 | 1282 |
| 160 | 1916 | 12 | 2722 |

The evidence reconstructs the original n,m, both literal words, the
selected values, and the future cutoffs from the stated binary-lift rule. Sources vary across this family only.
This refutes a uniform output-envelope bound at the proposed first
post-burst cut on ordinary finite histories. It does not exclude a
later selection on an infinite divergent input.

## 5. Inverse payment cannot change a fixed endpoint's forward debt

If an inverse word pays a different source m' for the SAME local output
y, its entire forward future from y, its depth envelope and its rows in
the finite reset optimizer are unchanged. Only the source multiplier and
the permitted slope interval change. Thus it can repair a completion
budget failure but cannot repair (1) at the same pair of endpoints.

More strongly, any single positive affine reset before the second bad
burst propagates to some positive slope at its entrance. If the window
contains the three sample times 1,6h+1,12h+1 of that burst, h=floor(r/2),
L4606 gives the same lower bound on its nonzero gap ratio:

    U V/(U+V+1) >= 9^h/3,
    U=(729/64)^h,       V=9^h.

This bound optimizes over all positive slopes already. Restricting them
by an original completion cap cannot reduce it. This is still an
obstruction to the stated endpoints/window, not to a new endpoint or to
the direct full-depth consumer.

## 6. Controls

The words and the displayed affine maps use the ternary +1 branch.
For both 3x-1 and 5x+1, in the same coordinate z=x+1, the odd branch
is z'=qz/2-1. Two common odd steps starting from z_y=a z_x produce
the nonzero gap a-1 after the first step when a differs from one.
The common-one pole ramp used here is therefore not the same identity.
The six return-word residual checks in L4600 and L4605 retain the exact
nonzero endpoint residuals for the unchanged maps.

Sign conjugacy gives different signed-map poles and may give related
formal or finite constructions. Neither the present obstruction nor a
transport identity excludes signed cycles or quinary divergence. The
ordinary cutoff additionally uses 27<32; its quinary analogue fails.
