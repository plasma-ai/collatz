---
name: theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_proof
desc: |
  Use the binary readings at the actual restart
  counts. A bounded number of restarts covers
  all but a small fraction of the available
  height. Finally condition on the given letters.
tags: []
sources: []
created: 2026-12-13T14:28:32Z
updated: 2026-12-13T14:28:32Z
---

# theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_proof

[[theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_index|..]]

***

## 1. No letters revealed

First take $Z$ empty. Work along subsequences with
$C_N/N$ convergent. For limit zero all entropies in
(1) are $o(N)$ by [[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_index|L13843]] (2) and determinism.
For positive limit $D_N=O(N)$ and $C_N/D_N$ is bounded
below by a positive constant. We detail the application
of the restart argument of [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_proof|L13841]].

Write $U_j=\max_{0\le i\le j}|J_i(Y)-i/2|$. Suppose
the starting dates are $O(N)$ and $E U_{\max_i j_i}=o(N)$.
At a restart $j=j_i$ let $e=J_j(Y)$. Iterating the map gives
$$
 T^jY=\lfloor 3^e Y/2^j\rfloor+A_j,\qquad
 0\le A_j\le1+j2^{2\theta U_j}.
$$
Each added half acquires a suffix multiplier of log
at most $2\theta U_j$ by the negative drift $-\beta$.
As in Section 1 of [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_proof|L13841]], the integer $A_j$ costs
$o(N)$ bits by comparison with masses proportional to
$(1+n)^{-2}$. Parity lifting identifies each word with
the corresponding low bits of that state. Hence replacing
these words by the low $t_i$ bits of the respective floors
costs $o(N)$ in entropy in either direction.

Giving the restart counts costs $O(\log(2N))$ bits and
increases the mean relative entropy of the initial word
from its reference by at most that amount. By Markov's
inequality outside probability $o(1)$ the conditional
relative entropies are uniformly $o(N)$. Use
[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_index|L13843]] (2) for each of these laws with the
multipliers $3^e$, enlarging the fixed constant for the
dates and the log multipliers. The error is uniform on
these choices by taking arbitrary sequences. On the
omitted events $V$ specifies every reading at cost at
most $N$ bits.

The target there is $1$-Lipschitz in the vector of
thresholds $\ell_i=j_i-\theta J_{j_i}(Y)$ in the
sup norm. Indeed apart from $C_N$ minimize
$$
      \sum_{i\notin S} t_i+\max_{i\in S}(D_N-\ell_i)_+
$$
over all subsets $S$, with empty maximum zero. For a
given maximum one includes every index it allows.
Thus replacing the thresholds by $\beta j_i$ costs
$o(N)$ in mean. Averaging gives the first line of
(1) for these restarts.

## 2. Reaching the height cutoff

Starting from $j=0$, take successive intervals of length
$\lfloor\min(C_N,D_N-\beta j)/2\rfloor$, each starting
immediately after the previous one. When $E U_j=o(N)$
Section 1 gives the next interval entropy equal to its
length up to $o(N)$. Its relative entropy from fair bits
is therefore $o(N)$. By fair binomial tails and binary
data processing the maximum error from the half count
in this interval is $o(N)$ in mean. Thus $E U_j=o(N)$
holds at each fixed number of restarts.

At each restart $D_N-\beta j$ contracts by a fixed factor
less than one up to bounded rounding since $C_N/D_N$
is bounded below. The increments of $U_j$ are bounded
by one. Taking the number of restarts to infinity after
$N$ proves $E U_{\lfloor D_N/\beta\rfloor}=o(N)$.
This gives the first line of (2). Section 1 now applies
through this last starting date. One long enough parity
window recovers its starting state since the support is
finite, proving the second entropy formula through the
same date. The state there costs $o(N)$ bits. Every
interval starting later is a function of that state.
Removing all such intervals leaves the displayed minimum
unchanged, since the first removed interval contributes
the bound given by the sum of earlier lengths. This proves
both formulas at all dates.

For the initial height reduce $B$ modulo $M2^N$ and write
$m=J_N(X)$. For the reduced terminal the range in
[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_proof|L13843]] Section 1 and $\theta m=L_N+o_{\Pr}(N)$
give the upper log bound $D_N+o_{\Pr}(N)$. Use (2) of
[[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_index|L13843]] to read $\lfloor\epsilon N\rfloor$ bits
starting at $\lfloor D_N-\epsilon N\rfloor$, for small
fixed $\epsilon>0$. The entropy differs from the length
by $o(N)$, so the all-zero reading has probability $o(1)$.
Letting $\epsilon$ decrease gives the matching lower bound.
Restoring the translation adds $3^m M\lfloor B/(M2^N)\rfloor$
to the reduced site. This gives exactly the initial log
estimate of (2) up to $o_{\Pr}(N)$, even when the quotient
is unbounded. At subsequent dates the log slope is
$-\beta j+o_{\Pr}(N)$ uniformly, and the offset plus one
has log $o_{\Pr}(N)$ by the same suffix estimate. The
predicted height is nonnegative throughout. This proves
the second line of (2).

## 3. Revealing the initial intervals

For each value of $Z$ prescribe the revealed letters
in the product law, leaving the others at their original
biases. This still has boundedly many intervals. The
mean conditional relative entropy is $o(N)$ by the
chain rule. The entropy profile for the new reference
is exactly the unrevealed profile $H_s$ of the statement.
The expected maximum change in the count profile $L_s$
is $o(N)$ by the suffix count bound of [[theory/models_computation/tao_power_rate/L13843_entropy_with_prescribed_parity_intervals/_proof|L13843]]
Section 1, taking differences at the bounded number
of exposed intervals. The same bound holds for the
expected changes in $D_N,C_N$ and both entropy targets,
by the minimum formulas.

Outside probability $o(1)$ the conditional relative
entropies are uniformly $o(N)$. Apply the no-revelation
entropy formulas to those laws, using uniformity along
all allowed sequences including ones of vanishing rate.
On the exceptional set all entropies are bounded by
$N$. This proves (1) by averaging. Finally the entropy
of $Z$ equals its reference entropy up to $o(N)$ by
the same cross entropy calculation as for suffixes.
Equation (2) concerns the original input distribution
and was proved before revealing the letters.
