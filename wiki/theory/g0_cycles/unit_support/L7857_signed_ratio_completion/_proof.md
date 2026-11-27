---
name: theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_proof
desc: |
  Self-contained author proof, with explicit domain and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_proof

***

For a positive integer $t$, put $R(t)=(t+1)/t$. Let $S$ be fixed from the coordinates of the source pairs, and let

\[
 R=\prod_i R(t_i)^{h_i}>1,\qquad h_i\in\mathbb Z.
\]

Write $R=P/Q$ in lowest positive terms. All primes in $P,Q$ belong to $S$. If $T=1/(R-1)=Q/(P-Q)$ is an integer, then $P-Q$ divides $Q$. Since $\gcd(P-Q,Q)=1$, this forces $P-Q=1$. Hence $T=Q$, $T+1=P$, and both coordinates are supported in $S$. Integrality is a separate acceptance condition, not a consequence of the source support.

For source parameters $t_i=3n_i$ with $n_i$ positive odd and $3\nmid n_i$, one has $v_3(R(t_i))=-1$ and $v_2(R(t_i))=a_i=v_2(3n_i+1)$. Thus

\[
 v_3(R)=-\sum_i h_i,\qquad v_2(R)=E=\sum_i a_i h_i.
\]

If $T$ is an accepted positive integer, consecutive coordinates are coprime. The conditions $\sum h_i=1$ and $E>0$ therefore imply $v_3(T)=1$, $T$ odd and $v_2(T+1)=E$. They give the literal eligible row

\[
 3(T/3)+1=2^E\operatorname{odd}(T+1).
\]

Conversely such an eligible accepted row has these two valuation conditions. If $E=0$, an integer pair is impossible because exactly one coordinate is even. A negative $E$ makes $T$ even. The generated row need not be a source-orbit row.

Multiplying two ratios gives

\[
 \Psi(a,b)=\frac{ab}{a+b+1},\qquad
 \Psi(a,b)+1=\frac{(a+1)(b+1)}{a+b+1}.
\]

Every integral output is smaller than both inputs and retains their support. With source parameters divisible exactly once by $3$, the weight-two product has $v_3(\Psi)=2$; its input divided by $3$ is not periodic-input eligible. The actual consecutive rows $35\to53\to5$ give $\Psi(105,159)=63$ and $3\cdot21+1=2^6$. This is an ordinary equation, with input divisible by $3$.

A signed triple of weight one gives

\[
 \Xi(a,b;c)=\frac{ab(c+1)}{c(a+b+1)-ab},\qquad
 \Xi(a,b;c)+1=\frac{c(a+1)(b+1)}{c(a+b+1)-ab}.
\]

Acceptance requires a positive denominator and an integral quotient, followed by the valuation conditions when literal rows are wanted. The contiguous ordinary path

\[
143\to215\to323\to485\to91\to137
\]

has exponents $(1,1,1,4,1)$. Its fixed support is $\{2,3,5,7,11,13,17,19,43,97,137\}$. It gives

\[
\Xi(429,645;273)=4521,\qquad 3\cdot1507+1=2\cdot2261.
\]

The resulting parameter is outside the joint binary closure of the five source parameters and the universal seed $\{1,2,3,8\}$, which is exactly

\[
\{1,2,3,8,273,387,429,645,969,1455\}.
\]

Every possible binary completion in that finite set is checked by the evidence. The support-preserving equation does not imply forward support closure: the next row from $2261$ reaches $53$, outside the source support.

The same rational identity preserves the supports of the sign and multiplier controls. For $mn-1=2^e y$, use the positive neighbor parameter $t=mn-1$, and reverse the source-ratio orientation when translating back to rows. For $mn+1=2^e y$, use $t=mn$. Filtering always uses the actual sign, multiplier and positive integer input. No universal growth or sign-exclusion assertion is made.
