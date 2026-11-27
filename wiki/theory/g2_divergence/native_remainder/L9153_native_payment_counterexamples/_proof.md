---
name: theory/g2_divergence/native_remainder/L9153_native_payment_counterexamples/_proof
title: Proof of L9153
desc: Ordinary pre-descent count and carry counterexamples, a complete smaller-source bank obstruction, and its delayed literal merger.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:20:00Z
---

# Proof of L9153

***

The block 110 acts as $z\mapsto(9z+4)/8$. For $r=8^j-4$,

$$
z_{3k}=9^k8^{j-k}-4\quad(0\le k\le j).
$$

Before the last block each state has the required residue 4 modulo 8.
The block endpoints increase, and its intermediate one steps increase
them further, so the entire prefix is at least $r$.
The output begins with 100 and then $3j-4$ ones: its value after
three steps is $3\cdot2^{3j-4}$. Consequently at $t=3j$,

$$
z_t=9^j-4,\quad Y_{t-1}=3^{3j-3},\quad
K_t=3-j,\quad B_t=4,\quad w_t=19\cdot3^{j-3}/5.
$$

This proves the unbounded negative-count family. Its shadow height is
still paid by a power of the ordinary source, since $r+4=8^j$;
different $j$ are different originals.

For odd $j\ge19$, replace $r$ by $5\cdot8^j-4$. The same source
prefix ends at $5\cdot9^j-4$, followed by 000. The output at time
$3j-1$ is $5\cdot3^{3j-3}$, followed by 001; its parity sequence
follows from $j$ odd and $3^{3j-3}\equiv1\pmod8$.
The final source is $(5\cdot9^j+3)/8$, and substitution gives
$K=2-j$ and $B=(3^{4-j}-3)/8<0$.
The inequality $9^{19}>8^{20}$ and monotonicity of $(9/8)^j$
put the final source above the original; it is the smallest of those
last three states. All earlier states are above the original too.

For the endpoint obstruction, the
[[research/g2_native_remainder/terminal_shadows/evidence/_index|executable evidence]]
enumerates all 446 shifted starts $2\le u<448$ to their first repeated
state, checks that each resulting cycle is $\{2,3\}$, and retains
their complete forward union. The union has 653 distinct values,
maximum 6561, and excludes 1535. This finite exhaustive calculation
is the proof of the all-native-times assertion: every later value is
already on an explicitly closed cycle. It is not an inverse search
with a truncated length or odd budget.

The same checker follows source 448, verifies at time 22 the values
$z=1535$, $Y=4617$, $O=15$, $V=16$, and hence $K=-1,B=4$.
It checks that source times 0 through 38 avoid the complete bank and
that $z_{39}=693$. The literal word 11 gives

$$
308\longrightarrow462\longrightarrow693.
$$

The first source value below 448 is $z_{40}=347$. Thus the delayed
merger is genuine, and the seventeen-step delay from the negative-count
endpoint is necessary for any smaller original. Its chosen output 308
is not the fixed half-original 224 of the terminal-shadow construction.

Small witnesses also refute the sign implications: $(r,t,z,Y,K,B)$
equals $(112,30,123,378,-1,3)$ or
$(2816,18,5711,17132,-1,-1/3)$, with the same pre-descent floor.
They are independently replayed by the evidence.

The full minimum-H2 condition is stronger than this finite floor:
it forbids every smaller ordinary ancestor of every future endpoint.
An eventual paid merger using that stronger condition remains open.
It would inherit the entire future at once. These finite convergent
examples disprove only the stated local replacements for that condition.
