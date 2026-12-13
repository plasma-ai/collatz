---
name: theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_proof
desc: |
  Use actual counts to choose the odd
  multipliers in the endpoint observations.
  Extend the count estimate a fixed number
  of times before taking limits.
tags: []
sources: []
created: 2026-12-13T13:34:49Z
updated: 2026-12-13T13:44:43Z
---

# theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_proof

[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|..]]

***

Use the notation of the statement. All information quantities
are in bits.

## 1. Using the count at each restart

Write $U_j=\max_{0\le i\le j}|J_i(Y)-i/2|$. For now
consider any family as in (1) with starting dates $O(N)$
and
$$
                         E U_{\max_i j_i}=o(N).                 \tag{3}
$$
We prove the first line of (1) under this hypothesis.
All dates and lengths are deterministic. When applying the
window estimate at dates $j_i\le C'N$, enlarge its constant
to $\max(C,C',\theta C')$ to include the multipliers. In
Section 3 allow also $C'=a+C$.

For $j=j_i$, $e=J_j(Y)$, iteration gives
$$
 T^jY=\lfloor 3^e Y/2^j\rfloor+A_j,\qquad
                0\le A_j\le 1+j\,2^{2\theta U_j}.              \tag{4}
$$
Indeed after each odd step the added half is multiplied by
a suffix slope whose logarithm is at most $2\theta U_j$,
using the negative drift $-\beta$ of the half count.
Comparison to reference masses proportional to $(1+n)^{-2}$
bounds the entropy of the nonnegative integer $A_j$ by
$O(1)+2E\log(1+A_j)=o(N)$. The first $t$ parities at a
site are in bijection with the site modulo $2^t$ by the
lifting argument in [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840]].
Thus for each interval the entropy cost in either direction
of replacing the parities by the low $t_i$ bits of the floor
in (4) is $o(N)$, even for very large $t_i$.

Give all counts $e_i=J_{j_i}(Y)$ at cost $O(\log(2N))$
since the number of intervals is fixed. The mean conditional
relative entropy of $W_N(X)$ from the same product law is
the original relative entropy plus the mutual information
with the counts, hence $o(N)$. By Markov's inequality with
a slowly decreasing tolerance, off a set of probability
$o(1)$ the conditional relative entropies are uniformly
$o(N)$. Apply [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]] (1) to each of these
conditional laws with fixed multipliers $3^{e_i}$. Its
$o(N)$ error is uniform over these choices by taking arbitrary
sequences. On the omitted laws the joint entropy is at most
$N$ since $V$ specifies everything.

The target in that result is $1$-Lipschitz in the sup norm
of the thresholds $j_i-\theta e_i$, by its subset formula.
Thus replacing these thresholds by $\beta j_i$ costs $o(N)$
in mean by (3). The resulting order is chronological.
Averaging proves the assertion under (3).

## 2. Reaching the last date

Put $j_0=0$, $J_*=\lfloor D_N/\beta\rfloor$ and repeat
$$
 t_r=\left\lfloor\tfrac12\min(C_N,D_N-\beta j_r)\right\rfloor,
 \qquad j_{r+1}=j_r+t_r .
$$
These are deterministic dates at most $J_*$. Starting from
$U_0=0$, suppose $E U_{j_r}=o(N)$. By Section 1 the next
$t_r$ parities have entropy $t_r-o(N)$, hence relative
entropy $o(N)$ from independent fair bits. At every fixed
positive tolerance times $N$, a prefix count deviation
beyond that tolerance has exponentially small probability
under fair bits by binomial tails and a union bound over
$O(N)$ cuts. By binary data processing it has probability
$o(1)$ here. The deviation is bounded by $O(N)$, so
$E U_{j_{r+1}}=o(N)$.

The ratio $C_N/D_N$ has a positive lower bound $\kappa$
depending only on $p,C$. Therefore
$$
 D_N-\beta j_r\le D_N(1-\beta\kappa/2)^r+O_{p,C}(1).
$$
Take $N$ to infinity for fixed $r$, then $r$ to infinity,
using that $U_j$ increases by at most one per step. This gives
$E U_{J_*}=o(N)$ and proves the count assertion in (2).

Now Section 1 proves the joint entropy through all starting
dates at most $J_*$. Take one interval long enough to determine
the entire site from its residue, possible by finite support.
This gives the state entropy in (1) there. In particular the
state at $J_*$ has entropy $o(N)$. All later observations
are functions of that state. Removing any intervals starting
later leaves the displayed minimum unchanged, since the first
such interval has zero remaining height and contributes the
bound given by the total earlier length. This proves (1) for
arbitrary dates, with the empty observation having entropy zero.

## 3. Heights

First take $B<M2^N$. Given $m=J_N(X)$ we have
$0\le Y<3\cdot3^m M$ by the affine formula, and
$\theta m=aN+o_{\Pr}(N)$ by binomial tails and relative entropy.
For any sufficiently small fixed $\epsilon>0$, read
$t=\lfloor\epsilon N\rfloor$ bits of $Y$ starting at position
$\lfloor D_N-\epsilon N\rfloor$. By [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]]
the entropy is $t-o(N)$, since $C_N$ exceeds $t$. The probability
of the all-zero word is $o(1)$ by binary data processing from
the uniform law. Thus $\log(1+Y)=D_N+o_{\Pr}(N)$ by letting
$\epsilon$ decrease.

For general $B$ restore the translation
$3^m M\lfloor B/(M2^N)\rfloor$ given $m$. This adds
$\log(1+B/(M2^N))$ to the height estimate up to $o_{\Pr}(N)$,
using the preceding bounds when the floor vanishes and direct
comparison when it is positive. Through $J_*$ the log slope
differs from $-\beta j$ by at most $\theta U_{J_*}$.
The offset is nonnegative with $\log(1+\text{offset})=o_{\Pr}(N)$
uniformly by (4). The predicted height is nonnegative throughout.
The two bounds therefore imply the remaining part of (2).
