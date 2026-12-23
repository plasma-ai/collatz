---
name: theory/g2_divergence/L14420_time_outside_two_short_returns
desc: |
  A weighted count of three residues has sharp endpoint error
  70. Two of the counts and the odd frequency estimate the
  time outside first returns of lengths three and eight, with
  sharp comparison factors. The estimate gives no bound on
  valuations after a gap.
tags: []
sources: []
id: L14420
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. In N>=1
  departures count J odd sites and A,B,Q sites congruent to
  -7 mod 2304, 39737 mod 73728, 7 mod 8 respectively.
  A and B start first returns to -7 mod 288 of lengths 3 and
  8 respectively. Let E count departures in [0,N) outside
  all half-open return intervals starting at A or B dates in
  [0,N). Put D=A+7Q-8J+5N. Then
  10A+5B+55Q>=65J-40N-70 and (D-21)/5<=E<=13D-3Q+119.
  The error 70 is sharp. The factors 1/5 and 13 are sharp
  even with arbitrary bounded additive errors.
  Also A+6Q>=8J-5N-8 with sharp error 8, yet arbitrarily long
  segments have A+6Q-8J+5N=0 and E=N.
  For each gap between consecutive return intervals of the
  two types, let h count uncovered departures and j the odd
  ones. Writing its endpoints as 288n-7, 288n'-7 gives
  2^h n'=3^j n+c with integral c, 288|c|<=7(3^h-2^h). The sum over
  these gaps of log_2(1+|c|) is at most E log_2 3.
  Along prefixes of any fixed nonrepeating positive path,
  liminf (A+B/2+11Q/2)/N >= (13/2) log_3 2-4.
  On a whole cycle the weighted inequality holds with error
  zero using the actual odd count. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:05:54Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14420_time_outside_two_short_returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14420_time_outside_two_short_returns/_proof|_proof]]: A potential on parity suffixes counts two kinds of first
return. Complete the last return to estimate the uncovered
time and lift periodic words to test both comparison factors.

[[theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/_index|evidence/]]: Check all suffix transitions and 16-bit words, first
returns through eight steps, and positive examples for
the sharp constants.

***

**Two residue counts and the number of odd departures determine
up to fixed factors and bounded errors how much time a segment
spends outside two short returns.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Take any
$N\ge1$ consecutive departures $x_i=T^i x_0$, $0\le i<N$.
Count the odd ones by $J$ and the following tests with multiplicity.

| Count | Residue of $x_i$ |
| --- | --- |
| $A$ | $-7\bmod2304$ |
| $B$ | $39737\bmod73728$ |
| $Q$ | $7\bmod8$ |

The $A$ and $B$ sites start first returns to $-7\bmod288$
of lengths three and eight. Cover $[i,i+3)$ for each $A$
date and $[i,i+8)$ for each $B$ date. Use only starts in
$[0,N)$, even when a return ends after $N$. Let $E$ count
uncovered dates in $[0,N)$ and put $D=A+7Q-8J+5N$. Then
$$
\begin{aligned}
 10A+5B+55Q&\ge65J-40N-70,\\
 (D-21)/5&\le E\le13D-3Q+119\le13D+119.
\end{aligned}
$$
The error $70$ is best possible. The lower and upper factors
$1/5$ and $13$ cannot be improved even with arbitrary bounded
additive errors. The separate inequality
$$
 A+6Q\ge8J-5N-8
$$
has sharp error $8$, but $A+6Q-8J+5N=0$ can coexist with
$E=N$ for arbitrarily large $N$.

In each nonempty uncovered gap between successive covered
intervals let $h$ count departures and $j$ odd departures.
The endpoints $288n-7,288n'-7$ satisfy
$$
 2^h n'=3^j n+c,\qquad c\in\mathbb Z,\qquad
 288|c|\le7(3^h-2^h).
$$
The sum of $\log_2(1+|c|)$ over these gaps is at most
$E\log_2 3$.

On prefixes of a fixed nonrepeating positive path,
$$
 \liminf_{N\to\infty}\frac{A+B/2+11Q/2}{N}
       \ge \frac{13}{2}\log_3 2-4 .
$$
On a whole cycle the weighted inequality holds with error zero
and the actual count $J$.

## What it says

Along any family of growing segments, $D=o(N)$ if and only if
$E=o(N)$. The test for $D$ uses no eight-step return count.
The coefficient seven on $Q$ matters because a triple of ones
cannot start inside either return. Reducing it to six in this
test loses the implication to small uncovered time.

## What it does not give

The examples proving sharpness of the factors vary the positive
start. The bounds do not force $D=o(N)$ on a fixed escape or
control valuations after cancellation in $3^j n+c$. No optimality
is asserted for $21$ or $119$.

## What was on file and what is new

[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|L1204]]
uses the words $10110110$ and $10110110110$ to construct
expanding pairs avoiding $111$. Both regular source classes
here lie in the residual class $569\bmod576$ of
[[theory/models_computation/moving_height_blocks/L9772_residual_credit_cover/_index|L9772]].
[[theory/models_computation/moving_height_blocks/L9774_credit_selector_limits/_index|L9774]]
uses the three-step map $(9x+7)/8$ in a charge comparison.
The [[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_proof|two return loops of L14069]]
have lengths three and five and concern two paths with a rotation
constraint. Here the weighted inequality bounds the duration
outside two first returns on a single unrestricted path.

**The search behind "new".** The corpus search on 2026-12-23
covered the ledger, theory, research and library pages for
“39737”, “73728”, “288n-7”, “1011011010110110”,
“weighted first returns” and “65J-40N”. The comparison is
internal. No literature search or priority claim is made.

## Standing

Proved, tier 0. The parity potential and return table come from
working arguments on residue counts. A first Astra reader derived
the duration comparison and a second Astra reader checked the
weighted bound, duration estimates and examples. Both readings
(Astra) were separate from this writeup. No independence from the
original writers is assumed. The [proof](_proof.md) derives the
bounds and examples directly and includes an executable check
of the finite tables. No formal proof or verification record
is filed.

**Dependency roles.** No other claim is required. The links
above are comparisons only.

## How to verify

Check the last payment in Section 2 of the proof and the two
uses of the final partial return in Section 3. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/main.py
~~~

The [[theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/_index|finite checks]]
cover the potential, residue tests, return table and examples.
The extension to arbitrary lengths is on paper.

## Roadmap

The duration comparison is complete. To use it for a descent
argument one would still need to control the effect of the
uncovered gaps on subsequent returns.
