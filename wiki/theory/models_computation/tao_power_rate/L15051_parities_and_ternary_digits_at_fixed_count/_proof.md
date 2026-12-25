---
name: theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_proof
desc: |
  Use addition with a high entropy word in each hidden
  block. In the resulting sum one can recover all the
  random blocks by separation at two and three.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_proof

***

For [[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]]
we use the notation of the statement.

## The information lost at a cut

For a law of entropy $as-o(s)$, relative entropy from
independent bits of bias $p$ is $o(s)$. The maximum
discrepancy of the prefix counts from $pt$ is $o(s)$
in mean, by binomial tails and the two-set entropy inequality.
The entropy on any $r$ designated sites is at most $ar+o(s)$
by cross entropy. A suffix after time $t$ determines the
count $J_t$ of previous ones. Together with this suffix,
the observed prefix letters and its numerator modulo
$3^{J_t+h-j}$ determine the record by the affine formula.
The record therefore costs at most

$$
 a(s-t+\#(I\cap[0,t)))+\theta(pt+h-j)+o(s).
$$

This proves the lower bound on remaining entropy. Along a
subsequence $p\to v$ the prefix concentration gives
$P\le2^{s\max(1,\theta v)+o(s)}$ with probability tending
to one. For $\theta v\ge1$ the quotient by $3^h$ costs
$o(s)$ bits, and the exact numerator determines the word
by taking successive valuations at two. We may also omit
$h\ge s$ since $P<3^s$.

## Smoothing by a single block

Put $\alpha=H_2(v)$. A word of length $d$ and fixed count
$m\sim vd$ with entropy $\alpha d-o(d)$ even given a
residue $X\bmod 2^d$ and data $Z$ satisfies

$$
 H(X\pm P(w)\bmod2^d\mid Z)
 \ge \alpha d+(1-\alpha)H(X\mid Z)-o(d).
$$

For details see `ph_binary_smoothing`. Scale both summands
by $\pm3^{-m}$. For a group of $b$ independent bits of
bias $v$ let $i_r$ be the successive positions of the ones.
Use $V=\sum_r 2^{i_r}3^{-r}\bmod2^b$, $U$ independent of $V$ and $C$
an independent uniform power of three modulo $2^b$. Write
$I_X(i)$ for the negative log mass in bits of the first
$i$ low bits of a sampled variable $X$. Given $V,U$,
an independent copy with the same multiplier collides
with probability averaged over the multiplier at most

$$
       4\sum_{i=0}^b2^{-(b-i)-I_U(i)-I_V(i)} .
$$

Indeed if the difference of the two $U$ values has
valuation $i<b$, both low strings agree through $i$
and the multiplier is fixed to precision $b-i$. Powers
of three occupy at least a quarter of that quotient.
The scaled $V$ determines its letters bit by bit. Hence
the expected maximum deviation of $I_V(i)$ from $\alpha i$
is $O(\sqrt b)$ by the square maximal inequality.
The corresponding expected maximum of
$I_U(b)-I_U(i)-(b-i)$ is $O(\log(b+2))$ by a union bound
over the suffix information tails. Jensen's inequality gives
$H(V+CU\bmod 2^b\mid C)\ge\alpha b+(1-\alpha)H(U)-o(b)$.

Apply the chain rule to blocks of $b$ output bits. At
each cut $t$ give the two prefixes, with $J_t$ ones in
the word prefix. Subtract the known translation and carry
and divide by $2^t$. This gives $U_t+3^{-J_t}V_t$ for
the next two blocks modulo $2^b$. Multiplying by the known
unit $3^{J_t}$ preserves conditional entropy and gives the
required form $V_t+3^{J_t}U_t$. At fixed $b$ the next
letters may be taken fresh
in mean total variation by the conditional relative
entropy bound and Pinsker's inequality. The next group
of $X$ may ignore the word prefix since the sum of the
corresponding conditional mutual informations is at most
$I(X;w\mid Z)=o(d)$. Finally replace the preceding $L$
letters by fresh ones in the average over multipliers.
This costs $o(1)$ in mean at fixed $L$ since the chain
rule costs are repeated at most $L$ times. Their count
tends to uniform modulo the order of three, by the finite
Fourier transform. Let $d$, then $L$, then $b$ grow.

## Recovering the hidden blocks

Now $\omega=1-\theta v>0$. Suppose $\theta(h-j)/s\to A$.
Reveal also the first $\lceil D(I,h)/a+\delta s\rceil$
unknown sites if available. Round the enlarged set out to
whole blocks in a partition into $K$ nearly equal lengths.
The number $U(t)$ of remaining unknown sites up to $t$
satisfies

$$
       a U(t)\le\max(0,\theta(pt+h-j)-a\delta s).
$$

Give all block counts at cost $O_K(\log s)$. Except with
probability tending to zero every block has proportion
$v+o(1)$ and conditional entropy $\alpha d-o(d)$ even
given all other blocks. Indeed the mean conditional relative
entropy from the product law increases only by the entropy
of the counts. Work with such count vectors.

Write the sum as $T+cP(w)$ for one unknown block and
let $Z$ be the revealed data. Take a fresh uniform $d$-bit
integer $V$ and put $G=T+cV\bmod3^h$ and
$X=V-P(w)\bmod 2^d$. The quotient of $P(w)$ by $2^d$
costs $o(d)$ bits by prefix concentration in this block.
Given $X$ and the original sum, this quotient and one
carry bit recover $G$. Use the smoothing inequality on
$V-P(w)$ with side data $G,Z$. The word has the required
entropy even given $V,G,Z$. Since $X,V$ are both uniform
given $Z$, the original conditional entropy is at least

$$
        \alpha H(G\mid Z)+(1-\alpha)H(T\bmod 3^h\mid Z)-o(d).
$$

Iterating replaces each unknown block by a fresh uniform
integer with independent probability $\alpha$ and by zero
otherwise, revealing the marks. The expected entropy after
replacement is a lower bound up to $o_K(s)$.

For any small $\eta>0$, outside probability $O(1/(K\eta^2))$
the unmarked blocks ending by $t$ have total length at
least $t-aU(t)-2\eta s$ for every $t$. This follows by
the variance maximal inequality. For such marks no two
replacement lists give the same sum when $K$ is sufficiently
large and fixed and $s$ is large. Here is the separation
step. Subtract two lists and divide by $3^h$, obtaining a
nonzero integer

$$
 D_0=\sum_i 2^{l_i}3^{-(h-j)-n_i}\Delta V_i,\qquad
 |D_0|=2^{bs},
$$

where cuts $l_i,r_i$ enclose block $i$ and $n_i$ counts ones
through $r_i$. The first difference forces valuation at
least $\lfloor\delta s\rfloor$ at two. Size gives
$b\le\omega-A+o(1)$. For each maximal run $[x,y]$ of
agreement starting by $(b+A-\eta)s/\omega$ subtract the
terms before $x$ from $D_0$ to form $Z_x$. Then

$$
 |Z_x-D_0|\le 2^{\omega x-As+o(s)}=o(|D_0|),\qquad
 |Z_x|_3\le 3^{h-j+n(x)}.
$$

Here $n(x)$ counts ones through $x$. The next differing
block forces valuation at two from $y$ up to its right
cut, excluding that cut. Successive valuations are
separated by at least the minimum block length, excluding
any fixed recurring linear relation. At fixed dimension
use coordinate forms at two and three. At infinity keep
$Z_0=D_0$ and subtract $D_0$ from every other coordinate.
The binary log of the product is at most $bs$ minus the
total length of these runs plus $o(s)$. Multiplication
by $3^h$ clears denominators and preserves the product.
The separation lemma `eng_separation` (a),(b) in the paper
bounds the total run length by $bs+o(s)$ since heights are
at most $2^{O(s)}$. It includes the case of one coordinate.
But the runs include all the unmarked blocks through the
chosen threshold. Their total length divided by $s$ is
at least

$$
 \min\{(b+A-\eta)/\omega,\ b-\eta+\alpha\delta\}
           -2\eta-o(1).
$$

Both entries exceed $b+2\eta$ for small enough $\eta$
since $b\ge\delta-o(1)$. This proves injectivity. Thus
the remaining uncertainty comes only from the omitted
marks and the extra letters. Take $s$, then $K$ to
infinity, then $\delta$ down to zero. The extra letters
cost at most $D(I,h)+a\delta s+O_k(s/K+1)+o_K(s)$.

## From entropy to counts

Each tail of the size assertion is a union of whole record
classes. If either has probability $2^{-o(s)}$ on a
subsequence, conditioning on that tail preserves the input
entropy to first order. The conditional entropy of the word
given the record is then the mean of the log class size,
contradicting the formula. For $h\ge s$ the residue gives
$P$ itself, since $0\le P\le3^s-2^s$. At fixed $j$ this
determines the word by parity lifting from $-P/3^j\bmod 2^s$.
Also $D(I,h)=0$ in this range. Thus there are only
polynomially many tests to sum over.

A word occurs precisely at $2^s y=P\bmod 3^j$. Over unit
classes the mean exceptional count is bounded by
$(3/2)2^{sf(p)-c_0s}$ and the mean total by $(3/2)2^{sf(p)}$.
By Markov, outside exponentially few classes in proportion,
these counts are at most $2^{sf(p)-\eta s}$ and
$2^{sf(p)+\eta s}$ for small enough $\eta$. L14148 and the
bounded final path give $2^{sf(p)-o(s)}$ retained words.
Classes of an observed word retaining less than a fraction
$2^{-\epsilon s/2}$ of their size contribute at most
$2^{sf(p)+\eta s-\epsilon s/2}$ starts. Sum over the sets
$I$, add the exceptional count using half the tolerance
and divide by the lower bound.
