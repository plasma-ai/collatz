---
name: research/record_depth_duality/characteristic_hard_factors/coverage_and_fast
desc: "Exact failures of constant-piece coverage and local FAST weights, with the remaining aggregate endpoint budget and global kernel estimate stated separately."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T09:03:17Z
---

# research/record_depth_duality/characteristic_hard_factors/coverage_and_fast

***

The
[[research/record_depth_duality/characteristic_hard_factors/_index|complete sketch]]
needs both an aggregate bound for arbitrary literal sub-record paths and
a FAST exclusion at the same cutoff. Restricted mechanical depth alone
settles neither input.

## Coverage: what fails and what remains

[[theory/models_computation/L9538_unbounded_mechanical_piece_count/_index|L9538]]
gives literal paths of parity $(011)^N$, from $2^{3N+1}-10$ to $2\cdot9^N-10$,
requiring at least $\lceil3N/47\rceil$ pieces. Each allowed piece may either
parse into critical one-odd blocks of lengths one or two, with either odd
position, or have pure log-height width less than $\log_2(3)$.
For $N=4,8,16,32,64$ the exact minimum counts are $2,2,4,7,13$.

Actual orbit tests also retain the original endpoint:

| Original start | Last strict record | Time | Minimum pieces |
|---:|---:|---:|---:|
| 27 | 4616 | 45 | 10 |
| 703 | 125252 | 48 | 13 |
| 77671 | 785412368 | 39 | 13 |

These are finite tests of a universal constant-piece proposal, supplemented
by the unbounded family theorem. They do not constrain the threshold of
an eventual depth estimate at divergent endpoints. The live replacement
is an aggregate endpoint charge. Net drift cannot pay the sum of signed
excursions unless their cancellations have been controlled; that control
is the missing input.

The original source size cannot be replaced by net endpoint growth. For
$h\ge12$, set $m=\lfloor hL\rfloor$, $e=m-h$ and

$$x=2^e(2^h-1),\qquad y=3^h-1.$$

There is a literal path of $e$ even steps followed by $h$ odd steps from
$x$ to $y$, of length $m\to\infty$, with $x<y<4x$. During the odd run
the intermediate values are $3^j2^{h-j}-1$. No even-prefix value equals
one of these: for $j<h$ they are odd, while the earlier even-prefix values
are even; the turning value is counted once. The last value exceeds every
earlier one. This is a pairwise-distinct strict sub-$y$ path.

Its reverse parity is $1^h0^e$. Any consecutive six bits contain either
four consecutive ones or three consecutive zeros. Four ones force adjacent
length-one blocks in a parsing into one-odd blocks of lengths one or two,
even when the two end bits use outside partners; critical block words have
no $AA$. Three zeros cannot be covered by those one-odd blocks. The same
six bits have log-height width at least $\min(4\alpha,3)>L$.
Thus every literal mechanical or narrow piece on this path has length at
most five. These inequalities are also checked at
$h=12,41,53,306,665$ by the
[[theory/models_computation/L9542_record_power_cut/evidence/_index|record evidence]].

Consequently no fixed constants can bound all such path lengths by
$A\log_2(y/x)+B M_{\rm own}$, where $M_{\rm own}$ is that path's
longest allowed piece. This does not
refute the stipulated charge using $\log y$ and the global
$B_{\rm mech}(y)$: here $\log_2 x$ already has order $m$.

## FAST: a kernel with the original start retained

[[theory/models_computation/L9539_discounted_record_kernel_bridge/_index|L9539]]
uses the finite kernel $K_{\beta,s}(y)=\sum\beta^m/x^s$ over every strict
sub-$y$ literal path from $x$ to $y$. Exact tests at every $2\le y\le2048$,
with $s=2$, give the following maxima of $yK(y)^4$ at $y=2$.

| $\beta$ | Maximum $yK(y)^4$ |
|---|---:|
| $15/16$ | $130321/32768$ |
| $63/64$ | $38950081/8388608$ |
| $255/256$ | $10355301121/2147483648$ |

The largest tree in these tests has 377 vertices. These facts do not
establish a uniform $y^{-1/4}$ bound with the tested parameters. There is
an unconditional weaker rate:
[[theory/models_computation/L9543_elementary_record_rate/_index|L9543]]
gives, for $r_\beta=\log_2(1/\beta)/\alpha$ and $s>r_\beta+1$,

$$K_{\beta,s}(y)\le
2^{r_\beta}\zeta(s-r_\beta)(y+1)^{-r_\beta}.$$

Its rate ratio is exactly $\alpha$. The same shifted growth argument
excludes the eventual cutoff $\tau_i\le C\log_2R_i$ for
$C\le1/\alpha$, including equality, but does not exclude a limiting
record rate equal to $\alpha$. A larger depth constant needs an improved
decay exponent and the strict ratio $\log_2(1/\beta)/t<1/C$.
That matching improvement remains open.

Same-exponent decay fails when $\beta(3/2)^s>1$ on the all-odd family
$2^h-1\to3^h-1$. Finite-residue local power weights fail on odd inverse
edges with equal residues. Adding a positive ternary-valuation credit fails
on native first-record resets, beginning with $134\to67\to101\to152$.
These are failures of specified local supersolutions, not of the global
kernel or of FAST itself. A nonlocal supersolution would need to pay
resets cumulatively in the tree of the same endpoint.

## Exact renewal and the power-cut repair

[[theory/models_computation/L9542_record_power_cut/_index|L9542]]
defines the native first-record parents $P(y)$ and proves

$$K(y)=y^{-s}+\sum_{(r,\ell)\in P(y)}\beta^\ell K(r),\qquad
D(y)=\max\bigl(\{0\}\cup\{\ell+D(r):(r,\ell)\in P(y)\}\bigr).$$

The times $\ell$ include all intervening excursions. Cutting the same
record tree at $M=\lfloor y^\theta\rfloor$ gives distinct boundary
sources in $[\lceil(2M+1)/3\rceil,M]$. Uniform eventual contraction

$$Q_{\beta,t,\theta}(y)=
\sum_{(r,\ell)\in B_\theta(y)}\beta^\ell(y/r)^t\le\rho<1$$

implies $K(y)=O(y^{-t})$ when $\theta(s-1)\ge t$. The source term
above the cut is bounded by $M^{1-s}/(s-1)$; it cannot be omitted.

This sufficient mechanism has an exact rate requirement. Put
$b=\log_2(1/\beta)$. Every cut edge must obey
$\ell\ge(t/b)\log_2(y/r)+\log_2(1/\rho)/b$.
Conversely, a uniform bound $\ell\ge C'\log_2(y/r)$ with $C'>C$
supplies matching contraction for suitable $b/t<1/C$. This equivalence
up to strict margins is about the positive cut mechanism, not about
fixed-start FAST. It exposes the next missing input: a uniformly slow
actual passage between power scales of the same endpoint.

The all-odd native spine $2^h-1\to3^h-1$ forbids this contraction for
$\theta\ge1/L$ in the useful range $t>b/\alpha$, including the boundary
exponent. A square-root cut avoids that family asymptotically. At all
endpoints through 32768, only seven square-root cuts are nonempty. For
the six nontrivial roots above two, $\beta=1/2,t=2$ passes $Q<1$,
while each of $t=8,32,128,1024$ has an individual summand above one.
At root 3644 the exact boundary is
$\{(55,40),(54,40),(41,38),(47,35)\}$. Passing at an easy rate says
nothing about the required matching rate; failing at finitely many roots
does not refute eventual contraction.

For $\theta<1/L$ the unresolved large-endpoint instances have actual
boundary source $x<2^m$, where $m$ is the full passage time to $y$.
Indeed $x\ge2^m$ and the elementary growth inequality would give
$y<2^{1/(1-\theta L)}$. Thus large freely chosen CRT lifts cannot test
this range. The actual small parity residue and its first-record conditions
must be controlled together. The first finite cut tests leave this route
unrefuted; they do not supply the uniform rate.

## Inherited depth slack instead of local valuation payment

[[theory/models_computation/L9544_local_record_potential_obstruction/_index|L9544]]
refutes every edgewise first-record potential
$F(n)=C\log_2(n+1)-a v_2(n)+H(n)$ with fixed $C\ge0$, real $a$ and
bounded $H$. Positive $a$ fails on one-step resets to $2^e$; nonpositive
$a$ fails on long even-prefix/odd-run first-record excursions.
This does not refute global logarithmic depth, since inherited slack can
pay a locally expensive edge.

The exact recursion for $S_C(y)=C\log_2(y+1)-D(y)$ is

$$S_C(y)=\min\left(\{C\log_2(y+1)\}\cup
\left\{S_C(r)+C\log_2\frac{y+1}{r+1}-\ell:(r,\ell)\in P(y)\right\}\right).$$

A successful charge must bound the accumulated deficit using this
inherited slack or another original-endpoint quantity. The local valuation
counterfamilies are the first necessary tests for such a replacement;
they leave the aggregate charge open.

## Why direct mechanicalization does not close the sketch

Inserting inverse doublings into an expanding word changes the native odd
inverse $O(x)=(2x-1)/3$ by $O(4x)=4O(x)+1$. For instance $O(41)=27$,
whereas $O(164)=109$. The unit changes subsequent guards. Carrying it as an
extra translation state gives an exact identity, but no bound for that
state at the original endpoint. Choosing a new CRT lift for each word
does not supply the missing original-endpoint budget.

The failed routes therefore leave two separate requirements: an aggregate
charge for arbitrary paths, and a global FAST estimate. Neither can be
reported as a consequence of the characteristic recurrence theorem.

The [[research/record_depth_duality/escaping_images/_index|maximal-image
alternative]] supplies an exact original-interval depth consumer and
native collision loss identity. Its open pressure condition yields an
explicit conditional depth coefficient. The separate
[[theory/models_computation/L9551_distinct_residue_fast/_index|distinct-source
criterion]] would provide matching FAST at a specified odd density.
The [[research/record_depth_duality/escaping_images/residue_fast|residue
analysis]] retains the harmonic correction for power-cut passages and
the strict density margin; a large boundary source does not imply that
all its intermediate values are large. Neither new supplier is established
by signed endpoint identities, single-run valuations or finite tests.
