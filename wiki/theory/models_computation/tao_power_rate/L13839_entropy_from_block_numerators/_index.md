---
name: theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators
desc: |
  A block of parity bits supplies entropy even
  after addition to an independent variable.
  The estimate allows replacing whole numerator
  blocks by a random selection of uniform digits.
tags: []
sources: []
id: L13839
statement: |
  Fix a parity bias 0<p<1. Put a=p log_2 3,
  h=H_2(p), A=max(1,a). At fixed count m in d
  bits, m/d tending to p, let P=sum 2^(s_i)3^(m-i)
  over the ordered positions of ones from zero
  in a uniform such word. Take Q=3^m for a>=1
  and Q=2^d otherwise. For every independent D
  modulo Q, H(D+P mod Q) is at least
  (h/A) log_2 Q+(1-h/A)H(D)-o(d), uniformly.
  For a fixed number of blocks of a length N word
  at relative entropy o(N) from product bias p,
  the replacement inequality (2) holds for
  observations of the joint numerator with bounded
  ambiguity under translation.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-13T13:27:10Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|_proof]]: Average a unit multiplier before revealing
the observed sum. Couple at fixed piece
counts to retain the coefficients between
pieces. Then transfer the addition estimate
by conditioning a uniform digit.

***

**In a lower bound for entropy one may replace each
block numerator by a uniform integer with a specified
probability, and by zero otherwise. The choice itself
is revealed.**

## Statement

Fix $0<p<1$. Write
$$
 \theta=\log_2 3,\quad a=p\theta,\quad h=H_2(p),\quad
 A=\max(1,a),\quad \alpha=h/A .
$$
Use binary logs and entropies. Brackets denote least residues.
For a binary word $w$ of length $d$ with ones at zero-based
positions $s_1<\cdots<s_m$ put
$$
 P(w)=\sum_{i=1}^m 2^{s_i}3^{m-i},\qquad
 Q(d,m)=
 \begin{cases}
  3^m & a\ge1,\\
  2^d & a<1 .
 \end{cases}
$$
For the shortcut $T(2x)=x,T(2x+1)=3x+2$, if $w$ records
the parities of $x$ through $T^{d-1}x$, then
$2^d T^d x=3^m x+P(w)$.

First take a uniformly random word at fixed $d,m$,
where $d\to\infty$ and $m/d\to p$. For any independent
residue $D$ modulo $Q=Q(d,m)$,
$$
 H([D\pm P(w)]_Q)
 \ge \alpha\log Q+(1-\alpha)H(D)-o(d) .                  \tag{1}
$$
The error is uniform in the law of $D$.

Now take a word $W$ of length $N$ with relative entropy
$o(N)$ from the product of bits of bias $p$. Divide it
into $K$ consecutive blocks of lengths differing by at
most one, for any fixed $K$. At given block counts, denote
the full numerator by $\sum_i b_i P_i$, where $P_i$ are the
block numerators. Only the lengths and counts enter the
coefficients. Explicitly $b_i$ is two to the number of earlier
letters times three to the number of later ones.

At each vector of counts take a function $f$ of an integer.
Suppose for all integers $z$ that giving $f(x)$ leaves at
most $C$ possibilities for $f(x+z)$ with $z$ fixed. Use the
same constant for all counts and $N$. Take independent
indicators $I_i$ of parameter $\lambda\in[0,\alpha]$,
independent of $W$. Given the counts, let $U_i$ be further
independent integers uniform in $[0,Q_i)$ with $Q_i$ given
by the block length and count. Then
$$
 H(f(P(W)))\ge
 H\left(f\left(\sum_i b_i I_i U_i\right)
                 \,\middle|\,\text{block counts}, (I_i)_i\right)
 -o(N).                                                   \tag{2}
$$
On both sides evaluate the function for the actual counts.
No distributional approximation of the numerator is asserted.

## Use

For a least residue modulo an odd integer, a known translation
requires one wrap choice. Reading $k$ binary intervals of
different multiples of that residue requires at most one
additional carry per interval. Thus (2) applies for fixed $k$.

## Roadmap

The entropy estimate is proved. The application above keeps the
number of intervals fixed.
