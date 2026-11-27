---
name: theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_proof
title: Pd transitions, chronological selection and the odd last coefficient
desc: |
  A decrease in the full pd-depth sequence is adjacent; its cofinal recurrence gives actual balanced forks with a certified genuine initial form.
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Pd transitions, chronological selection and the odd last coefficient

## Consecutive pd times

Set $h_t=3d_t-2t$. Since $z_t\le(3/2)^tz_0$,

$$
h_t\le3\log_2z_0+(3\log_2(3/2)-2)t\longrightarrow-\infty.
$$

Every suffix therefore has a maximum. The pd condition is exactly
$h_t\ge h_u$ for all $u\ge t$. For consecutive times $t<s$ in the
**full** pd sequence, $s$ is the earliest maximizer on $[t+1,\infty)$.
Indeed no earlier point can dominate that maximizer, and a prior tie
would itself be pd.

When $d_t>0$, the next step lowers depth by one, so
$h_{t+1}=h_t-5$. When $d_t=0$ and $t$ is pd, its next-step inequality
forces $d_{t+1}=0$, hence $h_{t+1}=h_t-2$. Consequently

$$
0\le h_t-h_s\le
\begin{cases}5,&d_t>0,\\2,&d_t=0.\end{cases}
\tag{1}
$$

Since $3(d_s-d_t)=2(s-t)-(h_t-h_s)$, a negative depth difference
forces $s-t=1$, and the depth difference is then exactly $-1$.
This assertion is about the full pd sequence, not a chosen shallow
subsequence.

## Adjacent depth pairs occur cofinally

Let $d$ be the least depth occurring infinitely often at pd times.
Such a depth exists by H2, and $d\le V$. After a finite time no pd
depth is less than $d$.

If higher depths recur arbitrarily late, subsequent returns to $d$
must cross from $d+1$ to $d$. The preceding lemma makes each crossing
an adjacent pair of ordinary times. Such crossings are cofinal.

Otherwise the full pd depth is eventually constant $d$. If $d=0$,
(1) forces every pd gap to be one; the orbit eventually follows only
$(z+1)/2$, contradicting divergence. If $d>0$, a gap of one would
lower depth, while (1) bounds a constant-depth gap by two. Thus all
gaps are two. For $d\ge2$, both intervening branches are $3z/2$,
lowering depth by two, a contradiction. For $d=1$, the eventual word
is $10$ repeated and

$$
z_{a+2}-2=\frac34(z_a-2),
$$

again contradicting divergence. This proves the cofinal adjacent-pair
assertion, including when the full pd-depth sequence is bounded.

## Chronological contact triples

For each start $a$ of such a pair let $e_a=z_{a+d}$. It has depth one,
and $z_{a+d+1}=3e_a/2$. These values are all distinct: repetition
anywhere on an ordinary deterministic orbit gives a periodic bounded
future.

In any tail of this infinite set choose an infinite residue class
modulo $2^{\max(K,2)}$. At some deeper binary split it has two
nonempty children, at least one infinite. Such a split exists because
an infinite set of distinct ordinary integers cannot remain in a
single residue modulo every power of two. Choose $a$ in the other
child. Inside the infinite child, after $a$, choose an infinite finer
residue class modulo $2^{r+2}$, where $r$ is the splitting depth.
Choose $b<c$ there. Then

$$
v_2(e_a-e_b)=v_2(e_a-e_c)=r,\qquad
s=v_2(e_b-e_c)\ge r+2.
$$

Both contacts are finite by distinctness. This construction works
after every time cutoff, without a density or return-gap hypothesis.

## The crossed bank is genuine

Take $\tau=(a,b,b+1,c+1)$, $N=c+1$, $M=N+d$. Its cuts are all pd,
of depths $d+1,d+1,d,d$. Their first $d$ bits are common ones.
At the split their values are

$$
(e_a,e_b,3e_b/2,3e_c/2),
$$

with two even and two odd entries. The vector in the statement has
zero mass on each branch and zero total value, by
[[theory/g2_divergence/L4314_balanced_split_image/_index|the balanced-split identity]].
The common preceding word transfers the zero value to the initial
bank. Its entries have gcd one.

The contacts give $v_2(\delta_E)=r$, $v_2(\delta_O)=s-1$, hence

$$
v_2(g)=r,\qquad \beta\text{ odd},\qquad
v_2(\alpha)=s-r-1.
\tag{2}
$$

Every full prefix has $P_t=3^{O_t}/2^t$. In the aligned initial
leading coefficient, the last cut contributes $\beta3^{O_N}$, odd;
all earlier terms contain a positive power of two. Thus the initial
multiplier $\lambda$ is odd, in particular nonzero. The initial
polynomial is genuinely $\lambda(Z-z_0)$.

Exactly the same last-coefficient argument applies at every shift:
in $F_j$ the last term remains $\beta3^{O_{N+d+j}}$, while all
others have factors $2^{N-\tau_i}$. Thus its leading coefficient
and full coefficient gcd are odd.

By L4314 the first next-value sum is $\delta_E\delta_O/g\ne0$,
so $F_1(z_0)=2^{M+1}\delta_E\delta_O/g$. Its valuation is
$M+1+(s-1)=M+s$. Dividing the full odd content preserves it.
Equation (2) also gives
$\|\kappa\|_1=2(|\alpha|+|\beta|)\ge2^{s-r}+2$.

## What the construction does not supply

Taking two entire adjacent pairs would instead allow the formal
relation $(3,-2,-3,2)$. The crossed bank and its odd last coefficient
avoid that failure. An arbitrary infinite integer set can have only
singleton first splits, for example $\{2+2^j:j\ge2\}$; the pd
transition lemma is additional actual-orbit structure.

The multiplier $\lambda$ has not been divided to a least genuine
class. Its possible odd index remains in the original-source height.
The coefficient norm bound is not a bound for the primitive pair's
height after cancellation and full content removal.

If all three starts are moved $h$ steps backwards along available
one runs and $d$ is increased by $h$, the terminal split times and
$M=N+d$ remain fixed. The coefficients and every full $F_j$ are
identical. Thus such depth padding gives no independent precision gain.

Integrality is used in distinct ordinary values, the residue selection,
the integer coefficient gcd and the last-coefficient parity. All
prefixes belong to one $z_0$. The signed $3x-1$ cycle has repeated
values and a vanishing fixed-point form, so it fails the divergence
input. For $5x+1$, growth is $5/2$ and the decay of $h_t$ above is
unavailable. The theorem imports no assertion about that map.
