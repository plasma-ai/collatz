---
name: theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension/_proof
desc: |
  The missing block encodes low bits of the iterate of the
  least representative. Two nearby readings give a congruence
  for the intervening digits. The rational Subspace Theorem
  forces that block of digits to vanish at large depths.
tags: []
sources: []
created: 2026-12-24T04:47:00Z
updated: 2026-12-24T04:47:00Z
---

# theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension/_proof

***

We prove the
[[theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension/_index|criterion of L14535]].
Only the implication from the sampled bounds to a positive
integer uses the finite-place rational Subspace Theorem.

## 1. The missing block

Put $\theta=\log_2 3$. We use $3/2<\theta<8/5$ from
$2^3<3^2$ and $3^5<2^8$. For $T(2u)=u$, $T(2u+1)=3u+2$
on $\mathbb Z_2$, let $J_m$ count odd departures at dates
$0,\ldots,m-1$. Retain the paths satisfying
$B_m=5\theta J_m-4m>0$ at every $m\ge1$.

If two inputs first differ at bit $i$, counted from zero,
their difference has valuation $i$ at two. At each step of
equal parity this valuation drops by one. Thus their first
different departure parity is at date $i$. In particular
the $2^m$ input residues correspond bijectively to the
$2^m$ parity words. Every finite word satisfying the strict
inequalities through its length extends indefinitely by
odd steps. The compatible input residues give a retained
path.

Fix one such path and a depth $m\ge1$. Write $r_m$ for
its least residue modulo $2^m$. Each extra step costs at
most four units of $B$, attained by an even step. Hence
the first missing length is
$$
 h_m=\lceil B_m/4\rceil=\lceil5\theta J_m/4\rceil-m,
 \qquad 1\le h_m\le m .                                      \tag{1}
$$
The upper bound uses $J_m\le m$ and $\theta<8/5$.
At this length the all-even continuation gives
$-4<B_m-4h_m\le0$. Any odd step would add $5\theta>4$
to this terminal value. Earlier failure is impossible.
Thus just one block $z_m$ of $h_m$ extra input bits is
missing. Moreover (1) determines $J_m$ since $5\theta/4>1$.

For any lift $r_m+2^m z$ the first $m$ steps give
$T^m(r_m)+3^{J_m}z$. Exactly the multiples of $2^{h_m}$
have $h_m$ consecutive even departures, so
$$
 w_m=(-3^{J_m}z_m)\bmod 2^{h_m}
     =T^m(r_m)\bmod 2^{h_m}.                                 \tag{2}
$$
Both residues are least nonnegative. Write
$$
 q_m=\max(0,(4h_m-m)/5),\qquad
 a_m=\theta J_m-m .
$$
By (1),
$$
      a_m\le (4h_m-m)/5<a_m+4/5 .                            \tag{3}
$$

## 2. A positive integer passes the tests

A positive integer reaching one has $J_m/m\to1/2$, since
$1,2$ alternate. Hence $B_m/m\to5\theta/2-4<0$. A positive
integer on a retained path must miss one.

Every positive start through $100$ reaches one. Here is a
direct check. An even start decreases, and an odd start
$u>1$ congruent to one modulo four reaches $(3u+1)/4<u$.
For the others the following rows give successive odd sites,
each followed by the odd part of three times itself plus one.
The two lines beginning with $27$ and $233$ form one path.
$$
\begin{array}{l}
3,5,1\\
7,11,17,13,5\\
15,23,35,53,5\\
19,29,11\\
27,41,31,47,71,107,161,121,91,137,103,155,233\\
233,175,263,395,593,445,167,251,377,283,425,319,479,719,\\
\quad 1079,1619,2429,911,1367,2051,3077,577,433,325,61,23\\
39,59,89,67,101,19\\
43,65,49,37\\
51,77,29\\
55,83,125,47\\
63,95,143,215,323,485,91\\
75,113,85,1\\
79,119,179,269,101\\
87,131,197,37\\
99,149,7
\end{array}
$$
Process starts in increasing order through $100$. Every
start congruent to three modulo four occurs in the table.
The row beginnings increase, and a start already seen
in an earlier row reaches one with that row. Each new row
reaches one, a site on an earlier row or a site smaller
than its first entry. For example the row from $63$ joins
the path from $27$ at $91$. This proves the check by induction.

For any positive integer $x$ missing one, every site thus
exceeds $100$. At an odd site $u$ we have
$3u+1\le(301/100)u$. Put $\eta=\log_2(301/300)<1/200$,
using $\ln(1+1/300)<1/300$ and $\ln2>2/3$ by integrating
the tangent to $1/t$ at $3/2$ on $[1,2]$. Hence
$$
    1\le T^m x\le x2^{(\theta+\eta)J_m-m},\qquad
    \liminf_{m\to\infty}\frac{B_m}{4m}
       \ge\frac{5\theta}{4(\theta+\eta)}-1>\frac6{25}.        \tag{4}
$$
The last inequality uses $\theta>3/2$. Since $B_m$ tends
to infinity, there is a last minimum among $m\ge0$, with
$B_0=0$. If it is at $s$, then $T^s x$ has strictly
positive values $B_{s+i}-B_s$ at all depths $i>0$. This
proves that the tree contains a positive integer whenever
some positive start misses one.

Now let $x$ itself be a positive integer on a retained path.
By (1) and (4), $h_m\ge6m/25$ eventually. Also $r_m=x$
eventually, so (2) to (4) give
$$
 \log_2(1+w_m)\le\log_2(2x)+q_m+\eta m\le q_m+m/200
$$
for all large $m$. Both tests hold even before sampling.

## 3. Two readings constrain the intervening input

On a fixed retained path suppose both tests hold at all
sufficiently late samples. Take consecutive such depths
$m,n=m+d$. Then $0<d\le9m/100+o(m)$. Write
$$
 v=(r_n-r_m)/2^m,\qquad 0\le v<2^d,\qquad j=J_n-J_m .
$$
The intervening parity word acts by
$t\mapsto(3^j t+C)/2^d$ with $0\le C\le3^d-2^d$.
Indeed the numerator offset starts at zero and appending
bit $e$ after $i$ steps sends it to $3^e C+2^i e$,
giving the bound by induction. The word from $T^m(r_n)$
is the intervening word, so
$$
 2^d T^n(r_n)=3^j T^m(r_m)+C+3^{J_n}v .
$$
Since $B_n\ge B_m-4d$, (1) gives $h_n+d\ge h_m$.
Thus (2) gives
$$
 L=2^d w_n-3^j w_m-C\equiv U=3^{J_n}v\pmod{2^{h_m}} .        \tag{5}
$$

From (3), $a_n-a_m=\theta j-d\le(\theta-1)d$ gives
$q_n\le q_m+(\theta-1)d+1$. Bounding the three terms
of $L$ by the two position tests and $C\le3^d$ yields
$$
 |L|\le4\cdot 2^{q_m+\theta d+n/200}.
$$
If $q_m=0$, then $h_m-q_m\ge6m/25$ by the depth test.
Otherwise $h_m-q_m=(h_m+m)/5\ge m/4$ since $h_m>m/4$.
The saving follows from
$$
 \frac6{25}-(1+\theta)\frac9{100}-\frac{109}{20000}
 >\frac{11}{20000}>\frac1{2000}.
$$
In particular for all sufficiently late pairs,
$$
               2^d|L|2^{-h_m}\le 2^{-m/2000}.                 \tag{6}
$$

## 4. The intervening block must vanish

Suppose $v>0$ for infinitely many pairs. At large $m$,
$d<h_m$, so $U$ is nonzero modulo $2^{h_m}$ and (5)
forces $L\ne0$. By (1),
$\theta J_n\ge\theta J_m>4(m+h_m-1)/5>h_m$ for large
$m$, using $h_m\le m$. Thus
$$
                0<|L|<2^{h_m}<U .
$$
The real maximum norm of $(U,L)$ is at most $2^{3m}$ for
large $m$ since $U<3^n2^d$.

Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in dimension two, with $X,Y$ at infinity and three, and
$X,X-Y$ at two. These forms are independent at each place.
With $|p|_p=1/p$ their product on $(U,L)$ satisfies
$$
 |UL|\,|UL|_3\,|U(U-L)|_2
 \le v |L|2^{-h_m}\le2^{-m/2000}
 \le\|(U,L)\|_\infty^{-1/6000}.
$$
Here $|U|_3\le3^{-J_n}$ and (5) bounds $|U-L|_2$.
The stated theorem covers nonprimitive integer vectors.
Equivalently, dividing out a common positive factor $g$
divides the product by $(g|g|_2|g|_3)^2\ge1$ and cannot
increase the real norm. One proper rational subspace must
contain infinitely many
of these pairs. Since $U>0$, the ratio $L/U$ is constant
there. But
$$
 |1-L/U|_2\le2^{d-h_m}\longrightarrow0
$$
since $v_2(U)=v_2(v)<d$. This forces $L=U$ on that
subsequence, a contradiction.

Thus every sufficiently late pair has $v=0$. These blocks
cover every sufficiently high bit of the same input.
The first bit is one since $B_1>0$. The input is therefore
a positive integer.
