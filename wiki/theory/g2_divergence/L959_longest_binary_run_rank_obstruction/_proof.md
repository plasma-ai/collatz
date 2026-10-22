---
name: theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_proof
desc: |
  Four explicit multiplication-by-nine blocks set equal longest runs
  on both sides. Two length-three and length-four carry loops then
  supply every large length, and the complete carry flush adds one bit.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_proof

All words in this proof are written least significant bit first.
Reversing a word does not change its longest run lengths. Fix `s`
and set `S=max(s+3,10)` and `r=S-2>=8`. Use the shortcut map on
the [[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_index|statement
card]]. We construct finite positive integers, each with its actual
three-step segment, without assuming a divergent orbit.

## Fixed boundary and a common carry state

The fixed low input word represents `2^S-5`. The fixed low output
word represents `2^(S-3)-5`. Any positive continuation gives

\[
 n=2^S A-5,\quad A\ge1,\qquad
 T^3(n)=9\,2^{S-3}A-5=\frac{9n+5}{8}.              \tag{1}
\]

The actual parities are `110`. The two odd depths are two and one,
and every input exceeds one. Both endpoints have residue `-5` modulo
`2^s`. After the fixed words, multiplication by nine has carry eight:
an input bit `e` emits `f=(9e+k) mod 2` and updates the carry to
`floor((9e+k)/2)`.

The final runs of the fixed words are ones of lengths `S-3=r-1`
and `S-6=r-4`, respectively; no run is longer. From carry eight,
input `010` emits `010` and ends at carry three. Both sides now
end in an isolated zero. Call this the common boundary state.

## Four blocks set the maxima on both sides

Each block below starts and ends at carry three, with both words
ending in an isolated zero. Starting with that isolated zero, neither
side ever acquires a run longer than `r`. Together the four blocks
make both the input and output attain a zero run and a one run of
length exactly `r`.

For an input zero run use

\[
 I_Z=1\,0^r\,110.
 \tag{2}
\]

The first bit raises carry three to six and emits zero. The next
`r` bits emit `0110^(r-3)` and end at carry zero. The final `110`
emits `110` and returns to carry three. Input zeros attain length
`r`; output runs have lengths at most `max(3,r-3)`. The initial
isolated zero is included in the bound three.

For an input one run use

\[
 I_O=1^r\,010.
 \tag{3}
\]

The first three ones emit `010` and reach carry eight; the remaining
ones emit ones. The suffix emits `010` and returns to carry three.
Input ones attain length `r`; output runs have lengths at most
`max(2,r-3)`.

To prescribe a string of output bits `f`, choose at each step the
unique input bit `e=(f-k) mod 2`. For output zeros, the carry cycle
starting at one is

\[
 1,5,7,8,4,2,1,
 \qquad\text{input period }111000.                 \tag{4}
\]

Start with input zero from the common boundary state; it emits one
and leaves carry one. Force `r` output zeros using (4), then choose
the bit that emits one. Append `0000 110`. The four zeros clear
any carry `0,...,8`; the final `110` restores the common state.
Call this block `O_Z`; its length is `r+9`.

The forced period has input runs at most three. The opposite-output
bit and the clearing four zeros can extend an input zero run to at
most eight; every other input run is shorter. The output zero run
has length exactly `r`, bounded on each side by one. The short
clearing and return suffix has output runs at most five. Thus all
runs stay at most `r>=8`, including the incoming boundary zero.

For output ones, start at carry three and use the cycle

\[
 3,1,0,4,6,7,3,
 \qquad\text{input period }001110.                 \tag{5}
\]

Force `r` output ones, choose the bit emitting zero, and again
append `0000 110`. Call this `O_O`, of length `r+8`. The initial
output zero separates the forced one run. Input runs of the period
are at most three even with the incoming isolated zero; the same
suffix argument bounds every new input run by eight and every new
output run by five. The output one run attains exactly `r`, and
the common boundary state is restored.

Concatenate `I_Z I_O O_Z O_O`. Its length is `4r+24`. The common
boundary conditions justify concatenation without merging two
uncontrolled runs. Both longest runs on both sides are now exactly
`r`. These conclusions follow from the displayed carry cycles and
short suffixes, not from a finite sample of `r`.

## Coprime loop lengths and the positive endpoint

At carry three, the input loops

\[
 C=110,\qquad D=0110                              \tag{6}
\]

emit `011` and `1001`, respectively, and return to carry three.
Any word `C^a D^b`, `a,b>=0`, has runs at most three on both sides,
including its junction with the preceding isolated zero. After it,
append input `111`, which emits `010` and ends at carry eight.
Flush the complete carry, whose low-to-high expansion is `0001`.
The output junction has a zero run of length four, still below `r`.
The input and output both end in their actual most significant one.

The complete input is the fixed low word, the connector `010`, the
four blocks, the loops and the suffix `111`. Its length is

\[
 L=S+3+(4r+24)+3a+4b+3=5S+22+3a+4b.                \tag{7}
\]

The output started with three fewer fixed bits, emitted one bit for
every continuation bit, and acquired four bits from its final carry.
Its length is therefore exactly `L+1`. All four longest-run maxima
remain exactly `r`. Equation (1) proves the actual guarded trajectory
and the common low residue.

Every integer `j>=6` is `3a+4b` with nonnegative `a,b`. For `j=6,7,8`
use `(2,0),(1,1),(0,2)`; larger values follow by adding three.
Equation (7) consequently supplies every `L>=5S+28` claimed.

## Rank contradiction and exact scope

Suppose a rank as stated weakly decreases on every guarded step.
Define

\[
 f(L)=F(L,r,r,-5\bmod2^s).
 \tag{8}
\]

For every `L>=5S+28`, the actual three-step segment constructed above
forces `f(L+1)<=f(L)`. Thus these values are bounded above. Choosing
one constructed input of each length gives integers tending to
infinity, contradicting coercivity. If the rank instead strictly
decreases in a well-founded order, (8) gives an infinite strict
descending chain.

No two constructed inputs are asserted to lie on one Collatz orbit.
Only the proposed rank identifies their four statistics. General
ordered word maps can distinguish them and are not ruled out.
Every actual step used here has depth at most two, so the obstruction
also holds for every larger depth cap.
