---
name: theory/g1_tower/L3215_endpoint_primitive_saturation/_proof
desc: Endpoint atoms determine the norm, and two adjacent odd ternary slopes construct the sharp paired lower bound.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# theory/g1_tower/L3215_endpoint_primitive_saturation/_proof

***

At $D=N-1$ there are no contact equations. By L3214, the quotient unit
ball is the convex hull of $\pm(1,\beta_k)$, $0\le k\le D$. Since
the coefficients are nonnegative, $\alpha\le\beta_k\le\beta$. Each
positive atom lies on the segment joining $(1,\alpha)$ and
$(1,\beta)$; its negative lies on the opposite segment. Thus only the
two endpoints are needed. Their uniquely determined reversed coefficients
are

$$
u_0=\frac{\beta a-b}{\beta-\alpha},\qquad
u_D=\frac{b-\alpha a}{\beta-\alpha}.
$$

Their sum is $a$ and their weighted sum is $b$. The two nonzero
polynomial coefficients are $p_0=u_D/3^D$ and $p_D=u_0/2^D$.
Their total weighted cost is the asserted norm, and full rational clearing
is valid by L3214. Replacing any other atom by its two convex weights
does not increase cost, proving optimality.

For a positive integer $M$, the endpoint representation gives

$$
|aM+b|\le(M+\alpha)|u_0|+(M+\beta)|u_D|
\le(M+\beta)h(a,b).
$$

Every nonzero value in the stated frontier has absolute value at least
$Q$, proving the upper bound. Put $\ell=Q/(M+\beta)$ and
$r=Q/(M+\alpha)$. Choose $a_0$ to be the least integer congruent to
3 modulo 6 with $a_0\ge\ell$, and put $a_1=a_0+6$.
Then $a_0<\ell+6$, $a_1<\ell+12\le r$. For $b_i=Q-Ma_i$,

$$
\alpha a_i\le b_i\le\beta a_i,\qquad
h(a_i,b_i)=a_i,\qquad a_iM+b_i=Q.
$$

In particular $a_i,b_i>0$, so the roots are negative. Since $a_i$
is odd and $Q$ is a power of two,
$\gcd(a_i,b_i)=\gcd(a_i,Q)=1$. Also $3\mid a_i$ and
$b_i\equiv Q\not\equiv0\pmod3$. The determinant of the two pairs is
$-6Q\ne0$. Both values have exact valuation $H$, and their maximum
cost is less than $\ell+12$. Dividing $Q$ by this bound proves the
lower paired-gain inequality.

For the conditional H1 application the full source horizon satisfies
$H_N\ge N$, so $Q\ge2^N$; eventually $M<Q$. L3195 bounds
$M+\beta$ by $C_{M,\delta}(N+1)^\delta$ for every fixed
$\delta>0$. Once a positive deposit beyond the constant coefficient
has occurred, $\beta-\alpha$ has a fixed positive lower bound. Such a
deposit exists for the nonrational H1 carry series. Hence

$$
r-\ell=\frac{Q(\beta-\alpha)}{(M+\alpha)(M+\beta)}\longrightarrow\infty,
\qquad\frac{M+\beta}{Q}\longrightarrow0.
$$

The interval condition holds eventually and the two gain bounds have ratio
tending to one. This provides no gain of a fixed positive power of $N$.
It therefore does not contradict L3195 or settle L527.
