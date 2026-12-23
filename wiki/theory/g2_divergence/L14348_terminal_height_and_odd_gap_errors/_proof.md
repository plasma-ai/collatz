---
name: theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_proof
desc: |
  Odd integrality limits the upward change in a run of
  correct predictions. Count shortcut factors before the
  first low state, then group errors and unit crossings.
tags: []
sources: []
created: 2026-12-23T00:40:21Z
updated: 2026-12-23T00:40:21Z
---

# theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_proof

***

Use the notation of [[theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_index|L14348]].
The only imported estimate is the high segment bound in
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof|equation (1) of the proof of L14151]],
which uses the finite-place rational Subspace Theorem.

## One upward change per correct run

Put $f_i=\lfloor H_i-a\rfloor$, $u_i=\{H_i-a\}$ and
$\delta_i=\log_2(1+1/(3y_i))$. The exact change is
$$
 f_{i+1}-f_i=\lfloor u_i+\theta+\delta_i\rfloor-g_i .
$$
It is at most one since $\theta+\delta_i\le2$ and $g_i\ge1$.
A correct prediction makes it nonnegative. A correct increase
therefore has $g_i=1$. Its odd output $z=y_{i+1}$ and the new
threshold $b=2^{a+f_{i+1}}$ satisfy
$$
                  z-1/2=3y_i/2<b\le z.
$$
Indeed the predicted floor is one, so $H_i+\theta-1$ is below
$a+f_i+1$. A second correct increase without an intervening
error would have threshold $2b$ and odd output
$z'\in[2b,2b+1/2)$. This would put the odd integer $2z-z'$
strictly between $-1/2$ and $1$.

Thus a correct run from height $h$ stays in $(h-1,h+2)$.
The positive variation of $f$ is at most $E+1$ in the correct
runs together and at most $E$ at errors. Every $H_i$ is at most
$H+2E+2$. The drop in one error can be large. For instance
$y_0=(4^q-1)/3$ has gap $2q$ and lands at one for every integer
$q\ge2$.

## A high prefix on the shortcut clock

Fix an error cap $M$, $0<c<1$ and $0<\varepsilon\le1$. Start at
an odd site of log height $h$ and put
$D=\lfloor(1+\varepsilon)h\rfloor$. We show that for sufficiently
large $h$ the following two conditions cannot both hold.

* Every shortcut state from time zero through $D$ has log height
  at least $ch$.
* At most $M$ odd departures before $D$ have wrong gap predictions,
  with the actual gap used even if it finishes after $D$.

At the odd departures the phases $u_i$ differ modulo one from
$u_0+i\theta$ by at most $O(D2^{-ch})$, by summing the positive
corrections $\delta_i$. At distance $d\ge1$ the ideal phases are
separated on the circle by $\|d\theta\|\gg 3^{-d}$. In fact
$3^d$ differs from the nearest power of two in log scale by at
least one, and that power is at most $2\cdot3^d$. The mean value
theorem for the logarithm gives the bound.

Divide the odd departures into consecutive chunks of
$\lfloor ch/(2\theta)\rfloor$ dates, shortening the last.
In each chunk the separation is $\gg 2^{-ch/2}$. Thus at most
one date per cut, for the cuts $0$ and $2-\theta$, can have ideal
phase within the correction bound of that cut. Mark those dates
and all errors. There are $O_{c,M}(1)$ marks.

In the parity word of the $D$ shortcuts, a gap spells a one
followed by $g_i-1$ zeros, possibly cut short at the end. For
length $\ell\ge1$ at most $2\ell$ starts per marked gap cross
one of its boundaries. Wholly inside it there are at most two
distinct words. Elsewhere the gaps have length one or two and
follow the ideal rotation. A word there starts at a one or
with a single zero left over from the preceding one. Its remaining
bits are determined by at most $\ell$ ideal labels, extending by
rotation for unused labels. The translates of the two cuts
through $\ell$ positions make at most $2\ell$ cut points, hence
$O(\ell)$ label words even counting the points separately.
This bounds the number of distinct length-$\ell$ factors wholly
inside the parity word by $C\ell$, with $C\ge1$ depending only
on $c,M$. Both odd and even starts are counted.

For fixed $0<\gamma<1$ and $\eta>0$, the cited estimate applies
at $\ell=\lfloor\gamma D\rfloor$ with lower height $(c/2)D$
through the output. It requires no distinctness and gives
$$
                  D\le h+\big((1+\theta C)\gamma+\eta\big)D
$$
for sufficiently large $D$. Choose $\gamma,\eta$ so that the
coefficient is less than $\varepsilon/(1+\varepsilon)$.
This contradicts $D/h\to1+\varepsilon$ and proves the assertion.

## The first fall and the terminal height

First, a segment with at most $M$ errors and distinct odd
departures starting at height $h$ has at most $C_M(h+1)$ returns.
Indeed a correct run at large starting height $h'$ has at most
$2h'$ returns by the high prefix argument with $c=1/2$ and
$\varepsilon=1$. Its odd heights exceed $h'-1$ and all intervening
even states are larger than the next odd site. At bounded $h'$
the upper bound $h'+2$ and distinctness bound the run length.
Split at the errors and use the peak bound $h+2M+2$ to obtain
the claim. It applies to each suffix with its own initial height.

For the original segment write $x_t=T^t y_0$ and
$G=\sum_{i<N}g_i$, so $x_G=y_N$. Let $J(t)$ count odd inputs
before shortcut time $t$. For $0\le t\le G$ the log increments give
$$
        \theta J(t)=t+\log_2 x_t-H-\sum_{i<J(t)}\delta_i .
$$
Fix $0<\xi<1/2$. If all heights through $G$ are at least $\xi H$,
the high prefix bound gives $G\le(1+\varepsilon)H$ for large $H$.
The identity at $G$ yields $\theta N\le H_N+\varepsilon H$.

Otherwise let $t$ be the first time with $\log_2 x_t<\xi H$.
One shortcut loses at most one bit, so all heights through $t$
are at least $\xi H-1$. Use $c=\xi/2$ to get
$t\le(1+\varepsilon)H$ and thus
$\theta J(t)\le(\varepsilon+\xi)H$. The first odd site at or
after $t$ is $y_{J(t)}$ and has height at most $\xi H$. If the
cut falls inside a gap the remaining halvings add no odd departure.
The suffix bound now gives
$$
             N-J(t)\le C_M(\xi H+1).
$$
In this case $\limsup N/H$ is at most
$(\varepsilon+\xi)/\theta+C_M\xi$. Letting $\varepsilon,\xi$
decrease at fixed $M$ proves (1) in both cases since $H_N\ge0$.

## Sharpness and growing error counts

Prescribe $G_i=\lfloor i\theta\rfloor$ for $0\le i\le N$ and gaps
$G_{i+1}-G_i$. Set
$$
    A_i=3^i y_0+\sum_{r<i}3^{i-1-r}2^{G_r}.
$$
The requirement $A_N\equiv2^{G_N}\pmod{2^{G_N+1}}$ determines
one input class since $3^N$ is odd. As
$A_{i+1}=3A_i+2^{G_i}$ and $G_{i+1}>G_i$, backward induction
gives $v_2(A_i)=G_i$ at every date. Hence $A_i/2^{G_i}$ are
exactly the successive odd sites.

Choose a representative $y_0$ between $N^2 2^{G_N+1}$ and twice
that number. Then
$$
 H_i=H+\{i\theta\}+\sum_{r<i}\delta_r\ge H .
$$
The partial corrections are $O(3^{-N}/N)$ since $y_r\ge y_0$.
The phases $\{i\theta\}$ through $N$, including zero, have
pairwise separation $\gg3^{-N}$ by the integer spacing above.
For large $N$ the corrected heights remain distinct and the
correction cannot carry a phase across one. With $a=H$, taking
the predicted floor at $i<N$ uses the same correction added to
$\{i\theta\}+\theta$. Its fractional part before correction is
$\{(i+1)\theta\}$, also separated from one. Thus $E=0$ and
$H=\theta N+O(\log N)$.

For fixed positive integer $M$ split just after each $M$th error.
By (1) and the peak bound, a piece starting at height $h$ has
at most $2h+C'_M$ returns, using the crude bound for bounded $h$.
Therefore
$$
        N\le(1+E/M)\big(2(H+2E+2)+C'_M\big).
$$
Divide by $(H+E+1)(E+1)$ and let $E\to\infty$. The upper limit
is at most $4/M$. Let $M\to\infty$ to get (2). If $E=O(\sqrt N)$
and $H=O(\sqrt N)$ along a sequence with $N\to\infty$, a bounded
error subsequence contradicts the crude bound, and a subsequence
with $E\to\infty$ contradicts (2). This proves the stated height
consequence and the error bound on a fixed escape by choosing
a minimizing cut at each length.

## Crossings near a band

On an escape $3y_i+1$ cannot be a power of two since that would
give $y_{i+1}=1$. Adding one to $3y_i$ thus preserves its binary
length, giving exactly
$$
 h_{i+1}-h_i=\lfloor\{H_i\}+\theta\rfloor-g_i .
$$
An error at cut zero is a nonzero change of level. Count each
unit of change separately, with a crossing of level $j$ between
$j-1$ and $j$. For $j>h_0$ there are $1+2D(j)$ crossings in all,
since the path starts below $j$ and eventually stays above it.

Start at the first visit $s$ to $[A,B]$ in the integer heights.
Let $t\ge s$ be the first departure for which
$\sum_{r=s}^t|h_{r+1}-h_r|\ge K$. Such a date exists by escape.
Restart at the next visit strictly after $t$, and repeat as long
as there is a visit. Every date $s\le i\le t$ has
$|h_i-h_s|<K$. There are fewer than $K$ errors before the last
departure, so (1) gives $\theta(t-s)\le H_t+o_K(H_s)$. Hence
$$
        \sum_{i=s}^t\frac1{h_i}
        \le\frac{t-s+1}{h_s-K+1}\le 1/\theta+o_K(1)
$$
uniformly as $A\to\infty$. This counts the departure at $t$ even
when its landing is far below the band. Charge the first $K$
unit crossings of the group. All have levels between $A-K+1$
and $B+K$, even if the last step crosses further levels. No
crossing is charged twice. This proves (3).

For (4) keep $K$ fixed. Eventually $b\ge K$, so enlarge only
the sum of downward counts in (3). Multiplying by $B$ gives
$$
 \sum_{j=A}^B V(j)
 \le \frac{B(1/\theta+o_K(1))}{K}
       \left(w+2K-1+2\sum_{j=A-b+1}^{B+b}D(j)\right).
$$
Take $A,w,b$ to infinity first and then let $K$ grow.

Finally apply the grouping on the first $N$ departures without a
band, beginning after a fixed initial part where the heights
may be small. All $h_i\ge1$. For fixed $K$ each sufficiently late
group costs at most two in reciprocal height, including a last
incomplete group by the same argument. Thus on this fixed escape
$$
 W_N\le O_K(1)+2(U_N+D_N)/K .
$$
Since $U_N-D_N=h_N-h_0$ and $h_N\to\infty$, we have
$U_N\to\infty$ and $D_N\le U_N+h_0$. Sending $K$ to infinity
after $N$ gives $W_N=o(U_N)$. If $h_N=O(W_N)$ then
$D_N\sim U_N$ and $D_N/W_N\to\infty$. A peak of order at most
$\sqrt N$ suffices by $W_N\ge N/\max_{i<N}h_i$.
