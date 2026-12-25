---
name: theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof
desc: |
  Count a prescribed suffix by exchanging pairs in its prefix.
  For short prefixes interchange the two paths and count the
  visitors in a ternary progression. For longer deadlines,
  increase the ternary width in the estimate for inserted zeros
  and pass to least ancestors.
tags: []
sources: []
created: 2026-12-24T03:50:02Z
updated: 2026-12-24T03:50:02Z
---

# theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof

***

For [[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526]]
use the notation of the statement, with binary logarithms. Sections
1 to 5 prove the relative estimate and its limitation. Sections 6
and 7 prove the count and concentration on both clocks. The latter
use only the size comparison from the first argument.
Section 8 uses the ballot bound at the binary length.

## 1. Counts on progressions

For departure bits $e_i$ put
$$
 Z_i=\theta J_i-i,\qquad R_t=\tfrac13\sum_{i<t}e_i2^{-Z_i},
 \qquad \chi=-\log(1-a)-h=\log_3(a/(1-a)).
$$
Iteration gives
$$
 T^t x=2^{Z_t}(x+R_t),\qquad
 1+R_t/x=\prod_{i<t:\ e_i=1}(1+1/(3T^i x)).                    \tag{5}
$$
A word of length $t$ has probability $2^{-ht+\chi Z_t}$ under
independent bits of bias $a$, whose law we write as $\Pr_a$.
Let $\Pr_f$ denote the fair law. We have $19/12<\theta<8/5$
by integer powers. In particular
$$
 5/8<a<12/19,\quad 0<\eta<1/6,\quad
 h+\chi=-\log(1-a)>7/5,\quad \chi-\eta>2/5.
$$
Here $h>H_2(2/3)=\theta-2/3$ by concavity of the binary entropy.
The last inequality uses $h+\eta=1$.

For a walk starting at height $s\ge-1$ under $\Pr_a$, the chance
of staying above or at $-1$ for $t$ steps and ending at any one
specified height $v\ge-1$ is at most
$$
                C(2+s)(2+v)(1+t)^{-3/2}.                         \tag{6}
$$
This is [[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, (2a)]]
with initial distance $1+s$ from the floor. Heights at a fixed
date are spaced by $\theta$.

We give two applications of
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 (1)]].
For a word of length $N$ take $m=\lfloor(1-\beta)N\rfloor$ with
a small fixed $\beta>0$. On an interval of $U$ successive indices
of a positive progression of step $3^b$ suppose
$$
              b=O(N),\qquad \log U\ge m+cN
$$
for fixed $c>0$. Take a single interval of at least $N/12$
positions in $[0,m)$ and pair consecutive letters there disjointly
from the left. Use the sums of those pairs and the literal unpaired
bits through $N$ and for a further $l\le 2\epsilon N$ letters as
the observation $\Pi$. Here and below a word through length $N$
stops just before departure $N$. In L14504 use $\kappa=1-a$,
$\zeta=1/12$, spacing parameter $3$ and the full interval of
index fractions. Choose $\beta<1/8$ so small and then
$0<\epsilon<\beta/20$ so that $N-m+2\epsilon N$ lies strictly
within its linear allowance for large $N$.

Let $\mathcal A$ impose any prescribed set of counts on each
prefix through $N$, including $Z_N\ge-1$. For each fixed $F>0$,
$$
 \sum_\pi\left|\#\{\mathcal A,\Pi=\pi\}
              -U\Pr_f(\mathcal A,\Pi=\pi)\right|
        \ll_F U2^{-\eta N}N^{-F}.                                \tag{7}
$$
The count is on the progression. Constants can depend on the
fixed parameters above. We can in particular restrict any event
in the literal bits by summing over the corresponding observations.

First use a complete block of $2^m$ indices. The first $m$ bits
run once through all words. Changing the index by $2^j$ preserves
the first $j$ bits and changes the next state by $3^{b+J_j}$,
which is odd. Thus a continuation also specifies one residue of
$T^m x$ modulo the corresponding binary power.

Give the first $m$ bits bias $a$. Fix the bits outside the
pairing interval and then average over them with their biased
weights. Put the count tests through $m$ inside L14504's event,
even if a test uses the order of a mixed pair. Given a profile
$\pi_0$ through $m$, the count $J_m$ is known. For any particular
continuation $w w'$ of lengths $N-m,l$, the remaining tests can
be run from $J_m$ and $w$. By L14504 the biased mass with this
continuation differs from $2^{-(N-m+l)}$ times the biased prefix
mass by at most $2^{-(N-m+l)}d_{\pi_0}$, where
$\sum_{\pi_0}d_{\pi_0}\ll_F m^{-F}$. The same $d_{\pi_0}$ work
for all continuations because the supremum over residues is
inside the sum in L14504.

As in [[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_proof|L14142, A block of consecutive starts]],
restoring the uniform index law multiplies each prefix mass by
$2^{-\eta m-\chi Z_m}$. Including the continuation weight gives
$$
 2^{-\eta m-\chi Z_m}2^{-(N-m+l)}
     =2^{-\eta N-\chi Z_N}\Pr_a(w)2^{-l}.
$$
On the retained words $2^{-\chi Z_N}\le2^\chi$. Summing the
errors proves (7) for complete blocks. The remaining indices
lie in another complete block. Its retained count is
$O(2^m2^{-\eta N})$ by the same estimate and the fair weight
bound, negligible by the index length assumption.

**One prescribed suffix.** For $N/4\le i\le N$, fix all bits on
$[i,N)$ and a height $Z_i=s\ge-1$. With $Z_j\ge-1$ for $j\le i$
the count is at most
$$
          C U2^{-N+hi-\chi s}(2+s)(1+i)^{-3/2}.                  \tag{8}
$$
There is no constraint after $i$ besides the prescribed bits.
Use the pairs in $[0,\lfloor N/8\rfloor)$. If $i<m$, prescribe
the suffix up to $m$ **before** applying L14504. Those bits
are literal and cost exactly $2^{-(m-i)}$ in the uniform block.
Tilt only the first $i$ bits, fixing the literal bits outside
the pairing interval before averaging. Test the one remaining
continuation, of fair weight $2^{-(N-m)}$. Restoring the
prefix weight gives the factor $2^{-N+hi-\chi s}$ times the
biased prefix probability plus error inside the same factor
of $O_F(N^{-F})$. If $i\ge m$, apply the complete-block
argument through $m$ and sum only over the free words $w$
on $[m,i)$. The weight is now
$$
          2^{-\eta m-\chi Z_m}2^{-(N-m)}
               =2^{-N+hi-\chi s}\Pr_a(w).
$$
The same error bound follows. In both cases apply (6) and
take $F>2$. Extend any remainder to a complete block as before.

**Offsets.** On $Z_j\ge-1$ through $N$ the count and even the
sum of $(1+R_N)^2$ are $O(Uw_N)$. Indeed bound $R_N$ by
$\sum_{i<N}2^{-Z_i}$. Expand the square and apply (7) for each
choice of at most two dates and heights. The number of choices
is polynomial in $N$ and the extra factors are bounded on this
floor. For the fair estimate restore the weight
$2^{-\eta N-\chi Z_N}$ after applying (6) to the pieces between
the cuts under $\Pr_a$. For two dates $i\le j$ the factors in
the sums over their heights $s,t$ and final height $v$ are
bounded by a constant times
$$
        2^{-s-t-\chi v}(2+s)^2(2+t)^2(2+v).
$$
Their sum is bounded uniformly by spacing. The convolution of
three copies of $(1+i)^{-3/2}$ is $O((1+N)^{-3/2})$ since
one duration is at least $N/3$ and the others have summable
weights. This includes coinciding cuts. With fewer cuts omit
the corresponding factors. The same calculation without offsets
bounds the count with $Z_N>K\ge1$ by
$O((2+K)2^{-\chi K}Uw_N)+o(Uw_N)$ for fixed $K$.

## 2. Reducing to the last smaller site

We approximate $S$ by a prefix floor test and bounded observations
at the two ends. Throughout Sections 2 to 4 assume
$L\ge(1-\epsilon)n$. All estimates allow any fixed change in the
deadline since (7) has slack in both the block and continuation
lengths.

For $x>\sqrt X$ and $n\le2L$, absence of descent through $n$
is equivalent for large $X$ to $Z_i\ge0$ for $0\le i\le n$.
Sufficiency follows from (5). Conversely the product on such a
path is $1+O(L/\sqrt X)$. We use the separation in
[[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_proof|L14142, The two size tests]].
For integers $j,k\ge0$ of order at most $L$, a ratio
$3^k2^{-j}\ne1$ differs from one by at least $2^{-o(L)}$.
Indeed on $(2^j,3^k)$ take the difference and second coordinate
at infinity, the coordinates at two and three. The product is
$|1-3^k2^{-j}|$. An exponentially small product forces a fixed
rational line infinitely often by the Subspace Theorem. A line
fixes the ratio, which is impossible. This argument works in
either direction. In (1) the omitted starts cost $o(Xw_n)$.

Write $Y=T^n x$ and work on no descent through $n$. Given an
arbitrarily small allowed multiple of $Xw_n$, we may retain only
$$
         x\ge c_0 X,\quad Z_n\le K,\quad R_n\le C_0,\quad
         T^q Y<c_0 X                                             \tag{9}
$$
for fixed $c_0>0,K,C_0,q$. First take $c_0$ small by the
progression count through $c_0 X$, then $K,C_0$ large by the
offset and terminal bounds. Now $Y\le2^{K+1}X$. In a fair
extension of length $q$ the fraction of ones is at most $9/16$
except with probability exponentially small in $q$. Then the
gain is at most $2^{-q/10}$ and the additive offset at output
is at most $(3/2)^q$. Use (7) with the extra $q$ bits and
choose $q$ large after the other cuts. All cuts are for counting.
In particular the decision for $S$ will read no future bits.

At fixed $Y$ there are $O_K(1)$ possible counts $J_n$ and at
each count $x=2^{-Z_n}Y-R_n$ gives at most $1+\lfloor C_0\rfloor$
starts. Write $M_0$ for this multiplicity bound. These cuts
adapt [[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof|L14064, Cutoffs on all starts without descent]].

Contact by $n$ is equivalent to a smaller start visiting $Y$,
since a visitor can follow the same tail. Restart at the last
site $w<x$ before reaching $Y$. If its remaining duration is $t$,
then $t\ge1$, $w\ge(2x-1)/3$ and $T^j w\ge x$ for $1\le j\le t$.
For one $w$ take the earliest eligible arrival at any retained
endpoint, say at date $t_0$. Its orbit is below $c_0 X$ at
$t_0+q$. No arrival at or beyond that date can qualify with
this last smaller site for any retained reference. Thus $w$
serves at most $qM_0$ references, with no bound on $t_0$.

For $t>n+B_0$ the path from $w$ has no descent through $n+B_0$.
By (5) it satisfies the floor $-1$ through that date. Counting
all such $w\le X$ by Section 1 bounds the loss by
$O(qM_0 2^{-\eta B_0}Xw_n)$ for each fixed large integer $B_0$.

## 3. Durations between the two ends

Suppose $B_0<t<n-B_0$. Write
$$
 r=J_n(x),\quad j=J_t(w),\quad b=r-j,\quad d=n-t.
$$
The visitor stays above the floor $-1$ in walk height by (5).
Since $Y\le2^{K+1}x$ for large $X$ and $w\ge x/2$,
$$
       -1\le\theta j-t\le K+3,\qquad \theta b=d+O_K(1).
$$
Take $B_0$ large enough that $j,b>0$. Cut the reference word
just before the first of its last $j$ ones. At that date $i$,
$J_i=b$ and $s=Z_i=\theta b-i\ge-1$. For each choice of indices
and counts we seek the following bound divided by $Xw_n$,
with constants depending on the cuts in (9),
$$
      O\left(\frac{n^{3/2}(2+s)2^{-(h+\chi-1)s}}
                  {(1+i)^{3/2}(1+t)^{3/2}}\right).              \tag{10}
$$

For $i\ge n/4$ count visitor words first. By (6) and the
weight at the prescribed height there are
$O_K(2^{ht}(1+t)^{-3/2})$ such words. Each fixes $Y\bmod3^j$.
For fixed $i,j,r$ the reference suffix has fixed gain and offset
at most $2^s C_0$, since its offset is $2^s(R_n-R_i)$.
Each compatible suffix can be lifted to the same sufficiently
large endpoint in the prescribed class. Indeed its input varies
by $2^{n-i}$ and its output by $3^j$. At this common output,
the differences of offsets are integers, and distinct suffixes
have distinct inputs. There are therefore $O_{C_0}(2^s)$
possible suffixes. Apply (8) to each, obtaining (10) since
$i+t=n-s+O_K(1)$.

For $i<n/4$ and $d>n/2$, count reference prefixes by (6),
then use at most $1+X2^{-n}$ starts for each full word. This
costs a factor $O(2^{\epsilon n})$ over (10), but
$s\ge n/4-O_K(1)$. Since $h+\chi-1>2/5$, the sum over these
indices is negligible.

For $i<n/4$ and $d\le n/2$, count the visitors in a progression
instead. Now $t\ge n/2$. Set $\Delta=d-i$, $V=T^i x$ and
$P=2^{(-\Delta)_+}V-2^{\Delta_+}w$, an integer. Equality at
the endpoint gives
$$
 \begin{aligned}
 w+R_t(w)&=3^b2^{-d}(x+R_n(x)),\\
 V-2^\Delta w
   &=2^\Delta\big(R_t(w)+3^b2^{-d}(R_i(x)-R_n(x))\big).
 \end{aligned}
$$
Since $\Delta=s+O_K(1)$ and $s\ge-1$,
$|P|\ll_{K,C_0}2^s(1+R_t(w))$.
Each reference prefix fixes $V\bmod3^b$. Thus $P$ fixes
one residue of $w$ modulo $3^b$, the coefficient of $w$
being a binary power. Its index length through $X$ has logarithm
$$
       L-\theta b+o(1)\ge t-\epsilon n-O_K(1)
                         \ge(1-2\epsilon)t-O_K(1).
$$
This permits Section 1 at length $t$, with $b=O(t)$.
The offset square bound on the visitor floor gives at most
$$
         O_{K,C_0}\big(X3^{-b}w_t(1+|P|2^{-s})^{-2}\big)
$$
visitors in that class for this $P$. Each determines $V$ and
hence $x$ at the fixed prefix. Sum the weights in $P$ at cost
$O(2^s)$. By (6) there are
$O(2^{hi-\chi s}(2+s)(1+i)^{-3/2})$ prefixes. The exponential
part after division by $Xw_n$ is as in (10) because
$$
      hi-\chi s-\theta b+\eta d+s=-(h+\chi-1)s+O_K(1).
$$

At fixed $t$ there are boundedly many $r,j$. For $i\ge n/4$
cancel the $n^{3/2}$ against the first denominator and sum the
height factor over $i$ by spacing. The sum over $t>B_0$ costs
$O(B_0^{-1/2})$. For short $i$ in the last case cancel against
the second denominator. At fixed $i$, the heights $s=\theta b-i$
have bounded repetitions since both terminal heights are bounded.
Also $i+s\ge B_0-O_K(1)$. Either $i\ge B_0/3$ or the height
sum has an exponentially small tail. Including the negligible
case, the loss relative to $Xw_n$ is $O_{K,C_0}(B_0^{-1/2})+o(1)$.
We can now fix $B_0$.

## 4. Testing the remaining durations

**Nearly equal durations.** Suppose $|t-n|\le B_0$. We adapt
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_proof|L14064, Near durations]]
so only an initial quarter of either path is inspected. Put
$p=(n-t)_+$, $p'=(t-n)_+$ and let $\tau$ be the first $i\ge0$
with $U_i=T^{p+i}x$ equal to $V_i=T^{p'+i}w$. It is at most
$\min(n,t)$. Consider a dyadic scale $M\le\tau<2M$. Equality at
that meeting and the common tail give
$$
 \begin{aligned}
 d&=J_n(x)-J_t(w)=J_{p+\tau}(x)-J_{p'+\tau}(w),\\
 w&=F x+c,\qquad F=2^{p'-p}3^d,\qquad
 c=F R_{p+\tau}(x)-R_{p'+\tau}(w).
 \end{aligned}
$$
The offsets are $O_{B_0}(1+M)$ by the floor. Thus
$F=(w+R_{p'+\tau}(w))/(x+R_{p+\tau}(x))$ lies in $[1/2,2]$
for large $X$. Hence $d=O_{B_0}(1)$ and $|c|\ll_{B_0}1+M$.
By integrality the denominator of $c$ divides
$2^p3^{(-d)_+}$. There are $O_{B_0}(1+M)$ relations to test.

For each relation fix the two deleted words of lengths $p,p'$.
On the aligned paths write $V_i=3^{k_i}U_i+c_i$, where
$k_i=d+J_{p'+i}(w)-J_{p+i}(x)$. At $i=0$ the intercept is
fixed and must have odd denominator for an actual pair. If the
two next bits are $e,f$ respectively, then
$$
 f\equiv e+c_i\pmod2,\qquad
 k_{i+1}=k_i+f-e,\qquad
 c_{i+1}=(3^f c_i+f-3^{k_{i+1}}e)/2.
$$
This preserves odd denominators. One can therefore read either
path forward and simulate the other in the $2$-adic integers.
Whether the next bits mismatch is known from the earlier bits
in either reading.

Inspect only $m_0=\lfloor M/8\rfloor$ aligned steps. Including
the deleted words, each inspection ends in the first quarter of
the corresponding path for large $n$. Fix any $A_0>0$. On a
single path of independent bias $a$, the event of at least
$r_0=\lceil C\log M\rceil$ mismatches with at most half ones
among the first $r_0$ mismatching bits costs $O(M^{-A_0})$
for $C$ large enough. Indeed expose separate independent lists
for matches and mismatches, using predictability to choose the
next list. Bound the lower tail on the first $r_0$ entries of
the mismatch list without conditioning on their use. If there
are $r_0$ mismatches on the actual pair, one of the two readings
must incur this exception because the selected bits are
complementary.

Two further exceptions on the reference alone cost
$O_{B_0,A_0}(M^{-A_0})$ in biased probability.
First, a run of $v$ agreements starting at $i$ with $k_i\ne0$
requires
$$
                  (3^{k_i}-1)U_i+c_i\equiv0\pmod{2^v}.
$$
The exponent has magnitude $O_{B_0}(1+M)$. Successive squaring
gives $v_2(3^{k_i}-1)=O_{B_0}(\log M)$ for large $M$, also for
negative exponents. Given the past, the congruence prescribes
at least $v-O_{B_0}(\log M)$ further bits by parity lifting
when this difference is positive. Their probability is at most
$a^{v-O_{B_0}(\log M)}$. Sum over the possible starts of runs to
exclude lengths greater than a sufficiently large multiple of
$\log M$.

Second, the centered reference walk through the inspected
prefix has absolute heights $O_{B_0,A_0}(\sqrt{M\log M})$
except with the stated probability by the bounded increment
tail and a union bound. On actual pairs at $k_i=0$ the difference
$$
 V_i-U_i=2^{Z_{p+i}(x)}
         \big((c+R_{p'+i}(w))/F-R_{p+i}(x)\big)
$$
is a nonzero integer since $i<\tau$. By the floor and this
height bound its magnitude is at most
$O_{B_0}(1+M)2^{O_{B_0,A_0}(\sqrt{M\log M})}$. An agreement
run requires $2^v\mid V_i-U_i$, so has length
$O_{B_0,A_0}(\sqrt{M\log M})$. The exponent stays constant
during a run. With fewer than $r_0$ mismatches these bounds
cover only $O_{B_0,A_0}(\sqrt M(\log M)^{3/2})<m_0$ dates
for sufficiently large $M$.

To count either marginal exception with biased probability $u$
on an initial $l_0\le N/4$ bits, use (7) at $N=n$ or $N=t$
on starts through $X$, keeping the initial quarter literal.
Impose the floor $-1$. At height $s$ after the initial bits
apply (6) on the remainder and sum over the terminal heights
$v$ with weight $2^{-\eta N-\chi v}$. Since $s\le l_0$,
the count divided by $Xw_n$ is
$$
                 O_{B_0}((1+l_0)u)+O_{B_0,F'}(n^{-F'})
$$
for any fixed $F'>0$. For the visitor reading at fixed lag,
each $w$ gives at most $M_0$ references by (9). No joint
independence of the paths is used. Sum over the $O_{B_0}(1+M)$
choices of relations and deleted words at each scale. Since
$l_0=O_{B_0}(1+M)$ and $M\le n$, taking $A_0,F'>5$ makes
the relative loss for $\tau$ beyond a large fixed cutoff
arbitrarily small.

For bounded $\tau$ enumerate the short words ending at the
aligned meeting. The affine relation tests the visitor's
integrality and prescribed parities from bounded binary and
ternary residues of $x$. Initial parities give the binary
residue. The finitely many inequalities $1\le w<x$ and
$T^j w\ge x$ from its first step through the meeting stabilize
for large $x$, using the constant term in case of equal slopes.
After that meeting the reference has no descent. The test
therefore uses only bounded initial bits and trits.

**Short durations.** For $t\le B_0$ require at least $B_0$ ones
in a final block of fixed length $m_1$. On $Z_n\le K$ the loss
divided by $Xw_n$ is at most
$$
   O_K\left((2+m_1)\Pr_a(J_{m_1}<B_0)\right)+o(1).
$$
Indeed, use (7) with these bits literal. Given the suffix and
terminal height the earlier height is fixed and at most $K+m_1$,
so (6) on the prefix gives the bound after restoring fair weights.
Take $m_1$ large after $B_0$.

The suffix now fixes $Y\bmod3^{B_0}$ by (5). For each short
word reverse its steps from $Y$, testing the odd inverse
$(2y-1)/3$ at $y\equiv2\bmod3$ and using $2y$ for the even
inverse. These tests need only that residue. With $j$ visitor
ones and $r=J_n(x)$ the source is
$$
              w=2^{t-n}3^{r-j}(x+R_n(x))-R_t(w).
$$
The slope is bounded above and away from zero by (9), and
$r>j$. Its distance from one is at least $2^{-o(n)}$ by the
separation in Section 2 applied at scale $n$. The additive
terms are bounded in terms of the cuts. Thus the slope alone
decides $w<x$ and positivity holds for large $n$. Accepting
any smaller visitor here is sufficient.

## 5. The relative comparison and the obstruction

Complement the union of the two detections in Section 4.
Sections 2 to 4 show that given $\xi>0$, for all large $n$
the event $S$ agrees up to $\xi Xw_n$ errors with the test
$Z_j\ge0$ through $n$ and a decision using only $n,J_n$,
bounded initial and final bits and bounded initial trits.
The test is the same for all admissible $X$. Only the estimates
used $x/X$ or the future drop in (9).

For $E$ add a fixed number $q_1$ of future bits. With arbitrarily
small relative loss, there is an odd site below $x$ between
dates $n$ and $n+q_1-1$. Indeed retain the first three cuts in
(9). For a fair extension, except with probability exponentially
small in $q_1$, every prefix of length between $q_1/2$ and
$q_1$ has at most $9/16$ ones as a fraction of its length,
and there is a one in the last half. Use (7) and take $q_1$
large. The gain bound of Section 2 puts those late sites below
$x$. For the entire extension the additional offsets are
bounded in terms of the cuts and $q_1$, so separation makes the
drop tests equivalent to $Z_i<0$.

Find the first such odd drop at $d$. It is shared automatically.
Require $H>n$ and, if there is an odd date in $[n,d)$, require
$H>i$ at the last such date $i$. These are exactly the extra
checks needed since sharing persists. An earlier even drop
would keep the path below $x$ until its next odd site, so there
is no descent through $i$. Apply the preceding approximation at
each of the finitely many enlarged deadlines with errors chosen
after $q_1$. The extra prefix floor tests and total counts
are read from $J_n$ and the added bits. This gives the same
form of approximation for $E$, now with bounded future bits.

Use (7) with the pairing interval from (1) and enough literal
future bits for both the decision and the observation. Split
the starts by the larger of the observed and required trit
precisions, say $b$. Each progression has log index length
at least $(1-2\epsilon)n-O(1)$, more than sufficient in (7).
The separate errors sum in proportion to the lengths. The
integer class weights differ in total from uniform by at most
$O(3^b/X)=o(w_n)$. The prefix floor tests go inside (7),
and the remaining decision is read from its profile, literal
bits and the fixed class. Consequently the vector of masses
for either integer event and $O$ differs in sum of absolute
errors by at most $\xi w_n+o(w_n)$, up to rounding the cutoff,
from the vector for that same decision on fair bits and one
independent ternary integer.

To identify the limiting comparison, hold $n,l,e$ fixed and
send a second cutoff through powers of two to infinity.
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1) and (2)]]
give the limiting first shared date jointly with any fixed
number of initial bits and trits by conditioning on them in
each octave. The classes have limiting uniform weights by
parity lifting and coprimality. The dyadic mixture has the
same limit since bounded octaves have vanishing weight.
At any fixed positive date the drop test agrees for large
starts with $Z_i<0$ by (5) and $3^{J_i}\ne2^i$. For $E$
truncate the search for the first odd drop, then remove the
truncation. Its limiting tail vanishes by negative drift
and infinitely many ones under the fair law. Thus the limiting
vector is precisely $Q(A,O=\cdot)$. Comparing both cutoffs
with the same decision and letting $\xi$ decrease proves the
error in (1).

At $X=2^n n^{512}$, L14061 gives $P_X(A)\asymp w_n$ for
both events. This proves the size assertion in (1). After
normalization the observation laws at any admissible cutoff
and at this particular cutoff have distance tending to zero.
The profile fixes the entire walk $Z_i$ through $n$ up to
uniform error $\theta$ by choosing either order of each
mixed pair. Also (5) on no descent gives
$\log(T^i x/x)=Z_i+o(1)$ uniformly for $x>\sqrt X$, whose
complement is negligible even conditionally. The excursion
law of [[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064 at the particular cutoff]]
therefore transfers to the scale in (1).

**Support.** Under $Q$, $S$ requires $Z_n\ge0$ since the empty
incoming word passes at a negative height. Under $\Pr_a$ the
number of mixed pairs in (2) is binomial with parameters
$k,2a(1-a)$, even for nonadjacent pairs. Its upper tail beyond
$2a(1-a)k+n^{2/3}$ is exponentially small in $n^{1/3}$ or
empty. Restoring fair weights on $Z_n\ge0$ and dividing by
$Q(A)$ costs at most $O(n^{3/2})$. Outside this tail each
observation has unconditional $Q$ mass at most
$$
                   2^{-n-l-\theta e+2a(1-a)k+n^{2/3}},
$$
since each mixed pair has two orders. The integer support on
$A$ has size at most $X2^{-\eta n+o(n)}$, using L14501 (a)
on no descent when $L\le n$, and (1) just for the count
when $L>n$. Divide the displayed bound by $Q(A)$ and sum
over that support. By (2) the result tends to zero. Hence
the conditional total variation distance tends to one.

## 6. A word bound at the longer deadline

Put
$$
             d_*=\frac{47}{142},\qquad
             A_*=\frac{a(1-a)}{a^2+(1-a)^2}.
$$
In a word of length $m<n\le2m$ prescribe all bits outside
at most two free intervals of total length $M\asymp m$. Fix
the number $k$ of free ones and put $Z=\theta k-M$,
$\ell=n-m$. Let $C$ count the words whose starting residues
modulo $2^n$ lie in any given interval of $2^m$ consecutive
residues. For sufficiently small fixed $\rho>0$, uniformly
when $Z\ge0$ and $(\ell/M-d_*)_+\le C_1\rho$, we have
$$
 \log C\le hM-\ell-(\chi-O_{C_1}(\rho))Z+
                         O_{C_1}(\rho^2m)+o_\rho(m).             \tag{11}
$$
Use $\log0=-\infty$. The constants in the two big O terms
are independent of sufficiently small $\rho$. We need the
quadratic loss even for a deadline just beyond $(142/95)L$.

We use the block estimate in
[[theory/g2_divergence/L14186_delayed_first_contact/_proof|L14186, (10) to (15)]],
including the partition and separation lemmas there from
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
We detail the change of exponent. The ternary law in L14186 (10)
comes from the last $j$ ones of a block of length $d$ with
$j$ ones. Read backwards through those ones, the numerator
modulo $3^j$ is $2^d\sum_{i=1}^j3^{i-1}2^{-s_i}$ with
$s_i$ the successive cumulative gaps. Under bias $a$ the
mass of a word is at most the geometric gap mass because
the remaining zeros have weight at most one. The numerator
measure at this count, even with further restrictions, is
dominated by a unit multiple of the law in
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index|L14501 (d)]].
With $r=71/59$, $1/r-1/2=d_*$. Converting uniform probability
norms to counting norms, L14186 (10) holds with factor
$3^{15d_*}(3^j)^{-d_*}$. The constant costs $O(1)$ in the
log per block. The number of blocks stays bounded before
taking the limit in $m$.

In L14186 (12) the ternary replacement probability is now
$2d_*$. The intervals allowed by (11) and (13) there depend
only on the block lengths, counts and separation margins.
In particular the two adjacent blocks used for the spacings
are in the same piece, so prescribed positions between free
intervals do not cost any required ones. At positive score
$z=\theta t-1$ for piece frequency $t$, the log width per
letter in L14186 (13) is $1+z$ up to the partition errors, and the
cover and ternary modulus have equal log length up to the
same errors. Hence the last row of (14) there contributes
$d_*(1+z)$ per letter to the expected width of each group,
without changing its saving.

Explicitly the choices of saving $\sigma$ and width $\omega$
needed from that argument, with $\sigma_0=\eta+\chi z$, are
$$
 \begin{array}{c|c|c}
 \text{score and base}&\sigma&\omega\\ \hline
 -1\le z<-1/2,\ 2 &\log(5/4)+t\log(3/5)&(15/17)(1+z)\\
 -1/2\le z\le0,\ 2 &\sigma_0&A_*\\
 z>0,\ 3 &\sigma_0&d_*(1+z)\\
 z>0,\ 2 &\sigma_0-A_*z&A_*(1+z)
 \end{array}
$$
The first row uses bias $3/8$, the other three use $a$.
As in L14186 (15),
for each list of pieces and local counts, with bars denoting
free-length averages, the log count is at most
$$
 M-\ell-M\min(\bar\sigma,\bar\sigma+\bar\omega-\ell/M)+o(m).      \tag{12}
$$
Indeed the two group norms give the combined gain
$\min(\ell,M\bar\omega)$, and the change of bias and cover costs
give $M\bar\sigma$. Mixtures are realized in each piece by
rounding the proportions of block pairs, with one block in
each group. L14186 takes the number of pairs large, the
partition error and separation margins small, all before
taking $m$ large. The polynomial number of lists costs $o(m)$.

Here $A_*\ge84/193>d_*+1/10$ by $1/2<a<12/19$.
For $z\le0$ the indicated rows give
$$
        \sigma\ge\sigma_0,\qquad
        \sigma-\sigma_0+\omega\ge d_*+1/10 .
$$
For the first row check the affine expressions at $-1,-1/2$.
At $-1$, $\sigma_0<-2/5$ and $\sigma=\log(5/4)>6/19$.
At $-1/2$, $\sigma_0<0$ by $\chi>2/5$ and $\eta<1/6$,
while $\sigma>6/19-a/2>0$ and $\omega=15/34$.
The log bound follows from $5^{19}>2^{44}$.

Put $d_+=(\ell/M-d_*)_+$. Start with the ternary row on
positive pieces. If the share of nonpositive pieces is at least
$10d_+$, both arguments of the minimum in (12) are at least
$\overline{\sigma_0}=\eta+\chi Z/M$. Otherwise the positive
share exceeds half and $\overline{z_+}\le Z/M+10d_+$.
Switch a fraction $20d_+$ of each positive piece to the binary
row. This gains at least $d_+$ in average width. Both arguments
now reach at least
$$
             \overline{\sigma_0}-20d_+ A_*(Z/M+10d_+).
$$
Since $d_+\le C_1\rho$, (12) gives (11) without any smallness
restriction on positive $Z$.

## 7. Counting simultaneous deadlines

For finite $H$ we have $B=J_H$. Once sharing starts it persists
to the next odd site, and any string of halvings is finite.
For finite $D$, contact occurs by $D$ and (5) gives
$\theta J_D<D$. Thus $H\le D$ and $\theta B\le D$ in the
extended order, so $\mathcal C$ requires $D>N$. L14501 (a)
at $\lfloor N\rfloor$ gives the upper half of (3).

**Producing references.** Put $m=\lfloor L\rfloor-1$ and for
small fixed $\rho>0$ set
$$
 q=\lfloor\rho m\rfloor,\qquad n=\lceil N\rceil+2q,\qquad
 r=16q,\qquad H_0=2^{m-2q}.
$$
Apply [[theory/g2_divergence/L14186_delayed_first_contact/_proof|L14186, (7), (8) and Lower count by successive digit matches]].
Here $q,m-q,n-m,r$ are all of order $m$ at fixed $\rho$ and
$n+r\le2m$ eventually. Its two required margins
$$
      A_*(n-q)-(n-m),\qquad A_*(n-q)+r/2-(n+r-m)
$$
are positive by fixed multiples of $m$ since $1-L/N\le d_*<A_*$
and $\rho$ is sufficiently small. Its matching argument uses
binary estimates at the two biases $a,1/2$ and the chapter's
digit noise lower bound. It gives at least $2^{E_0-o_\rho(m)}$
starts $x\in[2^m,2^{m+1})$ with
$$
 \begin{aligned}
 E_0&=m-q-\eta(n-q),\\
 Z_i(x)&=(\theta-1)q+o_\rho(m) \quad(q\le i\le n),\\
 J_{n+j}(x)-J_n(x)&=j/2+o_\rho(m)\quad(0\le j\le r),
 \end{aligned}
$$
and the first $q$ bits all one. Thus $T^i x>x$ for $1\le i\le n$.
With $Y=T^n x$, all states through the added $r$ steps are at
least $2^{m-r}$, so the log correction in (5) is $o(1)$. Hence
$$
 \log T^rY\le m+(\theta-1)q-(1-\theta/2)r+o_\rho(m)<\log H_0
$$
since $16(1-\theta/2)>1+\theta$.

**Removing short arrivals.** Restart every visitor from below
$x$ at its last $w<x$ before $Y$ as in Section 2. Remove the
reference if some such path satisfies either inequality
$$
              t\le n-\theta q-1,\qquad J_t(w)\le J_n(x)-q.       \tag{13}
$$
We recall the insertion of L14186 (3) to (5) to specify exactly
the application of (11). Either test implies $t=O(m)$, since
$Y>w$ and $Y/w\le2^{2J_t(w)-t}$. On both paths the offsets
at all relevant dates are $O(m)$ by (5) and the last smaller
site condition. Put $d=n-t$, $b=J_n(x)-J_t(w)$. Then
$$
 \lambda=3^b2^{-d}
   =\frac{w+R_t(w)}{x+R_n(x)}\in[1/2,1+O(m2^{-m})].
$$
As $d\le\theta b+1$, either test gives $b\ge q$. At the first
$i$ with $J_i(x)=b$ we have $i\ge q$ and
$$
 \Delta=d-i=Z_i(x)-\log\lambda=(\theta-1)q+o_\rho(m)>0,\qquad
 P=T^i x-2^\Delta w=O(m2^\Delta).
$$
Indeed $P/2^\Delta=\lambda(R_i(x)-R_n(x))+R_t(w)$.
Translating $x$ by $-2^i3^{-b}P$ modulo $2^n$ preserves its
first $i$ bits and gives $2^\Delta w$ at date $i$ modulo
$2^{n-i}$. The new word consists of that prefix, $\Delta$
zeros and the visitor word. Its total count is still $J_n(x)$.

At fixed indices and $P$ this translation is injective into
an interval of $2^m$ residues. Prescribe the first $q$ ones
and the inserted zeros. The remaining at most two free intervals
have total length $M=n-q-\Delta$, count $k=J_n(x)-q$ and
score $Z=\Delta+o_\rho(m)>0$. Thus $\ell=n-m$ satisfies
$\ell/M\le d_*+O(\rho)$ for large $m$. There are polynomially
many choices of indices and counts, and $O(m2^\Delta)$ choices
of $P$ for given indices. By (11) the log count removed is at
most the largest corresponding bound
$$
 \begin{aligned}
 \Delta+hM-\ell-\chi Z+O(\rho^2m)+o_\rho(m)
    &=E_0-(\chi-\eta)\Delta+O(\rho^2m)+o_\rho(m).
 \end{aligned}
$$
This saves a positive multiple of $m$ for small fixed $\rho$.
At each remaining reference, **every** path from below it
to $Y$ exceeds both thresholds in (13), since restarting
only shortens the two clocks. The reference itself exceeds
them as well.

**Taking least ancestors.** Each endpoint has $O(m^2)$
references, since $x=2^{-Z_n}Y-R_n(x)$ and there are $O(m)$
terminal counts and offsets of magnitude $O(m)$. Keep endpoints
with at least one remaining reference. Remove those reachable
at any time from below $H_0$. On any such path take the last
$w'<H_0$ before the endpoint. Its ensuing duration exceeds
$n-\theta q-1>N$, and it has no descent through that duration.
Use L14501 (a) at size $H_0$ and deadline
$\lfloor(N/L)\log H_0\rfloor$. The first eligible endpoint
from $w'$ forces a return below $H_0$ within $r$ further
steps, so each $w'$ gives at most $r+1$ endpoints. The log
count lost is at most
$$
 (1-\eta N/L)(m-2q)+o_\rho(m)\le E_0-\Omega_\rho(m)
$$
since $E_0=m-\eta N-(1+\eta)q+O(1)$ and
$2(1-(142/95)\eta)>1+\eta$.

For each surviving endpoint $Y$ choose its least positive
ancestor $y$ over all visiting times. Then $H_0\le y\le x<Y$.
If $y=x$, use the reference visit. Otherwise take any visit
from $y$. Its duration exceeds $N$ and its odd count exceeds
$$
          J_n(x)-q=(N+q)/\theta+o_\rho(m)>v .
$$
No smaller start can reach a site through this arrival, since
it could follow the path to $Y$. This protects the indicated
odd departures even when $Y$ is even. Therefore $y\in\mathcal C$.
Each such $y$ gives at most $r+1$ endpoints. After the first
one it falls below $H_0$ within $r$ steps, and every subsequent
endpoint after that fall would have an ancestor below $H_0$.
The polynomial losses leave at least $2^{E_0-o_\rho(m)}$ starts.
Let $m$ grow and then $\rho$ decrease to zero. All margins
were uniform in $N/L$ in the stated range, proving (3).

**Concentration.** Fix $\delta>0$ and take $\rho>0$ sufficiently
small compared with $\delta$. For $D>N+\delta L$ test only
through $n=\lfloor N+\rho L\rfloor$. Put $m=\lfloor L\rfloor$.
Apart from $x\le\sqrt X$ the size comparison in Section 2 gives
$Z_n\ge0$. Cover the starts by two intervals of $2^m$ residues.
Use (11) with $M=n$, since $(n-m)/n\le d_*+O(\rho)$. Summing
over counts, with the coefficient of $Z_n$ negative, gives
log count at most
$$
               L-\eta N-\eta\rho L+O(\rho^2L)+o_\rho(L).
$$
This saves a fixed positive multiple of $L$, and so does the
omitted range through $\sqrt X$. This controls all three upper
tails, including infinite dates.

If $H<N-\delta L$ on $\mathcal C$, then $N=\theta v$ and
$\theta J_H=\theta B>N$. For each possible date $i=H\le m$
there are at most $1+X2^{-i}$ lifts per word and the tilted
weight bound gives log count at most
$$
                   L-\eta i-\chi(N-i)+O(1).
$$
Indeed each allowed word has biased mass at least
$2^{-hi+\chi(N-i)}$. For $m<i<N-\delta L$, use (11) at
length $i$ with $M=i$, $(i-m)/i\le d_*+O(1/m)$ and
$Z_i>N-i$. This gives the same upper bound with loss
$O(\rho L)+o_\rho(L)$ after summing the possible counts.
Since $\chi>\eta$, take $\rho$ small enough to retain a linear
saving after summing over dates.

Finally $H>0$ on $\mathcal C$. For $H=O(L)$ and $x>\sqrt X$,
all states through $H-1$ are at least $x$. Thus (5) gives
$\theta B=\theta J_H\ge H-1-o(1)$. Outside the upper tail
already counted, an early $\theta B$ therefore incurs the
early $H$ bound at half the tolerance. There is no lower tail
for $D$ below $N$. Dividing the counts by (3) proves (4).

## 8. The minima of exiting components

Let $n=\lfloor\log X\rfloor$. Since $H\le D$, each selected
minimum $x$ has $D(x)>n$. For $x>\sqrt X$ this forces
$Z_i\ge-1$ through $n$ by (5) alone. Each word has at most
two lifts through $X$. Counting words by (6) and summing
$(2+v)2^{-\chi v}$ over the possible terminal heights $v\ge-1$
gives
$$
       \#\{G\ {\rm selected}\}
          \ll \sqrt X+2^{hn}n^{-3/2}\ll X^h(\ln X)^{-3/2}.
$$

Put $q=1/(2-p)$ and $t=X^{-q}\ln X$. The selected terms with
$u_G<t$ have total $p$th power
$$
          O\big(X^{h-pq}(\ln X)^{p-3/2}\big)=o(1),
$$
including $pq=h$. For large $X$ we have $2/X\le t\le1$.
Every exiting component omits one. By
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof|L14187, (9)]],
for some fixed $b<p$ and $K\ge1$ the remaining terms with
$\min G>K$ contribute at most
$$
          O_p(K^{b-p}+X^{-1}t^{p-2})
            =O_p(K^{b-p}+(\ln X)^{p-2}).
$$

Each fixed minimum of a full escaping component has $H=\infty$
and remains the minimum of an exiting piece at every cut containing
it. By the argument following (8) in that proof, the normalized
mass of this piece tends to $d_F$. Every other fixed vertex either
joins a smaller vertex inside all sufficiently large cuts, by
a finite connecting path, or eventually stays inside with its
cycle. Thus $V_X$ converges coordinatewise to $V$. L14187 (2)
gives summability of the limiting powers. Let $X$ and then $K$
tend to infinity in the tail bounds to obtain convergence in
absolute sum. Finally $u_G\le1$ for exiting components since
they omit one. Apply the Lipschitz function $s\mapsto s^{2/p}$
on $[0,1]$ coordinatewise and sum to obtain the square limit.
