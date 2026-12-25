---
name: theory/g2_divergence/L14546_schedule_of_first_repetitions/_proof
desc: |
  Partition a prefix using earliest occurrences up to the
  allowed exchange. Bound the union of later copies by the
  height estimate for repeated summands. Merge those copies
  and count the lengths each component represents.
tags: []
sources: []
created: 2026-12-24T05:48:52Z
updated: 2026-12-24T05:48:52Z
---

# theory/g2_divergence/L14546_schedule_of_first_repetitions/_proof

***

Use the clocks and comparisons of
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546]].
All logs below are natural. Each $b(n)$ exists on an infinite
word by counting. It is nondecreasing since matches restrict
to prefixes. In a finite word take the first later start
among matches wholly contained in the word, when one exists.

## 1. Charging later copies

In a prefix of length $L$ take at most $k$ matches, for
fixed $k$. Mark the later interval of each match and let $U$
be the length of their union. Write $\lambda=9/8$ for triples,
and $M_i=(x_{3i}+7)/2$. Set $h=\ln M_0/\ln\lambda$ for
triples and $h=0$ for single steps. We claim
$$
                     \rho U\le L+h+o(L).                 \tag{4}
$$
For triples this allows finite prefixes with varying starts
and $\ln M_0=O(L)$. For single steps keep the orbit fixed.

Fix $0<\epsilon<1$ and set $q=\lfloor\epsilon L\rfloor$.
Cut the prefix into consecutive pieces of length $q$ with
a possibly shorter final piece. Choose the earliest
occurrence of each piece anywhere in the prefix, allowing
the exchange for triples. The chosen intervals avoid the
interior of each mark after trimming $q$ letters at each
end. Indeed, a chosen interval meeting that interior lies
wholly in the mark. Translation by the negative lag of
the match then gives an earlier occurrence. This works
also for overlapping copies since two exchanges cancel.

The union of the chosen intervals therefore has length
at most $L-U+2kq$, counting an empty interior when a mark
is short. Divide the union at every endpoint of a chosen
interval. Copy this subdivision back to each original
piece. Each part now uses one cell or its exchange.
The sum of the lengths of the cells is at most $L-U+2kq$.
There are $O_\epsilon(1)$ parts and $q$ is already a cut,
so the same cells suffice on $[q,L)$.

We use `prop_repeated_summands` (T3) in
`paper/parts/p07_machinery/separation_lemmas.tex`.
In the form needed here take positive integers $X,Y$ with
$\ln X=O(L)$ and an identity
$$
 2^t3^{-u}Y=X+\sum_i a_i D_i z_{j_i},\qquad
 D_i=2^{v_i}3^{w_i},
$$
where $t,u$ are nonnegative integers and $v_i,w_i$ integers.
The numbers of terms and generators, rational coefficients
$a_i$ and incidence indices $j_i$ are fixed. The $D_i$ and
nonzero rational generators $z_j$ have logarithmic heights
$O(L)$ and denominators supported on 2 and 3. Suppose
$|D_i z_{j_i}|\le X\exp(-\delta L)$ for fixed $\delta>0$.
Then
$$
 \begin{aligned}
 t\ln 2&\le\ln X+\sum_j\omega(z_j)+o(L),\\
 \omega(z)&=\max\{0,\ln(|z|\,|z|_2\,|z|_3)\}.
 \end{aligned}                                             \tag{5}
$$
Here $|p|_p=1/p$. This is the input using the rational
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem at infinity, 2 and 3]].
We omit zero generators. At fixed $\epsilon,k$ one can
pass to a subsequence fixing all finite incidences and
signs, including the choice of omitted terms. Applying
this to any sequence violating the bound justifies the
little-oh estimates uniformly over these choices.

### Triples

Direct composition gives $8M_{i+1}=9M_i-e_i$ with $e_i=0$
for $101$ and $e_i=1$ for $110$. All $M_i$ for $i<L$ are
integers. For $L\ge2$, the initial residue is 0 or 1
modulo 8 and $M_0\ge4$, so $M_0\ge8$. Iteration gives
$$
 (M_0-1)\lambda^i\le M_i\le M_0\lambda^i .
$$
For a cell $W$ of length $d$ put
$$
 z(W)=\frac19\sum_{j=0}^{d-1}\lambda^{-j}W_j .
$$
It lies in $[0,1]$ with denominator dividing $9^d$.
Its weight when nonzero is at most $d\ln 9$ by clearing
that denominator. Its exchange has generator
$1-\lambda^{-d}-z(W)$. Write $W_i$ for the actual part
starting at $i$ in the suffix partition. Then
$$
 \lambda^{-(L-q)} M_L
       =M_q-\sum_i\lambda^{-(i-q)}z(W_i).
$$
Expand exchanges using the extra generator 1 of weight
zero. Every multiple has magnitude at most 1, exponentially
small relative to $M_q$. Heights are $O(L)$. The terminal
site $x_{3L}$ need not be odd. In (5) take $Y=2M_L$,
$t=3(L-q)-1$, $u=2(L-q)$ and $X=M_q$. Thus
$$
 (L-q)\ln 8\le \ln M_q+(L-U+2kq)\ln 9+\ln 2+o(L).
$$
Use the upper bound for $M_q$ and divide by $\ln\lambda$.
Since $\rho=\ln 9/\ln\lambda$, the mesh costs at most
$(2k+1)\rho q$ in (4). Let $\epsilon$ decrease to zero.

### Single steps

Let $J_i$ count odd inputs before date $i$. For $q\le i\le L$
we have $\ln x_i\ge c_\epsilon L$ for some $c_\epsilon>0$
eventually. Indeed positive lower speed gives this directly.
With limiting frequency $\alpha$ and $3^\alpha>2$ it also
follows from $x_i\ge x_0 3^{J_i}2^{-i}$. Set
$D_i=2^{i-q}3^{J_q-J_i}$. For a part $W$ starting at $i$,
of length $d$ with $v$ ones and $s_j$ ones before position $j$
in the part, the affine formula gives
$$
 \begin{aligned}
 D_{i+d}x_{i+d}-D_ix_i&=D_i z(W),\\
 z(W)&=\sum_{\substack{0\le j<d\\ W_j=1}}2^j3^{-s_j-1}.
 \end{aligned}
$$
The denominator divides $3^v$ and $3^v z(W)$ is bounded
by $\sum_{j<d}2^j3^{d-1-j}<3^d$. Hence $\omega(z(W))$
is at most $d\ln 3$ for nonzero generators. The multiples
are nonnegative. Their sum is exponentially small relative
to $x_q$ because
$$
 \frac{D_L x_L}{x_q}=
 \prod_{\substack{q\le i<L\\ x_i\ {\rm odd}}}
       \left(1+\frac1{3x_i}\right)
 =1+O(L\exp(-c_\epsilon L)).
$$
All heights are $O(L)$. For limiting frequency,
$\max_{0\le i\le L}|J_i-\alpha i|=o(L)$, by splitting off
a fixed initial segment before applying convergence.
Thus $s_j=\alpha j+o(L)$ uniformly and $v=\alpha d+o(L)$.
Summing a geometric series of ratio $2/3^\alpha<1$ gives
$z(W)\le\exp(o(L))$. Clearing the denominator now costs
at most $\alpha d\ln 3+o(L)$ in weight.

Take $\gamma=\ln 3$ or, for the refinement, $\alpha\ln 3$.
Apply (5) to the telescoped identity with $Y=x_L$,
$X=x_q$, $t=L-q$ and $u=J_L-J_q$. It gives
$$
 (L-q)\ln 2\le\ln x_q+(L-U+2kq)\gamma+o(L).
$$
Here $\ln x_q=O(q+1)$ and $\rho=\gamma/(\gamma-\ln 2)$.
Letting $\epsilon$ decrease proves (4).

For comparison, on any distinct orbit with $\ln x_i=o(i)$,
matching parities at $i<j$ over $n$ steps imply
$2^n\mid x_j-x_i$ by subtraction of the iterates.
For $j=O(n)$ this is impossible eventually since the
nonzero difference has magnitude at most $\exp(o(n))$.

## 2. Components and four tests

For increasing match lengths at first later starts, starts
are nondecreasing and ends strictly increase. Merge marks
which touch or overlap. If a component starts at $s$, has
length $u$ and follows components of total length $V$, (4)
on the prefix ending at $s+u$ gives
$$
               \beta u+\rho V\le s+h+o(s+u).                \tag{6}
$$
Here we use boundedly many marks and, for varying starts,
require $\ln M_0=O(s+u)$. With one length on a fixed orbit
and $b(n)=O(n)$, this gives $\beta n\le b(n)+o(n)$.
Thus $A\ge\beta$.

For (3) assume a match exists at all four lengths within
the indicated starts. Mark the first later copy at each.
Write $t=36$ or $4$ respectively. All copies fit since
$(t+1)15N$ is the stated horizon. All component ends
are comparable to $N$. In triples $h/N\le5\beta/6$,
and in single steps use the base $\beta$ and $h=0$.

Number the copies in order. By (6), each of the first
three events below forces the corresponding lower bound
for $h/N$ up to $o(1)$.
$$
 \begin{aligned}
 1\text{ through }3\text{ together}&:\quad 10\beta-4t,\\
 2\text{ starts a group containing }3&:\quad 10\beta+4\rho-6t,\\
 3\text{ starts a group containing }4&:\quad 15\beta+6\rho-10t .
 \end{aligned}
$$
Excluding the first two events separates the second and
third copies. Excluding the third event then isolates the
fourth. At least $(6+10)N$ earlier letters are covered,
giving the fourth lower bound $15\beta+16\rho-15t$ up to
$o(1)$. For triples each expression
exceeds 16 and $5\beta/6<15$. For single steps each exceeds
1. The rational bounds in Section 5 suffice. This proves (3).

## 3. Harmonic weight of early lengths

Fix $t>\beta$, $R>1$ and $\eta>0$. Group lengths in $[N,RN]$
using half-open bins with endpoints $N(1+\eta)^i$, $i\ge0$.
In each bin containing a qualifying $n$ with $b(n)\le tn$,
choose the largest such $n$. The number of choices is
bounded independently of $N$. If there are no choices the
weight is zero. Otherwise mark the selected later copies and
merge as above. For component $j$ write $s_j,u_j$ for its
start and length, $U_j$ for cumulative length through it,
$U_0=0$ and $r_j=s_j/u_j$. We have
$$
 N\le u_j,\qquad U_j\le(t+1)RN,\qquad
 \beta+\rho U_{j-1}/u_j-o(1)\le r_j\le t .
$$
Indeed (6) applies since $h$ is fixed. Each qualifying
length in a bin assigned to $j$ lies between
$s_j/(t(1+\eta))$ and $u_j$, since the selected width is
at most $1+\eta$ times that length and fits in the component.
Thus the harmonic weight assigned to $j$ is at most
$\ln(t(1+\eta)/r_j)+o(1)$ by integral comparison.

Pass to a subsequence attaining the upper limit with fixed
component count and limiting normalized starts and lengths
after division by $N$. The first component costs at most
$\ln(t(1+\eta)/\beta)$ in the limit. For $j>1$ the limiting
$r_j$ exceeds $\beta$ since $U_{j-1}\ge N$. In the limit,
$$
 \frac{U_j}{U_{j-1}}\ge 1+\frac{\rho}{r_j-\beta}
                        =\frac{r_j+1}{r_j-\beta}.
$$
The remaining costs are at most $d(t(1+\eta))$ times
the sum of the logarithms of these cumulative ratios.
That sum telescopes to at most $\ln((t+1)R)$. The objective
defining $d$ extends continuously by zero at $r=\beta$,
so compactness gives right continuity in $t$. Letting
$\eta$ decrease to zero gives
$$
 \limsup_{N\to\infty} H_t(N,R)
 \le \frac{\ln(t/\beta)+d(t)\ln((t+1)R)}{\ln R}.
$$
This holds for real $N$ as well. Let $R$ grow for the
successive limits. For the bound from 1 use the same
estimate with fixed $R$ on successive intervals from $R^i$
to $R^{i+1}$. An initial finite set of bins and one last
partial bin cost a bounded amount as the endpoint grows.
Then send $R$ to infinity. The sum over all lengths gives
the trivial bound 1 in both limits. If $d(t)<1$, the
fixed-$R$ upper bound is strictly below 1 for some $R$.
Since the full harmonic sum on that interval divided by
$\ln R$ tends to 1, an unqualified length must occur
for every sufficiently large $N$.

## 4. Coupling the limits

Suppose $B<\infty$. Each constant run of $b(n)$ ends
since $A\ge\beta>0$. Mark only the last width $m$ of each
run, using the interval from $b(m)$ to $b(m)+m$, excluding
its right endpoint. Let $U(L)$ be the covered length before
$L$, counting truncated copies. We first prove
$$
                      \rho U(L)\le L+o(L).                   \tag{7}
$$
Discard marks starting before $\epsilon L$. Their union
has length $O(\epsilon L)+O(1)$ since $b(m)\ge\beta m/2$
eventually. The remaining marks have untruncated length
at least $\epsilon L/(B+1)$ for large $L$. Among marks
crossing the boundary keep the earliest starting one,
truncating both copies of that match to the same width.
It covers all truncated marks there. Take a minimal
subcover of the union of the remaining contained marks.
No point is covered three times, since of three intervals
through a point the two with extreme endpoints cover the
third. At most $2(B+1)/\epsilon$ contained marks remain.
Apply (4) at fixed $\epsilon$, then let $\epsilon$ decrease.
This proves (7) without a growing number of terms in (5).

An infinite final component would contradict (7) since
$\rho>1$. Order the finite components as in Section 3.
At $L=s_j+u_j$, (7) implies $u_j=O(s_j)$ and
$$
                \beta u_j+\rho U_{j-1}\le s_j+o(s_j).
                                                               \tag{8}
$$
Let $m$ be the last marked width in component $j$. The
next run begins at width $m+1$ and its mark has the same
start as the match of width $m+1$. Hence
$$
 \begin{aligned}
 s_{j+1}=b(m+1)&\le (B+o(1))m,\qquad m\le u_j,\\
 s_j+u_j=b(m)+m&\ge(A+1-o(1))m .
 \end{aligned}
$$
Thus $v_j=u_j/s_j$ stays bounded away from zero. Put
$y_j=U_j/s_{j+1}$ and $y=\liminf y_j$. By (8),
$\beta v_j+\rho y_{j-1}\le1+o(1)$, so $\limsup y_j<1/\rho$.
Every width $n$ in a run marked in component $j$ satisfies
$b(n)/n\ge s_j/u_j$. Consequently
$$
                 A\ge\frac{\beta}{1-\rho y}.
$$
The two bounds on $m$ also give
$$
 \frac{U_j}{m}\ge
 (y_{j-1}+v_j)\max\left\{\frac1{v_j},
                    \frac{A+1}{1+v_j}\right\}-o(1).
$$
For $0\le z<1$, $(z+v)/v$ is nonincreasing and
$(z+v)(A+1)/(1+v)$ is increasing. The maximum is least
at $v=1/A$, with value $1+Az$. Thus
$B y_j\ge 1+A y_{j-1}-o(1)$. Taking lower limits yields
$$
        (B-A)y\ge1,\qquad y\le\frac{A-\beta}{\rho A}.
$$
In particular $A>\beta$ and
$B\ge A+\rho A/(A-\beta)=A(A+1)/(A-\beta)$.
The minimum over $A>\beta$ occurs at
$A=\beta+\sqrt{\beta\rho}$ and equals
$(\sqrt\beta+\sqrt\rho)^2$. This proves (1).

## 5. Rational comparisons

For $c>0$, $d(t)<c$ if
$$
 t<\min_{r>\beta}r\left(\frac{r+1}{r-\beta}\right)^c .
$$
Indeed the objective for $d$ attains its maximum after
extension at $\beta$. The displayed minimum increases
with $\beta$, by comparison at the minimizing point.
Logarithmic differentiation gives its unique minimizer
as the positive root of
$$
            r^2-(\beta-1+c(\beta+1))r-\beta=0 .
$$
For $c=1$ this recovers the minimum in Section 4, proving
the fixed-interval assertion of (2).

For the two base choices respectively take
$b=17.65484757$ and $b=1.70951129$. Then
$b<\beta<b+10^{-8}$. To check this by small rational
sums, for $x=2,9/8,3/2$ put $z=(x-1)/(x+1)$ and
$$
 L(x)=2\sum_{i=0}^{15}\frac{z^{2i+1}}{2i+1},\qquad
 H(x)=L(x)+\frac{2z^{33}}{33(1-z^2)}.
$$
The logarithm series gives $L(x)<\ln x<H(x)$.
For $(a,x)=(3,9/8),(1,3/2)$ respectively, substitution
gives $bH(x)<aL(2)$ and $aH(2)<(b+10^{-8})L(x)$.
For the corresponding cutoffs $t_0=72.605617,8.723411$
one has $0<t_0-2b-1$ and
$(t_0-2b-1)^2<4b(b+1)$, as required in (1).

For the density bounds use the following rational brackets.
In each row let $l$ be the last entry and $u=l+10^{-6}$.
Use the triple value of $b$ in the first three rows and
the single-step value in the last two.

| $t$ | $c=p/q$ | $l$ |
| --- | ---: | ---: |
| 18 | 3/1000 | 17.707820 |
| 36 | 3/10 | 23.018293 |
| 72 | 99/100 | 35.618807 |
| 4 | 161/500 | 2.319113 |
| 8 | 9/10 | 3.620276 |

Explicitly, with $a=b-1+c(b+1)$ the rational comparisons
in every row are
$$
 \begin{aligned}
 b<l,\qquad l^2-al-b&<0<u^2-au-b,\\
 l^q(u+1)^p&>t^q(u-b)^p .
 \end{aligned}
$$
The first line brackets the minimizing root for $b$.
The second bounds the minimum from below using that
$(r+1)/(r-b)$ decreases. These comparisons involve
only integers after clearing powers of ten and $q$.
They prove all five bounds in (2).
