---
name: theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof
desc: "Proof of L6000: Every finite nonrepeating shortcut orbit has an explicit uniform reciprocal bound, including the terminal-segment correction."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_proof

***

Use exactly one halving in each step. The parity words of length k
biject with residues modulo 2^k: at a length-j residue r, write
T^j(r)=(P*r+B)/2^j, with P odd. The two lifts r and r+2^j have
endpoints differing by P, so exactly one has each requested next parity.
Induction proves the bijection, with the zero residue represented by 2^k
in {1,...,2^k}. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

For n<=2^k with a odd inputs, the homogeneous contribution to T^k(n)
is at most 3^a. Each odd step injects 1/2. Dropping subsequent even
halvings bounds the sum of the injections by

```text
(1/2)*sum_(r=0)^(a-1) (3/2)^r=(3/2)^a-1.
```

Hence T^k(n)<=3^a+(3/2)^a-1<2*3^a. Call a word exceptional if
a>3k/5. Its number E_k is bounded by the binomial generating function:

```text
E_k <= (5/2)^k*(3/2)^(-3k/5) < 2^(39k/40),
3^(3k/5) < 2^(39k/40).
```

The strict inequalities follow, respectively, from the integer
certificates 5^40<2^55*3^24 and 3^24<2^39. For indices i<=L-k,
the ordinary points x_i<=2^k inject into their distinct k-step endpoints
x_(i+k), all below 2*3^(3k/5). Exceptional points number at most E_k,
since the x_i are distinct in {1,...,2^k}. The terminal k indices cost
at most k. If k>L, the entire segment has at most k points instead.
Thus, for k>=1, the count is at most

```text
k+2*3^(3k/5)+E_k <= k+3*2^(39k/40) <= 4*2^(39k/40).
```

Here k<=2^(39k/40) follows from k=1,2 and induction using
(k+1)/k<=3/2<2^(39/40) for k>=2; the latter is certified by
3^40<2^79. The case k=0 is immediate.

Put J=floor(log_2 M) and partition into shells [2^j,2^(j+1)), j>=J.
The reciprocal contribution of one shell is at most
4*2^(39/40)*2^(-j/40). Summing the geometric series and using
2^(-J/40)<=2^(1/40)*M^(-1/40) gives the stated K.
Finally log(1+1/(3x))<=1/(3x), so summing over odd input states
proves the carry bound. The prefix carry may use only x_0,...,x_(L-1).

## Scope and controls

Distinctness is essential: repeating the positive cycle 1,2 has unbounded
reciprocal sum. The integer residue census and injection use actual
positive integer states. The estimate is a finite-prefix form of the
reciprocal-summability mechanism, not a new claim of novelty for the
infinite-orbit conclusion already recorded in L683. The threshold
argument uses a>k/2 for binomial decay while keeping 3^(a/k)<2;
multiplier five admits no such threshold. A minus-sign analogue, where
available on nonrepeating segments, does not apply to its repeating cycles.

## Executable scope

The evidence checks the exact integer certificates, finite parity and
compression counts, and the terminal correction on distinct segments.
It tests the proof's ingredients; the displayed argument supplies the
theorem for arbitrary L and M. No finite test asserts convergence.
