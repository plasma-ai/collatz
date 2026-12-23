---
name: theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities
desc: |
  For word numerators modulo M prime to six, the largest
  multiplicity is at most 4n^4 times the mean through
  M=2^(0.522448n). A second bound controls larger moduli.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), Section 4.1, especially (4.2a) and (4.2b)."
id: L14496
statement: |
  Let n,M be positive integers with gcd(M,6)=1. For each
  binary word of length n with ones at 0<=s_1<...<s_k<n,
  form N=sum_{i=1}^k 2^(s_i) 3^(k-i). Let F be the maximum
  number of words with N in one class modulo M. Write
  g=log_2 3, x=(log_2 M)/n and let 1/2<p<1 solve
  -p log_2 p-(1-p)log_2(1-p)=gp. Put t=1/3,
  q=(2^t-1)/(3^t-2^t), R=log_2(1+q), S=log_2 q,
  e=(S+g-g(R+t)/2)/(S+g-gt),
  K=gp/(1+(g-1)p), u=(2g-(g+1)x)/(3g-1), v=K(1-x/g).
  Then F<=4n^4 2^(n U) for
  U=min(max(1-x,1-e),max(1-x,u,v,0)).
  In particular F<=4n^4 2^n/M for x<=e, where e>0.522448.
  For x>=g we have F<=n+1. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T07:17:25Z
updated: 2026-12-23T07:17:25Z
---

# theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities/_proof|_proof]]: Recover a block from its weight and the outside bits.
When the end blocks overlap, combine a first moment at one
end with a weighted cube root moment at the other.

***

**For moduli prime to six through $2^{0.522448n}$, each residue
contains at most $4n^4$ times the mean number of words.**

## Statement

Let $n,M$ be positive integers with $\gcd(M,6)=1$. For a binary
word $w$ of length $n$ with ones at $0\le s_1<\cdots<s_k<n$, set
$$
 N(w)=\sum_{i=1}^k 2^{s_i}3^{k-i},\qquad
 F(n,M)=\max_{r\bmod M}\#\{w:N(w)\equiv r\pmod M\}.
$$
Count all weights, including zero, and count distinct words
even when their numerators are equal.

Put $\theta=\log_2 3$, $\alpha=(\log_2 M)/n$ and let $p$ be the
unique root in $(1/2,1)$ of
$$
 H(p)=-p\log_2 p-(1-p)\log_2(1-p)=\theta p.
$$
For the small-modulus cutoff put
$$
 t=\frac13,\quad q=\frac{2^t-1}{3^t-2^t},\quad
 \rho=\log_2(1+q),\quad \tau=\log_2 q,\quad
 e=\frac{\tau+\theta-\theta(\rho+t)/2}{\tau+\theta-\theta t}.
$$
For larger moduli define
$$
 \kappa=\frac{\theta p}{1+(\theta-1)p},\qquad
 U_1(x)=\frac{2\theta-(\theta+1)x}{3\theta-1},\qquad
 U_2(x)=\kappa(1-x/\theta).
$$
Then
$$
 \begin{aligned}
 U(x)&=\min\{\max(1-x,1-e),\max(1-x,U_1(x),U_2(x),0)\},\\
 F(n,M)&\le 4n^4\,2^{nU(\alpha)}.
 \end{aligned}
$$
For $\alpha\ge\theta$ we also have $F(n,M)\le n+1$.

## What it says

Let $s$ solve $U_1(s)=1-e$ and let $z$ solve $U_1(z)=U_2(z)$.
The exponent is continuous, nonincreasing and $1$-Lipschitz.

| Range of $\alpha$ | $U(\alpha)$ |
|---|---|
| $[0,e]$ | $1-\alpha$ |
| $[e,s]$ | $1-e$ |
| $[s,z]$ | $U_1(\alpha)$ |
| $[z,\theta]$ | $U_2(\alpha)$ |
| $[\theta,\infty)$ | $0$ |

The [proof](_proof.md) gives
$$
 0.522448<e<0.522449,\qquad \kappa<0.711781.
$$
In particular $F(n,M)\le 4n^4\,2^n/M$ for $\alpha\le e$.

## What it does not give

The bound allows a polynomial factor over the mean.
It gives no relative error estimate. The modulus need
not divide $2^n-3^k$. The result does not count reduced
denominators or exclude any integer cycle.

## What was on file and what is new

[[../library/lagarias_1990_rational_cycles/_index|Lagarias (1990)]]
asks in (4.2a,b) for a polynomial multiple of
$\max(1,2^n/M)$. Section 4.1 uses a moving block and bounds
the small-modulus range through
$(1-H(1/\theta))/(2-H(1/\theta))$ in the variable $\alpha$.
Here two overlapping blocks extend this range through $e$.
For $z\le\alpha<\theta$ the factor $\kappa<1$ reduces the
exponent $1-\alpha/\theta$ in the large-modulus estimate.

[[theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_index|L14300]]
gives a lower exponent $\sigma(1-\alpha/\theta)$ for suitable
moduli of size $2^{\alpha n+O(1)}$ at each fixed
$\alpha_*<\alpha<\theta$, where
$$
 \sigma=\log_2((1+\sqrt5)/2),\qquad
 \alpha_*=\frac{1-\sigma}{1-\sigma/\theta}.
$$
The two arguments leave the polynomial bound undecided for
$e<\alpha\le\alpha_*$. The count of
[[theory/models_computation/tao_power_rate/L13820_distinct_word_numerators/_index|L13820]]
concerns distinct integer values before reduction modulo $M$.

**The search behind "new".** The comparison covers the ledger,
word numerator results in the article, relevant research and
problem pages, and the library text of Lagarias Section 4.1.
It concerns the local corpus only.

## Standing

Proved, tier 0. Working notes on Lagarias's numerator problem
supply the two end blocks and the large-modulus exponents.
A weighted moment of order $1/3$ gives the cutoff $e$.
Splitting at a real weight threshold counts all weights
together and gives the common factor $4n^4$.

**Dependency roles.** The [proof](_proof.md) is elementary
and self-contained. Lagarias supplies the question. The other
claims above serve only for comparison.

## How to verify

Check the reconstruction coefficient, the maximum summand
argument in Section 2 and the two ways of counting the last
block in Sections 4 and 5. Check the identity
$1+3^t q=2^t(1+q)$ in the weighted moment. Section 6 gives
rational checks for the constants and the signs in Section 5.

## Roadmap

The moment bounds count choices at opposite ends separately.
An improvement could use compatibility of those choices
with the same overlapping bits.
