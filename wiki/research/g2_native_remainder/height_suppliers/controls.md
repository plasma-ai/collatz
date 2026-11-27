---
name: research/g2_native_remainder/height_suppliers/controls
title: Exact limits of the height and clock repairs
desc: Zero-lift and rational price counterexamples, an illegal denominator-clearing clock and its adaptive repair, formal time-change failures, and correlated inverse and parity controls.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Exact limits of the height and clock repairs

These controls delimit the
[[research/g2_native_remainder/height_suppliers/_index|height-supplier argument]].
They neither refute L528 nor exhibit a divergent ordinary Collatz orbit.
The [[research/g2_native_remainder/height_suppliers/evidence/_index|evidence]]
replays the exact inputs and arithmetic exceptions.

| Proposed link | Standing and exact failure | Surviving repair |
| --- | --- | --- |
| Two-sided Lipschitz zero clocks transfer H2 | False on the growing formal words below | Concavity or another directional condition |
| New clock error is charged only to a nonzero source lift | False at the unchanged fourteen/fifteen-block original below | Retain unused whole-original credit and active facets |
| Positive real source height pays the concave error | False on bounded positive rational sources | Use ordinary integrality quantitatively |
| Half projective rational height pays every useful growth slope | False at the exact 96-block positive rational witness | Product height is first-tested but unproved; ordinary CC remains open |
| Wait for the opposite-tail shadow denominator to clear | False as a guaranteed native clock: its quota can lie past parity agreement | Select the periodic suffix and keep its actual agreement window |
| Every suffix selector has denominator at most $115\sqrt r$ | False at the retained forty-block word | The joint height bound by $r$ remains open |
| Clock invariance excludes adaptive estimates | Invalid inference | Estimate the fixed output using a useful clock |
| Independent endpoint rarity excludes a cofinal inverse merger | Invalid conditioning along one actual orbit | Analyze nested ancestor sets or a coherent paid selector |
| Fair independent output bits refute an original-price supplier | Unproved model; output parity records each source symbol exactly | Retain the joint residue, count and carry |

## A zero-lift failure of local price induction

For the prefixes of lengths fourteen and fifteen of 111100010010011,
the least positive source is the same integer

$$
r=259769312342468814006639951016.
$$

At length fourteen the minimum concave budget is 11, forced by
$(U_{25},V_{25})=(90,61)$ and attained by slope $4/5$. At length
fifteen the pair $(U_{27},V_{27})=(97,63)$ forces budget at least
$73/5$, attained by the exact hull. No new source lift has been paid.
The whole original price still exceeds $97/2$, so this consumes existing
credit rather than refuting CC. In particular the local rule that every
increase must be accompanied by a larger source is false.

The earlier count-debt word 00111011 has equal sources at lengths seven
and eight, but both minimum half-integral concave budgets are 11.
It does not refute this new potential; the different witness above does.

## Positive rational controls

Let $r_N$ be the least source of an alternating $N$-prefix and
$M=128^N$. The reduced odd-denominator rational

$$
z=\frac{65M-r_N}{M-1}
$$

is congruent to $r_N$ modulo $M$ and lies strictly between 64 and 65
for $N\ge2$. Its positive literal remainder has the same tested word
as the ordinary remainder. The minimum concave budgets for
$N=40,80,160$ are $333/5$, $652/5$, and 246. More generally the
periodic rational control gives $U_k=(7/2)k+O(1)$ and
$V_k=(207/100)k+O(1)$ on this increasing agreement window. For growing
comparable indices, $(4/5)U_k-V_k=(73/100)k+O(1)$ tends to infinity.
Thus bounded positive real height cannot pay the clock. Positivity of
the input and output does not replace ordinary integrality.

Even half the logarithm of projective height is insufficient. The retained
96-block positive rational $p/q$, in lowest terms, satisfies
$2990<p/q<2991$ and $\max(p,q)<2^{376}$. At zero index 189,

$$
U_{189}=664,\quad V_{189}=274,\quad
(77/100)U_{189}-V_{189}=5932/25>188.
$$

Since $2^{539}>3^{339}$, the lower slope $77/100$ is below the
binary growth threshold $2\log3/(7\log(3/2))$. Hence every lower
slope that supplies binary growth already fails this half-projective
price. The exact reduced numerator, denominator, and full word are in
`evidence/assets/native_words.json`; the checker independently replays
the positive rational orbit. The product-price repair
$(\log_2(pq))/2$ passes these inputs but has no general proof.

For arbitrary ordinary remainders, $z=28$, $R=14$ has
$(U_{12},V_{12})=(45,22)$. A clock of lower slope one needs budget
at least 23, exceeding the laboratory half-original-height price.
Both actual orbits reach the shifted cycle $\{2,3\}$. This only
refutes the unconditional finite-price extension, not one assuming
divergence.

## A failed quota clock and a genuinely adaptive repair

Close an $N$-symbol prefix with the constant symbol opposite to its last
symbol. Its negative source shadow has the same prefix. The initial
remainder shadow has reduced denominator $q3^{5N-2}$, with $q\mid115$.
Indeed its numerator modulo $3^5$ is, up to factors prime to three,
one of $128\cdot136+115\cdot172=37188$ and
$128\cdot172+115\cdot136=37656$. Both have three-adic valuation
exactly two; earlier terms have at least five factors of three.

At $T_N=7(N-1)$ the residual exponent is
$\max(K_N+3,0)$, where $K_N=5(N-1)-O_N$. Waiting for the actual
output to accumulate all $5N-2$ ones need not stay in the known
agreement window:

| Word | Known window | First parity disagreement | Actual clearing quota |
| --- | ---: | ---: | ---: |
| 01 | 7 | 10 | 13 |
| 10 | 7 | 8 | 19 |
| Retained 96-block word | 665 | 665 | 1076 |

The long input still has residual exponent 202 at the end of its
guaranteed word. These are exact failures of this clock rule.

Allowing the suffix period to vary repairs that long example. Its
denominator-minimizing suffix has period one, initial exponent 183,
and actual clearing clock 470, inside the 665-step window. The
remaining denominator is 115. Other inputs retain nonzero exponents;
the selector is not claimed always to clear them. Every clock here is
read from the same literal ordinary remainder.

The forty-block fast-zero input has a 280-bit original and, after taking
the minimum over all forty suffix periods, a 148-bit denominator. Exact
comparison gives $D_N^2>115^2r_N$. This rejects that square-root
price for this selector, while the proposed price by $r_N$ and the
joint numerator/denominator price remain unrefuted.

## Two-sided time slopes do not transport H2

Concatenate the formal chunks

$$
A_j=0^{15j}(1^{10j}0)^3 1^{10j},\qquad
C_j=0^{15j}(1^{11j}0)^3 1^{11j},\qquad j\ge1.
$$

Their zero sequences have the same indexing and satisfy
$U_k-U_i\le V_k-V_i\le(11/10)(U_k-U_i)$ for all $i<k$.
Every zero gap either stays one or changes from $10j+1$ to $11j+1$.
The source has limiting one density $8/11$, with $3^8>2^{11}$;
both formal homogeneous products tend to infinity.

The source chunk starts are pd of depth zero: the first subsequent
run has score $30j-30j=0$, and every later run has smaller score.
No output zero is pd, since the following run gives positive score,
at least $33j-30j=3j$ from the beginning of its zero block.
In each of the first three output one-runs, comparison with the next
run forces a pd depth $d$ to satisfy $5d\ge33j-2$. In the final
one-run comparison with the next chunk forces $5d\ge3(j+1)$.
Thus every output pd depth tends to infinity. The full envelopes are
finite because run lengths grow linearly and elapsed chunk times
quadratically. Replacing 10 and 11 by an even $q$ and $q+1$ makes
the distortion arbitrarily close to one.

These are formal words, not asserted integer or rational orbits.
They disprove word-only Lipschitz transport. Concavity prevents precisely
the later rise in time slope exploited here, as the proof of L9141 shows.

## What statistical and clock arguments do not exclude

For a fixed output, H2 is independent of its observation clock. It does
not follow that a clock cannot establish a missing estimate. The literal
five-one lengths 8,7,6 already reset a coefficient while retaining
intercept 22, and concave clocks give another quantitative use.

For successive endpoints $W_i$ of one actual orbit, let
$\mathcal A_i=\{m\ge2:S^t(m)=W_i\text{ for some }t\ge0\}$.
Then $\mathcal A_i\subseteq\mathcal A_{i+1}$. A paid smaller ancestor,
once found, pays every later endpoint by appending the actual forward
word. Estimates for independently sampled endpoints cannot show that
this monotone event becomes less likely along the known orbit. The
existing changed-word merger is therefore a valid persistence witness;
it still supplies no universal cofinal merger theorem.

There is also exact source/output parity correlation. Two binary prefixes
with equal first bit and first differing source symbol $j\ge1$ have
$v_2(\Delta r)=7j+2$, by the source congruence
$r\equiv-\sum c_i128^i243^{-i-1}\pmod{128^N}$.
Thus their remainder difference has valuation $7j-5$. While output
parities agree, their difference is halved and multiplied by an odd
integer at each step. The first differing output parity is therefore
exactly at time $7j-5$. The source bits are recorded at these specified
output positions; replacing the whole word by independent fair bits
loses this arithmetic.

A branching model predicting $v$ zeros per source block and an
independently distributed minimum completion predicts failure of the
half-height price at slope $c$ only when $(7c-3)v>15$. Its marginal
objection at $c=6/7$ does not object to every useful lower slope.
Neither that arithmetic model nor its independence assumptions are
proved for actual sources, so it refutes no supplier. The exact tests
at $4/5$, $5/6$, and $6/7$ are finite support, not a statistical
proof or an impossibility result.
