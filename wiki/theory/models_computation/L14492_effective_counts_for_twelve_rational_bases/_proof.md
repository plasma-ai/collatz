---
name: theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/_proof
desc: |
  Separate selected blocks in frequency and count their
  additive energies by a finite carry graph. An independent
  terminal piece supplies a second moment. Keep the constants
  uniform in the translation and the length.
tags: []
sources: []
created: 2026-12-23T06:28:49Z
updated: 2026-12-23T06:28:49Z
---

# theory/models_computation/L14492_effective_counts_for_twelve_rational_bases/_proof

***

We prove the [twelve bounds](_index.md) together.

## 1. Statement

For the coprime integers $p,q$ in one row below put

$$
 \beta=p/q,\qquad \alpha=\log_q p,\qquad
 \theta=\log_q\beta=\alpha-1,\qquad
 \rho=\theta/\alpha,\qquad B=\frac{p}{p-q}.
$$

Given real $A\ge0$ and $X\ge1$, set $h=\lceil\log_q X\rceil$,
$H=\lceil4/c\rceil$ and

$$
 M=\begin{cases}
 0 & h<H,\\
 \lfloor ch\rfloor-2 & h\ge H,
 \end{cases}
 \qquad N=h+M.
$$

**Theorem.** The positive reals $\xi\in[A,A+X)$ satisfying

$$
 0\le\{\beta^i\xi\}<1/q\qquad(0\le i\le N)
$$

occupy at most $C X^{\theta-\delta}$ distinct integer parts.
If the inequalities hold for all $i\ge0$, the bound counts the
reals themselves.

| $p/q$ | $10^6 c$ | $H$ | $10^7\delta$ | $C$ |
| --- | --- | --- | --- | --- |
| $3/2$ | 75109 | 54 | 72488 | 180000 |
| $4/3$ | 118621 | 34 | 59302 | 90000 |
| $5/4$ | 75264 | 54 | 31844 | 340000 |
| $5/3$ | 200645 | 20 | 39848 | 20000 |
| $7/4$ | 176464 | 23 | 36905 | 10000 |
| $6/5$ | 53899 | 75 | 15263 | 1720000 |
| $7/5$ | 96212 | 42 | 39786 | 110000 |
| $8/5$ | 131188 | 31 | 48176 | 20000 |
| $9/5$ | 161062 | 25 | 33267 | 10000 |
| $9/4$ | 75109 | 54 | 15783 | 30000 |
| $11/5$ | 58242 | 69 | 21364 | 120000 |
| $12/5$ | 67748 | 60 | 14265 | 20000 |

In particular the bound at $3/2$ is
$180000 X^{\log_2(3/2)-0.0072488}$. Longer tests can only reduce
the count. The bounds leave existence open.

We use a nonnegative kernel to count words. Before taking Fourier
coefficients, we allow each piece of a word to be chosen independently.
This lets us bound the number of choices in the gaps by the exact
growth rate $\beta$ and use just one finite energy estimate per base.

## 2. Greedy words and possible floors

Write $\beta^i\xi=g_i+y_i/q$ with $g_i$ integral and $0\le y_i<1$.
Success at two consecutive dates gives

$$
 w_i=qg_{i+1}-pg_i=\lfloor\beta y_i\rfloor,\qquad
 y_{i+1}=\beta y_i-w_i.
$$

The digits lie in $\{0,\ldots,D\}$ with $D=\lfloor\beta\rfloor<q$.
Since $w_i\equiv-pg_i\pmod q$, the floor $g_i$ determines $w_i$
and $g_{i+1}$. Two infinite survivors with the same initial floor
therefore differ by less than $\beta^{-i}/q$ for every $i$ and coincide.
For a length-$n$ word put

$$
 C_n(w)=\sum_{i=0}^{n-1}p^{n-1-i}q^i w_i.
$$

Telescoping gives $C_n(w)=q^n g_n-p^n g_0$. Thus the word determines
$g_0$ modulo $q^n$.

Use the greedy recursion from $x_0=1$ to define
$d_s=\lfloor\beta x_s\rfloor$ and $x_{s+1}=\beta x_s-d_s$.
For $s>0$, $q^s x_s$ is an integer congruent to $p^s$ modulo $q$,
so $0<x_s<1$. Write $d[:s]=d_0\cdots d_{s-1}$.
Let $\mathcal W_n$ consist of the words for which every consecutive
factor of length $l$ is lexicographically at most $d[:l]$, for every
$1\le l\le n$. Include the empty word at length zero. Every factor
of a surviving code satisfies these tests. Indeed it begins at a
value $y_i<1$, and as long as digits agree, each iteration multiplies
the difference of the two values by $\beta$. The same comparison with
$x_s$ shows that each shift of $d$ is at most $d$.

For the word count use states $s\ge0$ starting at zero. The digit
$d_s$ advances to $s+1$ and each digit $0\le a<d_s$ returns to zero.
The current state $s$ records a suffix $d[:s]$. Hence the factor test
of length $s+1$ allows the next digit of any word of $\mathcal W_n$.
Conversely, each factor read from any state follows a shift of $d$
until it ends or uses a digit smaller than that shift, so passes the test.
Let $T$ count edges from row to column. Then $Tx=\beta x$ since
$d_s x_0+x_{s+1}=\beta x_s$. In particular $(T^j)_{00}\le\beta^j$.
Every path ending at $s$ has a forced suffix of $s$ advances from
zero. Thus

$$
 |\mathcal W_n|\le\sum_{s=0}^n\beta^{n-s}\le B\beta^n.
 \tag{1}
$$

Possible floors lie in $\lfloor A\rfloor+[0,q^h]$. Set aside its
last integer. On the remaining $q^h$ consecutive integers each
length-$h$ word fixes at most one floor. The direct bound is
$1+B\beta^h$, including $h=0$.

## 3. A finite energy bound for each language

Write $e(z)=\exp(2\pi i z)$ and for any set $\mathcal A$ of
length-$l$ words put

$$
 f_{\mathcal A}(z)=\sum_{u\in\mathcal A}e(z C_l(u)),\qquad
 E_{2J}(\mathcal A)=\int_0^1 |f_{\mathcal A}(z)|^{2J}\,dz.
$$

By orthogonality, $E_{2J}$ counts ordered pairs of ordered $J$-tuples
of words with equal sums of $C_l$. It increases under inclusion.
The estimate we need for every $l\ge0$ is

$$
 E_{2J}(\mathcal W_l)\le W\Lambda^l .
 \tag{2}
$$

The following table specifies the automaton size $m$, the energy
order $2J$, the witness length $n_z$, the integer $P=10^8\Lambda$
and the minimum $m_0$ over the coordinates with carry zero. The last
column $R$ will be used in the sampling estimate.

| $p/q$ | $m$ | $J$ | $n_z$ | $P$ | $m_0$ | $W$ | $R$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $3/2$ | 14 | 3 | 470680 | 484567770 | 3026483 | 3305 | 1233 |
| $4/3$ | 16 | 2 | 9316 | 191382476 | 15169751 | 660 | 643 |
| $5/4$ | 16 | 2 | 9316 | 164430693 | 307694556 | 33 | 181 |
| $5/3$ | 12 | 2 | 3081 | 342475345 | 47844238 | 210 | 316 |
| $7/4$ | 12 | 2 | 3081 | 394145681 | 163316358 | 62 | 196 |
| $6/5$ | 16 | 2 | 9316 | 152932678 | 334193252 | 30 | 208 |
| $7/5$ | 14 | 2 | 5565 | 217740857 | 87048494 | 115 | 331 |
| $8/5$ | 14 | 2 | 5565 | 306493642 | 959499652 | 11 | 95 |
| $9/5$ | 12 | 2 | 3081 | 429703475 | 354158148 | 29 | 149 |
| $9/4$ | 8 | 3 | 7260 | 3271848220 | 18848226 | 531 | 652 |
| $11/5$ | 8 | 3 | 7260 | 2937375542 | 1534904 | 6516 | 2547 |
| $12/5$ | 8 | 3 | 7260 | 4454389177 | 55270282 | 181 | 428 |

### The finite graph

Use states $0,\ldots,m-1$, initially zero and all accepting.
Allow $0\le a\le d_s$ at $s$. The next state is the greatest
$0\le j<m$ for which $d[:j]$ is a suffix of $d[:s]a$.
This tracks the longest matching suffix of length below $m$ in the
whole word read so far. Indeed a nonempty new match comes from a
previous match one digit shorter, and every shorter match is a
suffix of the longest one. At each step the factor comparison of
length $s+1\le m$ allows the next digit of a word in $\mathcal W_l$.
Thus the finite language from zero contains $\mathcal W_l$ even
when $l<m$ or the last test ends at the very last digit.

### Carries

At date $i$ let $\sigma_i$ be the sum of the left $J$ digits minus
the sum of the right $J$ digits. The equal-sum condition is equivalent
to the existence of integer carries

$$
 r_0=r_l=0,\qquad p r_i=\sigma_i+q r_{i+1}
 \quad(0\le i<l).
 \tag{3}
$$

Indeed, starting at the right with $r_l=0$, the remaining equation
at index $i$ is
$$
 \sum_{j<i}p^{i-j}q^j\sigma_j + q^i(\sigma_i+q r_{i+1})=0.
$$
Reduction modulo $p$ gives an integer $r_i$ in (3) by coprimality.
Division by $p$ gives the preceding equation, and at $i=0$ we get
$r_0=0$. Conversely (3) telescopes. The carries are unique.

* In the eight binary rows with $J=2$, $|\sigma_i|\le2<p$.
  Backward induction from $r_l=0$ forces every carry to vanish.
* At $9/4,11/5,12/5$ the digits are $0,1,2$ and $J=3$.
  Now $|\sigma_i|\le6<p$, with the same conclusion.
* At $3/2$ the digits are binary and $J=3$. If
  $|r_{i+1}|\le1$ then $|3r_i|\le3+2<6$,
  so $r_i\in\{-1,0,1\}$. Nonzero carries occur. The triples
  $(10,10,00)$ and $(01,01,01)$ each have sum $6$ at length two
  and give $r_1=-1$. Exchanging the triples gives $r_1=1$.

### Ordering and checking the witnesses

List the $u=\binom{m+J-1}{J}$ nondecreasing $J$-tuples of graph
states in lexicographic order. Within each side of an ordered
pair, sort its current states to obtain tuples $U,V$. Identify
$(r,U,V)$ with $(-r,V,U)$. List the representatives in this order.

1. For $r=0$ take $U\le V$ in lexicographic order of $(U,V)$,
   with $U$ the outer index. There are $u(u+1)/2$ such entries.
2. Only at $3/2$, append $r=1$ with every ordered pair $(U,V)$,
   again in lexicographic order. A negative carry is stored here
   with its sides exchanged. This adds $u^2$ entries to the first
   $157080$.

For the matrix $F$ on representatives, begin at $(r,U,V)$ and
enumerate all ordered choices of the $2J$ allowed digits, one per
coordinate. Compute $\sigma$ and set $r'=(pr-\sigma)/q$.
Discard a choice unless $r'$ is an integer in the allowed carry set.
Advance the graph states, sort the two tuples separately and take
the representative at $r'$. Add one to this destination in the
current row for each choice, even if several choices agree there.
Permuting the coordinates on either side permutes the labeled choices
and preserves their destination classes. Exchanging sides and
negating the carry does the same. Thus row counts into classes are
independent of the representative. Starting at the first entry
$o=(0,(0,\ldots,0),(0,\ldots,0))$, the energy for the finite
language is exactly $(F^l\mathbf 1_{r=0})_o$ by (3) and determinism.

Use the [integer witnesses](evidence/_index.md) in the zlib files named `e4_p_q_Mm.bin.z`, `e6z_p_q_Mm.bin.z`
and `e6c_p_q_Mm.bin.z` with $p,q,m$ replaced by their decimal
values. These correspond respectively to the three cases above,
with kinds $1,2,3$. Require the eight initial bytes `MHLEFF01`
after decompression. The remaining data are unsigned 64-bit
little-endian integers, beginning with
$(\mathrm{kind},p,q,m,P,10^8,n_z)$ and followed by exactly $n_z$
entries of a column $z$ in the stated order.

The finite tests are positivity of every coordinate, the listed
minimum $m_0$ on the first $u(u+1)/2$ coordinates, and

$$
 z_o=\begin{cases}10000305700 & p/q=3/2,\\
                    10000000000 & \text{otherwise},\end{cases}
 \qquad W=\lceil z_o/m_0\rceil,\qquad 10^8 Fz\le Pz.
 \tag{4}
$$

Check the last inequality in integers in every row by summing
the destination values over the retained digit choices. Since
$\mathbf 1_{r=0}\le z/m_0$ and $F$ is nonnegative, (4) gives
$(F^l\mathbf 1_{r=0})_o\le\Lambda^l z_o/m_0$. Inclusion of
languages proves (2).

## 4. Counting with independent pieces

Assume $h\ge H$ and put
$$
 Q=q^M,\qquad L=\lceil\log_p(2Q)\rceil,\qquad
 \Delta=\frac{1}{4(p+q)Q}.
$$
Here $M\ge2$, $q^h\ge4(p+q)$ and $2Q>p$. These conditions hold at
$H$ in every row and persist by monotonicity. Thus $L\ge2$ and
$2Q\le p^L<2pQ$.

Let $\mathcal L$ be any set of length-$N$ words containing all the
surviving codes. For modular inverses use the denominator displayed
in the phase. Put
$$
 S(k)=\sum_{w\in\mathcal L}e\left(\frac{-k p^{-N}C_N(w)}{q^N}\right).
$$
The floor count is at most
$$
 1+\frac{\pi^2}{4Q}
 \left(|\mathcal L|+\sum_{0<|k|<Q}|S(k)|\right).
 \tag{5}
$$
Indeed, after setting aside the last possible floor as in §2,
each remaining occupied floor gives a distinct word. Subtract
$\lfloor A\rfloor+(q^h-1)/2$ from its residue $-p^{-N}C_N(w)$
and divide by $q^N$. The resulting point has circular distance
at most $1/(2Q)$ from zero. On this arc the Fejér kernel
$$
 K_Q(z)=Q^{-1}\left|\sum_{j=0}^{Q-1}e(jz)\right|^2
       =\sum_{|k|<Q}(1-|k|/Q)e(kz)
$$
is at least $4Q/\pi^2$ by the sine quotient and continuity at
zero. Nonnegativity allows us to sum over all of $\mathcal L$
before expansion. The translation has modulus-one phase and the
Fourier weights are at most one, giving (5).

A block of length $l$ starting at $t$ contributes
$p^{N-t-l}q^t C_l$ to $C_N$. Its phase thus uses the argument
$$
 a_{t,l}(k)=-k p^{-(t+l)}/q^{N-t}\pmod 1.
$$
We will take $J$ disjoint blocks of length $L$ in $[0,h)$
starting with one at zero. Include a gap after each block up to
the next block or $h$, allowing empty gaps. The terminal piece
has length $M$ and starts at $h$. For each of these $2J+1$ pieces
of length $l$ take the entire set $\mathcal W_l$ independently.
Their Cartesian product, concatenated in order, contains every
surviving code by the factor tests. Use this product as
$\mathcal L$ in (5). The sum $S(k)$ now factors exactly into
the functions $f_{\mathcal W_l}(a_{t,l}(k))$ over the pieces.
In particular (1) gives
$$
 Q^{-1}|\mathcal L|\le B^{2J+1}q^{h\theta-M(1-\theta)}.
 \tag{6}
$$

## 5. Placing the blocks

Write $w=\rho^{J-1}$ and $D_*=2-w-\rho w$. The two scalar tests
for placement, verified in Section 7, are
$$
 0<cD_*<w,\qquad
 2D_*>(\alpha-\theta w)(1+\log_p2).
 \tag{7}
$$
For $0\le t\le h-2$ call the shift bad if some integers satisfy
$$
 p^{t+L}u-q^{N-t}v=k,\qquad
 0<|k|<2Q,\qquad |u|<\Delta q^{N-t}.
 \tag{8}
$$
Otherwise the shift is good. At a good shift the points
$a_{t,L}(k)$ for $0<|k|<Q$ are pairwise at circular distance
at least $\Delta$, since a closer pair would furnish (8) by
subtracting their frequency indices and choosing a least absolute
residue.

Neither $u$ nor $v$ can vanish in (8), since $q^{N-t}>2Q$
and $p^{t+L}\ge2Q$. Also
$$
 |v|<\Delta p^{t+L}+2q^{t-h}\le2\Delta p^{t+L}.
$$
The last step uses $q^h\ge4(p+q)$, $q^t\le p^t$ and $p^L\ge2Q$.
At zero this gives $|v|<p/(p+q)<1$, so zero is good.

For adjacent bad shifts $t,t+1$ take witnesses with subscripts
$1,2$. Elimination gives
$$
 p^{t+L}|u_1v_2-pq u_2v_1|
 =|k_1v_2-qk_2v_1|
 <4Q\Delta(p+q)p^{t+L}=p^{t+L}.
$$
Thus the integer determinant vanishes. In a run of $b\ge1$ bad
shifts from $s$, multiply these identities and cancel nonzero
intermediate entries. This gives
$u_1v_b=(pq)^{b-1}u_bv_1$. Multiplying the last equation (8)
by $u_1$ then shows $p^{b-1}\mid u_1 k_b$, also for composite $p$.
Consequently
$$
 p^{b-1}\le |u_1k_b|<2Q\Delta q^{N-s}
 =\frac{q^{N-s}}{2(p+q)},\qquad b<\frac{N-s}{\alpha}.
 \tag{9}
$$

Take $t_0=0$ and seek each next good start at or after $t_i+L$.
The lower bounds on the remaining lengths $N-t_i$ will be
$$
 \psi_i=\rho^i N-\theta(1-\rho^i)L,\qquad
 \psi_{i+1}=\rho(\psi_i-L).
$$
These decrease with $i$. Since $M\le ch-2$ and
$L<M/\alpha+1+\log_p2$, (7) gives
$$
 \begin{aligned}
 \psi_{J-1}-M-L
 &=wh-(1-w)M-(\alpha-\theta w)L\\
 &>wh-D_*M-(\alpha-\theta w)(1+\log_p2)>0 .
 \end{aligned}
$$
Initially $N-t_0=\psi_0$. If $i<J-1$ and $N-t_i\ge\psi_i$,
then $s=t_i+L$ satisfies $\rho(N-s)\ge\psi_{i+1}>M+L$.
In particular $s\le h-2$. Skipping an initial run of bad shifts
from $s$ leaves at least $\rho(N-s)$ positions by (9) and
$\rho=1-1/\alpha$. The run cannot exhaust the shifts through
$h-2$, since that would leave only $M+1$ positions. The next good
start exists and preserves the claimed bound on remaining length.
This proves that all $J$ blocks fit inside $[0,h)$.

## 6. Sampling the moments

For a good shift $t$ and $S_*=4(p+q)+2\pi Jp$ we have
$$
 \sum_{0<|k|<Q}|f_{\mathcal W_L}(a_{t,L}(k))|^{2J}
 \le S_* Q E_{2J}(\mathcal W_L).
 \tag{10}
$$
To see this, let $P_0(z)=\sum_{n=0}^d b_n e(nz)$ and
$U(z)=e(-dz/2)P_0(z)$. Orthogonality on a unit interval gives
$\|U'\|_2\le\pi d\|P_0\|_2$ because the shifted frequencies have
absolute value at most $d/2$. On the arc $I$ of length $\Delta$
centered at a sample $a$,
$$
 |U(a)|^2\le\Delta^{-1}\int_I |U|^2+\int_I |UU'|.
$$
Indeed average the bound on the difference of squared moduli
obtained by integrating $2|UU'|$ between $a$ and a variable
point of $I$. Each point on either half appears with weight at
most $1/2$. The arcs have disjoint interiors and the absolute
values are periodic. Summing and applying Cauchy-Schwarz gives
the factor $\Delta^{-1}+\pi d$ times $\|P_0\|_2^2$.
Take $P_0=f_{\mathcal W_L}^J$. Since $D\le p-q$,
$$
 0\le C_L\le D\frac{p^L-q^L}{p-q}<p^L<2pQ,
$$
so $d<2JpQ$. This proves (10).

For the terminal piece we have
$$
 \sum_{0<|k|<Q}|f_{\mathcal W_M}(-k p^{-N}/Q)|^2
 \le2Q|\mathcal W_M|.
 \tag{11}
$$
Indeed $C_M$ modulo $Q$ determines the first digit by reduction
modulo $q$, since $p$ is a unit there and $D<q$. Subtract its
contribution and divide by $q$ to recover the remaining digits
recursively. Thus these residues are distinct. Each nonzero
frequency modulo $Q$ occurs twice, so (11) follows from finite
orthogonality.

The gaps have total length $h-JL$ and their factors cost at most
$B^J\beta^{h-JL}$ by (1). Apply Hölder over $0<|k|<Q$ with
exponent $2J$ for each of the $J$ selected blocks and exponent
two for the terminal piece. By (1), (2), (10) and (11),
$$
 \begin{aligned}
 Q^{-1}\sum_{0<|k|<Q}|S(k)|
 &\le B^J\beta^{h-JL}
        (S_* W\Lambda^L)^{1/2}(2B\beta^M)^{1/2}\\
 &\le B^J R q^{h\theta-GM},
 \end{aligned}
 \tag{12}
$$
where
$$
 E=J\theta-\tfrac12\log_q\Lambda,\qquad
 G=E/\alpha-\theta/2 .
$$
Here $R^2\ge2BWS_*$ and $E>0$ by Section 7. The exponent before
rounding $L$ is $h\theta+M\theta/2-LE$ and $L\ge M/\alpha$.

## 7. Scalar tests and conclusion

In addition to (7), the required scalar inequalities are
$$
 \begin{gathered}
 R^2\ge2BW\left(4(p+q)+\tfrac{44}{7}Jp\right),\\
 E>0,\qquad 0<\delta<\theta,\qquad \delta<cG<c(1-\theta),\\
 3G\log_2 q<3/10,\qquad H\delta\log_2 q<1,\\
 C\ge1+2B\beta,\qquad
 C\ge C_*:=1+\frac52\beta
 \left[B^{2J+1}(q^2/p)^3+\frac54 B^J R\right].
 \end{gathered}
 \tag{13}
$$
The next table gives lower bounds on the placement and exponent
margins. The last column checks the constant for $h\ge H$.

| $p/q$ | $10^8(w-cD_*)$ | $10^{10}(cG-\delta)$ | $\lceil C_*\rceil$ |
| --- | --- | --- | --- |
| $3/2$ | $>154$ | $>516$ | 175493 |
| $4/3$ | $>112$ | $>270$ | 81748 |
| $5/4$ | $>79$ | $>888$ | 337677 |
| $5/3$ | $>2$ | $>174$ | 12661 |
| $7/4$ | $>67$ | $>295$ | 9451 |
| $6/5$ | $>20$ | $>881$ | 1715581 |
| $7/5$ | $>140$ | $>370$ | 101481 |
| $8/5$ | $>158$ | $>923$ | 19840 |
| $9/5$ | $>159$ | $>533$ | 9806 |
| $9/4$ | $>154$ | $>787$ | 28672 |
| $11/5$ | $>100$ | $>794$ | 112397 |
| $12/5$ | $>149$ | $>685$ | 18534 |

Here are rational instructions to reproduce the comparisons.
For each of $2,p,q,\Lambda$ reduce by powers of two to $1\le x\le2$.
With $z=(x-1)/(x+1)$ use
$$
 0\le\ln x-2\sum_{i=0}^{24}\frac{z^{2i+1}}{2i+1}
 \le\frac{2z^{51}}{51(1-z^2)}.
$$
This follows from the geometric series for the derivative of
$\ln((1+z)/(1-z))$. Restore the powers with the same bounds for
$\ln 2$. Round lower endpoints down and upper endpoints up to
multiples of $10^{-20}$ if desired. Form ratios of positive
quantities by dividing the lower numerator by the upper denominator
for a lower bound, and conversely for an upper bound. Apply this
to $\alpha$ and use $\rho=1-1/\alpha$. Use the lower $w,\rho$
for the upper $D_*$ and conversely. For the lower $E$ subtract
the upper half-logarithm from the lower $J\theta$, and for the
lower $G$ divide the lower $E$ by the upper $\alpha$ and subtract
the upper $\theta/2$. Reverse the endpoints for upper bounds.
In particular $\rho<0.37$ and $\alpha<1.585$ in all rows, so
$2D_*>2.98$ while
$(\alpha-\theta w)(1+\log_p2)<\alpha+\log_q2<2.59$.
All other tests in (7) and (13) follow by substitution.
The bound $\pi<22/7$ gives the required sampling factor.

For $h<H$ we have $X^\delta\le q^{H\delta}<2$ and $q^h<qX$.
Hence the direct bound $1+B\beta^h$ is at most
$(1+2B\beta)X^{\theta-\delta}$. For $h\ge H$ put
$\nu=\theta-\delta>0$. Since $M>ch-3$, (13) gives
$$
 q^{h\theta-M(1-\theta)}\le(q^2/p)^3 q^{h\nu},\qquad
 q^{h\theta-MG}\le q^{3G}q^{h\nu}<\tfrac54 q^{h\nu}.
$$
The last step uses $2^3 4^{10}<5^{10}$. Also
$q^{h\nu}\le\beta X^\nu$ and $\pi^2/4<5/2$.
Substituting (6) and (12) in (5) now bounds the count by
$C_* X^\nu\le C X^\nu$. This proves the twelve rows.
