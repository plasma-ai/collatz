---
name: theory/models_computation/L7719_scalar_word_cost_obstruction/_proof
title: "Proof: Scalar word costs with finite binary budgets cannot pay all unit edges"
desc: "Full author argument and its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Proof: Scalar word costs with finite binary budgets cannot pay all unit edges

***

The following proof uses the
[[theory/models_computation/L7716_joint_radix_windows/derivation/periodic_tails|elementary periodic remainder counts]].
Its single-window estimate and finite-state entropy argument are proved
here. The ordinary-integer limiting law is never identified with a
length-averaged stationary law without an argument.

Fix a complete DFA D with rational transition and final weights, reading
canonical base-b words, b=2 or 3, in either direction. Put

```text
F(n) = W(n) + beta bitlen(n)
       + sum_(p in P) gamma_(q(n),p) v2(n-p).
```

Here beta and the gamma's are rational, P is a finite subset of Q intersect
Z_2 containing no positive integer, and all states and coefficients are fixed.
Restrict to U={n>=1:3 does not divide n}. A terminal override at n=1 is
allowed. Assume F is bounded below on U. Strict scalar
payment gives F(n)-F(Tn)>=epsilon>0 on every unit source n>1. A common rational
denominator supplies such an epsilon. Each natural coordinate of a proposed
tuple is bounded below separately.

## Short windows: short-window averaging on sufficiently wide intervals

Let n be uniform in [A,A+N) intersect (c+m Z), with gcd(m,b)=1. If

```text
N >= m^2 b^(ell+2w),
```

every ell-digit window at positions i with
0 <= i <= log_b N-ell-w has total variation O(b^-w) from uniform.
The constant depends only on b and ell. In particular, if A and N are
comparable, only O(ell+w) top digits are excluded.

Proof: in the low-window regime, the parameter j in n=c+m j ranges across
at least b^w full residue periods modulo b^(i+ell). In the high-window
regime b^i>=m b^w, count lattice points in the successive intervals of
length b^i corresponding to a fixed window. The rounding error divided by
the number of samples is O(m/b^i), and the incomplete full window period
costs O(b^(i+ell)/N). Both are O(b^-w) before the stated upper boundary.
The regimes overlap under the displayed size condition. This proof is
uniform in the interval's offset; it makes no assertion about positions far
above log_b N.

Fixing or excluding a bounded number of bottom base-b digits changes only a
bounded boundary. Apply the same argument after removing those digits.
For b=2 a fixed mod-3 restriction can instead be included in the coprime
modulus. These observations retain the unit guard.

For the two-run ternary family below, take the source length L=ceil(2k),
where 2^k is its parity modulus, and take w=floor(sqrt(k)). Since
2>2 log_3 2, W* applies to every fixed window length for all sufficiently
large k. The average empirical law of each fixed digit block tends to the
uniform law. This is an honest simultaneous limit, not L first with an
uncontrolled constant depending on k.

## Entropy lemma: normal block laws control deterministic runs

Let a sequence of long random words, or stationary periodic words, have
average ell-block law tending to the uniform b-ary law for every fixed ell.
Run a fixed deterministic complete automaton. Take any subsequential limit
of the empirical joint (state,digit) law, denoted nu. Boundary effects vanish,
so the state flow is stationary.

For ell consecutive input digits D_0,...,D_(ell-1) and their starting state
Q_0, determinism and the entropy chain rule give

```text
H(D_0...D_(ell-1)) - log |Q|
  <= H(D_0...D_(ell-1) | Q_0)
  <= sum_(i<ell) H(D_i | Q_i).
```

To apply this to finite words choose a uniform starting position and discard
the ell boundary positions. Its limiting process is stationary; for a
periodic run take a full period of the augmented word/state orbit. Passing
to the limit gives

```text
H(D | Q) >= log b - log |Q|/ell.
```

Let ell grow. Entropy is at most log b, with equality only for the uniform
conditional digit law. Hence nu(q,d)=nu(q)/b. In particular nu(q) is a
stationary law of the uniform-digit Markov chain on D. It is a mixture of
the stationary laws of closed irreducible classes. If their mean transition
weights are all mu, the mean weight per digit tends to mu, independently
of initial state and any group/length phase. Final weights cost O(1).

This proof uses only finite-state entropy inequalities. It is not an
assertion of independence between two different integers' representations.
It also does not apply to a nondeterministic minimizing run.

For the ternary and binary periods in the linked derivation, exact block counts give the required
normal block laws as r or j grows. Let rho^- and rho^+ be the smallest and
largest eventual per-digit rates of *all* runs on the period, allowing every
starting state and cyclic phase, in the relevant reading direction. If all
closed-class generic means equal mu, the lemma proves

```text
rho^- -> mu,   rho^+ -> mu.
```

Reversal preserves the uniform block laws. The extrema avoid any assumption
that an incoming head selects a particular group coordinate or cycle.

## Ordinary edges force recurrent-class rates to agree

This step uses the proposed weak inequality F(n)>=F(Tn), which follows for
the first coordinate of a natural lex tuple as well as for a scalar rank.
Let mu_C be the uniform-digit rate in a closed class C reachable by a
canonical unit input. Any prescribed finite read prefix entering C can be
followed by arbitrarily long ordinary integer inputs. After a fixed prefix
and fixed arithmetic congruences, the entropy lemma gives average leading
rate mu_C. The finite-centre budgets have bounded average on such a fixed
congruence class, possibly with a constant depending on that class; this is
enough because the class is fixed before length tends to infinity.

We connect any ordered pair C,D by one *fixed literal orbit block* and a
positive-density family of large integer realizers:

* Base 3, MSB first: read prefixes are open intervals of leading mantissas.
  A sufficiently chosen fixed halving block 0^h takes an interval in C to
  an interval in D, after an integer power of three rescales lengths.
  The powers of two have dense mantissas in base three because log_3 2 is
  irrational. Intersect the source interval with 2^h Z and U. This leaves
  an ordinary positive arithmetic progression. The target is the same
  source divided by 2^h, not a separately chosen realizer.
* Base 2, MSB first: use a fixed odd block 1^h instead. It maps
  n to (3/2)^h(n+1)-1 on n=-1 mod 2^h. Its mantissa rotation is
  irrational in base two. The bounded offset does not affect an open
  mantissa intersection for sufficiently large integers. Add the unit
  restriction by CRT.
* Base 3, LSB first: prefixes specify unit residues modulo powers of three.
  Extend the two prefixes to a common precision s within their closed
  classes. Powers of two act transitively on the units modulo 3^s, so a
  fixed halving block connects the desired residues. The elementary order
  identity is ord_(3^s)(2)=2*3^(s-1), proved by the binomial remainder calculation.
* Base 2, LSB first: a source residue a mod 2^s determines its first s
  literal parity steps. Their affine map sends a+2^s Z_2 bijectively onto
  Z_2, since its remaining slope is an odd power of three. Impose the
  target prefix as an additional fixed congruence. Positive representatives
  far above 2^s realize the whole block without hitting one. The unit
  condition is compatible; if there is an odd step the output is a unit,
  and the original mod-3 restriction is retained, while an all-even block
  preserves units directly.

For each connection, source and target lengths differ by O(1), their free
digits satisfy W* at fixed modulus, and their budgets have O(1) mean.
Average the weak orbit inequality and divide by the growing digit length.
The beta terms have the same leading coefficient. Thus mu_C>=mu_D.
Connect D back to C to obtain equality. All relevant closed classes have
one common mu. Density of an irrational rotation can be proved by the
pigeonhole approximation to a small nonzero rotation and its multiples;
irrationality here follows from unique factorization of 2^u and 3^v.

This connects the class means using ordinary integer edges. None of the connections follows an infinite 2-adic orbit:
each uses a fixed finite block on arbitrarily large positive integers.

## The two-run families and finite budgets

For the ternary argument use

```text
w = 1^o 0^r 1^j 0^h,  k=o+r+j+h,  J=o+j.
```

One residue p_w mod 2^k realizes exactly this parity word. All sources
n_0=p_w+2^k t have

```text
n_1=T^k(n_0)=c_w+3^J t,
n_1 = -2^(-h) mod 3^j.
```

Thus the last j trits of n_1 form a window of the period for 1/2^h, in
the appropriate phase/orientation. The next o trits may be arbitrary; their
cost is O(o). The remaining head ranges over an interval, with only a fixed
native mod-3 restriction due to n_0 being a unit.

The long odd run is hidden at

```text
p(o,r) = 2^o(1-2^r)/3^o - 1.
```

Fix r=1 and choose o so p(o,1) avoids P. The points are distinct, so this
is possible. As j increases, every source agrees with this point to at least
o+r+j bits. Consequently every v2(n_0-p), p in P, is eventually constant.
State-dependent coefficients of either sign do not change this bound.
At the endpoint, the progression step 3^J is odd, so the valuations have a
uniformly bounded mean as the number of samples grows. The unit restriction
only removes one mod-3 class of the parameter and does not change this
2-adic conclusion. The truncation error also tends to zero in the simultaneous
limit: there are exponentially many samples compared with their O(k) size
in bits.

For the binary argument use w=1^o 0^1 1^j. Write n_0=2^o t-1. The exact
guard is t=-3^(-o) mod 2^(1+j), and bits o through o+j of n_0 are the
2-adic digits of

```text
x_o = -1 - 1/3^o.
```

After its first bit this fraction has a purely periodic expansion with
reduced denominator 3^o. Its periodic block laws tend to uniform by the binary remainder count.
The endpoint progression has odd difference 3^(o+j). Choose the free high
part of the source to have, for example, 4j bits. W* applies to the endpoint
in base two because its interval length greatly exceeds the square of that
modulus. The source head is an ordinary interval with a fixed mod-3 guard.
For fixed o its initial budgets are bounded as j grows; as o subsequently
grows they are at worst O(o), since p(o,1) approaches -1 2-adically and is
eventually separated from every other fixed centre. The endpoint budgets
again have bounded mean.

Taking these free parts sufficiently large makes every intermediate source
greater than one. There is no use of a raw path through the halt.

## Scalar contradiction: no scalar rank in this entire DFA class

Put theta=log_3 2. Boundedness below on generic unit inputs gives

```text
mu' = mu+beta log_2 3 >= 0       (base 3),
mu' = mu+beta >= 0               (base 2),
```

because generic budgets have bounded mean. In base three take source length
L=ceil(2k), first fix o,h, and let j tend to infinity. W*, the entropy
lemma, and common class rates give

```text
E W(n_0) = mu L + o(j),
E W(n_1) >= mu(L-theta k) + j rho_h^- + o(j) - O(o).
```

The bit-length change is J log_2 3-k+O(1). Summing strict payment over the
k literal steps and dividing by j yields

```text
rho_h^- + beta log_2 3 <= theta mu' - epsilon.
```

Let h grow. The periodic-rate lemma gives rho_h^- -> mu, hence

```text
(1-theta) mu' <= -epsilon,
```

contradicting mu'>=0. There is no uniform O(1) claim hidden in this limit:
L is a fixed multiple of j, and all averaging errors are o(j).

In base two let the free head have H=4j bits, first fix o, and let j grow.
Uniform head/endpoint laws and the largest periodic window rate give

```text
E W(n_0) <= mu H + j rho_o^+ + o(j)+O(o),
E W(n_1) = mu(H+(o+j) log_2 3)+o(j).
```

Include beta times the exact lengths and average strict payment. This gives

```text
rho_o^+ + beta >= mu' log_2 3 + epsilon.
```

Let o grow through values avoiding the finite centre set. Since rho_o^+->mu,

```text
(1-log_2 3) mu' >= epsilon,
```

again a contradiction. This proves the stated scalar exclusion.

With weak payment instead of strict payment the same proof gives mu'=0.
That conclusion concerns the first coordinate of a tuple only. In base
three mu is rational (a finite rational Markov chain), so rational beta
and irrational log_2 3 additionally force mu=beta=0. This arithmetic
observation does not assert that the whole coordinate is constant.



## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
