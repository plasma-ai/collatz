---
name: theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_proof
desc: |
  Partition the transition word by first occurrences.
  In the centered height coordinate, complementary
  pieces reuse a generator with the other sign.
tags: []
sources: []
created: 2026-12-25T03:28:22Z
updated: 2026-12-25T03:28:22Z
---

# theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_proof

***

For [[theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_index|L15089]]
consider the repeated case with $H\le cn$, as the
other cases are immediate. Put $r=p/q$. Form the $n-1$
bits $d_i=s_i+s_{i+1}\bmod2$. A factor of $d$ of length
$k-1$ determines a length-$k$ factor of the digits up
to complementation. Conversely complementary words
have identical transitions. The factor count in $d$
is therefore $P_n(k)$ and at least one factor repeats.

Fix $0<\epsilon<\alpha/3$, $a=\lfloor\epsilon n\rfloor$.
Use the first occurrence partition of
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof|L14402]]
for $d$ on $[a,n-1)$ with cut size $a$ and test length
$k-1$. Eventually $1\le a\le(k-1)/2$. It gives a bounded
number of pieces for fixed $\epsilon$ with distinct
pieces of total length $D\le P_n(k)+2a-2$. Make the same
cuts on the digits up to $n-1$ exclusive. Equal pieces
of $d$ give equal or complementary digit words, using
only the internal transitions.

With $X_i=2h_i+1$ we have
$qX_{i+1}=pX_i+(p-q)(2s_i-1)$. Choose a representative
digit word $W$ for each distinct transition piece.
For $l=|W|$ set
$$
 C_W=\frac{p-q}{p^l}\sum_{i=0}^{l-1}
                  (2W_i-1)q^i p^{l-1-i}.
$$
The numerator is prime to $p$ by its last term and
the geometric series gives $0<|C_W|<1$. Complement
changes the sign. For the starts $t$ of the pieces,
$$
 r^{-(n-1-a)}X_{n-1}
   =X_a+\sum_t \sigma_t r^{a-t}C_{W(t)},\qquad
 \sigma_t\in\{-1,1\}.
$$
Pass to a subsequence fixing term and generator counts,
indices and signs. Use `separation_lemmas_several_primes`
with all primes dividing $6pq$. The logarithmic heights
are $O(n)$ and the common denominator has no prime
outside this set. Each term has modulus at most one,
exponentially small relative to $X_a\ge r^a$. Each
generator of length $l$ costs at most $l\log_2 p$ by
its reduced denominator. At primes dividing $q$ use
the valuation of the left side and elsewhere the
nonnegative valuation of $X_a$. Thus
$$
 (n-1-a)\log_2 q\le\log_2 X_a+D\log_2 p+o(n).
$$
Since $X_a\le 2(h_0+1)r^a$, this gives
$P_n(k)\ge cn-H-3a-o(n)$. Apply this on a further
subsequence of any proposed sequence of violations by
a fixed positive fraction of $n$, choosing $\epsilon$
sufficiently small. For an infinite path use $n=Mk$
for each fixed integer $M>1$, then let $M$ grow.
