---
name: theory/g1_tower/L3469_pd_reciprocal_mass/_proof
desc: Weighted reverse words have growth below two per odd letter, and positive integer mantissas transfer exit counting to pd-anchor reciprocals.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:00:00Z
---

# theory/g1_tower/L3469_pd_reciprocal_mass/_proof

***

Choose one fixed pd exit $e_0$ beyond which all pd depths are at least
$V=600$ and all clearances are positive. A block between successive
pd exits is an arbitrary gap of length $G$ followed by a marked odd run
of length $d$, with $G<3d/2$. Every suffix of this block contains at
least two fifths marked letters: a suffix starting in the gap retains
the entire marked run, and one starting in the run is fully marked.
Every backward window of length $\ell$ ending at a later pd exit and
lying after $e_0$ therefore contains $F\ge2\ell/5$ marked letters.

In reverse time its mark mask starts with 1 and every completed marked
run has length at least $V$. Thus L3468 bounds the number of masks by
$C_V(\ell)\le\lambda^{\ell-1}$, for $\lambda=65/64$.
The mask is distinct from the actual parity word: its unmarked positions
are free to contain shallow odd letters as well as even letters.

For a fixed mask with $F$ marked bits, summing $2^{-S}$ over actual
parity words compatible with it, where $S$ counts all odd letters,
gives

$$
 2^{-F}(3/2)^{\ell-F}
 \le[(3/2)3^{-2/5}]^\ell.
$$

The rational inequalities

$$
 (\lambda-1)^2\lambda^{599}\ge1,\qquad
 \frac{27}{32}\lambda^5<(63/64)^5<1
$$

give a weighted count $Z_\ell\le q^\ell$, with $q=63/64$.
Overcounting words with several possible masks is harmless. Consequently
the number of eligible windows with exactly $K$ odd letters, over all
lengths, is at most

$$
 \sum_{\ell\ge K}2^Kq^\ell=64(63/32)^K.
$$

For $X\ge1$ set $K=\lceil\log_3(X+1)\rceil$. A pd exit value
$y\le X$ with at least $K$ preceding odd letters after $e_0$ has a
window obtained by looking back to the $K$-th odd letter. Its parity
word determines $y$ modulo $3^K$ by the backward cylinder identity.
Because $3^K>X$, two distinct exit values cannot have the same word.
At most $K$ pd exits have insufficient preceding history: every pd block
already adds an odd letter. Hence

$$
 N_{\rm exit}(X)\le K+64(63/32)^K=O(X^s),
 \qquad s=\log_3(63/32)<\theta=\log_3 2.
$$

The fixed discarded prefix adds a fixed number of values only.

For a pd anchor $x$ of depth $d$ and its exit $y$, the actual positive
odd integer mantissa $m$ gives

$$
 x+1=2^dm,\qquad y+1=3^dm,\qquad
 x+1\ge(y+1)^\theta.
$$

The last inequality uses $m\ge1$ and $\theta<1$. Thus
$1/x\le2(y+1)^{-\theta}$. The counting exponent $s<\theta$
makes the sum of these anchor reciprocals finite by dyadic shells.
The run beginning at $x$ has reciprocal mass at most $3/x$, by the
geometric estimate in L3468. This proves the claimed pd-run summability.

Distinct actual exit values and positive integer mantissas are essential.
Nothing here sums the intervening non-pd reciprocals, or the pd portion
of the additive real raw series. In particular an unbounded affine
correction cannot be dropped when comparing the latter to reciprocals.
The multiplier-three run law and its clearance bound are used explicitly;
no exclusion of 5x+1 divergence follows.
