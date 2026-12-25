---
name: theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator
desc: |
  Under the Hecke zero hypothesis, every positive a prime to six
  is the least site of a primitive cycle of the shortcut 3x+d map
  for at least a constant times log Y times log log log Y shifts
  up to Y in every fixed class compatible with coprimality to 6a.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem (1990), pp. 44–45, Theorem 3.4 and Conjecture P, DOI 10.4064/aa-56-1-33-53 (question and extension by zeros)"
  - "C. M. Hong, Collatz cycles cancel at random, Hexagon 2612.04976v1, proof of Lemma 5 (pair argument)"
  - "OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, preprint of 11 December 2026, Corollary 1.2 (zero theorem used as an assumption)"
  - "H. L. Montgomery and R. C. Vaughan, The large sieve (1973), DOI 10.1112/S0025579300004708 (additive large sieve and Brun–Titchmarsh inequality)"
  - "C. Hooley, On Artin's conjecture (1967), DOI 10.1515/crll.1967.225.209 (subdivision of indices)"
  - "L. Grenié and G. Molteni, An explicit Chebotarev density theorem under GRH (2019), DOI 10.1016/j.jnt.2018.12.005, (2.5)–(2.8), (3.1) (completed function and logarithmic derivative)"
id: L14507
statement: |
  Assume that for every finite-order Hecke character over Q or
  the splitting field of x^ell-2 for prime ell>=5, every zero
  of its L-function in 0<Re z<1 has real part 1/2.

  (i) Fix A>=1 coprime to six, a positive multiple J of six and
  a unit c modulo J. For all sufficiently large multiples n of four
  and every integer k with |k-n/2|<=sqrt(n), there are
  >>_{A,J} 2^n/n^(3/2) distinct primes p of size comparable to 2^n
  such that p=c mod J, every prime factor of (p-1)/ord_p(2) divides
  J and Ap is the numerator of a word of length n with k ones.
  This numerator is N(w)=sum_{j=1}^k 2^(i_j)3^(k-j), where
  0<=i_1<...<i_k<n are the positions of its ones.

  (ii) Fix a>=1 coprime to six and b mod q, q>=1. If gcd(b,q,6a)=1,
  then for every sufficiently large Y there are
  >>_{a,q} log(Y) log log log(Y) distinct 1<=d<=Y in that class,
  coprime to 6a, such that a is the minimum of a cycle of the map
  T_d(x)=x/2 for even x and (3x+d)/2 for odd x. Equivalently, a/d
  is the least point on a rational T_1 cycle. If gcd(b,q,6a)>1
  there are none.
  One can also prescribe the first m>=1 parities of a under T_d
  with the implied constant allowed to depend on m. For a word v
  beginning in one with j ones this is possible exactly when the
  class -3^j a/N(v) mod 2^m agrees with b mod gcd(q,2^m) and
  gcd(b,q,6a)=1. A word beginning in zero is impossible.
status: proved
tier: 0
depends_on: [L6, L13744]
created: 2026-12-23T20:15:19Z
updated: 2026-12-23T20:25:30Z
---

# theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|_proof]]: Coalescence and a sieve give word numerators with a prime cofactor
whose residue and index satisfy prescribed conditions. Appending
zeros controls the class of the reduced denominator.

***

Lagarias poses Conjecture P on page 45 of
[[../library/lagarias_1990_rational_cycles/_index|The set of rational cycles for the 3x+1 problem]].
For $d$ prime to six, let $T_d$ halve an even input and take an
odd input $x$ to $(3x+d)/2$. A primitive cycle for $T_d$ has
every site coprime to $d$. For $a>0$ coprime to six, the question
is whether infinitely many $d>0$ admit such a cycle containing $a$.
Theorem 3.4 on page 44 reduces this to a single occurrence.

## The result

Let $K$ be $\mathbb Q$ or the splitting field of $x^\ell-2$
for a prime $\ell\ge5$. For every finite-order Hecke character
over $K$, assume that each zero of its $L$-function in
$0<\Re z<1$ has real part $1/2$. This input is stated in the
[Hecke corollary of the December preprint](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L104-L108).

For $a>0$ prime to six, $q\ge1$ and $\gcd(b,q,6a)=1$, we have
for all sufficiently large $Y$
$$
 \#\left\{1\le d\le Y:
   \begin{array}{l}
     d\equiv b\bmod q,\quad \gcd(d,6a)=1,\\
     a\text{ is the least site of a cycle of }T_d
   \end{array}\right\}
       \gg_{a,q}\log Y\,\log\log\log Y .
$$
We can also specify any compatible finite parity prefix. For
instance $a=5$ and $d\equiv7\bmod112$ give the prefix $1100$
even though $d$ is divisible by seven.

The result implies Conjecture P under this input. It leaves open
the positive-density question for $a=1$. The denominator varies.
There is no conclusion on new positive integer cycles at $d=1$.

## Proof inputs

The construction uses [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6(ii)–(iii)]]
at sign $+1$ for parity words and rational returns. Its central
step uses [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
for two integer starts of the shortcut map $T_1$. We look for
a word of numerator $Ap$ with $A$ a fixed multiple of $a$ and
$p$ prime. A sieve after fixing the prefix controls how many prime
candidates the construction loses. A mean square estimate for
nearby primes uses the Hecke zero hypothesis. We then append
zeros to prescribe the class of the reduced denominator.
