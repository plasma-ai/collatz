---
name: theory/models_computation/pair_trace/L6049_residual_run_price/_proof
desc: "Integer divisibility limits each odd run, while a complete source pool certifies the finite fourteen-run obstruction."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# theory/models_computation/pair_trace/L6049_residual_run_price/_proof

## The general necessary bound

An actual block of $\ell$ odd inputs starting at a positive integer
$u$ satisfies

\[
 2^\ell\mid u+1,\qquad
 \ell\leq\log_2(u+1),\qquad
 T^\ell(u)+1=(3/2)^\ell(u+1)\leq(u+1)^\lambda,
 \quad\lambda=\log_2 3.
\]

The divisibility follows by iterating the odd affine branch; its
numerator is $3^\ell(u+1)-2^\ell$. Its denominator $2^\ell$ is
coprime to $3^\ell$. Positivity and integrality give
$2^\ell\leq u+1$. An even step decreases the state plus one.

The completed head assumptions imply $a+1<B=R/G$. If the residual
head has no odd block, $W\leq1$ and $\gamma W\leq G$, a contradiction.
For $r\geq1$, induction bounds the state plus one before its $j$th
odd block by $(a+1)^{\lambda^{j-1}}$. Thus its total odd count $P$ obeys

\[
 P\leq\log_2(a+1)\frac{\lambda^r-1}{\lambda-1}
   <\log_2 B\frac{\lambda^r-1}{\lambda-1}.
\]

Zero steps only attenuate the clock. As $\log_2(3/2)=\lambda-1$,

\[
 G/\gamma<W\leq(3/2)^P<B^{\lambda^r-1}.
\]

For $G=1$ and $D=1/\gamma$, taking logarithms gives the claimed
necessary bound. It supplies no upper bound on the complexity of
some gain, and does not show that any gain exists.

For exact computation, if $u+1\leq H$ is integral, one odd block
ends at a state plus one at most

\[
 F(H)=\max_{0\leq\ell\leq\lfloor\log_2H\rfloor}
       3^\ell\left\lfloor H/2^\ell\right\rfloor.
\]

Iterate $H_{j+1}=F(H_j)$; the corresponding total odd-count bound is
$\sum_{j<r}\lfloor\log_2H_j\rfloor$. This may overestimate reachable
heights. Its purpose is an upper bound, not an attainment assertion.

## Complete finite endpoint certificate

The original source $1567$ reaches $x_{11}=5024$ with $O_{11}=8$.
Put $A=3^8/2^{11}$ and $R=(5024+1)/A=3430400/2187$.
For any actual incoming head of clock $V$, positivity of its affine
carry gives $Vm\leq5024$. A relative gain $V/A>1$ therefore requires
$m<5024/A<1569$. All possible sources lie in $1,\ldots,1568$.

The executable certificate follows every one of these sources until
it hits 5024 or repeats a state; every nonhit closes in the explicit
$1,2$ cycle. It also follows 5024 into that cycle, proving the endpoint
nonperiodic. Thus a source has at most one head into 5024; there is no
unexamined later head or length cutoff supplying the conclusion.
Every hit is checked with its complete affine conductor. The gaining
heads and their canonical cuts are exactly as follows:

| Source | Head length | Odd count | Residual odd count | Residual odd blocks |
| --- | --- | --- | --- | --- |
| 703 | 78 | 51 | 43 | 15 |
| 937 | 80 | 52 | 44 | 16 |
| 1055 | 77 | 50 | 42 | 15 |
| 1249 | 82 | 53 | 45 | 17 |
| 1406 | 79 | 51 | 43 | 15 |
| 1407 | 79 | 51 | 43 | 14 |

Cut immediately after the eighth odd inverse step from 5024. Each
exposed suffix has length 16, count 8, and odd source
$z=50165=32\cdot1567+21$, with price $D=32$.
The residual head is the prefix before this canonical suffix.
In particular its number of odd blocks is always at least fourteen.

For the general height bound, $a+1\leq1568$ gives $H_1=59049$,
$H_2=14348907$ and a two-run odd-count budget $10+15=25$, smaller
than the required 42. Source 1055 does pay: its residual head has
length 61, odd count 42 and fifteen odd blocks. The full relative gain is

\[
 \frac{109418989131512359209}{73786976294838206464}>1.
\]

The certificate refutes a universal thirteen-run allowance at this
endpoint. It does not refute a source-dependent allowance or an
endpoint-adaptive supplier: by original time thirteen there are
short lower-count gains.

## The one-run first test on 27

For $0\leq t\leq59$, the exact original orbit has $J_t<32$.
The complete tightness certificate through 58 in
[[theory/models_computation/pair_trace/L6045_integer_conditioning_bound/_index|L6045]]
rules out a canonical cut with $D<1$ in this auxiliary first test.
A strict gaining residual head has a positive source with $a+1<32$,
so a single odd block has length $Q\leq4$. Its clock is at most
$81/16<8$. This excludes every canonical equal-count price $D\geq8$
for this one-run class.

At time 58, the complete positive odd-source profiles at prices
$D=1,2,4$ are respectively

\[
 (D,h,z)=(1,0,27),\quad(2,1,55),\quad(4,1,109).
\]

They are enumerated from all positive odd $z$ with $z+1\leq DJ_{58}$,
checking their actual endpoint, word length and odd count. Oddness is
essential: the canonical cut is immediately after the prescribed odd
inverse step. An even exposed source is moved into the residual head,
not omitted as an additional canonical cut.

After deleting leading even steps, a one-run residual head is
$1^Q0^e$. That deletion increases its clock and leaves a positive
integer source. Its full guard and clock are

\[
 3^Q\mid2^e z+1,\qquad W=(3/2)^Q2^{-e}.
\]

For $Q\leq4$ and $W>D$ exactly thirteen triples $(D,Q,e)$ remain;
all fail their full guard. Appending the original suffix embeds each
earlier canonical cut into the time-58 profile. Thus this one-run
family yields no higher-count gain through 58, at any price.

The lower-count gain at time 59 is retained: source 15 reaches
$23=T(15)$. The exact 39-symbol original / 34-symbol incoming witness
has equal odd counts, and also lies outside a higher-count residual
payment claim. Positive and negative signed offsets can both be paid:
the evidence checks $303\leftarrow239$ through $2n+1$ and
$1820799\leftarrow1438655$ through $4n-1$, both with gain $81/64$.
None of these finite tests supplies all-start coverage.

## Integrality and controls

The pivotal inequality $2^\ell\leq u+1$ uses one positive integer.
For a formal word or a rational with a small real magnitude, high
$2$-adic divisibility gives no such lower bound. Capacity also belongs
to the positive integer source of the completed head.
The shift $u+1$ uses the positive three-plus intercept. Three-minus
has a different shift, and five-plus has shift $u+1/3$ and a different
exponent. The stated control cycles are explicitly checked; this
necessary bound is not a convergence argument for any of these maps.
