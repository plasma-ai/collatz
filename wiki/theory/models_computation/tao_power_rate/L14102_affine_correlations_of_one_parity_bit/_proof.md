---
name: theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_proof
desc: |
  Bound terminal atoms of a count difference using a
  Fourier estimate on short rows. Separate near powers
  from exact powers, then restart the fair pair at
  a small fraction of the full duration.
tags: []
sources: []
created: 2026-12-18T22:48:01Z
updated: 2026-12-18T22:48:01Z
---

# theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_proof

[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|statement]]
and binary logs. All samples below use independent fair low
bits, equivalently the uniform distribution on each complete
period. Extend the bits independently when needed. The sole
specialized input is the fair pair argument of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744(b1), steps 1 to 3]].
In particular shifting a uniform input by an integer $h$
changes $f_s$ in mean absolute value by at most
$$
 O\left(\sqrt{(1+\log(1+|h|))/(s+1)}\right),                 \tag{6}
$$
since merger makes the two bits equal. Section 5 specifies the
other estimates used from that argument.

## 1. Few slopes correlate on a short row

The first $s$ departure bits determine the first $s$ input
bits bijectively, by induction using
$$
 T^s(x+2^s u)=T^s x+3^{J_s(x)}u .
$$
In particular $f_s$ changes sign under translation by $2^s$.
At $s\ge2$ the order of three modulo $2^{s+1}$ is $q=2^{s-1}$.
Indeed $v_2(3^j-1)$ equals one for odd $j$, and $2+v_2(j)$
for even $j>0$ by successive squaring.

Fix $\eta>0$. Uniformly for odd $C$, the number of residues
$r\bmod q$ with
$$
 \sup_I|\mathbb E_y f_s(y) f_s(C3^r y+I)|>\eta              \tag{7}
$$
is $O_\eta(q^{1-\lambda})$ for some $0<\lambda<1$ depending
only on $\eta$. Choose a small $\epsilon>0$ and smooth the
second function before composition by averaging its translates
by $0,\ldots,W-1$ with $W=\lfloor2^{\epsilon s}\rfloor$.
By (6) this costs $O(\sqrt{\epsilon+1/s})$, below $\eta/3$
for this choice and large $s$. Write $P=2^{s+1}$ and take
normalized Fourier coefficients on $\mathbb Z/P$. Only odd
frequencies occur. Outside $|k|\le P/\sqrt W$ in centered
representatives, the averaging multiplier has magnitude
$O(W^{-1/2})$ by the geometric sum. Their contribution is at
most this order by Parseval. The remaining correlation has
absolute value at most
$$
 \left(\sum_{|k|\le P/\sqrt W,\ k\ {\rm odd}}
             |\widehat f_s(C3^r k)|^2\right)^{1/2}
$$
by Cauchy-Schwarz, since translation only introduces phases.
For each odd $k$ the $q$ images are distinct. The mean of the
sum over $r$ is $O(P/(q\sqrt W))=O(W^{-1/2})$, proving (7)
with the asserted bound on the number of exceptions.

## 2. A count difference with fresh signs

Take any odd integer lift $C$ and any integer $D$. Write
$X_i=T^i x$, $Y_i=T^i(Cx+D)$ and
$$
 R_i=J_i(Cx+D)-J_i(x),\qquad Y_i=C_iX_i+D_i,\qquad C_i=C3^{R_i}.
$$
All fractions here have odd denominator. The prefix
$\mathcal F_i$ reveals the first $i$ low bits of $x$.
Given it, $D_i,R_i$ are known and $X_i$ has fresh uniform
bits. The disagreement indicator $I_i$ of the two departure
bits at $i$ is $D_i\bmod 2$. The increment of $R$ vanishes
if $I_i=0$ and is a fresh fair sign if $I_i=1$. In particular
$R$ is a martingale. At level $r$ write
$q_r=v_2(C3^r-1)$, allowing infinity. For finite $q_r$ the
mean number of steps through the next move, conditional on
any prefix at this level, is at most $2+q_r$. Indeed $k$
successive agreements require equality modulo $2^k$ at the
start, of conditional probability at most $\min(1,2^{q_r-k})$.

Fix the full horizon $t$ and put $H=\lceil12\log t\rceil$.
By the order calculation there is at most one $r_*$ with
$|r_*|\le t$ and $q_{r_*}\ge H$, for large $t$. We need an
estimate on a prescribed block ending near $t$. Starting at
the beginning of any block, keep the original increments until
the first date $\sigma$ in it where
$$
                q_{R_i}\ge H,\qquad 2^H\mid D_i.             \tag{8}
$$
From that date on replace them by independent increments
$-1,0,1$ with probabilities $1/4,1/2,1/4$. Keep the original
bits in parallel. The replacement decision precedes the bit
at that date. Call the resulting martingale $\widetilde R$.

For every fixed $\xi>0$, on every subblock of length
$t^\xi\le n\le t$ within this construction, conditional on
its starting history, the variance of the change in
$\widetilde R$ is uniformly
$$
                        (1/2+o(1))n .                         \tag{9}
$$
By orthogonality the difference from $n/2$ is the conditional
expectation of $\sum_{i<\sigma}(I_i-1/2)$ on the subblock.
Ignore its first $s'=\lfloor(\log n)/4\rfloor$ dates. Replace
$i<\sigma$ by $i-s'<\sigma$ using the original bits. This
costs at most $s'$ further terms on each sample. Conditional
on the prefix at $i-s'$, the error from $1/2$ in the mean of
$I_i$ is at most $\eta/2$ except for the bad residues of (7)
at $s'$.

To bound their expected occupation before replacement, each
visit costs $O(H)$ in conditional mean through its next move,
including a visit in progress at the start of the subblock.
For $q_r<H$ this follows from the wait estimate. At the
exceptional level before (8), $H$ agreements are impossible.
Truncate the visit at replacement or the subblock end.
The signs used on moves extend to a simple symmetric walk
by independent padding, since each choice to use a sign is
made before seeing it. At jump number $j$ the probability
of a given residue modulo $q'=2^{s'-1}$ is
$O(1/q'+1/\sqrt{j+1})$ by unimodality of binomial masses
on their parity lattice. Indeed, away from the largest term
on each side one can charge the intervening lattice points
toward the mode. First apply the conditional duration bound
at entry, then discard the requirement of entry and use this
walk estimate. The expected bad occupation is at most
$$
 O_\eta\left(H(q')^{1-\lambda}(n/q'+\sqrt n)\right)=o(n).
$$
Letting $\eta$ tend to zero proves (9). This proof also
applies without replacement when every continuation in the
block avoids the exceptional level.

## 3. Uniform bound on terminal atoms

For any target level $a$, any block of length $L$ as in
section 2 and $0<\alpha<1/2$, the conditional probability
at block entry of ending at $a$ for $\widetilde R$ is
$$
                    O_{\alpha,\xi}((t^\xi/L)^\alpha).         \tag{10}
$$
At remaining length $n\ge t^\xi$ normalize the displacement
from $a$ by $\sqrt n$ to obtain $z$. Set
$F(z)=(1+z^2/P)^{-P}$ for a sufficiently large integer $P$.
Writing $u=1+z^2/P$ gives
$$
 \frac{zF'/2+F''/4}{F}
 =-\frac1{2u}+\frac{z^2(1-z^2)}{Pu^2}
 \le-1/2+O(1/P)<-\alpha .
$$
For the inequality, after adding $1/2$ the numerator over
$Pu^2$ is $3z^2/2-(1-1/(2P))z^4$. Take $\lfloor\delta n\rfloor$
steps, $e=\lfloor\delta n\rfloor/n$ and $V$ their change
divided by $\sqrt n$. Its mean is zero and second moment
$e(1/2+o(1))$ by (9) with $\xi/2$. Taylor expansion gives
$$
 \frac{\mathbb E F((z+V)/\sqrt{1-e})}{F(z)}
 =1+e\frac{zF'/2+F''/4}{F}+o(e)+O_P(e^{3/2})
 \le (1-e)^\alpha .
$$
Fix $P$, then small $\delta$, then large $t$. To see uniformity,
expand first in the random shift at $z/\sqrt{1-e}$, then in
the dilation. The logarithmic derivative and
$|F'''|/F$, $|zF'|/F$, $|z^2F''|/F$, $|zF'''|/F$ are bounded
and dilation decreases $F$. For the random remainder,
$\mathbb E |V|^3\exp(C_P|V|)=O_P(e^{3/2})$ by the bounded
increment martingale inequality of Azuma. Iterate down to
remaining length below $t^\xi$. At that cut the chance of
ending at the target is at most $2\exp(-z^2/2)\le C_P F(z)$
by the same inequality. The factors telescope to give (10).

Put $s=\lfloor(\log t)/8\rfloor$, $q=2^{s-1}$, $L=q^2$,
$u=t-s-L$. Run the construction on $[u,t-s)$. Conditional
on any prefix through $u$ the auxiliary endpoint lies within
$q\log t$ of its initial level except on mass $o(1)$. By (7)
there are $O_\eta((\log t)q^{1-\lambda})$ bad integers
in this interval. Choose $2\alpha>1-\lambda$, then $\xi>0$
small enough that $q^{1-\lambda-2\alpha}t^{\xi\alpha}\log t$
tends to zero. By (10) their total probability is $o(1)$.
Transfer this event to the original endpoint at cost at most
the conditional probability of replacement. Condition on the
actual prefix at $t-s$ to apply (7) for the last $s$ steps.
Thus, letting $\eta$ decrease,
$$
 |\mathbb E[f_t(x)f_t(Cx+D)\mid\mathcal F_u]|
 \le o(1)+\Pr(\sigma<t-s\mid\mathcal F_u),                    \tag{11}
$$
with $\sigma=\infty$ if no replacement occurs. The error
is uniform. In particular it applies after any selection of
prefixes measurable at $u$.

## 4. Cancellation near a short power

Suppose $g_t(C)/\sqrt t\to\infty$. When $r_*$ is absent
or $|r_*|/\sqrt t\to\infty$, Azuma's maximal inequality
and (11) give vanishing correlation. On any remaining
subsequence we may pass to $|r_*|=O(\sqrt t)$, with
$H\le q_*=q_{r_*}\le t$. Indeed $q_*>t$ would give an
exact short power.

**Agreement through more than $u$ bits.** If $q_*>u$,
invert the affine permutation if necessary, interchanging
the two factors in the expectation. Thus
$C\equiv3^h+2^{q_*}w\bmod Q$ with $h=|r_*|$, $w$ odd.
Put $U=2^{t-q_*}$. Replacing the two arguments $x,Cx+D$
by $x+U,Cx+D+3^hU$ negates the correlation exactly.
Indeed $CU-3^hU\equiv2^t\bmod Q$, and translation preserves
the uniform law. By (6) the sum of the mean absolute changes
is $O(\sqrt{(1+h+t-q_*)/t})=o(1)$. For a fixed power with
just the top bit changed this is $O(1/\sqrt t)$.

**Agreement through at most $u$ bits.** If $q_*\le u$, at
any date $v\in[u,t-s)$ look back $q_*$ steps. Let $a,b$ be
the counts for these steps and $P,P'$ the respective integer
additive numerators, so $2^{q_*}X_v=3^a X_{v-q_*}+P$ and
likewise for $Y$. Then
$$
 D_v=\frac{3^bD_{v-q_*}+P'-P}{2^{q_*}}
        -\frac{C_v-1}{2^{q_*}}P.                             \tag{12}
$$
Each additive numerator divided by $2^{q_*}$ has mean
$q_*/4$. Indeed on a fresh fair word the additive part
starts at zero and the next step multiplies it by $1/2$ or
$3/2$ with mean one and adds a term of mean $1/4$. Both
marginals are fair. By Markov and a union bound these two
nonnegative ratios are at most $t^4$ simultaneously at
all these dates off an event of probability $o(1)$.

Fix the prefix at $v-q_*$. Enumerate both counts as indices.
When $R_v=r_*$ the slope $C_v$ is fixed and the last
coefficient in (12) is a unit at two. Integrality at two
fixes $P'-P$ modulo $2^{q_*}$, leaving $O(t^4)$ choices
within the size bound. For each, $2^H\mid D_v$ now fixes
$P\bmod 2^H$. At fixed count $a$ the first words give
distinct $P\bmod 2^{q_*}$ since
$P\equiv-3^a X_{v-q_*}\bmod 2^{q_*}$. Hence at most
$2^{q_*-H}$ of the $2^{q_*}$ equiprobable first words
qualify. This count uses no conditioning on future counts
or sizes. Summing over dates, counts and differences costs
$O(t^7 2^{-H})=o(1)$. This rules out (8) on the block
except with probability $o(1)$, including waits already
underway at its start. Apply (11).

## 5. Exact short powers

Take $C=3^g$ with $0\le g=O(\sqrt t)$, using inversion if
necessary. Set $Z_i=g+R_i$. Write $I$ hereafter for the
integer intercept after orienting the relation at the current
date as $3^{|Z|}Y+I$ against $Y$, interchanging the roles if
needed. It is integral by the affine substitutions. More
explicitly before interchange it is
$3^{(-Z)_+}Y_i-3^{Z_+}X_i$ and changes sign on interchange.
Put $G=\sqrt{|I|/(1+3^{|Z|})}$ and let $\tau$ be the first
date with $Z=I=0$. The primitive pair estimates of L13744(b1),
steps 1 and 2, give
$$
 \mathbb E[G_{i+1}\mid\mathcal F_i]\le\kappa G_i+1,\quad
 \kappa=(\sqrt2+\sqrt6)/4<1,\qquad
 \sqrt{n+1}\Pr(\tau>n)+\mathbb E|Z_n|\ll1+g+G_0 .             \tag{13}
$$
The input for the last term is the stopped estimate there at
$\tau\wedge n$. The pair starts with adjusted gap $g$ since
its slope is $3^g$. The transition and these bounds hold
from every such pair state. Both arguments have fresh bits
given the prefix, so reorientation is allowed.

Suppose $g/\sqrt t\to v>0$. Stop at the first $Z_i\le t^{1/4}$.
Through the stop or date $t$, whichever comes first, the number
of moves through date $i$ is $i/2+o_{\Pr}(t)$ uniformly in $i$.
In fact, in any block of $\lfloor t^{1/8}\rfloor$ steps begun
before stopping, every continuation avoids the only exceptional
level $Z=0$. By (9) the expected move count given the entry
prefix is half the length up to a uniformly smaller order.
The centered block counts, including the whole block containing
the stop, sum to a martingale with second moment $O(t^{1+1/8})$.
Use the maximal inequality and allow a partial block at either
cut.

Reflection for the embedded symmetric walk gives probability
$\operatorname{erf}(v/\sqrt a)+o(1)$ of avoiding the stop
through $\lfloor at\rfloor$ at every fixed $0<a\le1$.
Indeed bracket the number of moves at this deadline or at the
stop by using the deterministic walk lengths $at/2\pm\epsilon t$
for the two survival bounds. The initial distance from the
barrier is $(v+o(1))\sqrt t$, so the normal limit for reflection
gives the formula on letting $\epsilon$ decrease to zero.
The same limit at $a=1$ holds at dates $t-o(t)$.
On avoidance through $u$, the gap exceeds $2L$ since
$2L\le t^{1/4}/2$. Thus replacement is impossible on that
block. By (11) each of equality and disagreement at bit $t$
has probability at least
$\tfrac12\operatorname{erf}(v)+o(1)$, for every intercept.

For each fixed $K$ the direct mismatch probability is
$$
       \tfrac12\operatorname{erf}(g/\sqrt t)+o(1)              \tag{14}
$$
uniformly for $g\le K\sqrt t$ and $G_0\le t^2$. To prove
this first take the same positive limit $v$. By (13) and a
union bound, $G$ at the stop is at most $t^5$ off mass $o(1)$.
If the stop occurs by $t-t^{3/4}$ and this bound holds there,
run $O(\log t)$ steps to reduce the conditional mean of $G$
to $O(1)$, changing the gap by at most $O(\log t)$.
The remaining nonmerger probability is $o(1)$ by (13).
The probability of a first stop in the last $t^{3/4}$ steps
tends to zero by continuity of the survival limit.
On avoidance through $u$, (11) gives half its mass as
mismatches up to $o(1)$. When $g/\sqrt t\to0$ use the
logarithmic reduction immediately, then (13). Subsequences
give uniformity in (14).

Taking $D=0$ attains the limiting lower bound on disagreement.
Together with the bound for both outcomes at arbitrary $D$
and section 4, this proves (1) along every sequence by
subsequences. For (3) sandwich the admissible exponents
between the two thresholds from (1) at $a\pm\epsilon$.
The corresponding signed powers are distinct by the order
calculation. Let $\epsilon$ decrease to zero.

## 6. Relative errors and fixed intercepts

It remains for (2) to treat $g\to\infty$ with $g=o(\sqrt t)$.
Stop the gap at zero or $b=\lfloor\epsilon\sqrt t\rfloor$.
At $0<j<b$ the expected duration per visit is at most
$4+v_2(j)$ by section 2. The embedded walk hits $b$ first
with probability $g/b$, and its expected visits to $j$ before
exit equal $2\min(g,j)(b-\max(g,j))/b$ by solving the linear
difference equation with unit source at $j$ and zero boundary.
Thus the mean time to exit is at most
$2g\sum_{j=1}^{b-1}(4+v_2(j))\le10gb$. Reaching $b$ first
by $\delta t$ has probability at least
$(g/b)(1-10\epsilon^2/\delta)$. Apply the lower bound for
both outcomes in section 5 to the remaining steps for each
such prefix. It gives at least
$\tfrac12\operatorname{erf}(\epsilon)+o(1)$ uniformly by
compactness, for $0<\delta<1$ fixed. Let $t$ grow and
then $\epsilon$ decrease. Either outcome has probability
at least $(1-o(1))g/\sqrt{\pi t}$.

For the matching bound we need
$$
 g\le\mathbb E|Z_m|\le g+O(1+\rho^g G_0)
 \quad\text{at every }m,\qquad \kappa<\rho<1                 \tag{15}
$$
with $\rho$ fixed. Let $\sigma_0$ be the first entrance to
zero. Before it, at $Z_i=j>0$, (13) gives
$$
 \mathbb E[\rho^{Z_{i+1}}G_{i+1}\mid\mathcal F_i]
 \le(\kappa/\rho)\rho^j G_i+\rho^{j-1}.
$$
Let the upper boundary in the visit formula tend to infinity.
The expected occupation of $j$ before $\sigma_0$ is at most
$2\min(g,j)(4+v_2(j))$. Telescope to $\sigma_0\wedge m$.
The expected $G_{\sigma_0}$ on $\sigma_0\le m$, counted with
the event's probability, is at most
$$
 \rho^gG_0+2\sum_{j\ge1} j(4+v_2(j))\rho^{j-1}.
$$
Use (13) after this entrance. The rest contributes exactly
$g$ to the absolute gap by optional stopping at
$\sigma_0\wedge m$. This proves (15) including $g=0$.
Since $|Z_m|$ is a submartingale, $V(g,D)$ exists and is
finite for fixed $g,D$. At $g=0,D\ne0$ the first
disagreement occurs at $v_2(D)$, creating absolute gap one.
This proves positivity for the stated pairs.

Use either $D=0$ and growing subcritical $g$, or fixed
$g,D$. Put $m=\lfloor\delta t\rfloor$, $n=t-m$ for
$0<\delta<1/2$. With $A=1+g+G_0$, (13) gives
$$
 \Pr(\tau>m)\ll A/\sqrt m,\qquad
 \mathbb E Z_m^2\le g^2+O(A\sqrt m).
$$
Indeed the variance increment is bounded by the probability
of nonmerger at that date. Apply (14) conditionally only
on $\tau>m$, $|Z_m|\le\sqrt n$ and $G_m\le n^2$, reorienting
if necessary. Larger gaps cost $O(\mathbb E Z_m^2/n)$
including their linear terms. The event $G_m>n^2$ with
smaller gap costs $O(n^{-2})$ by (13). Expanding
$\operatorname{erf}(w)=2w/\sqrt\pi+O(w^2)$, the direct
mismatch probability equals
$$
 \frac{\mathbb E|Z_m|}{\sqrt{\pi n}}
 +O((g^2+A\sqrt m)/n)+o(1)O(A/\sqrt m)+O(n^{-2}).
$$
Multiply by $\sqrt t/g$ for growing $g$ and use (15), or
by $\sqrt{\pi t}$ for fixed pairs and use the limit defining
$V$. Let $t$ grow before sending $\delta$ to zero. This
proves (2) and (4).

## 7. The two adjacent comparisons

Put $A=V(0,1)$, $B=V(1,-1)$, $C=V(1,2)$, $D=V(2,-1)$
and $E=V(2,1)$ in this section only. Splitting the input
by parity and using a fresh uniform argument gives
$$
 2A=C+B,\quad 2B=D+A,\quad
 C=V(1,1)=V(2,2)/2=(D+E)/4.
$$
Indeed the two children of $x,x+1$ after reorientation have
second arguments $3y+2$ and $3y-1$ against $y$. For
$x,3x-1$ they are $9y-1$ and $y-1$, using
$V(0,-1)=V(0,1)$. For $x,3x+2$ they are $3y+1$ and
$3y+2$. For $x,3x+1$ they are $9y+2$ and $y$.
For $x,9x+2$ they are $9y+1$ and $9y-1$.

Hence $10A-8B=E-D\le V(0,2)$ by the triangle inequality
through $9x-1$ and uniformity of this argument. In the
triangle $x,x+1,x+2$ the two outer counts and states agree
after four steps on $x\equiv8\bmod16$. At $8,9,10$ the
states are $2,17,2$ and the counts $1,3,1$. The lift
identity in section 1 preserves the outer equality. Each
inner absolute count difference therefore has conditional
mean at least two at all later dates by the martingale
property, while the outer difference stays zero. The mean
triangle surplus is at least $4/16$, so
$V(0,2)\le2A-1/4$. Substitution proves (5).
