---
name: theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals
desc: |
  At many cuts of a hypothetical escape, sampled extensions
  on copies admit no smaller visitor through a growing lag.
tags: []
sources: []
id: L14065
statement: |
  Suppose there is a positive shortcut escape. Among escapes
  let P minimize F(x)=lim T^i(x) 2^i/3^J_i(x), J counting odd
  departures. For a in P and k>=1 put H=log_2(3^J_k(a)/2^k),
  L=floor(H/2) and B=ceil((L+1)/log_2 3). Append to the first k
  bits of a a word of any length m>=1 with independent bias
  log_3 2 conditioned on nonnegative log gain throughout that
  word, optionally pinned at any attainable z in [0,C sqrt m].
  Put n=k+m. The bad event is that some x>a realizing this
  word with x=a mod 2^k 3^B has T^n x=T^t w for positive w<x
  and 0<=t<=n+L. For each fixed C and epsilon>0 count pairs
  (a,k) with k<=X where the supremum of bad probabilities over
  these laws is at most epsilon. Even restricting log_3(T^k a)
  mod 1 to any fixed nonempty open arc, this count divided by
  X^(1/(1+s)) has infinite upper limit for .90679804<s<1.
  Without the logarithm estimate or the improved occupation
  input, L=floor(H/100) gives arbitrarily late such cuts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13886, L14061]
created: 2026-12-17T16:56:41Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof|_proof]]: Project incoming words at a moving cut and sum arc lengths.

***

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let $J_i$
count odd departures through $i$ steps. Put $\theta=\log_2 3$,
$\alpha=1/\theta$, $G_i=3^{J_i}/2^i$, $F_i=T^i/G_i$. Suppose
there is a positive escape and let $P$ be the set of all escapes
minimizing $F=\lim F_i$. This is a nonempty finite set.

At $a\in P$, copy its first $k\ge1$ departure bits. Write
$H=\log_2 G_k(a)$, $L=\lfloor H/2\rfloor$ and
$B=\lceil(L+1)/\theta\rceil$. Append $m\ge1$ independent bits of
bias $\alpha$ conditioned on $Y_j=\theta J'_j-j\ge0$ throughout,
where $J'_j$ counts the ones in the first $j$ appended bits.
One may also condition on $Y_m=z$ at any attainable
$0\le z\le C\sqrt m$ for fixed $C>0$. Put $n=k+m$.

Call a word bad if there exist integers $x>a$, $1\le w<x$ and
$0\le t\le n+L$ with
$$
 x\equiv a\pmod{2^k3^B},\qquad T^n x=T^t w
$$
and $x$ realizing all $n$ bits. Every word admits arbitrarily
large such lifts before imposing the meeting condition, by
parity coding and coprimality. Equivalently one can test for
a meeting at any $i\le n$ with incoming duration at most $i+L$,
since equality persists upon continuing to $n$.

For $\varepsilon>0$ count the pairs $(a,k)$ with $k\le X$ at
which the supremum of the bad probabilities over all these
lengths and laws is at most $\varepsilon$. Restrict also to
$\log_3 T^k a\bmod 1$ in any fixed nonempty open arc. Write $U(X)$
for this count. Then for $.90679804<s<1$,
$$
                \limsup_{X\to\infty} U(X)X^{-1/(1+s)}=\infty .
$$
In particular on one fixed minimizing path there is a sequence
of cuts with bad probability tending uniformly to zero. One may
increase $C$ along the sequence and then use finiteness of $P$.
With $L=\lfloor H/100\rfloor$ and $B$ adjusted accordingly, the
existence of arbitrarily late cuts in each arc holds using just
the elementary estimates in the proof. For a lag cap identically zero one may take $B=0$.

Section 1 of [paper 207](https://rstation.ai/problems/collatz/papers/207) uses a corrected minimum for copies at the original deadline. Theorem 2 samples dates for the canonical lift with a growing allowance. Here the continuation is sampled and the test covers all qualifying lifts.

## Roadmap

The condition $x>a$ excludes the original start $x=a$. This result
supplies neither a sampling law on that path nor a conclusion
for unrestricted incoming durations.
