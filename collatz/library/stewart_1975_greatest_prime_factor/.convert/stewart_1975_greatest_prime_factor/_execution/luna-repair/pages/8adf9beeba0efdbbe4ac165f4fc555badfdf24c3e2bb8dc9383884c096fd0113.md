## The greatest prime factor of $a^n-b^n$

by

O. L. STEWART (Cambridge)

**1. Introduction.** It was conjectured by Erdős (see p. 218 of [4]) in 1965 that $P(2^n-1)/n$ tends to infinity with $n$, where $P(m)$ denotes the greatest prime factor of $m$. The elementary result that $P(a^n-b^n)\geq n+1$ when $n>2$ and $a>b>0$, was first proved by Zsigmondy [8] in 1892 and the result was rediscovered by Birkhoff and Vandiver [3] in 1904. It was improved by Schinzel [6] in 1962; he showed that $P(a^n-b^n)\geq 2n+1$ if $ab$ is a square or twice a square, provided that one excludes the cases $n=4,6,12$ when $a=2$ and $b=1$. In the present paper we shall obtain some further results in this context; in particular we shall prove that

$$
(1)\qquad P(a^n-b^n)/n\to\infty
$$

as $n$ runs through the sequence of primes, and, in fact, more generally, as $n$ runs through a certain set of integers of density $1$ which includes the primes.

For any integer $n>0$ and relatively prime integers $a,b$ with $a>b>0$, we denote by $\Phi_n(a,b)$ the $n$th cyclotomic polynomial, that is

$$
(2)\qquad \Phi_n(a,b)=\prod_{\substack{i=1\\(i,n)=1}}^n(a-\zeta^i b),
$$

where $\zeta$ is a primitive $n$th root of unity. We shall write, for brevity,

$$
P_n=P(\Phi_n(a,b)).
$$

Our main theorem is then as follows:

**THEOREM 1.** *For any $x$ with $0<x<1/\log 2$ and any integer $n (>2)$ with at most $x\log\log n$ distinct prime factors, we have*

$$
(3)\qquad P_n/n>f(n)
$$

*where $f$ is a function, strictly increasing and unbounded, which can be specified explicitly in terms of $a$, $b$ and $x$ only.*

It will be observed that, since almost all integers $n$ have $(1+o(1))\times