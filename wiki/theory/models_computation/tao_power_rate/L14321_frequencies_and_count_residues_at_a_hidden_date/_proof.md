---
name: theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date/_proof
desc: |
  Rotate the log input while shifting the hidden date and
  the prefix length together. The resulting count shift
  controls both frequencies and residues. A stopped fair
  walk gives the shape at the exceptional frequency.
tags: []
sources: []
created: 2026-12-23T00:43:44Z
updated: 2026-12-23T00:43:44Z
---

# theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14321_frequencies_and_count_residues_at_a_hidden_date/_index|L14321]].
We use $\ell^1$ distance for mass functions, including complex
ones. Write $\mathbb E_C$ for expectation conditional on the
component $C$. A uniform draw at real height $h$ means a uniform
positive integer through $2^h$. All logs are binary except $\ln$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the density $p_C$ of each component is its mass under a single
probability on the first minima of $2^{i/128}T^i x$. Each
component contains a point of positive mass. Indeed take an
odd departure, after which the sites stay prime to three, and
take the minimizing site from there. It is odd since a halving
improves the tilted value, and minimizes its own tilted path.
These are exactly the support conditions. Thus the $p_C$ are
positive and sum to one. The density of any union of components
is its mass under the same law. Partial summation gives the same
limits under the harmonic sampling on the card. A path without
repetitions tends to infinity because bounded sets are finite.

## 1. A unit shift of the count

For $\lambda=0,1$ and all integer $j$ put
$$
 M_\lambda(y,j)=\mathbb E\bigl[
     \mathbf1_{\{Y=y,J=j\}}\chi(\lambda\log X)\bigr].
$$
We claim that, with an absolute constant,
$$
 \sum_{y,j}|M_\lambda(y,j+1)-
              \chi(-\lambda\theta)M_\lambda(y,j)|\ll b^{-1/2}. \tag{5}
$$

At height $h$ use the local comparison in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]].
Replace one step by a fair bit $\xi$ and a fresh uniform draw at
$h-1+\theta\xi$. At $\ell=1+\lfloor h^{1/8}\rfloor$ steps of
the original path we can match its site and odd count with
those after $\ell-1$ steps from the fresh draw, adding $\xi$
to the latter count. The failure probability is $O_N(h^{-N})$
for every $N>0$. Equality then persists at all later dates.

Choose an auxiliary independent uniform integer $s$ from
$\lceil b/4\rceil$ to $\lfloor b/3\rfloor$. Given $s$, take a
fair binomial count $k$ of length $s$ and put $c=3^k2^{-s}$.
For uniform positive starts through $u\in[2^b,2^{b+1}]$,
iterate the comparison $s$ times and retain the joint endpoint
and count at a fixed $t\in[5b,6b)$. The height stays at least
$2b/3$ and at most $2b$, and the remaining duration always
exceeds the local comparison time. The result, up to
$O_N(b^{-N})$ in summed distance for every $N$, is a uniform
draw through $cu$ run for $t-s$ steps, adding $k$ to the
count. Here and below we may increase the input error exponent
to sum the local errors. This is a mixture over the fair count.

To pass to harmonic sampling set $M=2^b$ and
$f(u)=\chi(\lambda\log u)/u$. For cumulative sums in place of
probabilities the new cumulative sum has multiplier
$\lfloor u\rfloor/\lfloor cu\rfloor$. Replacing it by $1/c$
costs $O(2^{-2b/3})$ relative to $u$, since $cu\ge2^{2b/3}$.
Partial summation retains the error bound because
$$
 M|f(M)|+2M|f(2M)|+\int_M^{2M}u|f'(u)|\,du=O(1).
$$
The new sum has weight $f(w/c)/c$ on the integers between
$cM$ and $2cM$. The normalizer is $\ln 2+O(1/M)$.
Equivalently take $v$ uniform in $[0,1)$ independently of the
other variables and use
$$
 W=\lfloor c2^{b+v}\rfloor,\qquad
 (T^{t-s}W,k+J_{t-s}(W)),\qquad \text{weight }\chi(\lambda v).
$$
Indeed on each full cell $w\le c2^{b+v}<w+1$ the weight
integrates to $f(w/c)/(c\ln2)+O(w^{-2})$ by substitution.
The sum of the errors and both end cells cost $O(1/(cM))$.
Endpoint conventions for the original octave cost $O(1/M)$.

Now send
$$
 v'=\{v-\theta\},\qquad d=\theta+v'-v\in\{1,2\},\qquad
 (s',k',t')=(s+d,k+1,t+d).
$$
This preserves the argument before flooring since
$-d+\theta+v'-v=0$. It preserves the remaining time, raises
the reported count by one and multiplies the weight by
$\chi(-\lambda\theta)$. The rotated $v'$ is uniform.
Conditionally on it the two translated uniform intervals
lose $O(1/b)$ at their edges. Away from the edges the binomial
laws differ in summed distance by $O(1/\sqrt b)$, since adding
$d$ bits gives a mixture of shifts by at most two, and the
unit shift of a unimodal probability costs twice its maximum.
The central binomial bound proves (5).

Transforming in $j$ in (5) with $\lambda=1$ gives the factor
$\chi(-a)-\chi(-\theta)$. Thus away from $a=\theta\bmod1$,
$$
          P_b(a)\ll \min\{1,1/(\sqrt b\,\|a-\theta\|)\}.         \tag{6}
$$
Restriction to a set of endpoints before normalization cannot
increase the error in (5).

## 2. Escape and the input phase

Fix an escaping component $C$ and a reference start $z\in C$.
For $x\in C$ put
$$
 B(x)=J_i(x)-J_j(z)\quad\text{if }T^i x=T^j z,\qquad
 D(x)=\sum_{\substack{i\ge0\\ T^i x\text{ odd}}}
              \log\left(1+\frac1{3T^i x}\right).
$$
Two meetings give the same $B$ by continuing the earlier one
to the later date on the first path and using absence of repeats
on the second. Let $D_F$ keep only departures at sites at most
$F$. By [[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|L13904, (6) and (8)]]
we have, for some absolute $\beta>0$,
$$
 0\le D-D_F\ll F^{-\beta},\qquad
 \mathcal L(D(x)\mid x\in C)\ \Longrightarrow\ \nu_C            \tag{7}
$$
for uniform draws at height $h\to\infty$. Indeed (6) bounds
the reciprocal sum over large sites on distinct paths. In (8)
the correction takes values on the real line on this component.
Divide the limits of integrals of continuous functions by $p_C$.

The log product estimate before the second cut in the
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|proof of L13889]]
gives $0\le D\le u_*=1451/(10000\ln2)$, as used in
[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof|L14024, Section 2]].
In fact the low check gives arrival at one from every odd
input below $2^{24}$. Thus every finite prefix of an escape
lies before the second cut. The bound in natural logs is
$1451/10000$ there. Pass to the limit and convert bases.
The product bound $29/20$ alone would not give this arc.

The step identity
$$
 \log(T^n x)=\log x-n+\theta J_n(x)+D(x)-D(T^n x)
$$
at a meeting and at the hidden date gives
$$
 \log X\equiv\phi-\theta B(X)-D(X)\pmod1,\qquad
 J=B(X)-B(Y),\qquad \phi=\log z+D(z).
$$
On this component the conditional laws of $Y$ given $X$
are within $o(1)$ in mean summed distance of a common law
depending on $b$, by Section 2 of L14024. That proof aligns
the intervals of $b$ dates on the reference orbit. It gives
the mean estimate for uniform octave starts, hence also for
harmonic starts by bounded density ratio, including after
conditioning on $C$. Remove the factor $\chi(\phi-aB(y))$
inside each absolute value, then make this replacement.
Uniformly in $a$ we obtain
$$
 \sum_y\bigl|\mathbb E_C[\mathbf1_{\{Y=y\}}
                   \chi(aJ+\log X)]\bigr|
     =\bigl|\mathbb E_C\chi((a-\theta)B(X)-D(X))\bigr|+o(1).    \tag{8}
$$

## 3. Stopping the fair count

We give the comparison needed both for (8) and for the
entropy bound below. Let $l(x)$ be the first minimizing
date for $2^{i/128}T^i x$, $P(x)=T^{l(x)}x$ and
$K(x)=J_{l(x)}(x)$. In particular $l(x)\le128\log x$.
When using $D_F$ set it to zero off the fixed escaping
component. All other entries are defined on every component.

Start at real height $h>R$ for large $R$. For independent
fair bits $\xi_i$ put
$$
 S_j=\sum_{i=1}^j\xi_i,\qquad h_j=h-j+\theta S_j,\qquad
 \tau=\min\{j:h_j\le R\}.
$$
The drift is $-\gamma<0$ and $R-1<h_\tau\le R$.
Given the stopped bits take $W$ uniform at height $h_\tau$.
For $F\le2^{R/2}$ we can couple a uniform draw $x$ at height
$h$ with this experiment so that
$$
 P(x)=P(W),\qquad K(x)=S_\tau+K(W),\qquad D_F(x)=D_F(W)       \tag{9}
$$
outside probability $O_N(R^{-N})$ for every $N>0$, uniformly
in $h>R$.

To see this, apply the one-step comparison of Section 1 at
height $v>R$, with $\ell=1+\lfloor v^{1/8}\rfloor$. Each
actual path, considered separately, begins above $2^{3v/4}$
except at cost $O(2^{-v/4})$. Thus its first $4\ell$ sites
exceed $2^{v/2}$ even under pure halving. The law of these
parities differs from fair bits by $O(2^{4\ell-v})$ in total
variation. Each word specifies exactly one binary residue,
since adding $2^i$ preserves the first $i$ bits and changes
the state at $i$ by the odd integer $3^{J_i}$. By the binomial
tail bound, apart from probability exponentially small in
$\ell$, each count through $j\le4\ell$ differs from $j/2$
by at most $\ell/20$. Relative to the start, the tilted log
height at $j$ is then
$$
 -(\gamma-1/128)j+\theta(J_j-j/2)+O(\ell\,2^{-v/2}).
$$
Date $4\ell$ beats every date through $\ell$ since
$3(\gamma-1/128)>2\theta/20$, using $3^5<2^8$.
Both minima therefore lie on the common tail, where the
tilts differ by a constant factor. The counts differ by the
added fair bit, and the two discarded parts contribute nothing
to $D_F$. The common tail also fixes component membership.

Iterate on the joint laws of the three entries, conditioning
on the fair prefix at each comparison. The expected number of
visits of the height walk to any unit interval is bounded
absolutely. From the first such visit, the chance of another
$j$ steps later is at most $\Pr(j-\theta S_j\le1)$ for a
fresh walk, exponentially small for large $j$. Sum the local
errors with exponent $N+2$ over the unit intervals above $R$,
first up to a bounded horizon. Then let the horizon increase
using almost sure finiteness of $\tau$. This proves (9) by
coupling the resulting tuples and drawing inputs conditionally.

## 4. The profile at the peak

For uniform draws at height $h$ in $C$, the weak limit is
$$
 \left(\frac{B(x)-h/(2\gamma)}{\sqrt h},D(x)\right)
 \ \Longrightarrow\
 \mathcal N\left(0,\frac1{4\gamma^3}\right)\otimes\nu_C .       \tag{10}
$$
First fix $R$. The strong law gives $\tau/h\to1/\gamma$
as $h\to\infty$. Put $V_j=S_j-j/2$. Then
$$
               \gamma S_\tau=(h-h_\tau)/2+V_\tau .             \tag{11}
$$
We may replace $V_\tau$ by $V_{\lfloor h/\gamma\rfloor}$
up to $o_{\Pr}(\sqrt h)$. Indeed on a window of radius
$\epsilon h$ about this deterministic time, the probability
of an increment from the center exceeding $\delta\sqrt h$
in modulus is $O(\epsilon/\delta^2)$ by the maximal inequality
for centered independent sums in each direction. First let
$h$ increase, then let $\epsilon$ decrease. The binomial
central limit theorem and (11) give the normal in (10)
for $(S_\tau-h/(2\gamma))/\sqrt h$ before conditioning.

On success in (9), $x\in C$ iff $W\in C$, and on $C$
$$
 B(x)=K(x)+B(P(x))=S_\tau+B(W).
$$
At fixed $R$ the last term is bounded since $W\le2^R$.
Taking $F=\lfloor2^{R/2}\rfloor$, (7) and (9) permit
replacement of $D(x)$ by $D(W)$ up to $O(F^{-\beta})$.
Given the stopped bits, the restart at $h_\tau\in(R-1,R]$
satisfies, for every continuous $g$ on $[0,u_*]$,
$$
 \mathbb E[\mathbf1_{\{W\in C\}}g(D(W))\mid
                   \xi_1,\ldots,\xi_\tau]
       =p_C\int g\,d\nu_C+o_R(1)
$$
uniformly in the stopped word, by (7). Read the integrand
as zero outside $C$. Use this before restricting to success,
paying for failure by its unconditional probability times
the bound on the test. Test against bounded Lipschitz functions
of the normalized count. Let $h$ and $R$ tend to infinity
in that order and divide by $p_C$. This proves (10),
including the independence in the limit.

For $b\le h\le b+1$ the same limit holds uniformly with
$b$ in the centering and scale, by applying (10) along
arbitrary sequences and using tightness. Partial summation
with $1/x$ gives (10) under the harmonic octave law with
$b$ in place of $h$. Indeed the cumulative sums of any
bounded continuous test restricted to $C$ are $u$ times
their limiting mean including $p_C$, plus $o(u)$ uniformly
for $2^b\le u\le2^{b+1}$. The boundary terms and the integral
against $du/u^2$ give the limiting mean times $\ln2$ plus
$o(1)$.

Given any sequence $a=a_b$ let $\delta_b\in[-1/2,1/2)$
represent $a_b-\theta$ modulo one. If $\sqrt b\,\delta_b$
tends to $s\in\mathbb R$, (8) and (10) give limit
$$
   \left|\int\chi(-v)\,d\nu_C(v)\right|
       \exp\left(-\frac{\pi^2s^2}{2\gamma^3}\right).
$$
Indeed $B$ is integral and centering removes a constant
phase. The changing frequencies on the normalized count
converge uniformly on compacts, which suffices by tightness.

For a fixed cyclic component the corresponding contribution
tends to zero uniformly in $a$. By
[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof|L14024, Section 3, (2)]]
the sublaws of $(Y,J)$ on this component from uniform starts
through $2^{b+v}$ and $2^b$ differ by $o(1)$ in summed distance
for each fixed $0\le v\le1$. Subtract the cumulative counts
at two such cutoffs and divide by $2^b$. This gives the sublaw
at $v=0$ times the interval length in the variable $w=X/2^b$,
up to $o(1)$. Approximate $w\mapsto\chi(\log w)/w$ uniformly
by step functions on $[1,2]$. Its integral is
$(\ln 2)\int_0^1\chi(v)\,dv=0$. Thus the harmonic weighted
sublaw with this phase tends to zero in summed distance even
before multiplying by $\chi(aJ)$ and summing over counts.

Components have disjoint endpoint sets, so their contributions
add with their sampling probabilities. The omitted terms after
keeping finitely many components are bounded by the omitted
mass. Exhaust their limiting densities to obtain (1) for
convergent scaled frequencies with
$$
 A=\sum_{C\ \mathrm{escaping}}p_C
            \left|\int\chi(-v)\,d\nu_C(v)\right|.
$$
Centering the arc $[0,u_*]$ shows each modulus is between
$\cos(\pi u_*)$ and one. For $\sqrt b\,|\delta_b|\to\infty$
both sides tend to zero by (6). Every sequence admits a
subsequence of one of these two types, proving uniformity.

## 5. Residues given the endpoint

Put $q_y=\mathcal L(Z\mid Y=y)$ and let $d_y$ be its summed
distance from its cyclic unit shift. Reducing (5) for
$\lambda=0$ modulo $m$ gives $\mathbb E d_Y\ll b^{-1/2}$
uniformly in $m$. Averaging the translates shows that the
expected total variation distance of $q_Y$ from uniform is
$O(m/\sqrt b)$.

For any event $E$ specified by $Y$ of probability $p>0$
we also have $\mathbb E[d_Y\mid E]\ll1/(p\sqrt b)$. Each
atom of $q_y$ is at most $1/m+d_y$, by comparing with its
smallest atom around the circle. Using minus the log of the
largest atom as an entropy lower bound, then Jensen's
inequality, gives in the law conditional on $E$
$$
 H_E(Z\mid Y)\ge\log m-
               \log\left(1+\frac{C_0m}{p\sqrt b}\right)         \tag{12}
$$
for an absolute $C_0$.

On escape $X,Y$ determine the date and hence $Z$. On each
fixed cyclic component of least period $l_C$ the probability
of entry by $5b$ tends to one, by
[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof|L14024, Section 1]]
and bounded harmonic reweighting. Once this event holds,
given $X,Y$ the possible dates are uniform on one progression
of length $b/l_C+O(1)$ and step $l_C$. The counts increase
by $k_C$ on this progression. Therefore the conditional
residue law differs from uniform on a coset of size
$m/\gcd(m,k_C)$ by $O_C(m/b)$ in total variation, by counting
one incomplete period.

At fixed $m$ the first entropy in $I_b(m)$ tends to $\log m$
by (12). The second tends on each cyclic component to
$\log(m/\gcd(m,k_C))$ by entropy continuity, and is zero on
escape. The omitted mass costs at most $\log m$ times that
mass. This proves (2).

For the moduli in (4) we may replace $q_Y$ by uniform at
cost $o(1)$ in the mean distance, by the translate bound.
The distance of the other law from uniform is $1-1/m$ on
escape. On each fixed cycle after early entry it is
$1-1/k_C+o(1)$ since eventually $k_C$ divides $m$. Exhaust
the components using boundedness to obtain (4).

## 6. Growing moduli

We need a matching upper estimate on escape when $m$ exceeds
$\sqrt b$. Under a uniform draw $x$ at height $h$,
$$
   \mathbb E\log P(x)=O(1),\qquad
   \mathbb E|K(x)-h/(2\gamma)|\ll\sqrt h                       \tag{13}
$$
for large $h$. Indeed $P(W)\le W$ in (9), so
$\Pr(\log P(x)>R)\ll_N R^{-N}$ for every large $R$, trivially
also for $R\ge h$. For the other estimate take $R=\sqrt h$.
We have $\mathbb E\tau=O(h)$ since for $j>2h/\gamma$ the event
$\tau>j$ requires a binomial deviation of order $j$. The
centered sum satisfies $\mathbb E V_\tau^2\le\mathbb E\tau/4$
by stopping first at a bounded time and applying Fatou's lemma.
Equation (11) bounds the mean deviation of $S_\tau$ by
$O(\sqrt h)$. On success add at most $128R$ for $K(W)$.
On failure use $K(x)\le128h$ and the error in (9).

The harmonic octave law is bounded by an absolute multiple
of the uniform law at height $b+1$. If $e>0$, conditioning
on the union $E$ of escaping components costs a further
bounded factor depending on $e$. By (13),
$$
 H_E(P(X))=O_e(1),\qquad H_E(K(X))\le\tfrac12\log b+O_e(1).
$$
Indeed expected negative log probability under any positive
reference law bounds entropy from above. Use masses proportional
to $j^{-2}$ for $P$ and to
$\exp(-|j-b/(2\gamma)|/\sqrt b)$ for $K$, the latter having
normalizer $O(\sqrt b)$.

Choose one reference start in each escaping component. Given
$P(X),K(X),Y$ on escape the count is determined since
$$
              J=K(X)+B(P(X))-B(Y).
$$
Thus $I_b(m)$ under conditioning on $E$ is at most
$\min(\log m,\tfrac12\log b+O_e(1))$. By (12) and the
determinacy given $X,Y$, it is at least
$\log\min(m,\sqrt b)-O_e(1)$.

On a fixed cyclic component first condition on entry by $5b$.
Given $X$ the $b$ choices of $t$ give distinct pairs $(Y,J)$
because a lap has positive odd count. There are at most
$l_C(6b+1)$ possible pairs overall. Thus the information
about $X$ in $(Y,J)$ is at most $\log(l_C(6b+1)/b)=O_C(1)$.
This bounds the conditional information in $Z$ beyond $Y$
as well. Revealing the entry event costs at most one bit.
On its complement use the bound $\log\min(m,6b+1)$, also
valid for any omitted components.

Since $Y$ determines the component, conditional information
averages over this partition. For $m\to\infty$ the last
bound divided by $\log\min(m,\sqrt b)$ is bounded absolutely
for large $b$. Hence late entry on any fixed cycle contributes
$o(1)$ after division. Exhaust the cyclic masses and use the
escape estimate when $e>0$. This proves (3) without requiring
a rate of entry uniform over cycles.

Finally a cycle with a single odd site $x$ obeys
$(2^{l_C}-3)x=1$, forcing $x=1$ and $l_C=2$. Every other
cycle has a prime divisor of $k_C$, and every component has
positive density. Formula (2) for all primes and formula (4)
therefore give the two stated convergence tests.
