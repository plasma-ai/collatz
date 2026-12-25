---
name: theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_proof
desc: |
  Charge all earlier copies against a positive interval of
  scaled log height. At a length with an early first repeat,
  the previous two groups of copies constrain where the
  last zero of the height can lie.
tags: []
sources: []
created: 2026-12-24T22:28:43Z
updated: 2026-12-24T22:28:43Z
---

# theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_proof

***

Use the notation of
[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_index|L15100]].
The proof uses the repeated summands estimate T3 in
`paper/parts/p07_machinery/separation_lemmas.tex`. The corollary
also uses L14546. All logarithms are binary. Set
$$
 \theta=\log 3,\quad \beta=1/(\theta-1),\quad
 \rho=1+\beta=\theta\beta,\quad A=\liminf b(n)/n.
$$
The finite alphabet ensures that the first repeat exists.
Its date is nondecreasing with length by restriction to prefixes.

## 1. Scaled heights

Along any integer scales $L\to\infty$ pass to a subsequence
on which the linear interpolations of $\log(x_i+1)/L$ at
$i/L$ converge uniformly on compact intervals to $f$.
Indeed the one-step ratios of $x_i+1$ lie between $1/2$
and $3/2$. Thus $f(0)=0$, $f\ge0$ and all secant slopes
lie in $[-1,1/\beta]$. Using $\log x_i$ changes the scaled
values by at most $1/L$.

For a match of length $m$, its distinct initial integers
differ by a multiple of $2^m$, by subtracting the two
affine iterates. The main term of each log increment depends
only on the parity. The errors $O(1/x_i)$ sum to $O(\log L)$
on any $O(L)$ consecutive dates by distinctness. Hence for
limiting starts $i\le s$ and width $d>0$ after division by
$L$ we have
$$
 \max(f(i),f(s))\ge d,\qquad
 f(i+v)-f(i)=f(s+v)-f(s)\quad(0\le v\le d).                 \tag{1}
$$
Call a start with height at least $d$ high. Even overlapping
matches satisfy (1), including $i=s$ in the limit. In
particular $A\ge\beta$ by the upper slope bound.

For the rest of the main proof suppose
$B=\limsup b(n)/n\le C=593/100$. Mark all intervals
$[b(n),b(n)+n)$. Let $U(H)$ be their union length in $[0,H)$,
and $y=\liminf_{H\to\infty}U(H)/H$. By another extraction
$U(vL)/L$ converges uniformly on compact intervals to $W(v)$,
since these functions are 1-Lipschitz. Thus $W(v)\ge yv$.

## 2. Coverage paid for by one positive interval

If $f(u)=0$ and $f>0$ on $(u,v)$, then
$$
              v-u\le\theta(v-W(v)).                         \tag{2}
$$
This counts the marks before $u$ as well.

Take the prefix ending at $H=\lfloor vL\rfloor$. Discard
marks of width below $\epsilon L$. They occupy at most the
first $(C+1)\epsilon L+o(L)$ dates. Of the others crossing
$H$, keep just the one starting earliest and truncate it.
For those contained in the prefix take a minimal subcover
of their union. No point belongs to three chosen intervals,
since the two with extreme endpoints would make a third
redundant. Thus their count, including the crossing mark,
is bounded by $k=1+2v/\epsilon$.

Take rounded dates $l,r$ of two fixed points strictly inside
$(u,v)$, in increasing order. Partition $[l,r)$ into a bounded
number of pieces of positive length at most $\eta L$ for a
fixed $\eta>0$. Represent each piece by its earliest occurrence
in the whole prefix. A representative lying wholly inside a
retained mark would translate to an earlier occurrence. Thus
its intersection with any retained mark lies within $\eta L$ of the
ends. The representatives' union has length at most
$$
 H-U(H)+(C+1)\epsilon L+2k\eta L+o(L).
$$
Cut the representatives at all their endpoints, and pull
the subdivisions back to the actual pieces. A cell in the
union may now represent several actual pieces.

Let $J_i$ count odd departures before $i$ and
$D_i=2^{i-l}3^{J_l-J_i}$. For a cell with word $V$ of width
$h$, let $w_j$ count ones before its position $j$, and put
$$
 z(V)=\sum_{0\le j<h,\ V_j=1}2^j3^{-w_j-1}.
$$
Then $3^{w_h}z(V)$ is an integer bounded by
$\sum_{j<h}2^j3^{h-j-1}<3^h$. With $V_i$ the cell used
by the actual piece beginning at $i$, telescoping gives
$$
 D_r x_r=x_l+\sum_i D_i z(V_i).
$$
Each term is nonnegative. The sum divided by $x_l$ is
exponentially small in $L$, since $D_r x_r/x_l$ is the
product of $1+1/(3x_i)$ over odd departures on this compact
interval of positive scaled height.

Omit zero terms and use one generator per remaining cell.
For fixed meshes the term count, generator count and
incidences can be fixed by extraction. All logarithmic
heights are $O(L)$, the multipliers are products of powers
of two and three, and the denominators have no other prime.
T3 with initial integer $x_l$, final integer $x_r$ and
exponents $r-l,J_r-J_l$ gives
$$
 r-l\le\log x_l+
   \sum_V\log^+\bigl(|z(V)|\,|z(V)|_2\,|z(V)|_3\bigr)+o(L).
$$
Here $|p|_p=1/p$, and clearing the power of three bounds
each weight by $\theta h$. Divide by $L$ and let the
interior points approach $u,v$. Then let $\eta$ decrease
to zero at fixed $\epsilon$, and finally let $\epsilon$
decrease to zero. The union bound gives (2).

## 3. Lower and upper bounds on coverage

When $\liminf (\log x_i)/i>0$, take $(u,v)=(0,1)$ in (2)
to get $y\le 1/\rho$. Otherwise scale along dates giving
$f(1)=0$. With $M=\max_{[0,1]} f$, take any fixed $d>M$
and the first repeat of length $\lfloor dL\rfloor$.
After extraction its high start must be past 1, so
$Bd\ge 1+\beta d$. Thus $B>\beta$ and
$M\ge 1/(B-\beta)$. The positive component $(u,v)$ of
$f$ containing a maximum has $v\le1$ and $v-u\ge\rho M$
by the two slopes. By (2), $y\le1-\beta/(C-\beta)$.
This last bound holds in the positive lower speed case too.

Merge marks touching or overlapping. Since $y<1$ there
are infinitely many finite components. The covered fraction
increases within components and decreases in gaps, so its
lower limit is attained along component starts. At such a
start $s$ after the first, take the last width $m$ with
$b(m)<s$. Then $b(m+1)=s$, so $m\ge s/C-o(s)$. The preceding
mark ends by $s$, giving
$$
 U(s)\ge m+U(b(m))\ge(1+Ay)m-o(s).
$$
It follows that $Cy\ge1+Ay$. In particular $A<C$.

Use the following exact constants, with $b$ distinct from
the function $b(n)$.
$$
 b=1.7095<\beta,\quad k=\frac b{2(1+b)},\quad
 K=b(b+2),\quad Y=\frac1{C-A},\quad H=b-(1+b)Y.
$$
The inequality for $b$ follows from $3^{3419}<2^{5419}$.
The bounds just proved give
$$
 Y\le y\le1-b/(C-b)<0.595,\qquad
 A\le C-1/(1-b/(C-b))<4.25,\qquad H>0.                      \tag{3}
$$

## 4. High copies separated by a zero

Whenever $f(u)=0$ and a match of width $d$ has later start
$s\ge u$, either some high start lies at or after $u$, giving
$s\ge u+bd$, or
$$
                         s\ge Kd-Hu.                         \tag{4}
$$
Indeed in the latter case the earlier start $i$ is high in a
positive component $(w,z)$ with $z\le u$. Then $i\ge w+bd$
and $i+d\le z$ by the slopes. By (1), $f(i+d)\ge d-f(s)$.
Using (2), $\theta\le(1+b)/b$ and $f(s)\le(s-u)/b$ gives
$$
 \frac{1+b}b(1-Y)u\ge\theta(z-W(z))\ge z-w
     \ge (b+2)d-(s-u)/b,
$$
which is (4).

Scale by widths $n$ for which $b(n)/n\to A$. Take the last
zero $u$ at or before $A$. Applied at $s=A,d=1$, (4)
would give $A(1+b)(1-Y)\ge K$, impossible since
$$
 C=A+1/Y\ge\frac{K}{(1+b)(1-Y)}+\frac1Y
    \ge\left(1+\sqrt{K/(1+b)}\right)^2>C.
$$
Thus $u\le A-b$ and the later start $A$ has positive height.
Write
$$
 P=W(A),\quad D=A-b,\qquad F=(1-k)D.
$$
Let $v$ be the earlier of $A+1$ and the next zero, using
$A+1$ if there is no next zero. Then $W(v)=P+v-A$, so (2)
implies $P\le A-(v-u)/\theta$.

If $v<A+1$, then $f(A)\le v-A<1$ and the earlier start
$i$ is high at or after $u$. Hence $i\ge u+b$ and
$i+1\le v$. By (1), $f(i+1)\ge1-(v-A)$, so descent to zero
requires $v\ge i+2-(v-A)$. Thus $v-u\ge1+b+(D-u)/2$,
also true if $v=A+1$. Consequently
$$
                YA\le P\le F+ku\le D.                         \tag{5}
$$
In particular $A>2.3$ since $(X-b)(C-X)-X$ is increasing
and negative on $[b,2.3]$.

## 5. Two preceding components of marks

Use limits along a further subsequence throughout.
Let $\sigma$ be the scaled start of the component of marks
containing $b(n)$. Since
$P=A-\sigma+W(\sigma)\ge A-(1-Y)\sigma$, (5) gives
$\sigma\ge b/(1-Y)>0$. The last width preceding this
component and its later date have scaled limits $q,t$.
As in Section 3,
$$
 q\ge\sigma/C,\quad t\ge Aq,\quad t+q\le\sigma,\qquad
 P\ge A-\sigma+q+W(t).                                       \tag{6}
$$
Let $\tau$ be the scaled start of the component containing
the mark at $t$, using the discrete component before taking
limits. Write $r,p$ for the scaled preceding width and date.
Then
$$
 r\ge\tau/C,\quad p\ge Ar,\quad p+r\le\tau,\quad r\le q\le1,
 \qquad W(t)=t-\tau+W(\tau)\ge t-\tau+r+Yp.                   \tag{7}
$$
If $\tau=0$, take $p=r=0$ even if no preceding mark exists.

We need a bound whenever a mark preceding a component starts
before $u$. Set
$$
 R=\frac{C}{b+CY},\qquad Z=1-Y.
$$
Suppose a match at $s$ of width $d$ has a high start
$h\in[u+bd,s]$. Let $\lambda$ be the start of its component
of marks, and let the preceding width and date be $e,l$.
Use either $(s,d,\lambda,e,l)=(A,1,\sigma,q,t)$ or
$(t,q,\tau,r,p)$. If $l<u$, we claim
$$
 \lambda\le\frac{R}{1+b}(bu+s-bd),\qquad W(s)\ge s-Z\lambda. \tag{8}
$$
The second bound follows from coverage on $[\lambda,s]$.
If $l+e\le u$, then
$\lambda\le Ce\le Cu/(1+A)\le Ru$ by (5) and $CY=1+AY$.
This gives the first bound as $s\ge u+bd$.

Otherwise $l<u<l+e\le u+d<h$. Since $f(l)\le u-l<e$,
the earlier copy at $j$ is high. Its positive component
$(w,z)$ satisfies $j+e\le z\le u$. Now
$z-W(z)\le Zl$ even if $z>l$, since $[l,l+e]$ is marked.
By (2), descent to $z$, (1), and then the upper slope
from $l+e$ to $h$,
$$
 \begin{aligned}
 \frac{1+b}{b}Zl
   &\ge z-w\ge(b+2)e+f(l+e)-f(l)\\
   &\ge(b+2)e+d-(s-l-e)/b-u+l.
 \end{aligned}
$$
Hence $bu+s-bd\ge (1+b)((1+b)e+Yl)
\ge(1+b)(b+CY)e$, proving (8) by $\lambda\le Ce$.

## 6. A high start for the preceding width

At width one there is a high start $h\in[u+b,A]$ by
Section 4. If $t<u$, apply (8) at $s=A$ to get
$\sigma\le RD$ and $P\ge A-ZRD$. This contradicts (5)
since $ZRD<b$ by Section 8. Thus $t\ge u$.

Suppose neither start of the match of width $q$ is high
at or after $u$. The earlier start is high before $u$.
Using its component as in (4) while retaining the final
height gives
$$
 \frac{1+b}{b}Zu\ge(b+2)q+f(t+q)-f(t).                      \tag{9}
$$
If $t+q\le h$, use $f(t+q)\ge1-(A-t-q)/b$ and
$f(t)\le(t-u)/b$. Thus $((1+b)Z-1)u+D\ge(1+b)^2q$.
The coefficient of $u$ is positive by (3). Since $u\le D$
and $q\ge b/(CZ)$, this forces $CZ^2D\ge b(1+b)$.

If $t+q>h$, then $f(t+q)\ge1-(t+q-h)\ge1-D+u$,
while $f(t)<q$. Thus (9) forces
$$
 \max(1,(1+b)Z/b)D\ge1+\frac{b(1+b)}{CZ}.
$$
Section 8 excludes both cases. Therefore the width-$q$
match has a high start in $[u+bq,t]$.

## 7. Exhausting the two possibilities for the preceding date

Put
$$
 Q=A/C,\quad a_1=(1+bY)/C,\quad a_2=(1+KY)/C,\qquad
 T_u=\max(AQ,u+bQ).
$$
Both $a_i<1$ by (3).

**If $p\ge u$**, apply (4) when $r>0$. Either $p\ge u+br$
or $p\ge Kr-Hu$. From (7), $r\ge\tau/C$ and $\tau\le t$,
$$
             W(t)\ge a_1t+Yu\quad\text{or}\quad
             W(t)\ge a_2t-YHu .
$$
For $r=0$ we have $p=\tau=u=0$ and the bounds still hold.
Use the applicable bound in (6). We can replace $q$ by
$\sigma/C$ and $t$ by $\max(A\sigma/C,u+b\sigma/C)$
in this lower bound. Its slopes in $\sigma$ are at most
$-1+(1+A)/C<0$. Thus we can set $\sigma=A$ there.

By (5) at least one of the expressions
$$
 \begin{aligned}
 E_1(u)&=F+ku-Q-a_1T_u-Yu+(F+ku-YA)/4,\\
 E_2(u)&=F+ku-Q-a_2T_u+YHu
 \end{aligned}
$$
must be nonnegative. The extra quarter in $E_1$ is
nonnegative by (5). Each expression is piecewise affine on
$[0,D]$ with its only possible corner at $DQ$. Section 8
rules out both at all three test points.

**If $p<u$**, apply (8) at $s=t,d=q$. Then
$$
 W(t)\ge t-\frac{ZR}{1+b}(bu+t-bq)\ge u+bq-ZRu .
$$
The last step uses $t\ge u+bq$ and $ZR<1+b$, which follows
from $Y>1/(C-2.3)$ and $R=C/(b+CY)$. In (6) substitute
$q\ge\sigma/C$, then $\sigma\le A$ since the resulting
slope is negative. By (5),
$$
              F-(1+b)Q+(k-1+ZR)u\ge0 .
$$
At $u=0$ this fails since $C(F-(1+b)Q)$ is linear in $A$
and less than $-1$ at $2.3$ and $4.25$. The test at $u=D$
fails by Section 8. This excludes the whole interval.

## 8. Rational comparisons

All decimals below denote exact rationals. Here is a short
coefficient check covering $2.3\le A\le4.25$. Put $V=C-A$.
Multiply each expression by its positive multiplier to give
a polynomial $g(A)$ of the indicated degree $m$. In $E_i$
use $T_0=T_{DQ}=AQ$ and $T_D=D+bQ$.

| Expression | Multiplier | $m$ | Split |
| --- | --- | ---: | ---: |
| $ZRD-b$ | $bV+C$ | 2 | 3.57 |
| $CZ^2D-b(1+b)$ | $V^2$ | 3 | none |
| $D-1-b(1+b)/(CZ)$ | $C(V-1)$ | 2 | none |
| $(1+b)ZD/b-1-b(1+b)/(CZ)$ | $bCV(V-1)$ | 3 | none |
| $E_1(0)$ | $C^2V$ | 3 | 3.50 |
| $E_2(0)$ | $C^2V^2$ | 4 | none |
| $E_1(DQ)$ | $C^2V$ | 3 | 3.26 |
| $E_2(DQ)$ | $C^2V^2$ | 4 | 3.34 |
| $E_1(D)$ | $C^2V$ | 2 | 3.10 |
| $E_2(D)$ | $C^2V^2$ | 3 | 3.17 |
| $ZRD-(1+b)Q$ | $C(bV+C)$ | 2 | 3.11 |

On each interval $[l,h]$ obtained by splitting at the
listed point, or the whole interval if none is listed,
all coefficients of
$$
             (1+z)^m g\left(\frac{l+hz}{1+z}\right)
$$
are less than $-1/2$ by multiplication. Explicitly, if
$g(A)=\sum g_i A^i$, the comparisons for $0\le j\le m$
are
$$
 \sum_{i=0}^m g_i\sum_{a=0}^{\min(i,j)}
 \binom ia l^{i-a}h^a\binom{m-i}{j-a}<-1/2
$$
with out-of-range binomial coefficients zero. For example
the first polynomial is $C(V-1)D-b(bV+C)$. This check
covers every $A$ in the interval by $z\ge0$ and the
leading coefficient at the right endpoint. Thus all rows
are strictly negative, completing the contradiction.

## 9. The speed if the limsup stays small

Suppose $B\le8.723411$. By the single-step case of
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546]],
the lower log speed is zero. At any sequence of dates $L$
with $\log x_L=o(L)$ extract a profile as in Section 1.
The peak argument of Section 3 only needs $B$ finite.
Thus each limiting maximum $M$ on $[0,1]$ satisfies
$M\ge1/(B-\beta)$. A maximum occurs at some time
$s\in(0,1-M]$ by descent to zero. At dates $\lfloor sL\rfloor$
the log speed tends to $M/s\ge1/(B-\beta-1)$. This proves
both speed assertions.

## 10. Varying starts on a finite interval of lengths

There is an integer $R_0>1$ such that for every sufficiently
large integer $N$, if $\log x\le N$ and the first
$\lfloor(1+C)R_0N\rfloor$ inputs are distinct, then some
$n\in[N,R_0N]$ has pairwise different length-$n$ words at
starts $0$ through $\lfloor Cn\rfloor$.

Otherwise there are integers $R_i,N_i\to\infty$ and such
starts $x^{(i)}$ with $b_i(n)\le Cn$ on every integer width
$N_i\le n\le R_iN_i$. All matched words in this test fit
inside the stated prefix. Mark only these widths, with
coverage $U_i$.

Call scales $L_i$ interior if $L_i/N_i\to\infty$ and
$R_iN_i/L_i\to\infty$. Subsequences are allowed. Define
$A,y$ to be the infima of subsequential limits on interior
integer scales of $b_i(L_i)/L_i,U_i(L_i)/L_i$, respectively.
Both infima are attained by diagonal selection, imposing at
stage $j$ that both scale ratios exceed $j$ and the value
be within $1/j$ of the infimum. A bounded positive change
of scale with factor bounded away from zero preserves
interiority, also after rounding.

On each such scale $\log x^{(i)}=o(L_i)$ and all sites
on every fixed scaled time interval are eventually
distinct. Thus Sections 1 and 2 apply unchanged with
$A\ge\beta$ and $W(v)\ge yv$. For Section 3, either
there is an interior profile with $f(1)=0$, in which
case the peak argument uses $C$ in place of $B$, or all
profiles are positive at every positive time, by rescaling.
The upper bound on $y$ follows in either case.

Take interior dates $H$ attaining $y<1$ in the limit.
If a date is covered, move back to the start of its
component. This date is at least $H-U_i(H)$ and thus
comparable to $H$. In a gap move forward to the next
component start, which exists by
$H<b_i(H)\le CH$ eventually, using $A\ge\beta>1$.
Both moves can only decrease the covered fraction.
The new dates are still interior, so their limiting
fraction is $y$. The first component starts by $CN_i$.
The last preceding width $m$ at each of these interior
component starts $s$ therefore exists and satisfies
$m+1\ge s/C$. Also $m\le s$ since the mark ends by $s$.
Thus $m$ and $b_i(m)$ are interior and the lower bound
in Section 3 follows as before.

Finally take interior widths attaining $A$. In Sections
4 to 7 each additional component start with a positive
scaled limit is interior. Its preceding width and date
are interior by the same comparison with $s$. The case
$\tau=0$ requires no further widths. Thus (3) through (9)
and the Section 8 contradiction hold, proving the finite
assertion.
