---
name: freund_2026_delayed_parity/input
title: "Recovery of the input from the final site"
desc: |
  The fraction of successful guesses for the leading
  bits changes when the count is hidden. A residue
  of the count permits an intermediate fraction.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# Recovery of the input from the final site

[[freund_2026_delayed_parity/_index|Source digest]]

***

**Read status: claims checked.**
[RECOVERY, (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/RECOVERY.md#L1-L33)
takes the shortcut $T$ with $X=A+U$ where $A\ge1$ is
known and $U$ uniform among the $2^m$ nonnegative
integers less than $2^m$. Let $Y=T^n X$, let $Q$ be the
number of odd departures, and put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 (m-\gamma n)/\sqrt m\to t,\quad
 Z=t+\theta G/(2\sqrt\gamma)
$$
with $G$ standard normal. For $b/\sqrt m\to a>0$,
given $Y,Q$ the optimal probability of recovering the
leading $b$ bits of $U$ tends to $\Pr(Z>a)$. The
negative binary logarithm of the mass of the observed
label, divided by $\sqrt m$, tends in law and all
positive moments to $Z_+$ with or without $Q$.

[STATE, (1)–(3)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/STATE.md#L1-L53)
treats $s$ guesses given $Y$ and the residue of $Q$
modulo $d$. For fixed $s,d$ multiply $\Pr(Z>a)$ by
$$
          \min\{1,(1+A/2^m)(1-3^{-ds})\}.
$$
Errors are uniform in $A$. At each large image width
one common periodic numerator supplies the site masses
for all likely counts. The weights of the possible
counts then decrease, to first order, by a factor
three per extra odd move.

[INPUT_BITS, (1)](https://github.com/GettysburgResearch/collatz/blob/efcae98dabea40e84f4e789d51dfd77a0c828f80/research/delayed-parity-20261212/trace/INPUT_BITS.md#L1-L36)
uses the matrix with a single one in each row, marking
the attained label. At squared relative Frobenius error
$\delta$, the binary logarithm of the required rank
divided by $\sqrt m$ tends to the $1-\delta$ quantile
of $Z_+$. The question of separate input factors in
the other parts of that note is distinct.

The article gives direct proofs. A restart conditional
on the desired bits handles growing lists and the endpoint
$a=0$. With bounded $A/2^m$, it also distinguishes bounded
rank from rank of order $\sqrt m$ below the atom of $Z_+$.
