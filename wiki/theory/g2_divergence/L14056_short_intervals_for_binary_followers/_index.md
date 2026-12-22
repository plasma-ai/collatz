---
name: theory/g2_divergence/L14056_short_intervals_for_binary_followers
desc: |
  A short string of jumps identifies the frequency at many
  disjoint positions. This yields a relative interval count.
tags: []
sources: []
id: L14056
statement: |
  Put S(M)=M+floor(M/8). In the residues modulo 8^L keep
  the starts whose last octal digit at dates 0 through L-1
  under S is zero or one. Put uniform mass on those residues
  divided by 8^L on the circle. For fixed 0<b<1, C>0 and
  A>0 the sum of absolute Fourier coefficients on any
  progression of odd step and length floor(exp(C L^b))+1
  after removing one largest term is O(L^(-A)). Uniformly
  on progressions of odd step and length X between
  8^L exp(-C L^b) and 8^L modulo 8^L, the count is
  (1+O(L^(-A))) X/4^L. Uses Evertse (1984), Theorem 2 (14)
  in fixed dimension. [map: S(M)=M+floor(M/8)]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T12:57:23Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14056_short_intervals_for_binary_followers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_proof|_proof]]: Many short jump strings independently identify the same
frequency. Encode it by one with few nonzero entries.

***

Put $S(M)=M+\lfloor M/8\rfloor$ on the integers. For $L\ge1$ let
$O_L$ consist of the residues modulo $8^L$ for which
$$
 S^i(M)\bmod 8\in\{0,1\}\qquad(0\le i<L).
$$
Use least nonnegative residues and retain the words $0^L$ and $1^L$.
Let $\nu_L$ be uniform on the points $M/8^L$ for $M\in O_L$ in
$\mathbb R/\mathbb Z$, and write
$\widehat\nu_L(k)=\int e^{-2\pi i kx}\,d\nu_L(x)$.

For every fixed $0<b<1$, $C>0$ and $A>0$, set
$K=\lfloor\exp(C L^b)\rfloor$. For arbitrary integers $B,d$
with $d$ odd, take $k_*$ maximizing $|\widehat\nu_L(B+dk)|$
over $0\le k\le K$. Uniformly as $L\to\infty$,
$$
 \sum_{\substack{0\le k\le K\\ k\ne k_*}}
        |\widehat\nu_L(B+dk)|\ll_{A,b,C} L^{-A}.               \tag{1}
$$
For $B=0$ take $k_*=0$. In particular this controls the whole
positive frequency range through $K$ by taking $d=1$.

For every progression $I$ modulo $8^L$ of odd step and length
$8^L\exp(-C L^b)\le X\le 8^L$,
$$
 |O_L\cap I|=(1+O_{A,b,C}(L^{-A}))X/4^L.                       \tag{2}
$$
The constants are ineffective. The argument uses a result of
Evertse in a dimension fixed before taking the limit.

## Roadmap

This gives no estimate at a fixed exponential saving $8^{(1-\delta)L}$
with $\delta>0$. At the smallest length covered by (2) the
expected count still grows exponentially, so this does not
exclude an individual positive start following the two digits forever.
