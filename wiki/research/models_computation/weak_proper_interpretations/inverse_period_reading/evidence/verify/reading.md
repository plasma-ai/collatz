---
name: research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence/verify/reading
desc: |
  Focused examination of the ordered inverse limits, observable periodic
  bounds, flat critical output and summed entrance measures in L5334 and
  L5335, with the displayed L5327 consequence.
tags: []
sources: []
created: 2026-10-27T01:42:33Z
updated: 2026-10-27T01:42:33Z
---

# research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence/verify/reading

***

**Question and result.** Do the extracted L5334 inverse-period argument and
L5335 rate/entrance proof justify the reachable spectral-radius ceiling and
the consequent exclusion of the displayed L5327 strict-row-growth format?
The focused finding is **refutation-failed within the stated scope**.
The scoped implication is supported. The
ordered limits and the summation over all entrance times can be justified
under the hypotheses actually stated. The independent derivations below
make the uniformity and periodic-component points explicit.
One wording qualification is necessary: fixed external products can lower
a middle product's exponential rate. The proof uses only the valid upper
rate bound, so the stronger wording does not obstruct this implication.

This is an isolated focused reading examined on **2026-10-27 UTC**. It
asserts no tier, gives no keystone ruling, and does not prove L529. The
finding concerns a certificate class, not boundedness of integer orbits.

**Exact implication.** Let $F,T$ be finite nonnegative square real
matrices, let $\alpha\ne0$ be a nonnegative row, and let $\beta>0$.
Every row of $T$ is nonzero. Write $A_0=F,A_1=T$, multiply in actual
most-significant-first order, and omit the leading binary one in $b(n)$.
If

$$
W(n)=\alpha A_{b(n)}\beta\ge W(C(n))\qquad(n\ge2),
$$

where $C(n)=n/2$ on even integers and $(3n+1)/2$ on odd integers, then
$\rho(F+T)\le2$ after deleting states inaccessible from $\alpha$.
No irreducibility, invertibility or carry identity is assumed.

## Subject and independence

The source extraction was frozen on 2026-10-27 at 01:12:13 UTC. The
following files under this report's `evidence/assets/` preserve exactly
the supplied mathematical text. The corresponding source directories are:

- `wiki/theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/`.
- `wiki/theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/`.
- `wiki/theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/`.

| Preserved file | Source within the matching directory | Cut and reading depth |
| --- | --- | --- |
| `L5334_statement_conventions.md` | `_index.md` | Statement field and mathematical sections; all supplied clauses read. |
| `L5334_proof.md` | `_proof.md` | Complete extracted mathematical proof; inverse arithmetic, normal periods and consumed rate argument checked. |
| `L5334_author_evidence_inspection.txt` | `evidence/main.py` | Complete source inspected; not imported or executed. |
| `L5335_statement_conventions.md` | `_index.md` | Statement field and mathematical sections; all supplied clauses read. |
| `L5335_proof.md` | `_proof.md` | Complete extracted mathematical proof; periodic bound, critical output, entrance sum and final contradiction checked. |
| `L5335_author_evidence_inspection.txt` | `evidence/main.py` | Complete source inspected; not imported or executed. |
| `L5327_statement_conventions.md` | `_index.md` | Displayed criterion and supplied mathematical explanation; canonical weakness and strict-row-growth consequence reconstructed. |

The statement cuts omit metadata, generated links, standing and roadmap.
The proof cuts omit metadata, titles and the standing-only final sentence.
The report does not identify the live versions of those files with the
preserved extracts.

The reviewer began without the authors' working context and did not help
construct the subject. Mathematical reading was confined to these seven
extracts and their identifying manifest and README. Operating instructions
were read separately. Subscriptions were empty, the mailbox remained
sealed, and no radio message bodies, notebooks, prior verdicts, live subject
cards or downstream L5336–L5339 proofs were read. No excluded mathematical
communication or search exposure occurred. The retained extracts were
copied without changing their bytes.

The independent checks are `arithmetic_checks.py` and `entrance_checks.py`
beside this report. They use the standard library only, assert isolation
with checks that survive `python -O`, and do not import author tooling.
The evidence index gives the complete rerun command. There is no external
paper premise. Finite-dimensional Perron theory, the matrix-power growth
bound and elementary entropy identities are the mathematical background;
the delicate applications are derived below. No live dependency-standing
or whole-statement tier examination was commissioned.

## Integral inverse segments and changing numerators

For fixed $p,v,s$, with $\ell=|v|>0$, write
$n_k=A2^{\ell k}+B$. The recurrence
$n_{k+1}=2^\ell n_k+c$ has integer $c$ and is a permutation modulo
$3^{t+1}$. An infinite set of unit indices has an infinite subset with
one residue modulo $3^{t+1}$. Since two generates the units of this
modulus, a fixed $j$ makes $y_k=2^j n_k$ congruent to $-1$ there.

Put $q_k=(y_k+1)/3^t$, which is divisible by three. Then

$$
x_k=2^t q_k-1,\qquad
C^i(x_k)=3^i2^{t-i}q_k-1\quad(0\le i\le t).
$$

For $i<t$ these are odd; all displayed values are units modulo three.
For large $k$ they exceed one. The endpoint is $y_k$, followed by $j$
actual halvings to $n_k$. Thus every use of weakness is on one finite
orbit of one positive integer. Different $k$ or $t$ may select different
starts. Nothing here constructs a prescribed infinite integer orbit.
The extra power of three is needed for the unit-only version: the unit
target five has odd predecessor three, which is not a unit.

The leading coefficient is $C_t=2^{t+j}A/3^t$. Its reduced odd
denominator is $D3^a$, with fixed $D$ coprime to six and $a=t+c_0$
for large $t$. The potentially changing $j$ changes the numerator and
binary phase, not this denominator structure.

Here is the uniform count needed for the changing numerator. Set
$h=\operatorname{ord}_D(2)$, or $h=1$ for $D=1$, and
$b=1+v_3(h)$. Condition on the doubling exponent modulo $h$. For
$a>b$, the residues modulo $3^a$ form one class modulo $3^b$ when
$h$ is even, and two opposite classes when $h$ is odd. This follows
from $\operatorname{ord}_{3^a}(2)=2\cdot3^{a-1}$ and the valuation
of $2^h-1$ or $2^h+1$, respectively. The order identity follows by
induction from $2^2=1+3$.

CRT combines each such class with its fixed residue modulo $D$ into
a progression of spacing $D3^b$. Each progression has exactly
$3^{a-b}$ points in a full denominator interval. In any subinterval,
its count differs from length times its full count by at most one.
Multiplication by any unit numerator merely changes these residue
classes. Averaging over the finitely many exponent classes therefore
gives, for every binary block interval,

$$
\left|\nu_t([w])-2^{-|w|}\right|\le3^{b-a}.
$$

The constant depends on $D$, not on the numerator. This establishes
weak convergence to fair Bernoulli even when the chosen numerators
change with depth. It does not assert that one periodic word is normal.

For each fixed $t$, $x_k=\lfloor C_t2^{\ell k}\rfloor+O_t(1)$.
The non-dyadic rational period contains both digits, so its runs of
zeros and ones have a finite maximum length. A bounded addition or
subtraction can propagate through at most one such run beyond its
bounded low-digit region. The beginning and ending pieces are therefore
bounded in $k$; their bounds may grow with $t$. There are only finitely
many such pieces and phases for fixed $t$. One may restrict further,
or take the maximum of their finitely many norm constants.

The correct order is: fix $t$ and its residue choice, let $k$ tend to
infinity through the selected indices, and only then increase $t$.
There is no required uniform carry bound in $t$ and no exchange of these
limits.

## Observable periodic bounds and flat critical output

Let $M=F+T$, $\rho=\rho(M)>0$ and $R=\rho/2$. Positivity of
$\rho$ follows already from the nonzero rows of $T$. The reachable
set is forward closed, so restriction preserves all series values.

For $f(w)=\log\|A_w\|$ in the entry-sum norm, subadditivity gives
the rate $\Lambda(\nu)=\inf_r r^{-1}\int f\,d\nu$. Each term
is upper semicontinuous on stationary digit measures, including the
value $-\infty$ when a zero product has positive cylinder mass.
Jensen's inequality and nonnegativity give

$$
\Lambda(\text{fair})\le
\lim_{r\to\infty}\frac1r\log\frac{\|M^r\|}{2^r}
=\log R.
$$

On a periodic measure the rate is the logarithm of the period-product
radius divided by its length. Cyclic rotations have the same nonzero
eigenvalues. Polynomial matrix-power factors, or eventual zero in the
nilpotent case, give the stated rate. Upper semicontinuity and the
uniform period count bound the inverse middle rate by $\log R+\epsilon$
for all sufficiently large fixed depths. Fixed external pieces cannot
increase its exponential rate in $k$.

The extracts' wording that these pieces have no effect on the rate is
stronger than this. For example, with $P=\operatorname{diag}(2,1)$
and $Q=\operatorname{diag}(0,1)$, one has $QP^k=Q$ for every $k$,
although $P^k$ has exponential rate $\log2$. The ceiling argument
requires only $\|BP^kE\|\le\|B\|\|P^k\|\|E\|$, which is
valid. Its separate observable lower bound is on the target pump, not
an equality between the middle and full inverse-source rates.

Conversely, for any nonempty $v$ choose a Perron class of $P=A_v$
with radius $r>0$ and reach a state in it by a fixed prefix $p$.
The positive right Perron vector on that class is dominated by a
multiple of $\beta$, hence
$\alpha A_pP^k\beta\ge c r^k$ for every $k$. This is valid for
an imprimitive class because the endpoint is summed against a positive
column; no single-coordinate all-$k$ lower bound is asserted.

The integers represented by $1pv^k$ have a periodic residue sequence
modulo three. On a progression with a nonzero residue use the empty
suffix. On a progression with residue zero append one digit one.
Since $T\beta\ge\kappa\beta$ for some $\kappa>0$, this retains
the lower bound and makes every target a unit. Applying the actual
inverse segments, then taking the limits in the preceding order, proves

$$
\rho(A_v)\le R^{|v|}. \tag{PB}
$$

In a union-graph component $D$, close any entry $(i,j)$ by a fixed
positive return word from $j$ to $i$. The resulting diagonal entry is
at most the spectral radius of the nonnegative full product. Applying
(PB) bounds every internal product by $C_DR^{|w|}$. A path crosses
at most $d-1$ component edges, so summing over the crossing positions
gives $\|A_w\|\le C(|w|+1)^{d-1}R^{|w|}$. Singleton acyclic
components contribute only empty internal pieces. Reducibility and
singular products cause no exception.

For a critical $D$, its positive left and right Perron vectors $u,v$
define the stationary measure
$\mu_D[w]=uA_{w,D}v/(\rho^{|w|}uv)$. The internal bound gives
$\mu_D[w]\le C_D2^{-|w|}$. Consequently
$H_r\ge r\log2-\log C_D$, while stationarity makes the entropy
rate the infimum of $H_r/r$. The rate is $\log2$, so every $H_r$
is maximal and every cylinder is uniform. Thus

$$
uA_{w,D}v=(uv)R^{|w|}. \tag{FLAT}
$$

This argument requires stationarity, not mixing. Periodic classes in
$D$ do not prevent flat binary output.

The separate unit-supported variant in the extract has a narrower
interface: after removing both inaccessible and unobservable states,
an observing suffix and an admissible power progression supply the
periodic lower bound even with zero terminal coordinates. Positive
accepted words are units by the support assumption. This proves (PB),
the internal/global bounds and (FLAT) at that trimmed-unit scope.
It does not supply the positive terminal column required below, nor a
radius bound for an untrimmed or arbitrarily masked representation.

## Entrance measures and fixed-modulus averaging

Work in the contradiction regime $\rho>2$, so the use of $\rho\ge1$
below is harmless. Let $e+1$ be the greatest number of critical
components on a reachable directed chain. Matrix powers have upper
order $O((N+1)^e\rho^N)$. Choose $D$ at the end of such a chain.
Fix connecting paths and restrict the dwell times in the first $e$
critical components to their admissible period classes. Each admissible
long dwell has weight bounded below by a constant times its Perron
power, and there are $\Omega(N^e)$ choices. The last component's
positive Perron column absorbs every remaining length. Thus paths
ending in $D$ have total weight at least $c(N+1)^e\rho^N$ for
all large $N$, not merely on one length progression.

Define $V_D$ by keeping just paths ending in $D$ and using terminal
column $v_D$. Since $\beta_D>0$, the original $W$ dominates a fixed
positive multiple of $V_D$. Decompose a path at its first entrance
prefix $p$, of length $t$, with entrance row $y_p$. Place on the
mantissa cylinder $p$ the pushed-forward measure
$\rho^{-t}\mu_{y_p}$, where
$\mu_y[w]=yA_{w,D}v_D/\rho^{|w|}$. Their sum for $t\le N$ is
$\nu_N$. These measures are independent of the remaining length, so
$\nu_{N+1}\ge\nu_N$, and

$$
\nu_N([0,1))=\rho^{-N}\sum_{|w|=N}V_D(1w)
\asymp (N+1)^e. \tag{ENT}
$$

The upper bound here is as necessary as the lower bound when summing
averaging errors; it follows from the same matrix-power estimate.

By (FLAT), the positive mixture $\sum_i u_i\mu_{e_i}$ equals
$(uv)$ times Lebesgue measure. Each basis-row measure therefore has a
bounded density. After division by its mass, $\mu_y$ is a convex
combination of the finitely many normalized basis-row measures.

Fix an odd modulus $Q$. Approximate these finitely many densities in
$L^1$ by dyadic step functions. At sufficiently fine level $L$, the
cells with a specified integer index modulo $Q$ occupy a fraction
$1/Q$ of each step interval, up to a cell-count error tending to zero.
Intersection with an arbitrary interval introduces only endpoint
errors. The $L^1$ remainder is uniform in the selection and in that
interval. Thus there is $\epsilon_{L_0}\to0$ such that for all
$L\ge L_0$, all residues, all intervals and all $y\ge0$, the
absolute error is at most $\epsilon_{L_0}yv_D$.

An entrance prefix changes the residue and rescales the interval but
does not change this bound. Entrances with $t\le N-L_0$ therefore
contribute at most $C\epsilon_{L_0}N^e$ normalized error in total.
For the later entrances, delete $D$ and retain only reachable vertices
that can lead to it. This predecessor graph has at most $e$ critical
components on any chain: otherwise adjoining $D$ would contradict
the definition of $e$. Its time-$t$ normalized entrance mass is
$O((t+1)^{e-1})$ when $e\ge1$, and decays exponentially when $e=0$.
Hence the last $L_0$ times contribute $o(N^e)$ for fixed $L_0$.
Unrelated branches are not used in this estimate.

First let $N\to\infty$ with $Q,L_0$ fixed, then let $L_0\to\infty$.
This proves the displayed AP formula, uniformly over intervals:

$$
\sum_{\substack{2^N\le m<2^{N+1}\\m\equiv a\pmod Q\\
                 m/2^N-1\in I}} V_D(m)
=\rho^N\left[Q^{-1}\nu_N(I)+o(N^e)\right]. \tag{AP}
$$

Dyadic-cell endpoint conventions change at most a bounded number of
terms. The global word bound makes these exponentially negligible
relative to $N^e\rho^N$. The proof neither assumes a density bound
uniform in $N$ for $\nu_N$ nor exchanges a growing modulus with the
length limit.

## Long odd prefixes and the displayed criterion

For fixed $K$ and $2^N\le q<2^{N+1}$, let
$n_q=2^K(q+1)-1$ and $m_q=3^K(q+1)-1$. There are exactly $K$
odd steps from $n_q$ to $m_q$, and the source word is $b(q)1^K$.
Writing $P=\lfloor K\log_2 3\rfloor$ and $\gamma=3^K/2^P$,
the targets lie in the residue $-1$ modulo $Q=3^K$ across levels
$L=N+P,L+1$. Their mantissa intervals are $[\gamma-1,1)$ and
$[0,\gamma-1)$, apart from bounded endpoint displacements.

Use (AP) at this fixed $Q$, then
$\nu_{L+1}\ge\nu_L$ and $\rho\ge1$. The two intervals together
capture at least $\nu_L([0,1))$. With the positive comparison from
$W$ to $V_D$, this gives

$$
\liminf_{N\to\infty}
\frac{\sum_q W(m_q)}{N^e\rho^N}\ge c\frac{\rho^P}{3^K},
$$

where $c>0$ is independent of $K$. For every fixed $K$,
$(N+P)^e/N^e\to1$. No error estimate uniform in $K$ was used.
The source identity and the global product bound give

$$
\sum_q W(n_q)=\alpha M^NT^K\beta
\le C N^e\rho^N(K+1)^{d-1}R^K.
$$

Weakness compares each pair of actual integers. After the length limit,
the resulting inequality holds for every fixed integer $K$ with the
same constants $c,C$. Now increasing $K$ produces exponential base

$$
\frac23\rho^{\log_2(3/2)}>1\quad\text{if }\rho>2,
$$

contradicting the fixed polynomial factor. This proves the scoped ceiling.

For the L5327 interface, put $z(m)=\alpha A_{b(m)}$. Its three
initial inequalities give $z(3m+c)\le z(m)B_c$ at $m=1$.
Appending digit $x$ uses the exact arithmetic identity

$$
3(2m+x)+c=2\left(3m+\left\lfloor\frac{3x+c}{2}\right\rfloor\right)
            +(3x+c\bmod2).
$$

The six displayed carry inequalities propagate the three comparisons.
The two terminal inequalities then give the odd and even weaknesses
for all $n\ge2$. This reconstruction needs no unseen assertion about
the carry system. The strict row inequalities imply nonzero rows of
$T$ and, after reachable restriction, still give
$(F+T)\mathbf1\ge2\lambda\mathbf1$. Iteration and the spectral
radius formula yield $\rho\ge2\lambda>2$, which is impossible.
The eleven mixed-word rules and the separate boundedness consumer were
not independently examined; they are unnecessary for this consequence.

## Deciding attacks and independent finite checks

The numerator attack uses residue orbits rather than importing the
author's long-division program. For $D=1,5,7,13,31,73$ and powers
$3^a$ with $a=b+1,\ldots,b+4$, every unit numerator is covered by
partitioning the units into doubling orbits. All one-, three- and
six-bit interval counts satisfy the explicit $3^{b-a}$ envelope.
In particular $D=73$ has odd order nine, so the two-class assertion
is tested beyond the primitive-root-only case. The control denominator
tests use $5^a$ and $D=1,3,11,31$, giving forty denominator cases
altogether. These are finite checks of the count, not the justification
of its uniform limit.

Direct reverse-step reconstruction checks 216 positive integral
segments across the three maps below and six pump families, at depths
one through four. Every bounded-suffix comparison leaves at least
32 higher bits to compare. The families include nontrivial coprime
denominator parts and denominators of $A$ divisible by three. A further
180 all-odd prefix checks test the three image formulas at lengths
one through twelve.

The reducible-chain attack uses the two internal digit matrices

$$
D_0=\begin{pmatrix}2&1\\0&1\end{pmatrix},\qquad
D_1=\begin{pmatrix}1&0\\1&2\end{pmatrix}.
$$

Each digit has column sums two, and their sum has row sums four.
Tensoring with a cyclic phase permutation of length $h$ makes an
irreducible critical component of period $h$ and radius four. Each
word product has radius exactly $2^{|w|}$, so (PB) holds at equality.
The two basis-bit continuation densities are $2(1-x)$ and $2x$;
their stationary mixture is flat, while an entrance row is not.

The checks join components with periods $(2,3)$ and $(2,3,2)$ by
one-way digit-labelled edges, giving $e=1,2$, with a concentrated
initial row. They also use a radius-two predecessor feeding a period-three
critical component, giving $e=0$. These matrices test the consequences
of (PB); they are not claimed to satisfy Collatz weakness.

Every entrance time is included. If $a_t$ is its normalized total
mass, the independently derived linear-density discrepancy bound is

$$
\left|\text{selected normalized mass}
       -Q^{-1}\text{interval normalized mass}\right|
\le6\sum_{t=0}^N a_t2^{-(N-t)}.
$$

Indeed the primitive of periodic cell selection minus $1/Q$ has
supremum at most $2^{-L}$, while the normalized basis densities have
supremum at most two and total variation at most two; integration by
parts on any interval gives the factor six. This finite inequality
tests the entire entrance sum without treating all rows as uniform.
For the two-component example,
$a_t=1/8+2^{-t-2}$ at odd $t$ and zero at even $t$. Thus periodic
entrance times remain genuinely present. For the subcritical predecessor,
$a_t=2^{-t-1}$.

Residue digit dynamic programming checks all residues for $Q=3,9,27$
on four intervals at $N=8,16,32,64,96$. It agrees with separate direct
word enumeration at lengths three, five and seven. The entrance-mass
sum agrees exactly with the full matrix-power count, and every AP
discrepancy satisfies the stated envelope. The experiments find no
periodic-class, nonuniform-row or late-entrance counterexample. The
proof of the vanishing general error remains the fixed-cutoff argument,
not numerical extrapolation from this grid.

## Controls, boundaries and remaining scope

For $3x-1$, the inverse choice is $2^j n\equiv1\pmod{3^{t+1}}$
and $x=2^t(2^j n-1)/3^t+1$. Sources and intermediate values are
positive units for sufficiently large targets. The normal-period and
observable-product arguments transfer. For the final averaging use
$n_q=2^Kq+1$, whose suffix is $0^{K-1}1$, and
$C_-^K(n_q)=3^Kq+1$. The general word bound replaces the special
$T^K$ bound. The same radius ceiling and certificate-class exclusion
follow for the corresponding weakness assumptions. This is compatible
with the bounded cycle $5\mapsto7\mapsto10\mapsto5$.

The specific $3x+1$ all-ones prefix must not be copied to $5x+1$:
$7\mapsto18\mapsto9$ is already a negative control. Nevertheless
the mechanism does transfer with the correct arithmetic. Two generates
the units modulo $5^a$, by the order-four base case and
$2^4=1+3\cdot5$. Choose
$3\cdot2^j n+1\equiv0\pmod{5^{t+1}}$ and set

$$
x=\frac{2^t(3\cdot2^j n+1)/5^t-1}{3}.
$$

The final division by three is integral because $5\equiv2\pmod3$.
The first $t$ steps are odd and all values are units modulo five.
The leading coefficient is still $2^{t+j}A/5^t$. The subgroup of
powers of $2^h$ is a fixed union of congruence classes modulo a fixed
power of five; the same CRT progression count gives uniform normal
periods. This checks the extra arithmetic input rather than assuming
an assertion for every odd multiplier.

For the forward prefix let $r_K$ be the residue $-3^{-1}$ modulo
$2^K$ in $[0,2^K)$, and let $h_K=(3r_K+1)/2^K$, equal to two
for odd $K$ and one for even $K$. Then

$$
n_q=2^Kq+r_K,\qquad
C_5^K(n_q)=5^Kq+\frac{5^Kh_K-1}{3}.
$$

All $K$ steps are odd. The same fixed-modulus averaging uses $Q=5^K$
and exponential base $(2/5)\rho^{\log_2(5/2)}$, again greater than
one when $\rho>2$. Thus this control also supports the analogous
certificate-class ceiling. It asserts no divergent orbit; the bounded
cycle $1\mapsto3\mapsto8\mapsto4\mapsto2\mapsto1$ remains.

Two qualifications cannot be silently removed. The supplied unreachable
example $F=T=\operatorname{diag}(1,100)$, $\alpha=(1,0)$,
$\beta=(1,1)^T$ has constant value one and untrimmed radius 200.
With zero terminal coordinates, $W(n)=1+n\mathbf1_{3\mid n}$ is
weak: halving preserves divisibility by three and decreases the extra
term, while an odd image is a unit. It has a radius-four nonnegative
representation. Explicitly use numeral row $[n,1]$, digit matrices
$\left(\begin{smallmatrix}2&0\\d&1\end{smallmatrix}\right)$,
tensor with the modulo-three remainder transition, select the numeral
coordinate at remainder zero in the terminal column, and add a constant
state. The block sum has diagonal blocks $2(R_0+R_1)$ and $R_0+R_1$,
of radii four and two. All remainder states are reachable, but several
terminal coordinates are zero. This explains exactly why the entrance
Perron-column comparison is unavailable there.
The value is constantly one on units and is not a proper boundedness
certificate.

No counterexample to the commissioned implication was found, and no
unresolved load-bearing inference remains in that implication after
the derivations above. The surviving conclusion excludes the displayed
strict-row-growth construction. It does not decide properness through
polynomial growth in word length at radius two, or exclude all
nonnegative rational series, other
terminal interfaces, or all certificate constructions for L529.
