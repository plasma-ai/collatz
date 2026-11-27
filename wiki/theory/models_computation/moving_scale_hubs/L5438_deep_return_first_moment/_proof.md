---
name: theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_proof
title: "A complete-return first moment supplies the hub consumer \u2014 argument"
desc: "Short high paths are bounded, leaving a scalar first-dip count with complete future labels and an exact signed occupation balance."
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# A complete-return first moment supplies the hub consumer — argument

[[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|Claim and standing]]

## Exact first ordinary dips

For each distinct \(b\in S_A^-\), follow its ordinary shortcut path
until the first value below \(R\), first value at least \(H=2A\),
or a repeat in the intervening interval. Let \(p_u\) count those first
lower exits \(u\) whose pre-dip number of odd inputs is at most
\(K=32\log_2A+7\). A lower exit is a halving, so
\(R/2\le u<R\). Each source has one first dip, irrespective of later
returns. Define

\[
 L(A,R)=\sum_{R/2\le u<R}p_u f_H(u),\qquad
 P(A,R)=\sum_{R/2\le u<R}u p_u.
\]

The complete indicator \(f_H\) is resolved by exit or cycle in the finite
graph below \(H\). It is not truncated at the pre-dip clock.
If \(P=0\), all packet masses and \(L\) are zero.

## Entire fork upper reduction

Assume \(4K\le R\le A/4\). The pair contribution whose entire
incoming arms stay above \(R\) is at most
\(6N(2K+1)(1+2AK/R)/R\) by L5436. Here \(N\le A/4\) counts
exiting supported sources.

For any remaining fork, at least one incoming arm dips below \(R\)
before its meeting, and that source belongs to \(L\). If both arms
dip, there are at most \(L(L-1)\) ordered source choices and
\(\omega(v)\le1\). If exactly one dips, the other forces the meeting
to be at least \(R\). There are at most \(2NL\) ordered choices,
each of weight at most \(2/R\). A source included in \(L\) whose
dip occurs only after a particular meeting merely enlarges this upper
bound. Thus

\[
 W(A)\le\frac{6N}{R}(2K+1)(1+2AK/R)+L(L-1)+\frac{4NL}{R}.
\]

The argument retains both original arm clocks and their common complete
exit. It does not discard a time remainder.

## Direct lower consumer and quantitative consequences

Let fertile odd \(w<R\) reach \(H\) and
\(X=(A/2-1)/2^{52}\ge64w\). L5433 gives at least

\[
 \frac{2^{-46}}{18660}(X/w)^{21/32}
\]

distinct selected endpoints reaching \(w\) below \(H\) in at most
\(6+\lceil32\log_2X\rceil\le K\) odd edges. Every one has a first
ordinary dip below \(R\) before that clock expires. Its complete label
exits because \(w\)'s does. This proves the lower bound for \(L\)
without using a quadratic fork count.

For dyadic \(A\ge64\), take \(R(A)=2^{\lceil5\log_2A/8\rceil}\).
It lies below \(A/4\) and eventually also satisfies \(R\ge4K\). The elementary bound \(P\le R|S_A^-|\le RA/4\) gives
\(L\le\Gamma R/8\), where \(\Gamma=HL/P\) and is zero if \(P=0\).
A fixed fertile point on an unbounded orbit forces
\(L\ge c_wA^{21/32}\) at every sufficiently large dyadic height.
Since \(R<2A^{5/8}\), it forces
\(\Gamma/A^{1/32}\ge c'_w>0\). This proves the cofinal consumer.

If \(\Gamma=O(A^{1/64})\), then \(L=O(A^{41/64})\). In the
fork inequality the good term is \(O(A^{3/4}(\log A)^2)\), the mixed
term is \(O(A^{65/64})\), and the square term is \(O(A^{41/32})\).
All are below the \(21/16\) lower-consumer exponent.
Likewise \(\Gamma=O((\log A)^d)\), \(d\ge0\), would give
\(W=O(A^{5/4}(\log A)^{2d})\).

For an initial \(m\), choose a fertile odd orbit point \(w\le2m\)
after its first odd image and removal of powers of two. The initial
segment stays below \(2m\). When the box and \(w<R\) conditions hold,
the lower and upper bounds imply
\(c(A/m)^{21/32}\le DA^{41/64}\) if the orbit reaches \(2A\).
A sufficiently large dyadic \(A\) proportional to \(m^{42}\)
violates this inequality. It also satisfies both threshold conditions:
they require only \(A\gg m\) and \(A\gg m^{8/5}\).
Thus the eventual power supplier implies \(M(m)=O(m^{42})\).
A cofinal supplier alone gives no such eventual record bound.

## Complete signed occupation

From each first-dip root \(u\), with weight \(p_u\), follow the full
path until its first upper exit or its first visit to the minimum of its
resolved internal cycle. Let \(\mu(n)\) be the weighted occupation
before these stops, and \(V\) the weighted terminal value. Every path
is finite under this specified stopping rule; there is no external time cap.
Telescoping gives

\[
 V-P=\sum_{n<H}\mu(n)(T(n)-n),\qquad
 HL\le V=P+\Delta/2,
\]

where

\[
 \Delta=\sum_{n\text{ odd}}(n+1)\mu(n)
         -\sum_{n\text{ even}}n\mu(n).
\]

With \(\mu(0)=0\), this is equivalently
\(\sum_{j\ge0}[2j(\mu(2j+1)-\mu(2j))+2\mu(2j+1)]\).
It does not assert fair parity. Even equal adjacent occupations leave
the positive odd-occupation term, whose full accumulation needs a bound.
For \(3x-1\) the summand is
\(2j(\mu(2j+1)-\mu(2j))\); for \(5x+1\) it is
\(2j(3\mu(2j+1)-\mu(2j))+4\mu(2j+1)\).
These literal formulas expose a possible separating arithmetic input;
they do not supply its cancellation.

## Exact failed shortcuts and controls

At \(A=128,R=32\), actual first-dip packets give \(P=154,L=2\),
\(\Gamma=256/77>1\), \(V=704\), and \(\Delta=1100>0\).
The escaping packet at 31 has mass 2 and upper label 350; four other
source units end in the known cycle. Hence neither \(\Gamma\le1\)
nor \(\Delta\le0\) is a valid universal shortcut.
At \(A=2048,R=128\), \(P=9532,L=35\) and
\(\Gamma=35840/2383\). At \(A=8192,R=512\), the net drift over
\(P\) is \(-11239/12912\), while the positive increments alone give
\(2006539/154944\). Taking absolute values loses actual cancellation.

All three maps are checked on 21 complete graphs with 75 first-dip tests.
The pre-dip clock remainder happens to vanish on this finite panel;
this is not assumed in the proof. Quinary controls use all annular odd
starts, since the selected ternary source rule is empty there. Every
finite upper label is resolved; no quinary finite excursion is called
divergent. No larger-constant, polylogarithmic or power supplier is
refuted by the displayed finite defects.
