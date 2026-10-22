---
name: theory/g2_divergence/L917_positive_residue_rewrite_simulation/_proof
desc: |
  Exact prefix and boundary identities give simulation on valid words;
  auxiliary inversions and a parity-weighted value give depth-one descent.
tags: []
sources: []
created: 2026-10-21T06:59:27Z
updated: 2026-10-21T06:59:27Z
---

# theory/g2_divergence/L917_positive_residue_rewrite_simulation/_proof

This proves [[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917]] at author
standing. The statement is a scoped result in the SAT route,
not the bounded-depth divergence exclusion.

The digit functions and eleven unannotated rules come from
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu,
Aaronson and Heule, arXiv-v3, Section 3.2]]. The argument below is
self-contained on valid positive words; it does not consume their
arbitrary-string termination theorem or external certificates.

## The actual language and all rules

Fix `B>=1`, `M=2^(B+1)`. The boundaries are `L,R`. A valid word is
`L a_1 ... a_s R`, starting at the **exact integer** `p_0=1`.
For binary digits use `b=0,1`, printed `f,t`, and for ternary digits
use `d=0,1,2`; these are distinct alphabets. Each digit is annotated
by `p_(i-1) modulo M`, where its numerical action is respectively
`p_i=2p_(i-1)+b` or `p_i=3p_(i-1)+d`. Denote such symbols by
`b_q` and `d_q`. Every positive integer has a valid binary word.
Every nonempty word represents an integer greater than one.

For every residue `q`, every binary `b` and every ternary `d`, put

\[
 j=\lfloor(3b+d)/2\rfloor,\qquad c=3b+d-2j.
\]

There are `6M` exchanges:

\[
 b_q\,d_{2q+b}\ \longrightarrow\ j_q\,c_{3q+j}.       \tag{X}
\]

Here `j` is ternary, `c` is binary, and every label is reduced
modulo `M`. The six unannotated exchanges, in digit notation, are

```text
f0 -> 0f    f1 -> 0t    f2 -> 1f
t0 -> 1t    t1 -> 2f    t2 -> 2t
```

There are exactly three left conversions:

\[
 L0_1\to Lt_1,\qquad
 L1_1\to Lf_1f_2,\qquad
 L2_1\to Lf_1t_2.                                    \tag{L}
\]

There are `M` even terminal rules and `M-2` odd terminal rules:

\[
 f_qR\to R,\qquad
 t_qR\to 2_qR\quad(q\ne M/2-1,M-1).                 \tag{D}
\]

Thus there are `8M+1` rules: 33 at `B=1` and 65 at `B=2`.
The alphabet has `5M` digit symbols and the two boundaries. The
right guard is exactly `2q+1 != -1 modulo M`, equivalent to
`v_2(x+1)<=B` for the represented odd integer. The rule for an
even terminal digit needs no guard.

The empty digit word represents one and has no rewrite. Halting at
one is part of this simulation; the ordinary shortcut cycle `1,2`
is not simulated indefinitely.

## Projection, preserved labels, and the infinite implication

For an exact incoming positive prefix `p`, both sides of (X) have
value `6p+3b+d`. Their incoming labels agree, their internal labels
are the numerical intermediate prefixes, and their outgoing values
agree exactly. Consequently an untouched suffix keeps every label.
The left rules replace the values 3, 4, 5 by their binary words;
their incoming prefix is exactly one. A terminal even rule replaces
`2p` by `p`, and a terminal odd rule replaces `2p+1` by `3p+2`.
These are precisely the two shortcut branches. They have no suffix
whose labels need repair.

Forgetting labels therefore projects every valid labeled rewrite
to the corresponding numerical rewrite. Conversely each permitted
numerical rewrite has a unique lift: the incoming residue forces
all labels in its replacement. Only the forbidden odd dynamic step
has been removed. This is a statement about representations of
actual positive integers, not about arbitrary paths in a residue
graph.

For a word let `a` be its trit count and `i` the number of pairs
consisting of a binary digit before a ternary digit. The auxiliary
rules decrease `(a,i)` in lexicographic order on `N^2`: an exchange
decreases `i` by one, and a left conversion decreases `a` by one.
Thus there is no infinite auxiliary rewrite sequence.

Every nonempty word can be prepared for its next dynamic step.
Move a rightmost binary digit through all trits to its right. If
there is no binary digit, convert the first trit at the left and
then move a resulting binary digit to the right. This finite
preparation preserves the exact value. The terminal rule then
applies unless the value is forbidden. In particular a positive
orbit that avoids the forbidden residue and never reaches one
lifts to an infinite valid rewrite sequence.

Conversely an infinite valid rewrite sequence must contain infinitely
many dynamic steps, since auxiliary rewriting terminates. Its values
at these steps form one positive shortcut orbit, avoid the forbidden
residue, and never reach one. Hence termination on the valid language
is **equivalent** to convergence to one of every positive orbit
avoiding that residue. It is sufficient for bounded-depth divergence
exclusion and is stronger than that exclusion because it also rules
out capped nontrivial cycles. No statement about termination on
invalid strings is needed.

## Depth-one rank and the four-coordinate feature realization

For the value `x` of a valid word define

\[
 h(x)=\begin{cases}5x&x\text{ odd},\\3x&x\text{ even},\end{cases}
 \qquad \mathcal R(w)=(h(x),a,i)\in\mathbb N^3.          \tag{R1}
\]

Use ordinary lexicographic order, with the first coordinate most
significant. Auxiliary rules preserve `h` and decrease `(a,i)`.
At an even dynamic step the drop in `h` is at least `x/2>=1`.
At an allowed odd step for `B=1`, `x=1 modulo 4` and `x>=5`;
the successor is even and the exact drop is `(x-3)/2>=1`.
Every rewrite therefore decreases (R1), proving termination at
depth one on the entire valid positive language.

This rank has a four-coordinate affine feature implementation.
Read the word left to right, starting at `(x,a,i,b)=(1,0,0,0)`,
where `b` counts binary digits. A binary digit `d` acts by

\[
 (x,a,i,b)\mapsto(2x+d,a,i,b+1),
\]

and a ternary digit `d` acts by

\[
 (x,a,i,b)\mapsto(3x+d,a+1,i+b,b).
\]

The feature matrices have entries in `{0,1,2,3}` and constants
in `{0,1,2}`. The terminal residue selects the multiplier 3 or 5
in the readout (R1); `b` is used to compute `i` and is not a
fourth ordered rank component. This is a four-dimensional feature
calibration with a state-dependent lexicographic readout. It is
**not** a four-dimensional natural-matrix interpretation in the
source's componentwise order. No such source certificate is being
attributed or inferred.

## Sign boundary and checked scope

The positive shortcut `3x-1` cycle is `5,7,10`. Under `x -> -x`
it becomes the negative `3x+1` cycle `-5,-7,-10`; its relevant odd
depths are `v_2(x-1)=2,1`. Keeping `x+1` on the positive cycle
instead gives `v_2(7+1)=3`. The negative cycle cannot be represented
from the exact positive boundary one. A residue label of one alone
would not impose this positivity; the finite numerical word does.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|exact
driver]] checks the complete rules at `B=1,2`, all valid mixed
words of length at most four, actual binary step controls, and
these sign conventions. The uniform simulation and depth-one
termination rest on the arguments above. Depth two and arbitrary
finite depth remain open.
