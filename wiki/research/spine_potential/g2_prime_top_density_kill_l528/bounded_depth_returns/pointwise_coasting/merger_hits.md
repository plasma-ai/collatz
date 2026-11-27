---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/merger_hits
title: "An actual noncanonical reset into a finite merger cylinder"
desc: "The fixed pair 507 and 253 undergoes a long reset and legal exact reentry, giving a one-event conditional consumer while its fixed-history lifts fail to supply the required row."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# An actual noncanonical reset into a finite merger cylinder

***

**Standing.** Author-recorded exact finite control and conditional
consumer. No occurrence theorem for a hypothetical divergent H2 minimum
is established. The [evidence entry point](evidence/_index.md) checks the
same original sources throughout, every literal parity, all displayed
rows, and each complete future depth envelope.

## One fixed ordinary pair

Fix $n=507$, $m=253=(n-1)/2$. Their original $(u,d)$ orders are
$(127,2)$ and $(127,1)$, so $m$ is paid. Their actual cuts
$(t,s)=(9,8)$ and $(10,55)$ have values

$$
(x_t,y_s)=(724,728)\longrightarrow(362,122).
$$

The output makes 47 steps, with 28 odd steps, following the entire word

```text
00011011101111010011101101111110011110001010100
```

The full output envelopes at the endpoints are $D(728)=0$, $D(122)=1$.
Both source bit tails have already ended at the starting cuts. One even
step on each side reaches $(181,61)$ at $(11,56)$, row
$y=x/3+2/3$. Following the actual parities gives this exact continuation:

| $t$ | $s$ | $x_t$ | $y_s$ | $a$ | $b$ | full $D(y_s)$ |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | 56 | 181 | 61 | $1/3$ | $2/3$ | 3 |
| 12 | 57 | 272 | 92 | $1/3$ | $4/3$ | 5 |
| 13 | 58 | 136 | 46 | $1/3$ | $2/3$ | 7 |
| 14 | 59 | 68 | 23 | $1/3$ | $1/3$ | 9 |
| 15 | 60 | 34 | 35 | 1 | 1 | 6 |
| 16 | 61 | 17 | 53 | 3 | 2 | 3 |
| 17 | 62 | 26 | 80 | 3 | 2 | 0 |
| 18 | 63 | 13 | 40 | 3 | 1 | 0 |
| 19 | 64 | 20 | 20 | 1 | 0 | 0 |

The actual entrance words $1000/1001$ reach $y=x+1$; proposing two
input zeros would fail immediately because 181 is odd. Every table edge
is an affine branch identity and preserves the label

$$
\sigma=a\frac{P_x(t)}{P_y(s)}=\frac{2^{45}}{3^{29}}\ne\frac12.
$$

Thus a nonexact reset can enter an exact component with a nonoriginal
label on a fixed ordinary pair. The last row is a merger at 20. The
input first loses its original minimum at $t=11$, so the reset reaches
$t=10$ within the finite minimum window but the reentry does not.
Both sources converge. This is neither a divergent global minimum nor
a positive finite-completion witness, and it implies no cofinal events.

## The finite merger consumer

[[theory/g2_divergence/L9337_paid_merger_cylinder/_index|L9337]] proves
the exact eight-step merger on

$$
x\equiv181\pmod{768},\qquad y=(x+2)/3>0.
$$

The words are $10000101/10011100$, and their common endpoint is
$(27x+233)/256$. Literal checks include
$(181,61)\mapsto20$, $(949,317)\mapsto101$ and
$(1717,573)\mapsto182$. The proof covers the whole positive cylinder.

This gives a second complete conditional path to
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]:

1. If a divergent H2 orbit exists, use
   [[theory/g2_divergence/L4532_stable_height_minimum/_index|L4532]]
   to choose its original $(u,d)$ minimum $n$.
2. Fix its finite proper-prefix bank $M(n)$, paid by
   [[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336]].
3. **Open supplier.** Find one $m\in M(n)$ and actual cuts $t,s$ with
   $T^s(m)=(T^t(n)+2)/3$ and $T^t(n)\equiv181\pmod{768}$.
4. L9337 merges their futures. This same originally paid $m$ is divergent
   H2, contradicting minimality.

This consumer requires one actual event. Merger transfers the entire
future, so a word-completeness assumption, a checkpoint-frequency bound,
or a sequence of full-depth certificates is unnecessary. The supplier
is wholly open, including arbitrary-H2 coverage. It has no confirmed
classification as strictly weaker than the target.

## Why the known histories do not supply the cylinder

All positive original half-source pairs preserving the displayed input
prefix through 11 and output prefix through 56 are

$$
n'=507+2^{57}k,\qquad m'=(n'-1)/2,\qquad k\ge0.
$$

There are six input odd steps and 34 output odd steps in those prefixes.
Their exact endpoints are

$$
x'_{11}=181+3^6 2^{46}k,\qquad y'_{56}=61+3^{34}k,
$$

and hence

$$
y'_{56}-\frac{x'_{11}+2}{3}
=3^5(3^{29}-2^{46})k. \tag{1}
$$

The coefficient is nonzero; only $k=0$ hits the required row. The
literal checks at $k=0,1,2$ preserve both original prefixes and verify
(1). Enlarging the merger cylinder therefore does not enlarge the
original paid example along these fixed histories. A changing family of
CRT representatives would not supply the required fixed-source infinite
argument in any event.

The next construction question is whether changing actual cuts on the
same original pair can force this one event, or one of a controlled
finite collection of merger cylinders. The existing
[two-source carry equation](canonical_carries.md) retains the correct
original-source data. It is an exact incidence equation, with no return
estimate yet available.

There is also an output-independent obstruction for this entrance:
the [entire input cylinder $507+2048k$](source_surgery.md) loses its
original $(u,d)$ minimum by time 12. Changing only the later output
continuation cannot repair it. The earlier family $507+512k$ retains
the entrance row $y_8=x_9+4$ and avoids that cylinder obstruction, but
the complete finite first test there gives no post-bit merger or hit in
the merger cylinder before minimum loss. Its all-source occurrence question
remains open.

## Controls

Signed reflection gives the same eight-step merger at
$x\equiv587\pmod{768}$, $y=(x-2)/3$, common value
$(27x-233)/256$. Positive instances $k=0,1,2$ are checked.
For positive five these same two words give constants 313 and 437
and slopes $125/256$ and $625/256$. Equality would require
$y=(125x-124)/625$, never an integer since its numerator is $1$ modulo
5. This tests the specific ternary cancellation, not all possible
quinary mergers. The original positive-three prefix price also remains
essential to the descent implication; the signed control does not have
that price theorem in its native order.
