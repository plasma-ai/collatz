---
name: theory/g1_tower/L3886_paid_bank_residue_norm/_proof
desc: Full content and reduced outside denominators give an exact reciprocal coefficient lattice minimum and sharp source-sensitive real norm bounds.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3886_paid_bank_residue_norm/_proof

This is a bounded author calculation toward L527, with no independent standing
and no target conclusion. The target remains exclusion of one positive integer
Collatz orbit whose pd depths **tend to infinity**, not merely unbounded depths.
The complete words and original clocks are those in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|joining bank quotients]]. The maximal-order barycentric calculation is
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order|reciprocal interpolation]].

Adding a fourth compatible bank genuinely improves the coefficient minimum in
the first tests. Thus the two-row obstruction does not extend to a generic
claim that additional banks provide no gain. The minimum can be characterized
and computed after charging the full residue content and the reduced outside
denominator. A sharp source-sensitive norm inequality survives that
normalization. What remains is a full-history estimate that couples this norm
to **useful original-source precision**; bare nonzero-image existence, the
lattice index, and the minimum norm alone do not provide it.

## Original-source data and two distinct integer lattices

At a finite set of compatible complete-reset prefixes, retain

\[
R_i=\frac1{M+Q_i}
 =\frac{\lambda_i}{n_i},
\qquad
\lambda_i=\frac{3^{e_i}}{2^{N_i}},
\qquad e_i=S_i-v_3(m_i),
\qquad n_i=m_i/3^{v_3(m_i)}.
\tag{1}
\]

Here $M$ is the fixed original bank, $Q_i=B_i/3^{S_i}$, and all $n_i$
are prime to six. Positivity of banks is used when discussing the Collatz
target; the finite signed control is explicitly separate. No late bank
replaces $M$.

Let the selected pole set have $q\ge2$ elements. Put

\[
T=\max_i N_i,\qquad e_*=\min_i e_i,\qquad
\ell=\frac{3^{e_*}}{2^T},\qquad
f_i=\lambda_i/\ell
 =2^{T-N_i}3^{e_i-e_*}\in\mathbb Z,
\]

\[
L=\operatorname{lcm}_i |n_i|,
\qquad Z_i=f_iL/n_i\in\mathbb Z.
\tag{2}
\]

Negative $e_*$ means a ternary denominator in $\ell$; the original clock is
still retained. For an integer residue vector $c$ with $\sum_i c_i=0$,

\[
\mathcal R(c)=\sum_i c_iR_i
 =\ell\,\frac{Z\cdot c}{L},
\qquad
D_{\mathrm{out}}(c)=\frac{L}{\gcd(L,Z\cdot c)}.
\tag{3}
\]

The last expression is the **reduced** prime-to-six denominator, including
all cancellation.

The initially proposed bank clearing uses

\[
\Lambda_{\mathrm{bank}}
 =\{(n_0b_0,\ldots,n_{q-1}b_{q-1}):
      b\in\mathbb Z^q,\ \sum_i n_ib_i=0\}.
\tag{4}
\]

It is contained in the larger lattice

\[
\Lambda_{\mathrm{out}}
 =\{c\in\mathbb Z^q:
      \sum_i c_i=0,\quad Z\cdot c\equiv0\pmod L\}.
\tag{5}
\]

For $v\in\Lambda_{\mathrm{out}}$, write

\[
I(v)=Z\cdot v/L\in\mathbb Z,
\qquad \mathcal R(v)=\ell I(v).
\tag{6}
\]

Equation (5) expresses cancellation of the total outside denominator.
It does not require separate divisibility of every residue by its bank.
That distinction matters when banks share prime factors.

## The full content, rather than a projective discount

Suppose first that $b$ in (4) is primitive, and set $c_i=n_ib_i$. Let

\[
h=\gcd_i|c_i|,\qquad c'=c/h,\qquad
I=\sum_i f_ib_i\ne0.
\]

Since every $n_i$ is prime to six, primitivity of $b$ implies
$\gcd(h,6)=1$. Thus

\[
\mathcal R(c')=\ell I/h,\qquad
D_{\mathrm{out}}(c')
 =\frac h{\gcd(h,I)}.
\tag{7}
\]

In particular, dividing the residue content usually restores an outside
denominator. The three-pole Unit bank vector has $h=7,I=1$, and the three-pole
Shallow bank vector has $h=175,I=1$. Their primitive images have outside
denominators seven and 175 respectively. There is no free projective
improvement in either example.

Define a precise coefficient price, with the original two- and three-adic
precision kept separately in $\ell$:

\[
\mathcal P_J
 =\min_{\substack{c\in\mathbb Z^q\text{ primitive}\\
                  \sum c_i=0,\ \mathcal R(c)\ne0}}
       \|c\|_\infty D_{\mathrm{out}}(c).
\tag{8}
\]

This is not just the height of an unnormalized bank-cleared vector. It charges
the reduced outside denominator after the **full** residue gcd is removed.
Every direction in (8) is available projectively to the bank construction:
multiply $c$ by $L$ and set $b_i=Lc_i/n_i$.

There is an exact characterization of the fully paid minimum:

\[
\boxed{\quad
\mathcal P_J
 =\min_{\substack{v\in\Lambda_{\mathrm{out}}\\I(v)\ne0}}
       \|v\|_\infty.
\quad}
\tag{9}
\]

For the forward inequality, start with a primitive $c$ in (8), put
$D=D_{\mathrm{out}}(c)$ and $v=Dc$. Then $v\in\Lambda_{\mathrm{out}}$,
and $\|v\|_\infty=D\|c\|_\infty$.

Conversely, take $v\in\Lambda_{\mathrm{out}}$ and divide by its content
$h$. The primitive image is $\ell I(v)/h$, whose outside denominator is
at most $h$. Its paid height is therefore at most $\|v\|_\infty$.
These two implications prove (9).

For a minimizing $v$, more is exact:

\[
\gcd(h,6)=1,\qquad \gcd(h,I(v))=1,\qquad
D_{\mathrm{out}}(v/h)=h.
\tag{10}
\]

Indeed, a common divisor of $h$ and $I(v)$ would divide $v$ to a smaller
nonzero-image vector in (5). If two or three divided $h$, it would also
divide $I(v)$, since $L$ is prime to six. Thus a minimizing vector
realizes its paid height exactly after normalization.

The unscaled bank-cleared minimum
$\min_{\Lambda_{\mathrm{bank}},\,I\ne0}\|c\|_\infty$ is another quantity.
It can exceed (9). Both were computed in the first test.

## A source-sensitive norm inequality that survives normalization

Let

\[
B_J=\min_{t\in\mathbb R}\sum_i|R_i-t|.
\tag{11}
\]

This is explicit: order the $R_i$, sum the largest $\lfloor q/2\rfloor$,
and subtract the sum of the smallest $\lfloor q/2\rfloor$. A median
minimizes (11). For every real vector $c$ with $\sum c_i=0$,

\[
|\mathcal R(c)|\le B_J\|c\|_\infty.
\tag{12}
\]

The constant is sharp: put equal positive coefficients on the upper half,
equal negative coefficients on the lower half, and coefficient zero at the
middle point when $q$ is odd.

For the one-norm, the exact fractional minimum at a prescribed image is

\[
\min_{\substack{\sum c_i=0\\\mathcal R(c)=A}}\|c\|_1
 =\frac{2|A|}{R_{\max}-R_{\min}},
\tag{13}
\]

attained on the two extreme reciprocals. Equal positive and negative mass
proves the lower bound; this is a fractional relaxation, not an integer
coefficient construction.

Combining (6), (9), and (12) gives

\[
\boxed{\quad
\mathcal P_J\ge \frac{\ell}{B_J}.
\quad}
\tag{14}
\]

More generally, for any primitive residue vector of nonzero image,

\[
\|c\|_\infty D_{\mathrm{out}}(c)\ge\frac{\ell}{B_J},
\qquad
\|c\|_1D_{\mathrm{out}}(c)
 \ge\frac{2\ell}{R_{\max}-R_{\min}}.
\tag{15}
\]

One can also see the normalization explicitly in (7):

\[
\|c'\|_\infty D_{\mathrm{out}}(c')B_J
 \ge \ell\frac{|I|}{\gcd(h,I)}
 \ge\ell.
\tag{16}
\]

Thus content division cannot evade this coefficient/outside-denominator
price. This is a source norm bound, not a count of image indices.

For a positive source and a pole window with endpoints $Q_a,Q_b$,

\[
R_a-R_b
 =\frac{Q_b-Q_a}{(M+Q_a)(M+Q_b)},
\qquad
B_J\le\lfloor q/2\rfloor(R_a-R_b).
\tag{17}
\]

Hence one explicit lower bound is

\[
\mathcal P_J\ge
\frac{3^{e_*}(M+Q_a)(M+Q_b)}
 {2^T\lfloor q/2\rfloor(Q_b-Q_a)}.
\tag{18}
\]

This keeps the original-source distances, both clocks, and all ordinary
coefficients. The factor $3^{e_*}$ cannot be replaced by one after moving
to a late window.

For any **conditional cofinal windows** with fixed $q$ satisfying
$T=N+o(N)$, $e_*=N-o(N)$ and
$Q_b-Q_a=2^{-(\log_2 3-1)N+o(N)}$. Equation (18), using
$M+Q_i\ge M>0$, yields

\[
\mathcal P_J\ge
2^{\,2(\log_2 3-1)N-o(N)}.
\tag{19}
\]

This applies even after projective content division. It is conditional on
the three displayed window estimates and is not an arbitrary-H1 assertion. Adding
earlier poles can lower $e_*$ and enlarge $B_J$; (19) does not silently
extend to such a changed support.

## The affine root remains in every dimension

For any number of complete rows, the normalized affine banks have the form

\[
n_i(X)=\lambda_iX+\mu_i,\qquad
\mu_i=B_i/(2^{N_i}3^{v_3(m_i)}).
\tag{20}
\]

The valuation normalization is fixed from the actual banks at $M$; (20)
is the resulting affine polynomial, not a claim that the same valuation
normalization remains canonical at every other $X$.

For bank weights $b$, put

\[
\mathcal L(b)=\sum_i\lambda_i b_i,\qquad
\mathcal C(b)=\sum_i\mu_i b_i.
\]

Then the exact bank relation is

\[
\sum_i b_in_i(M)=0
\quad\Longleftrightarrow\quad
M\mathcal L(b)+\mathcal C(b)=0.
\tag{21}
\]

If $\mathcal L(b)\ne0$, the polynomial
$X\mathcal L(b)+\mathcal C(b)$ has the root
$X=M=-\mathcal C(b)/\mathcal L(b)$. Adding banks enlarges the set of
integer linear combinations and can improve its norm substantially. It
does not remove (21) or prove a different original-source guard nonzero.
If $\mathcal L(b)=0$, the carry image also vanishes. Those zero-image
directions must be excluded during norm minimization.

This explains the appropriate next objective. The unconditional minimum
$\mathcal P_{\{0,\ldots,k\}}$ is a nonincreasing sequence of positive
integers, because old vectors can be padded with zeros. It therefore
eventually stabilizes on any infinite sequence of finite pole sets. That
observation gives **no** improvement in the images: an old vector can retain
its old reduced denominator while its displayed common clock grows.
The required quantity is a joint cost/precision problem, for example the
least nonzero $|I(v)|$ among vectors in (5) of a specified height, with
the actual reduced image recorded. It is not just (9) or the least image
spacing without a norm restriction.

A concrete head/tail formulation retains the remaining source problem.
For $v\in\Lambda_{\mathrm{out}}$ with $\|v\|_\infty\le H$, choose a
tail pivot $a$ and define

\[
D_a(v)=\sum_{i<a}v_i(R_i-R_a).
\]

Since $\sum v_i=0$,

\[
\mathcal R(v)
 =D_a(v)+\sum_{i>a}v_i(R_i-R_a),
\]

\[
|D_a(v)|
 \le |\mathcal R(v)|
   +H\sum_{i>a}(R_a-R_i)
\tag{22}
\]

for the increasing positive-shadow pole order. A useful full-history repair
would control this head rational function at the **one** actual $M$ against
the allowed tail error, uniformly over the paid coefficient budget. Clearing
its earlier poles produces the explicit original-source polynomial/root
problem. Neither the lattice index nor (14) supplies that missing bound.
Equation (22) is a concrete precision target for a guarded polynomial
construction, not a claimed solution.

## Exact first test: three versus four poles at the same source

The exact finite enumeration uses the complete-word construction in
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order|reciprocal interpolation]]. Within each fixture, the three-pole test is
the prefix of the four-pole test at the **same original integer**; no source
was changed to obtain the improvement. The complete lattice construction
and finite exhaustion argument are given below.

The first three complete-word fixtures retain all shallow letters:

* Unit: depths $(6,7,8,9)$ and gaps E, E, E.
* Shallow: depths $(18,33,48,63)$ and gaps
  $(EOO)^7E,(EOO)^{14}E,(EOO)^{21}E$.
* Core one: depths $(24,25,26,27)$ and three copies of
  $0010011001001000000$, with $0=E,1=O$.

The respective positive source integers are

```text
Unit: 497502103
Shallow: 17510265042995173373746061034995307612386542192708084043775341047662914259804243775
Core one: 162657483236542321863490658886224282742037
```

They are finite CRT sources obtained by the complete-word recipe in
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order|reciprocal interpolation]]. They do not constitute one infinite integer
realizer.

The displayed minimum bits refer to exact integers, not a floating-point
estimate:

| Fixture | Bank-cleared minimum, 3 poles | Fully paid minimum, 3 poles | Bank-cleared minimum, 4 poles | Fully paid minimum, 4 poles | Image integer $I$ at the paid 4-pole minimum |
|---|---:|---:|---:|---:|---:|
| Unit | 51 bits | 51 bits | 43 bits | 43 bits | $1$ |
| Shallow | 427 bits | 427 bits | 369 bits | 368 bits | $75485453385506252568$ |
| Core one | 212 bits | 212 bits | 168 bits | 168 bits | $3$ |

All four-pole minimizers displayed in this table are primitive and have
$D_{\mathrm{out}}=1$. The Shallow fully paid minimum is strictly below
the minimum in the stricter bank lattice. That is a genuine total-denominator
cancellation effect, already included in (9).

For Unit, the fully paid minima are exactly

\[
\mathcal P_3=1232368997940368,\qquad
\mathcal P_4=4769100763989.
\tag{23}
\]

The four-pole optimum is also bank-cleared. Its weights and residues are

\[
b=(2834,-1128,-757,123),
\]

\[
c=(1409920959902,\ -1598054489544,\ -4580967234347,\
   4769100763989).
\tag{24}
\]

Their content is one, their sum is zero, and their exact image is

\[
\mathcal R(c)=2^{-27},\qquad D_{\mathrm{out}}=1.
\tag{25}
\]

Thus the extra bank improves both the paid coefficient norm and the image
precision in this finite test. A blanket inference from the two-row
calculation that this cannot happen is false.

For comparison, the three-pole Unit bank optimum has residues

\[
(1232317186649927,\ 277676134708,\ -1232594862784635)
\]

of content seven. After dividing that content, its height is
$176084980397805$, its image is $1/917504$, and its outside denominator
is seven. Their product is the original paid height
$1232594862784635$. The slightly better three-pole optimum in (23)
belongs to (5), without the separate bank-divisibility restriction.

The four-pole Shallow optimum has image

\[
\frac{75485453385506252568}{2^{273}}
 =\frac{9435681673188281571}{2^{270}}.
\tag{26}
\]

Its minimum-height image integer is much larger than one. This explicitly
separates minimum nonzero norm from the smallest arithmetic image.
Core one's minimum has image $3/2^{135}$, again not the least possible
positive image at an unconstrained coefficient height.

The source-sensitive lower bounds (14) were checked exactly. For Unit they
are

\[
\frac{\ell}{B_J}
 =\frac{430088853153750959}{349}
\quad\text{at three poles},
\]

\[
\frac{\ell}{B_J}
 =\frac{23625013091893583839689609714603619901}
 {21848488235660171571779767}
\quad\text{at four poles}.
\tag{27}
\]

The integer minima in (23) lie above these fractional bounds. The gap is
the remaining integer norm problem, not a missing common denominator.

## Why the finite minima are exact

The calculation constructs integer bases, not a sampled relation list.

For (4), unimodular extended-gcd column operations reduce the bank row
$(n_i)$ to its gcd followed by zeros. The corresponding zero columns give
the complete integer relation lattice.

For (5), set $c_0=-\sum_{j>0}y_j$ and
$q_j=Z_j-Z_0$. Unimodular operations reduce $(q_j)$ to
$(d,0,\ldots,0)$. The first new coordinate must be a multiple of
$L/\gcd(L,d)$, while the others are arbitrary integers. This is an exact
basis of (5), including saturation.

Exact rational LLL changes those bases for efficiency. It is not treated as
a certificate of shortestness. At three poles the relation lattice has rank
two. Its nonzero image classes form a one-dimensional lattice; the dual
bound (12) limits the finitely many image multiples that can improve a
known upper bound. In each class the remaining zero-image direction is
one-dimensional, and the exact minimum of the maximum of finitely many
absolute affine functions occurs at the integer neighbors of their
breakpoints. For Unit, Shallow, and Core one, only the least positive image
class can improve the three-pole bound.

At four poles the lattice has rank three. Exact Gram–Schmidt enumeration
visits every lattice vector satisfying
$\|c\|_2^2\le4H^2$, where $H$ is the current coefficient upper bound.
Every potential improvement in $\|\cdot\|_\infty$ lies in that ellipsoid.
All arithmetic bounds and comparisons are rational or integer. Zero-image
vectors are excluded explicitly. The bank/outside enumeration node counts
were respectively 16/74 for Unit, 28/28 for Shallow, and 12/12 for Core one.
No search cap was reached.

Every output records the full residue content, primitive vector, exact
primitive image, complete reduced denominator, outside denominator, image
integer, and original clocks. Equations (7), (10), (15), and (21) were
checked where applicable. The tiny control minima were also independently
enumerated directly inside their coefficient boxes.

## Controls, exact scope, and remaining work

All six complete-word controls passed, for both lattices at three and four
poles, giving 24 exact finite minima.

* **Seed seven:** $M=1$, banks $(1,7,3,1)$ before ternary normalization.
  The minimum paid height is one for both supports. A minimizing vector is
  $(1,0,-1,0)$ at four poles, with image $5/32$.
  The common original clock is $N_3=9$, but the image integer is
  $80=5\cdot2^4$, so its reduced denominator is still $2^5$.
  Padding the old vector did not buy precision. The normalized second
  edge has $E_1=0$; no strict-good-edge hypothesis is imposed on these
  algebraic checks. The original guard
  $\Delta(u)=9(u-7)/4096=9(M-1)/512$ remains zero.
* **Signed cycle:** the checked $3x-1$ cycle is
  $5\to7\to10\to5$, represented by
  $8(-1)=9(-1)+1$ in the negative $3x+1$ bank chart.
  The minimum paid height is one. The four-pole minimum has image
  $17/512$; the three-pole minimum has image $1/8$.
  This is not a positive-source H1 orbit and has constant depths.
* **Multiplier five:** in $y=3x+1$, the checked cycle
  $1\to3\to8\to4\to2\to1$ has bank one and
  $2^5=5^2+7$. The minimum paid height is one; its four-pole image
  is $2793/32768$, and its three-pole image is $175/1024$.
  The calculation uses outside primes relative to $\{2,5\}$ for this
  control. No ternary H1 margin is transferred.

The post-mortem is therefore specific. Retry of adaptive residues is not
ruled out: (24) is a real finite improvement over two rows, with no hidden
denominator. What failed is the hope that nonzero-image availability or a
minimum coefficient norm would itself force a useful small original-source
guard. The primitive content can restore outside primes, and the cheapest
nonzero vector can choose a large numerator or merely pad an old image.

The remaining source norm/root gap is to couple a paid height budget to
original-source precision across the full history, especially when early
poles evade the late-window bound (19). Equation (22) states one concrete
head/tail obligation. It would require a new arithmetic lower bound or a
guarded polynomial construction at the same $M$, beyond the affine identity
(21). The finite norm gains and the local price (19) do not supply that
bridge or exclude H1.

The minimum-sign and high-source-precision alternatives are developed in
[[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|lower moment source guards]], and the tested positive polynomial repairs
are in [[theory/g1_tower/L3887_positive_reciprocal_guard_prices/_index|positive reciprocal numerators]].

## Verification record

The argument is author-recorded. The finite exact controls are reproducible
through the shared evidence entry point named on the claim card. They
supply no independent review and no estimate on an infinite H1 source.
