---
name: theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank/_proof
desc: |
  Repeat primitive words of small positive log growth.
  Match the endpoint valuations while making both sets
  of empirical frequencies approach the uniform laws.
tags: []
sources: []
created: 2026-12-19T12:19:01Z
updated: 2026-12-19T12:19:01Z
---

# theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank/_proof

[[theory/spine_potential/paid_excursion/L14117_joint_digit_profiles_and_primitive_rank/_index|..]]

***

Write $\log$ for $\log_2$. Use the chart and notation
of the statement. All implied constants may depend on
the fixed readings, $M,h$ and the chosen primitive word.

## 1. Slow literal repetitions

Fix $j\ge2$ with $d=\lfloor j\log 3\rfloor>j$ and
$0<\eta=j\log 3-d<\log(3/2)$. These choices include $j=2$
and allow arbitrarily small positive $\eta$ by irrational
rotation. Put
$$
 P=3^j,\qquad B=2^d,\qquad p=P-B,\qquad
 E=2^{j-2}(2^{d-j}-1).
$$
The word $1^j0^{d-j}$ is primitive. During the rises its
multiplier is at least $3/2$ and during the proper prefixes
with trailing zeros it is at least $2^{1+\eta}$.
It acts on $k$ by $(Pk+E)/B$ whenever this is integral.
Indeed integrality forces $v_2(k)=j-2$, so $4k=2^j u$
with $u$ odd. The first $j$ steps at $4k-1$ are odd,
ending at $Pu-1$. We have
$$
                   Pu-1\equiv-2^{d-j}\pmod{2^{d-j+2}} .
$$
Thus the following $d-j$ halvings are literal and give
$4(Pk+E)/B-1$. The single primitive letter $1$ acts by
$3k/2$ on even $k$.

## 2. Match the correction at both endpoints

For each large final shell $m$ let $W\ge1$ be the largest
alphabet size over the shells $[m/2,m]$, including 1.
Then $W=o(m)$. Put $Q=\sqrt{mW}$ and choose positive
multiples $a,f$ of $h$ with $3^a,2^f\asymp Q$.
Let $M_0$ be the part of $M$ prime to six. Take a multiple
$r$ of $h$ such that
$$
 r=\frac{m}{2d+2+\eta}+O(1),\qquad P^r\equiv B^r\pmod{pM_0}.
$$
This uses the fixed order of $P/B$ when the modulus
exceeds one. Impose on $V$ the conditions
$$
 \begin{aligned}
 B^r V&\equiv E\pmod{pM_0},\\
 v_3(B^r V-E)&=a+f+v_3(E),\\
 v_2(P^r V-E)&=a+f+v_2(E).
 \end{aligned}
$$
Specify one nonzero next digit in each valuation test.
This gives a progression of step
$D=pM_0\,3^{a+f+v_3(E)+1}2^{a+f+v_2(E)+1}$
by coprimality. Its logarithm is $O(\log m)$.

For large positive lifts set
$$
 K_i=\frac{P^iB^{r-i}V-E}{p}\quad(0\le i\le r),\qquad
 k_0=2^a K_0/3^a,\qquad k_1=3^f K_r/2^f .
$$
Since $P\equiv B\bmod p$, every $K_i$ is integral, and
$BK_{i+1}=PK_i+E$. The valuations at $K_0$ are
$(v_2(E),a+f+v_3(E))$ and at $K_r$ they are
$(a+f+v_2(E),v_3(E))$. So $a$ single letters lead from
$k_0$ to $K_0$, then $r$ copies lead to $K_r$, and $f$
single letters lead to $k_1$. The two outer endpoints
both have valuations $(a+v_2(E),f+v_3(E))$. Both are
divisible by $M_0$ and eventually by $M$. Hence $H$
cancels exactly.

## 3. Sample one path

The two outer progression steps have logarithms
$dr+O(\log m)$ and $(d+\eta)r+O(\log m)$ respectively,
by the expressions above and the step $D$. Imposing
$2^m\le k_1<2^{m+1}$ leaves an interval of
$2^{(d+2)r+O(\log m)}$ consecutive progression indices.
The starting shell satisfies
$$
         n=\lfloor\log k_0\rfloor=(2d+2)r+O(\log m).
$$
There are only boundedly many possible $n$, since $V$
varies by a bounded factor. Retain a longest subinterval
of constant $n$ and sample its indices uniformly. Throughout,
$m/2<n<m$ for large $m$.

We show that some index makes both profiles approach their
uniform lists. For each base and reading, use the largest
width $\ell$ with $b^\ell\le W$. Width zero requires no
test. A bound on the sum of absolute deviations of the
word counts from uniform transfers to every shorter width
by taking marginals and losing $O(\ell)$ end positions.
Here $\ell=O(\log m)$.

For a string of independent uniform base $b$ digits, let
$C$ be its count vector for $L$ windows of this width and
$u_b$ the uniform word law. Then
$$
             \mathbb E\|C-Lu_b\|_2^2=L(1-b^{-\ell}).
$$
Indeed two distinct windows coincide with probability
$b^{-\ell}$ even for a shift $s<\ell$, since their first
$s$ digits determine the next $\ell$ on coincidence.
For strings of length $O(m)$ the expected absolute sum
of errors is therefore $O(\sqrt{mW})$ by Cauchy-Schwarz.

For an affine reading $ck+t$ at either end split its
numeral at $s_b=\lfloor(d+1)r/\log b\rfloor$ low digits.
This cut in bits exceeds both log steps by a linear margin,
and is below the log sample size by a linear margin.
The high part has bounded density relative to independent
uniform digits of its length, allowing a bounded number of
lengths. In detail, for endpoint shell $l=n$ or $m$, let $S$
be the progression step of the reading. Its range has length
comparable to $2^l$ and consists of numbers comparable to
$2^l$. A high value has at most $1+b^{s_b}/S$ indices out
of $\asymp 2^l/S$. Its probability is $O(b^{s_b}/2^l)$,
as required, using a sum over the possible lengths. The
count estimate therefore applies.

The low part is uniform up to exponentially small total
variation on a single class modulo $b^{v_b(S)}$ within
the $s_b$ digits. This follows by counting complete periods
of the progression modulo $b^{s_b}$. Here $v_b(S)<s_b$.
The digits above the forced part of length $v_b(S)$ are
thus free, with the same expected count bound. The size of
the error from incomplete periods is exponentially small
even after multiplying by $O(m)$.

## 4. The two long forced strings

Except for binary at $k_0$ and ternary at $k_1$ only
$O(\log m)$ low digits are forced. In the two exceptional
cases the lengths are $dr+O(\log m)$ and $jr+O(\log m)$,
by the respective steps. Through the first $dr$ binary
digits and the first $jr$ ternary digits the readings agree
with the respective rationals
$$
     t-\frac{c2^aE}{3^ap},\qquad
     t-\frac{c3^fE}{2^fp}.
$$
For example the first congruence follows by dropping the
$B^r V$ term in $ck_0+t$. Put $p'=p/\gcd(p,cE)$. For all
large $m$ their positive reduced denominators are
$p'3^{a-v_3(cE)}$ and $p'2^{f-v_2(cE)}$. Both are
comparable to $Q$. In each case write the denominator
as $L=p'q^u$ with $q$ the other prime.

To read the low digits starting from a reduced numerator
$A$, emit the digit $e\equiv A/L\bmod b$ and replace $A$
by $(A-eL)/b$. After $O(\log m)$ digits the numerator
lies in $(-L,0)$. Indeed after $i$ steps its ratio to $L$
lies between $-1+b^{-i}+b^{-i}A/L$ and $b^{-i}A/L$
in terms of the original numerator. Take $b^i>|A|+L$
and use integrality and coprimality. It then stays in this
interval and is the negative representative of its orbit
under multiplication by $b^{-1}$ modulo $L$.

Take fixed $s$ with $b^s=1$ modulo $p'$ and modulo $q$,
also modulo four if $q=2$. Write $e_0=v_q(b^s-1)$. Each
successive $q$th powering increases the valuation by one,
by the binomial theorem. Thus $b^s$ generates the kernel
of reduction on units from $L$ to $p'q^{e_0}$ for large
$u$, by its order $q^{u-e_0}$. One full period has length
$\asymp L$ and consists of at most $s$ complete residue
classes of this fixed stride among the negative representatives.
A word at such a numerator is specified by $A/L\bmod b^\ell$.
The stride is prime to $b$, so each word has discrepancy
$O(1)$ per period. All complete periods together cost
$O(mW/Q)$ in absolute sum. The partial period costs $O(Q)$.

Cuts, the extra forced digits and the transient lose only
$O(\log m)$ windows. Thus over both endpoints and every
reading and base together the expected sum of absolute
count errors at the chosen widths is $O(\sqrt{mW})=o(m)$.
Select one path with this bound. Marginalize and divide
by the respective numbers of windows, each comparable
to $m$. Both profiles approach uniform on this one path.

## 5. From paths to a lower bound on every shell

Group the $a+r+f$ edges into groups of $h$. The gain,
cancellation of $H$, and continuity at the two profiles
give
$$
    m\Lambda_m-n\Lambda_n\ge r-o(m),\qquad
    m-n=\eta r+O(\log m).
$$
For fixed $j$ this says $L_m\ge L_n-o(m)$ with
$L_m=m(\Lambda_m-1/\eta)$. Each sufficiently large $m$
has such an $n$, with $n/m$ tending to
$(2d+2)/(2d+2+\eta)<1$. Iterate to a fixed large cutoff.
If each error above it is at most $\epsilon$ times the
current index, their sum is $O_j(\epsilon m)$ by geometric
decay. The finitely many terminal indices have a finite
lower bound. This proves $\liminf_m\Lambda_m\ge1/\eta$,
without assuming the uniform scores bounded.

For $j=2$ the middle word is $110$. The only maps used
are $k\mapsto 3k/2$ and $k\mapsto(9k+1)/8$ when integral.
Here $\eta=\log(9/8)$ and $F(4k-1)=\log k/\eta$ attains
the bound. On the full primitive graph we may now vary $j$
to make $\eta$ arbitrarily small. Thus $\Lambda_m\to+\infty$.

Finally take ordinary uniform shell samples $k\equiv1\bmod6$.
Each affine reading has bounded density relative to uniform
digit strings of its length by the same point count, now
with fixed step. Section 3 gives typical profiles with
bounded $H$ since both valuations vanish. Along a selection
of such samples $F(4k-1)/m\to+\infty$. Yet $3\mid 4k-1$,
and no primitive word ends at a multiple of three. Its
first letter is odd and all subsequent states are units
modulo three. The rank $D$ therefore vanishes there, while
gaining at least one on every edge by L9003. This proves
both remaining assertions.
