---
name: theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_proof
desc: |
  Read a high interval of the endpoint
  to locate the high input digits. Use a
  shorter prefix when mergers lose information.
  Apply the future law to large subfamilies
  of survivors.
tags: []
sources: []
created: 2026-12-13T13:37:21Z
updated: 2026-12-13T13:44:43Z
---

# theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_proof

[[theory/models_computation/tao_power_rate/L13842_high_binary_digits_and_survival/_index|..]]

***

## 1. A cut in the initial digits

Write $X_L=\lfloor X/2^L\rfloor$ and $c=\min(h,a)=1-u$.
By the parity bijection and the relative entropy hypothesis,
$H(X)=hN+o(N)$. In fact the entropy of every segment of
the first $N$ parities is $h$ times its length up to $o(N)$.
To see this, binary data processing and binomial tails show
$E\max_{j\le N}|J_j(X)-pj|=o(N)$, so the cross entropy has
the stated value. Subtract the relative entropy, at most
$o(N)$ by data processing.

At $L_0=\lfloor uN\rfloor$ we claim
$$
 H(X_{L_0})=cN+o(N).                                         \tag{3}
$$
The upper bound uses the number of digits. For the lower
bound write $Y=T^N X$, $m=J_N(X)$, $d=\lfloor(a-c)N\rfloor$.
By [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840]] with $B=0$, $M=1$ and multiplier
one, the low $\lfloor cN\rfloor$ bits of $\lfloor Y/2^d\rfloor$
have entropy $cN+o(N)$. Given $m,X_{L_0}$, this last integer
itself costs only $o(N)$ bits. Indeed
$$
 Y=2^{-N}(3^m X+P),\qquad
 E\log(1+2^{-N}P)\le(a-1)_+N+o(N).
$$
More precisely if $U=\max_{i\le N}|J_i(X)-pi|$, each added
half is propagated by a suffix whose log slope is at most
$(a-1)_+N+2\theta U$. Subtract the known integer
$\lfloor 3^m 2^{L_0-N-d}X_{L_0}\rfloor$. The remaining
nonnegative integer is bounded by
$$
 1+2^{\theta m+L_0-N-d}
           +N\,2^{(a-1)_+N+2\theta U-d}.
$$
Since $a+u-1=a-c\ge(a-1)_+$, the expected log of one plus
this bound is $o(N)$. Comparison to reference masses
proportional to $(1+n)^{-2}$ bounds the conditional entropy
by $o(N)$. Giving $m$ costs $O(\log(2N))$, proving (3).

For $L\ge L_0$ discard digits in (3) at cost at most one
bit each. This gives $H(X_L)=N-L+o(N)$. When $h\le a$
and $L<L_0$, monotonicity and the full entropy give
$H(X_L)=hN+o(N)$.

## 2. Before the cut when $h>a$

Here $u=1-a$. For $L<L_0$ take $j=\lfloor L/u\rfloor$,
$r=[X]_{2^j}$, $X^0=\lfloor r/2^L\rfloor$, $Z=\lfloor X/2^j\rfloor$.
The integer $X_L$ records exactly $(X^0,Z)$.
Equation (3) at length $j$ gives $H(X^0)=aj+o(N)$ up
to bounded rounding. Indeed $W_j(r)$ is a prefix so its
relative entropy is $o(j)$ on any subsequence with $j/N$
bounded below. For $j=o(N)$ the assertion follows by size.
Also $H(Z\mid r)=h(N-j)+o(N)$ by subtraction, since
$r$ records the first $j$ parities. Hence
$$
 H(X_L)\ge aj+h(N-j)+o(N).
$$
For the reverse bound put $m'=J_j(r)$ and $y=T^j r$.
The same calculation as for (3), with no division of the
endpoint and with $L=uj+O(1)$, gives $H(y\mid X^0,m')=o(N)$.
Now $T^jX=y+3^{m'}Z$. Given $m',y$ the remaining $N-j$
parities determine $Z$ by the parity bijection and oddness
of $3^{m'}$. Their entropy is $h(N-j)+o(N)$. Adding the
logarithmic cost of $m'$ proves equality. Subtract from
$H(X)$ to get
$$
 H(X\mid X_L)=L-vj+o(N)=L-vL/u+o(N).
$$
Together the cases prove (1).

## 3. Actual survivors

Set $p=1/\theta>1/2$. Rotate a word with $\lceil pN\rceil$
ones just after a minimum of its prefix sums $J_i-pi$.
Since its total excess is nonnegative, the rotated word has
all prefix excesses nonnegative. Each such word represents
a positive survivor by the affine formula. At most $N$
words rotate to any given word. Stirling's bounds yield
the lower count $2^{hN-O(\log N)}$.

For $x\in S_N$ and $i\le N$ we have
$$
 \log(T^i x/x)=\theta J_i(x)-i+O(N/x),
$$
since an odd step from $z$ contributes the correction
$\log(1+1/(3z))$ and $z\ge x$. Thus for $x\ge N^2$
one has $J_N(x)\ge pN-O(1)$. Every such word has product
probability at least $2^{-hN-O(1)}$ at bias $p$. This gives
the upper count including the at most $N^2$ small inputs.
On every subset of $S_N$ of size $2^{hN-o(N)}$, uniform
sampling gives cross entropy at most $hN+o(N)$, since small
inputs have negligible weight and each word costs $O_p(N)$.
Hence the relative entropy is $o(N)$.

Apply [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841]] (2) to any such subset with
$B=0$, $M=1$, $a=1$. This proves (2) with an exponentially
small exceptional fraction. Otherwise the exceptional inputs
themselves form such a subset along a subsequence, contradicting
the convergence in probability there.

Finally on any such subset $J_N=pN+o_{\Pr}(N)$. The log
ratio estimate gives $\log(T^N x/x)=o_{\Pr}(N)$, while
$\log(1+T^N x)=N+o_{\Pr}(N)$ by the same height law. Thus
$\log x=N+o_{\Pr}(N)$. At $j=\lfloor\lambda N\rfloor$
for fixed $0<\lambda<\min(\delta,1/\beta)$ the log height
is $(1-\beta\lambda)N+o_{\Pr}(N)$. It is strictly below
$\log x$ with probability tending to one. Applying this
to a putative subset of size $2^{hN-o(N)}$ surviving through
$\lfloor(1+\delta)N\rfloor$ gives a contradiction, proving
the strict exponent saving.
