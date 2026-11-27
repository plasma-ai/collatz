---
name: theory/g1_tower/L3678_proportional_gap_index_certificate/_proof
desc: A source ideal and pure-constant syzygies bound the complete projected image
  index, including bounded dyadic excess. Proof and exact scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L3678_proportional_gap_index_certificate/_proof

***

## Source and normalization

Use the degree-two source of L3667, over $F=\mathbb Q(t)$,
$t^{20}=2$, $O=\mathbb Z[t]$, $q=a/t^{26}$, $r=q^{-1}$,
$z_0=t^9q^{-11}$, $z_1=t^{15}q^{-10}$, and $m=4h+4$.
Write $(A_j,C_j)$ for the sources corresponding to $U=v^j$,
$j=0,1,2$. The projection $\pi$ has weights $1,1,2,2,2,2$ on
$E=\{0,3,8,11,15,16\}$. The five descent equations define $S_h$.
Identify the image $I_h$ with actual coefficient pairs of
$D(\pi(A_U)x-\pi(C_U))$, so its second coordinate is
$-D\pi(C_U)$. Reversing that sign changes none of its indices.
Set

$$d=\left\lceil\frac{234h^2+804h+78}{20}\right\rceil,
\quad D=2^d a^{28h+60},\quad
K=d+\left\lceil\frac{65h^2+890h+622}{20}\right\rceil.$$

Let $\alpha_0=h(2h+1)$, $e=\alpha_0+28h+60$,
$s_A=2^d/a^{\alpha_0}$ and $A'_j=s_AA_j\in O$.
Put $\mathfrak a_h=\sum_j A'_jO$, $k_h=[O:\mathfrak a_h]$,
$W_{jk}=A_jC_k-A_kC_j$, and

$$N_h=\gcd_{j<k,\,0\le f<20}D s_A\pi(t^fW_{jk})>0.$$

All gcd entries are integers. The integrality of $A'_j$ follows
coefficientwise from the least orders below: only powers of $2,a$
occur in the denominators. The full-source rank of L3664 and the nondegenerate
pairing $(x,y)\mapsto\pi(xy)$ ensure that at least one gcd entry is
nonzero. The pairing is nondegenerate because $F$ is a field and
$\pi$ is a nonzero rational functional.

## A sublattice bounds the entire image

The group $O/\mathfrak a_h$ has order $k_h$, so $k_h\cdot1$
belongs to the ideal. Choose $u_j\in O$ with
$\sum_j u_jA'_j=k_h$. Then $A_U=k_h/s_A$ is rational, so all
five descent equations hold, and the leading output is $a^e k_h$.
The inputs $u_j=t^fA'_k$, $u_k=-t^fA'_j$ have $A_U=0$ and
pure-constant output, up to sign, $Ds_A\pi(t^fW_{jk})$.
Integer Bezout combinations give $(0,N_h)$ in the image.
These two outputs generate a sublattice of determinant $a^ek_hN_h$.
Therefore the complete image index satisfies

$$J_h\mid a^e k_hN_h.$$

This is an upper certificate including all primes. It is not a
claim that particular local lower divisors exhaust the index.
An alternative leading certificate uses
$\gcd_j|\operatorname{Norm}(A'_j)|$: the integral multiplication
matrix adjugate shows that $\operatorname{Norm}(A'_j)/A'_j\in O$.
Equality of that gcd and $k_h$ is not needed or asserted in general.

## Exact dyadic and multiplier parts

At two, $t$ is a uniformizer and $O\otimes\mathbb Z_2$ is its
valuation ring. By
[[theory/g1_tower/L3663_proportional_gap_rational_image/_proof|L3663, Complete common denominator]],
with $N=2h$, $\ell=2$ and $m=4h+4$, the $H(0)$ term of $A_j$ has
uniquely least order:

$$\operatorname{ord}_t A_j=-(234h^2+804h)-13j(j+1).$$

The normalization makes the least of these orders
$\delta_h=20d-(234h^2+804h+78)$, attained at $j=2$.
It follows that $v_2(k_h)=\delta_h\in[0,19]$. At a prime
dividing $a$, the highest-degree term of $H$ is the uniquely least
term in $A_0$, with $a$-order $\alpha_0$: this is the congruence
$a^{-\alpha_0}A_0\equiv t^{-26\alpha_0}\pmod a$ of (4) in
[[theory/g1_tower/L3663_proportional_gap_rational_image/_proof|L3663, Complete common denominator]],
whose leading orders are multiplied by $v_p(a)$ at a prime $p\mid a$.
Thus $A'_0$ is a monomial unit there, including for composite odd
$a$, and $\gcd(k_h,a)=1$.

Let $R_j=A_jX-C_j$ in the dyadic completion. The first omitted
source index is $5h+5$. Direct substitution into the root product gives

$$\operatorname{ord}_tR_2=65h^2+890h+625,$$
$$\operatorname{ord}_tW_{12}=-169h^2+86h+599.$$

Indeed $W_{12}=A_2R_1-A_1R_2$, and the uniquely least product is
$A_1R_2$. The next term is at least six uniformizer orders higher:
at the first omitted $z_1$ point the nearest other-source root has
relative order six; all within-source, later-tail and other-product
separations are larger. Multiplication by some $t^f$, $0\le f<20$,
puts the least term in the rational coordinate. It cannot cancel
under $\pi$: its other unit-weight coordinate is three, while the
gap is six, and all remaining nonzero weights contain a factor two.
Consequently

$$K\le v_2(N_h)
\le2d+\left\lceil\frac{-169h^2+86h+599}{20}\right\rceil
\le K+4.$$

The first inequality uses that $N_h$ is an actual constant output
with source precision $K$. Since every image vector has that
precision, its index is divisible by $2^K$. The sublattice upper
certificate now gives $K\le v_2(J_h)\le K+23$.
For the prime multipliers $a=3,5$, a uniquely least multiplier term
in $W_{01}$ also gives $v_a(N_h)=2h+1$; after a monomial shift,
the leading difference $1-t^{-6}$ has nonzero projection at that
prime. This extra equality is only used in the finite checks.

## Ordinary size of the pure-constant supplier

The norm $\|\sum x_et^e\|_t=\sum|x_e|2^{e/20}$ is
submultiplicative and bounds every archimedean embedding. Write
$\alpha=\log_2a$ and $\gamma=\alpha-13/10>0$.
The root product and its coefficient transform give, uniformly in
$j=0,1,2$,

$$\log_2\|A_j\|_t\le9\gamma h^2+O_a(h),\qquad
\log_2\|R_j^\infty\|_t\le-\frac52\gamma h^2+O_a(h).$$

For the first bound, $|H(0)|$ has logarithm $9\gamma h^2+O_a(h)$;
each chosen root inverse costs at least $q^{-m-1}$ times a fixed
source factor, and the quadratic transform does not overcome that
cost for $0\le i\le2h$. The binomial sum contributes $O_a(h)$.
For the second, the exact tail terms are
$r^{n(n-1)/2}z_s^nH(r^{-n}/z_s)(r^{-n}/z_s)^j$,
$n\ge5h+5$. Each of the $2h$ root factors is bounded by
$(9/4)$ times its leading monomial: the largest possible relative
root size is $2^{3/10}<5/4$. At $j=2$ the remaining power of $r$
is $5h(h+1)/2$ and the remaining power of $z_s$ is $3h+3$.
Successive terms are bounded by a fixed geometric ratio below one.
These arguments apply coefficientwise in $F\otimes\mathbb R$;
no real value is identified with the dyadic source.

Using $W_{jk}=A_kR_j^\infty-A_jR_k^\infty$ and including $D,s_A$,
the bounded power-basis shifts and the full projection gives

$$\log_2N_h\le\left(\frac{299}{20}+\frac92\alpha\right)h^2+O_a(h).$$

The sublattice certificate therefore proves

$$\log_2J_h\le\left(\frac{299}{20}+\frac{13}{2}\alpha\right)h^2
+\log_2k_h+O_a(h).$$

The choice of $\eta$ changes signs, not the ideals or these bounds.
Neither this upper bound nor the bounded dyadic excess supplies an
ordinary shortest-vector estimate.
