---
name: theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_proof
desc: |
  Proof of the two clauses: an explicit primitive word of 6,843,900
  letters in the narrow window whose longest repeat is below the binary
  length of its largest state and whose reduced denominator is below
  n/25 - 4 log2(2n) bits, and an infinite family of such words whose
  denominators keep the cyclotomic factor of full order and have
  log2 q = o(n). The setting, the word, its repeats, its height, the
  cancellation by four periods, the family, the checks and what the
  argument uses.
tags: []
sources: []
created: 2026-12-01T02:29:31Z
updated: 2026-12-01T02:29:31Z
---

# theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_proof

[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|..]]

This page holds the argument for
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520]].
It is author-recorded. The Setting fixes the objects. Sections 1 to 4
build one word and prove clause (a). Section 5 builds the family and
proves clause (b). Section 6 says what was checked by program and
section 7 what the argument uses and what it does not give.

## Setting

**Words and cycles.** $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for
odd $x$. A word is $w=w_0\cdots w_{n-1}$ with letters 0 and 1; it has
$K$ ones, at the positions $j_0<\cdots<j_{K-1}$. Put

$$
\Delta=2^n-3^K,\qquad \rho(w)=\sum_{r<K}3^{K-1-r}2^{j_r} .
$$

When $\Delta>0$, the rational $x_0=\rho(w)/\Delta$ is the one number
whose first $n$ steps, taking $x\mapsto(3x+1)/2$ at the letters 1 and
$x\mapsto x/2$ at the letters 0, return to it. Write $x_s$ for its
state after $s$ steps, so $x_s=\rho(\sigma^sw)/\Delta$ with $\sigma$
the rotation of the word. All $x_s$ are positive and have the same
denominator in lowest terms, $q(w)=\Delta/\gcd(\Delta,\rho(w))$,
which is odd and prime to 3. The integers $X_s=q(w)x_s$ form a cycle of
the map $x\mapsto x/2$, $x\mapsto(3x+q)/2$, with $w$ as its word of
parities. A cycle of $T$ in the positive integers is the case $q(w)=1$.

**Three conditions on a word.**

- $w$ is **primitive** when no rotation by $0<s<n$ fixes it.
- $w$ is **in the window** when $0<n-K\log_23<1/4$, that is,
  $3^K<2^n$ and $2^{4n}<2\cdot3^{4K}$.
- $\ell_{\rm rep}(w)$ is the greatest $\ell$ for which two different
  cyclic positions of $w$ begin with the same $\ell$ letters, and
  $x_{\max}(w)=\max_sx_s$. The word is **saturated** when
  $\ell_{\rm rep}(w)\le\log_2x_{\max}(w)$.

[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 shows that the word of a cycle of $T$ in the positive integers is saturated]]:
for $q(w)=1$ it gives $2^{\ell_{\rm rep}}<x_{\max}$. So a lower
bound for $q(w)$ on every saturated primitive word in the window that
exceeded 1 would exclude the cycles of $T$ whose words lie in the
window. This page shows that no such bound can be linear in $n$.

**Theorem.** (a) The word $w$ of section 1 has $n=6\,843\,900$ letters
and $K=4\,318\,020$ ones. It is primitive, in the window and saturated,
with

$$
\ell_{\rm rep}(w)=3275,\qquad 2^{5941}\le x_{\max}(w)<2^{5942},\qquad
2^{260717}\le q(w)<2^{260718},
$$

so $\log_2q(w)<n/25-4\log_2(2n)$.

(b) For every $j\ge3$, with $G$ the product of the first $j$ odd
primes, and every pair $(b,k)$ that meets condition (1) of section 5,
the word of section 5 has $n=bG$ letters and $K=kG$ ones, is
primitive, in the window and saturated, and has $q(w)>1$ and

$$
\frac{\log_2q(w)}n<\Bigl(1+\frac1b\Bigr)\frac{\varphi(G)}G+\frac{\sum_{p\mid G}p}G .
$$

Such pairs exist for every $j$, and the right side tends to 0 as
$j\to\infty$. So for every $c>0$ and every $C$, some saturated
primitive word in the window has $\log_2q(w)<cn-C\log_2(2n)$.
Moreover $q(w)$ does not divide the least common multiple of the
numbers $2^{bd}-3^{kd}$ over the proper divisors $d$ of $G$.

**Notation of the proof.** A word is cut into blocks of $b$ letters with
$k$ ones each; $X=2^b$, $Y=3^k$ and $F_d=X^d-Y^d$. The numerator of a
block, $\rho(\text{block})$, is formed as above from the letters of
the block alone.

## 1. The finite word

Take $b=16295,\ k=10281,\ S=b/5=3259,\ G=420$. Concatenate blocks numbered $t=0,\ldots,G-1$. Each block has five consecutive packets numbered $j=0,\ldots,4$, each of length $S$. All binary fields below are most significant bit first, padded on the left with zeros to their specified width.

1. Form the phase field by concatenating $t\bmod 3,\,t\bmod 4,\,t\bmod 5,\,t\bmod 7$ in widths $2,2,3,3$. Reverse this ten-bit field if $j=1$ or $3$. Prepend the three-bit binary expansion of $j$.
2. Replace every data bit $0$ by **01** and $1$ by **10**. Prepend **0011110111100** and append **00**. Call the result the label. Each label has length 41 and contains 21 ones.
3. After each label put a filler of length $S-41=3218$, consisting of ones followed by zeros. In each block put $k-5\cdot21=10176$ filler ones into the five fillers from left to right, filling each before starting the next. Thus their five one-counts are $3218,3218,3218,522,0$.

This fixes every letter, including the cut at the beginning of block zero. In particular $n=bG$ and $K=kG$. Write $X=2^b,\ Y=3^k$. The small integer checks

$$
Y<X,\qquad 2500X<2501Y,\qquad 2501^{1680}<2\cdot2500^{1680}
$$

give $1<(X/Y)^{4G}<2$. So the word is in the window. The evidence also tests $3^K<2^n$ and $2^{4n}<2\cdot3^{4K}$ directly.

## 2. Least period and exact repeat length

The marker **01111011110** occurs once per packet, starting at its second bit. Indeed it consists of two maximal one-runs of length four separated by exactly one zero, with a zero on either exterior side. The encoded pairs have one-runs of length at most two. A filler has a single possible one-run, separated from other one-runs by at least two zeros on each side. These facts include the join of the last and first packets. The only such pair of runs is in the specified prefix.

Consider a shift by $s$ with $0<s<n$. A matching factor for a shift not divisible by $S$ cannot contain a whole marker. Marker starts are spaced $S$ apart, so its length is at most $S+9$. For a packet-aligned shift use the following direct bound. Suppose every packet has a data field of $h$ encoded bits at a fixed offset, and in each packet at least one bit of this field changes under the shift. Choose one differing pair per packet. Both letters in the pair disagree. Successive chosen pair starts are at most $S+2(h-1)$ apart, so at most $S+2h-4$ consecutive letters can agree.

* If $S\mid s$ and $b\nmid s$, the packet index changes in every packet. Take $h=3$.
* If $b\mid s$, the two block indices differ modulo $G$. Their phase fields differ by the Chinese remainder theorem. Their packet index and reading direction agree. Take $h=10$.

Every nonidentity shift therefore disagrees somewhere, and every common factor has length at most $S+16=3275$. To attain this length compare blocks $0$ and $120$. Their residues agree modulo $3,4,5$ and are $0,1$ modulo $7$. Their phase fields differ only in the last bit before reversal. In packet $1$ this is the first encoded phase pair, and in packet $2$ it is the last. All letters strictly between these two differing pairs agree. Their number is $S+2(10-1)-2=3275$. This proves both primitivity and the asserted equality.

## 3. Height

Use the positive rational cycle $x_s$ of the Setting. In the first three packets every filler is all ones. Write $z=41-21=20$, the number of zeros per label. The first $3S$ letters contain $H=3(S-z)$ ones. The first odd branch is at index 2 and gives $x_3>1/2$. From there on, each step multiplies the state by at least $3/2$ on an odd branch and by $1/2$ on an even branch. Hence

$$
x_{\max}\ \ge x_{3S}>\frac{3^{H-1}}{2^{3S-2}}
>2^{(3/2)S-(9/2)z+1/2}=2^{4799}.
$$

The strict second bound uses $3^2>2^3$. Since $4799>3275$, the word is saturated; this needs no computed maximum.

## 4. The small denominator

Let $f(t)=\rho(\text{block }t)$. For an encoded pair starting at position $u$ in a block, the number $a$ of ones after the pair is fixed. Its contribution to $f$ is $2^{u+1}3^a$ for **01** and $2^u3^a$ for **10**. Every other pair has fixed weight one, and all nondata letters have fixed positions and contributions. Thus $f$ is a constant plus a sum of integer multiples of individual phase bits. In particular it is a sum of integer-valued functions with periods $3,4,5,7$. The reversal only changes their fixed coefficients in the odd-numbered packets.

For a forcing function $v(t)$ of period $d\mid G$, the recurrence $Xy_{t+1}=Yy_t+v(t)$ has a $d$-periodic solution whose starting value is

$$
\frac{\sum_{t=0}^{d-1} X^tY^{d-1-t}v(t)}{F_d},
\qquad F_d=X^d-Y^d .
$$

This follows by composing the $d$ affine maps. Sum the solutions over the components of $f$. The sum solves the recurrence for the block boundaries, and its $G$-periodic solution is unique since $X^G>Y^G$. Thus the reduced denominator of $x_0=\rho(w)/(2^n-3^K)$ divides $\operatorname{lcm}_{d=3,4,5,7}F_d$. This is the cancellation of
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143]],
which has it for sparse decorations. Here the labels use it at every packet.

Since $F_1\mid F_d$ and $F_d/F_1\le dX^{d-1}$, this gives

$$
q(w)\le F_1\prod_{d=3,4,5,7}\frac{F_d}{F_1}
<420X^{16}<2^{260729}.
$$

The sum of the four exponents $d-1$ is 15. Also $n/25=273756$ and $2n<2^{24}$, so $n/25-4\log_2(2n)>273660$. This proves $\log_2q(w)<n/25-4\log_2(2n)$. The evidence finds $q(w)=\operatorname{lcm}(F_3,F_4,F_5,F_7)$ exactly.

## 5. A family retaining the cyclotomic factor of full order

Let $p_1,\ldots,p_j$ be the first $j\ge3$ odd primes, and put $G=\prod_i p_i$. Use the five-packet format of Section 1. The phase field is now the list of all $t\bmod p_i$, in order, with widths $\lceil\log_2 p_i\rceil$. Write $m$ for their total width, $D=3+m$, $\tau=15+2D$ for the label length, $s_1=8+D$ for its weight, and $z=7+D$ for its zero-count.

Define $\epsilon_p(t)$ to be $1$ at $t=0\bmod p$, $-1$ at $t=1\bmod p$, and zero elsewhere. Put $\chi(t)=\prod_{p\mid G}\epsilon_p(t)$. In **packet 4 only**, immediately after the label, insert **00**, one five-letter word from the table, and **00**.

| $\chi(t)$ | Word | Weight | Numerator |
| ---: | --- | ---: | ---: |
| $-1$ | **01100** | 2 | $3\cdot2+4=10$ |
| $0$ | **10001** | 2 | $3+16=19$ |
| $1$ | **00101** | 2 | $3\cdot4+16=28$ |

Choose coprime integers $b=5S,k$ satisfying

$$
 S\ge8\tau,\qquad 3S\le k\le10S/3,\qquad
 0<8G(2^b-3^k)<3^k. \tag{1}
$$

Here is an exact choice rule. Follow upper convergents $u/v$ to $\theta=\log_2 3$, with preceding lower convergent $u'/v'$. If $5\mid u$, try $(b,k)=(u,v)$. Otherwise choose $a\in\{1,\ldots,5\}$ with $au\equiv u'\pmod5$, and try $(b,k)=(au-u',av-v')$. Stop at the first pair satisfying (1). The determinant of consecutive convergents has absolute value one, hence each proposed pair is coprime. In the second case $b-k\theta=a(u-v\theta)+(v'\theta-u')>0$ tends to zero, as does the upper error in the first case. The denominators of the proposed pairs tend to infinity by irrationality. Thus $2^b/3^k\to1$ from above. Since $3/2<\theta<5/3$, all conditions eventually hold. Equivalently one can enumerate coprime pairs meeting (1). For $G=105$ the rule above first admits $(b,k)=(48400,30537)$; an enumeration of upper mediants first admits $(5755,3631)$, the member that the evidence checks. Both meet (1).

Set $X=2^b,\ Y=3^k,\ n=bG,\ K=kG$. Each packet still has length $S$. Fill the remaining places of the five packets, from left to right as in Section 1, with a total of $k-5s_1-2$ filler ones. This number is at least $3(S-\tau)$, since $3\tau-5s_1-2=D+3>0$. The remaining places suffice, since $k\le 10S/3\le5S-5z-7$ by (1). The first three fillers are all ones. Also

$$
 1<(X/Y)^{4G}<\left(1+\frac1{8G}\right)^{4G}
 \le\sum_{i=0}^{4G}2^{-i}<2 .
$$

So the word is in the window.

The inserted word has no one-run longer than two, and its guards isolate it. Sections 2 and 3 apply with phase width $m$. For equality in the repeat bound, compare two blocks whose residues are all zero in the first block and differ only by changing the last residue to one in the second. This changes the last phase bit. Packets 1 and 2 realize the full gap because the ternary choice is in packet 4. As $2m-4>9$, one obtains

$$
 \ell_{\rm rep}=S+2m-4,\qquad
 \log_2 x_{\max}>\tfrac32S-\tfrac92z+\tfrac12>S+2m-4 .
$$

The final inequality follows from $S\ge8(15+2D)$, $z=7+D$, and $m=D-3$. In particular every word is primitive and saturated.

**The upper bound.** Let $f(t)$ be the block numerator. The residue fields give a constant plus a sum of functions of the individual prime periods, as in Section 4. At the ternary slot, with fixed start $u$ and $a$ ones after the slot, the contribution is $2^u3^a(19+9\chi(t))$. Thus the only further term in $f(t)$ is $c\chi(t)$ with $c=9\cdot2^u3^a$.

For $d\mid G$ put $F_d=X^d-Y^d$ and set $H=\Phi_G(X,Y)$, the homogeneous cyclotomic factor. Let $P_\chi(T)=\sum_{t<G}\chi(t)T^t$. If $\zeta^G=1$ has proper order $d\mid G$, choose $p\mid G/d$. In the Chinese remainder coordinates, changing only $t\bmod p$ leaves $t\bmod d$, and hence $\zeta^t$, fixed. Summing $\epsilon_p$ over this coordinate gives zero. Therefore $(T^G-1)/\Phi_G(T)$ divides $P_\chi(T)$ in $\mathbb Z[T]$. Homogenizing to degree $G-1$ shows $F_G/H\mid Y^{G-1}P_\chi(X/Y)$. The $\chi$ term contributes a fraction with denominator dividing $H$. Applying Section 4 to the other terms gives

$$
 q\mid\operatorname{lcm}\bigl(H,\{F_p:p\mid G\}\bigr),\qquad
 \frac{\log_2 q}{n}<\left(1+\frac1b\right)\frac{\varphi(G)}G+
                            \frac{\sum_{p\mid G}p}G . \tag{2}
$$

Indeed $H\le(X+Y)^{\varphi(G)}<(2X)^{\varphi(G)}$, and $F_p<X^p$. The last term in (2) is at most $j/3^{j-1}$. The reciprocal of $\varphi(G)/G=\prod_{p\mid G}(1-1/p)$ is at least the sum of $1/a$ over all odd $a\le p_j$, by the finite Euler product. This odd harmonic sum diverges. Thus $\log_2 q=o(n)$.

**The surviving divisor.** Set $L=\operatorname{lcm}_{d\mid G,\ d<G} F_d$. We prove $q\nmid L$. The modulus $H$ is prime to six because $H\mid F_G$. In $\mathbb Z/H\mathbb Z$ put $Z=XY^{-1}$, so $\Phi_G(Z)=0$ and $Z^G=1$. For each $p\mid G$ let $e_p$ be the Chinese remainder idempotent equal to one modulo $p$ and zero modulo the other primes, represented in $[0,G)$. Expanding a product gives

$$
 P_\chi(T)\equiv\prod_{p\mid G}(1-T^{e_p})\pmod{T^G-1}.
$$

At a primitive $G$-th root $\zeta$, the element $\zeta^{e_p}$ has order $p$. Thus $\Phi_G(T)$ divides $\sum_{i=0}^{p-1}T^{i e_p}$. Evaluating at $Z$, every common divisor of $H$ and $1-Z^{e_p}$ divides $p$. The other components of $f$ have proper periods and their polynomials vanish at primitive $G$-th roots by the geometric sum. Since $c$ and $Y$ are units modulo $H$, the full numerator satisfies

$$
 \rho(w)\equiv cY^{G-1}\prod_{p\mid G}(1-Z^{e_p})\pmod H,\qquad
 \gcd(H,\rho(w))\mid G . \tag{3}
$$

For each $p\mid G$, put $d=G/p$. The integer $H$ divides $F_G/F_d$. Modulo a common divisor of $H$ and $F_d$, this quotient is $p Y^{(p-1)d}$, by its geometric sum and $X^d\equiv Y^d$. Hence $\gcd(H,F_{G/p})\mid p$. Every proper divisor of $G$ divides some $G/p$. Taking least common multiples yields $\gcd(H,L)\mid G$.

Finally $H>G^2$. Indeed for each primitive root $\zeta$,

$$
 |X-Y\zeta|^2=(X-Y)^2+XY|1-\zeta|^2>Y^2|1-\zeta|^2 .
$$

The product gives $H>Y^{\varphi(G)}\Phi_G(1)\ge Y$, since $\Phi_G(1)$ is a positive integer. The bounds $G\le2^m,\ k\ge3S,\ S\ge8\tau$ give $Y>G^2$. If $q\mid L$, the identity $F_G\mid q\rho$ would imply

$$
 H\le\gcd(H,\rho)\gcd(H,q)\le G^2
$$

by (3), a contradiction. This also proves $q>1$.

This divisor test rules out proper-period superposition on every grid of blocks with the same length and odd count, including rotations of the cut. In fact $\gcd(n,K)=G$ by (1). If there are $h>1$ such blocks, then $h\mid G$, and their length and odd count are $bG/h,kG/h$. An integer-valued forcing component of period $d\mid h,\ d<h$, contributes a denominator dividing $F_{dG/h}$ by Section 4. That index is a proper divisor of $G$. A sum of such components would imply $q\mid L$.

Even a proper-period decomposition with nonintegral coefficients is impossible. It would make the integer polynomial of the $h$ actual block numerators vanish at every primitive $h$-th root, by the geometric sum. Then $\Phi_h(X^{G/h},Y^{G/h})$ would divide the rotation numerator. This integer is divisible by $H$, since each primitive $G$-th root raised to $G/h$ has order $h$. But (3) holds in gcd form at every cut. Indeed the one-letter identity $2\rho_{i+1}=3^{w_i}\rho_i+w_i F_G$ preserves the gcd with $H$. Thus the rotated numerator also has gcd at most $G<H$.

## 6. What was checked by program

The [evidence](evidence/_index.md) builds both words from the text of
sections 1 and 5 alone and checks, in exact integer arithmetic:

- for the word of clause (a): $n$, $K$, the window, primitivity,
  $\ell_{\rm rep}=3275$ by ranking every cyclic factor, $q(w)$ by a
  greatest common divisor with the full numerator, the equality
  $q(w)=\operatorname{lcm}(F_3,F_4,F_5,F_7)$, the integer cycle of
  $x\mapsto x/2$, $x\mapsto(3x+q)/2$ letter by letter with its largest
  and least states, and $q^{25}(2n)^{100}<2^n$;
- for the member $G=105$, $(b,k)=(5755,3631)$ of the family: condition
  (1), $n=604\,275$, the window, primitivity,
  $\ell_{\rm rep}=1163=S+2m-4$, $2^{351051}\le q<2^{351052}$, the
  cycle with $2^{2057}\le x_{\max}<2^{2058}$, that $q$ divides
  $\operatorname{lcm}(H,F_3,F_5,F_7)$ and does not divide $L$, that
  $\gcd(H,\rho)=\gcd(H,L)=1$, and $q/\gcd(q,L)=H$.

For this member $\log_2q/n$ is $0.581$, and the bound (2) is $0.600$.
The family falls below a given slope only for large $j$: its rate is
about $\varphi(G)/G$, which tends to 0 like the reciprocal of the
logarithm of the largest prime. The word of clause (a) is the one word
checked here that lies below $n/25$.

## 7. What the argument uses, and what it does not give

**What it uses.** No claim of the corpus is a premise. The cancellation
of section 4 is the mechanism of
[[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143, which has it for sparse decorations on two periods]],
and
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061 has two guarded periodic masks]];
here four periods carry labels in every packet, and section 4 proves
what it needs. The two devices that make the words saturated are the
labels, which bound every repeat by one packet and a few letters, and
the three packets of ones, which raise the height above that length.

**What it does not give.**

- **No word with $q(w)=1$**, and nothing on the cycles of $T$. Every
  word built here has $q(w)>1$.
- **No lower bound for $q(w)$.** Whether $q(w)\ge2$ for every saturated
  primitive word in the window is untouched; so is any bound that grows
  more slowly than every linear function of $n$.
- **Nothing for coprime $n$ and $K$.** Every word of the family has
  $\gcd(n,K)=G$, and the word of clause (a) has $\gcd(n,K)=420$.
- **The divisor property needs the prescribed slot.** Identity (3)
  uses the three five-letter words of the table. Changing one pair of
  letters elsewhere can put a prime factor of $H$ into
  $\gcd(\Delta,\rho)$.
