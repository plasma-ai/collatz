---
name: theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation
desc: "An exact positive rational word with no weighted-pair certificate at any integer exponent, using effective p-adic and real logarithm reductions."
tags: []
sources: []
created: 2026-10-24T11:59:31Z
updated: 2026-10-24T11:59:31Z
---

# theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation

***

All assertions here are author-recorded. The two published logarithm
theorems identified below are external premises. Their applications and
the finite computation give a complete refutation, rather than a bounded
search that leaves exponent tails unexamined.

## The word and normalization

Let $w$ be [the exact word in the evidence input](evidence/assets/word.json).
Put $r_i=\rho(\sigma^i w)$ and $d=2^{485}-3^{306}$. The checker verifies

$$
K=306,\quad A=485,\quad 0<d<3^{306},\quad
\gcd(K,A)=\gcd(r_0,d)=1,
$$

$$
d<r_{\min},\qquad r_{\max}<2^{20}r_{\min},\qquad
r_{\max}<2^{512}. \tag{1}
$$

Coprime totals imply primitivity. The recurrence
$2^{e_i}r_{i+1}=3r_i+d$ computes all rotations exactly. Every $r_i$
is prime to 6, and the $r_i$ are distinct. The rational points are
$x_i=r_i/d$. Their minimum exceeds 3390 and their maximum is less than
$2643190000$; these descriptive bounds are not used in the proof.

For $a,b\in\mathbb Z$ and $\varepsilon\in\{-1,1\}$, set

$$
N=2^{\max(-a,0)}3^{\max(-b,0)}r_i
 -\varepsilon 2^{\max(a,0)}3^{\max(b,0)}r_j.
$$

Let $p_6(n)$ remove every factor of 2 and 3 from $|n|$. Multiplication by
a signed $\{2,3\}$-unit leaves $H(z)=|z||z|_2|z|_3$ unchanged, so

$$
H(x_i-\varepsilon2^a3^b x_j)=p_6(N)/d. \tag{2}
$$

The only zero occurs at $i=j,a=b=0,\varepsilon=1$: valuations first
force $a=b=0$, then positivity and distinctness determine the sign and indices.
If $i=j$ and the expression is nonzero,
its norm is $x_iH(1-\varepsilon2^a3^b)\ge x_i>1$, since a nonzero element of
$\mathbb Z[1/6]$ has norm at least one.

Exchanging $i,j$ and negating $a,b$ preserves the norm. It suffices to
consider $a>0$, with any $b$, and $a=0,b\ge0$. For $\varepsilon=1$ the possibilities are:

- $a=b=0$: ordinary pairs;
- $a>0,b=0$: $N=r_i-2^a r_j$ is odd, so only its 3-part is removed;
- $a=0,b>0$: $N=r_i-3^b r_j$ is a 3-unit, so only its 2-part is removed;
- $a,b>0$: $N=r_i-2^a3^b r_j$ is prime to 6;
- $a>0,b=-t<0$: $N=3^t r_i-2^a r_j$ is prime to 6.

For positive $a,b$, a certificate would force
$2^a3^b<(r_{\max}+d)/r_{\min}<2^{21}$ by (1). Thus $a\le20$
and $b\le13$ suffice. The finite check covers these weights, all ordinary
pairs, $1\le a\le128$ on the 2-axis and $1\le b\le64$ on the 3-axis.
None has norm below one. For $\varepsilon=-1$, if $a,b$ are both
nonzero the cleared numerator is a positive sum, prime to 6 and larger
than $d$. Thus positive sums need only the unweighted pairs and the two
axes. The same finite checks cover them too. The remaining work is to
exclude both signs on the axis tails and differences on the mixed tail.

## One-prime weight tails

Use [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent, Theorem 3]],
with valuation normalized by $v_p(p)=1$. For the 2-axis take
$p=3,\alpha_1=2,\alpha_2=\varepsilon r_i/r_j,b_1=a,b_2=1$; for the 3-axis take
$p=2,\alpha_1=3,\alpha_2=\varepsilon r_i/r_j,b_1=b,b_2=1$. The pairs are distinct.
The numbers are $p$-adic units and multiplicatively independent:
a dependence on the pure power of 2 or 3 would force $r_i/r_j=1$ by
its 2- and 3-valuations. The field and residue degrees are one. The
source's $g$ is 2 at $p=3$ and 1 at $p=2$.

Choose $\log A_1=2$, $\log A_2=512$. These meet the height and local
lower bounds by (1). With $t$ the positive exponent, the source has
$b'=t/512+1/2\le t$. Its prefactor, after multiplying the two heights,
is less than $300000$: at $p=3$ it is less than $72\cdot1024$;
at $p=2$ it is less than $243\cdot1024$, using $\log2>2/3$.
Since $1<\log3<6/5$, its maximum term is at most $\log t+12$.
Consequently

$$
v_p(r_i-\varepsilon q^t r_j)<300000(\log t+12)^2,
\qquad (q,p)=(2,3)\text{ or }(3,2). \tag{3}
$$

In the relevant tails, (1) gives
$|r_i-\varepsilon q^t r_j|/d>2^{t-1}$. A certificate therefore requires
$v_p(r_i-\varepsilon q^t r_j)>(t-1)/2$. This contradicts (3) for every
$t\ge10^{12}$. Indeed $\log(10^{12})<28$ and

$$
(10^{12}-1)/2>300000\cdot40^2;
$$

the function $(t-1)/(\log t+12)^2$ is increasing for $t\ge1$.

The much smaller residual intervals are excluded by exact discrete
logarithms, not by enumerating $10^{12}$ exponents.
If $a\ge129$ on the 2-axis, a certificate needs $v_3(N)\ge80$:
$|N|/d>2^{128}>3^{79}$. The base 2 generates the units modulo $3^{80}$,
with order $2\cdot3^{79}$. Compute $L_i$ such that
$2^{L_i}=r_i\pmod{3^{80}}$ by successive ternary digit lifting.
A possible exponent must satisfy

$$
a\equiv L_i-L_j+\frac{1-\varepsilon}{2}3^{79}\pmod{2\cdot3^{79}}.
$$

No such residue lies in $[129,10^{12})$. The least positive residue
over all ordered pairs is
$288423570416381963281802156098013$.

If $b\ge65$ on the 3-axis, a certificate needs $v_2(N)\ge96$:
$|N|/d>3^{64}>2^{95}$. Every odd unit modulo $2^{96}$ is uniquely
$s_i3^{M_i}$, with $s_i\in\{1,-1\}$ and
$M_i$ modulo $2^{94}$. The sign is determined modulo 8 and the exponent
by successive binary lifting. The signed ratio can be a power of 3 only
when $s_i=\varepsilon s_j$; then

$$
b\equiv M_i-M_j\pmod{2^{94}}.
$$

No such residue lies in $[65,10^{12})$. The least positive residue is
$838166930808399798254387$. Both moduli exceed $10^{12}$, so later
representatives cannot re-enter the intervals. This closes both axes.

The cyclic group assertions also follow directly from
$v_3(2^{2\cdot3^s}-1)=s+1$ and
$v_2(3^{2^s}-1)=s+2$ for $s\ge1$; each lifting step is checked exactly.

## Opposite-sign weights

Suppose $a,t>0$ and $0<|3^t r_i-2^a r_j|<d$. Put

$$
\lambda=a\log2-t\log3-\log(r_i/r_j).
$$

The linear form is nonzero, already by the 2-valuation of the proposed
equality. Since $d<r_i$,

$$
|\lambda|<2\cdot3^{-t},\qquad
|a-t\log_2 3|<21,\qquad a<2t+21. \tag{4}
$$

The first inequality follows from $|\exp(\lambda)-1|<3^{-t}$ and
$t\ge1$; the second uses (1) and the multiplicative interval
$(2/3,4/3)$ for $\exp(\lambda)$.

Apply [[../library/matveev_2000_linear_forms/_index|Matveev, Corollary 2.3, display (2.6)]],
to $(\alpha_1,\alpha_2,\alpha_3)=(2,3,r_i/r_j)$, real logarithms,
degree $D=1$, heights $(A_1,A_2,A_3)=(1,2,512)$, and coefficients
$(a,-t,-1)$. The height requirements, including the $0.16$ floor,
hold. Use the source's allowed $B^*=\max(a,t,1)<2t+21$ and
$C_1(3)\le2^{38}$, so $C_1(3)A_1A_2A_3<10^{15}$. It follows that

$$
\log|\lambda|>-10^{15}(1+\log(2t+21)). \tag{5}
$$

Equations (4) and (5) require
$t-1<10^{15}(1+\log(2t+21))$, which fails for $t\ge10^{20}$.
At $10^{20}$, the logarithm is less than 62, giving a strict
contradiction; thereafter the difference increases. Set $M=10^{20}$.

For the finite but enormous interval $t<M$, use an inhomogeneous
approximation reduction. Let $\theta=\log_2 3$, $\mu_{ij}=\log_2(r_i/r_j)$
and choose the exact integers

$$
p=3864812267597295609689840565,\qquad
q=2438425051595107335801557824.
$$

The checker encloses every required logarithm by rational intervals.
Writing $\|z\|$ for distance to the nearest integer, it establishes
simultaneously for every $i\ne j$ that

$$
\eta_{ij}=\|q\mu_{ij}\|-M|q\theta-p|
>\frac{2727257}{100000000000}>0,\qquad
3^{68}\eta_{ij}>3q. \tag{6}
$$

For a certificate, (4) and $\log2>2/3$ give
$|a-t\theta-\mu_{ij}|<3\cdot3^{-t}$. Multiplication by $q$,
with $qa-tp$ an integer, gives

$$
\|q\mu_{ij}\|\le3q\,3^{-t}+t|q\theta-p|.
$$

This contradicts (6) for $68\le t<M$. Thus $t\le67$, and (4)
leaves $a\le2t+21$ as a harmless inclusive bound. Every pair and
every weight in this final finite range has $|3^t r_i-2^a r_j|\ge d$.
For each weight, the checker finds the minimum distance between two sorted
scaled numerator lists; moving the pointer of the smaller entry cannot
skip a closer pair. This is an exact complete comparison.

## Logarithm intervals and boundary

All real computations in (6) use rational intervals. Scale by
$Q=10^{100}$. For $0\le u/v\le1/3$, sum the first 128 terms of
$2\operatorname{atanh}(u/v)$, rounding each term down to a multiple of
$1/Q$. The accumulated rounding is less than $128/Q$ and the remaining
tail is less than $1/Q$. The upper endpoint is the lower endpoint plus
$129/Q$. Reduce $n$ to $n/2^{\lfloor\log_2n\rfloor}\in[1,2)$ to
enclose $\log n$ and use interval division for base-2 logarithms.
The convergence bound follows from $3^{257}>3Q$. No floating-point
approximation decides a sign or an exclusion.

Finally, zero-based positions $169,170$ have $e_{169}=1$ and

$$
3r_{169}-2r_{170}=-d.
$$

Thus $(i,j,a,b)=(169,170,1,-1)$ has norm exactly one. The infimum over
all nonzero weighted differences is one and is attained. The free anchor
$x_i+1$ also gives no certificate on this word.

## Controls and scope

For an integer orbit every such nonzero difference lies in
$\mathbb Z[1/6]$, so its norm is at least one. This argument preserves
the negative $3x+1$ and positive $3x-1$ controls. The same argument with
$\{2,5\}$ preserves the $5x+1$ controls. The negative $3x+1$ and
positive $3x-1$ words lie in negative conductor cells; the $5x+1$ words
use a different multiplier. The present counterexample satisfies the
positive-cell multiplier-3 hypotheses but is rational, not integral.

The refutation excludes a universal two-point supplier with either sign,
including any nonzero S-unit multiple of one of these expressions. It does not exclude
longer linear combinations, arithmetic operations available only under
full integer solutionhood, or a theorem confined to a smaller class of words.

A concrete positive-combination repair succeeds on this very word:

$$
0<2r_{170}+r_{167}+r_{189}<34992d,\qquad
34992=2^4 3^7\mid 2r_{170}+r_{167}+r_{189}.
$$

Thus $H(2x_{170}+x_{167}+x_{189})<1$. The checker verifies both
divisibility and the strict bound. This is a four-term positive sum with
one index repeated, and lies outside the refuted two-point family.

**Source read scope.** Bugeaud–Laurent's Theorem 3 and its parameter
definitions are read from the held author-copy transcription, with the
statement and height conventions checked against PDF page 4. Matveev's
Corollary 2.3 and the height conventions are checked against printed page
1219 of the English translation (PDF page 3), with the coefficient
definitions read in the transcription. Their published proofs are not
reconstructed or independently verified here.
