---
name: theory/g2_divergence/native_remainder/L9137_recoded_prefix_payment/_proof
title: Proof of the recoded prefix payment obstruction
desc: A finite native phase calculation and a single predecessor digit bound the ternary difference for all integral sources.
tags: []
sources: []
created: 2026-10-28T06:43:00Z
updated: 2026-10-28T06:43:00Z
---

# Proof of the recoded prefix payment obstruction

Write $v=v_i$, $z=36v-4$ and $\lambda=243/128$. The canonical native
guards are $v\equiv88$ modulo 128 when $s_i=0$, and $v\equiv19$ when
$s_i=1$. Thus $v\ge19$. They follow by substituting $z=36v-4$ in the
source word with its next two leading ones. Conversely, substitution of
these guards verifies the three recoded words and deposits:

| $\delta$ | Words for 0 and 1 | Deposits |
| ---: | --- | --- |
| 17 | 1100111, 0111110 | 324, 307 |
| 26 | 1101011, 1011110 | 252, 226 |
| 32 | 1101101, 1101110 | 204, 172 |

Each recoded endpoint is $\delta v_{i+1}-4$, since its deposit is
$460-\delta(8+s_i)$. The original source's next guard is essential:
a final endpoint of an unguarded finite word need not have integral $v$.

If $128v=243w-d$ with integral $w$ and $d\in\{8,9\}$, then
$v_3(v)=0$ or 2 respectively. The coefficients $36-\delta$ are ternary
units, proving the assertion for $q=0$.

Every prefix of each displayed recoding word has homogeneous multiplier
at least $1/2$. After three complete blocks, positivity of the deposits
therefore gives, at every later native time,

$$
S^q(\delta v-4)\ge\frac{\lambda^3}{2}(\delta v-4)>36v-4
\qquad(q\ge21).
$$

For the last strict inequality it suffices to use $\delta=17$:
its slope exceeds 36 and its value at $v=1$ exceeds 32. Later complete
blocks only multiply the lower bound by additional factors $\lambda>1$.
Thus a strictly smaller observation has $0\le q\le20$.

For these times, enumerate the eight possible next three binary symbols.
If the recoding prefix has $a$ ones and deposit $E$, put

$$
A=36\,2^q-\delta3^a,\qquad
B=-4\,2^q+4\,3^a-E.
$$

Then $2^q(z-S^q(W))=Av+B$. For every row with $A<0$ the largest
possible crossing $B/(-A)$ is $153/35<19$, so it cannot be strictly
smaller at a permitted $v$. Among rows with $A\ge0$ there are 36 distinct
tuples $(\delta,q,A,B)$: one identity, at $\delta=32,q=3$, and 35 others.
For each nonidentity row, and each $d\in\{8,9\}$, exact arithmetic gives

$$
0\le v_3(128B-Ad)\le5,
\qquad v_3(128B-Ad)<5+v_3(A). \tag{1}
$$

The complete table and deterministic generator are retained as
`assets/ternary_clock_rows.json` and `util/recoding_pullback.py` in the
[[research/g2_native_remainder/evidence/_index|evidence]]. Equation (1)
is checked for every row, rather than sampled in $v$. Indeed,

$$
128(Av+B)=243Aw+(128B-Ad).
$$

The two summands have different ternary valuations, so their sum has
the valuation of the second. Division by $128\,2^q$ preserves it.
This proves the bound for every integral earlier $w$.

Finally let the actual original prefix be
$z=(3^o r+E_0)/2^t$. Reversing that same word from $W'=S^q(W)$ would
give $r'=(2^tW'-E_0)/3^o$, hence

$$
r'-r=\frac{2^t(W'-z)}{3^o}.
$$

Its integrality requires $3^o\mid(W'-z)$. Strictly smaller $r'$ requires
$W'<z$, whose difference has valuation at most five. This is impossible
for $o\ge6$. All arithmetic here concerns one original and its literal
words. No positive infinite source is inferred from finite residues.

**Verification record.** Author proof with a complete finite rational and
ternary phase calculation. No independent review or formal verification.
The conclusion uses the plus-three digits 8 and 9 and is an obstruction to
this payment construction; it is not a growth argument for either control
map or a whole-target theorem.
