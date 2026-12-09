---
name: research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic
desc: "An original-source Fourier-Laplace coupling leads to exact harmonic residue feedback, paid boundaries, scoped counterexamples, and an open signed root estimate."
tags: []
sources: []
created: 2026-10-27T21:48:57Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic

***

The target remains
[[theory/spine_potential/L529_no_divergent_orbit/_index|no divergent positive shortcut Collatz orbit]].
The [[research/spine_potential/fixed_source_phase_discrepancy/ordered_sampling|fixed-block argument]]
reduces it, subject to L6000, to the supplier L7777. The construction here
pays two boundary terms and retains an exact signed residue feedback. Its
remaining estimate is open; it is neither a proof of the supplier nor an
independently confirmed weaker keystone.

## Complete argument and the link still missing

Write $s=1/4$, $a=(3/2)^s$, $b=2^{-s}$, $\kappa=(a+b)/2<1$,
$\beta=b/2$, and $\gamma=3a/2$.

1. The original source moment is
   $A_j(n)=\sum_{0\le m<2^j}\lambda_n(m)^s$. The
   [[theory/models_computation/pair_trace/L7774_fixed_block_moment_consumer/_index|conditional block consumer]]
   identifies a finite limit inferior for every fixed $j$ with L529.
   This is the original open link, L7777.
2. Couple each ordinary source to its realizer
   $\theta_n(m)=x_n(m)/\lambda_n(m)$ in the exact transform below.
   This construction is proved; its absolute-frequency norm fails at the
   stated moving all-odd witness.
3. Integrate the coupled expression to obtain
   $h_n(m)=\lambda_n(m)^s/\theta_n(m)$ and
   $B_n=\sum_{1\le m<2^n}h_n(m)$. The
   [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|realizer transport theorem]]
   pays the finite lift boundary and the infinite harmonic completion.
4. With the theorem's residue operator $K$ and initial signed function
   $D_0$, the exact propagation is
   $P_{n+1}=\beta P_n+w_n$, $w_n=(K^nD_0)(2,3)$, and
   $B_n=\gamma P_n+(a\log3/2)n\kappa^{n-1}+O(\kappa^n)$,
   with an explicit nonnegative final error at most $\kappa^n$.
   **[GAP R]** Prove $\sup_n w_n<\infty$, or another bound making
   $\liminf B_n$ finite. The stronger sign $w_n\le0$ passes the exact
   first tests through depth twelve, but has no all-depth proof.
5. A divergent fixed positive source has bounded $\theta_n$ and
   $h_n\to\infty$, conditionally on L6000. It occurs in every sufficiently
   large $B_n$, so the proposed bound would exclude divergence. Then
   [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|the qualified coefficient-stopping bridge]]
   and [[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|the homogeneous fixed-interval consumer]]
   apply with the original endpoints, selected cuts and terminals.

Steps 2--4's identities and step 5's conditional implication are
author-recorded. GAP R is sufficient; neither its necessity for L529 nor
strict weakening is established. The expansion of $B_n$ is an exact formula
with a bounded remainder, not evidence that its signed main term is bounded.

## The fixed-source realizer and its scope

For a fixed positive $m$ and $0\le t\le H$, put

$$
S_t=\sum_{\substack{u<t\\x_u\text{ odd}}}\frac1{3\lambda_u},
\quad\theta_H=m+S_H,
\quad F_t^{(H)}=\lambda_t(S_H-S_t).
$$

Induction on the actual parity word proves

$$
x_t=\lambda_t\theta_H-F_t^{(H)},\quad
F_t^{(H)}\ge0,\quad F_H^{(H)}=0.
$$

At an odd step $F_{t+1}=(3F_t-1)/2$ and at an even step $F_{t+1}=F_t/2$.
This is the affine $3x-1$ rule along the prescribed word, without asserting
that the real values $F_t$ have that word's ordinary integer parities.
Also

$$
\theta_H=m\prod_{\substack{u<H\\x_u\text{ odd}}}
 \left(1+\frac1{3x_u}\right),\qquad
\lambda_t\ge1\ \Longleftrightarrow\ x_t+F_t^{(H)}\ge\theta_H.
$$

Every terminal is retained. The correct block identity at zero is

$$
A_j(H)=b^H+\sum_{1\le m<2^j}(x_H(m)/\theta_H(m))^s.
$$

The quotient at $m=0$ is undefined. The inequality
$\theta_H\le m+o_H/3$ is valid under coefficient survival, because the
relevant $\lambda_u$ are then at least one. It is false without this
hypothesis: $m=1,H=4$ has word $1010$, $\lambda_H=9/16$, and
$\theta_H=16/9>5/3=m+o_H/3$.

L6000's bounded logarithmic carry forces a hypothetical divergent positive
orbit to have finite $\theta_\infty$. An eventually periodic positive orbit
has period multiplier less than one: its positive affine constant gives
$x=\rho x+c$ with $c>0$, so $\rho<1$. Hence its $\theta_H$ tends to
infinity. Under the same premise, asking that every positive source have
$\theta_H\to\infty$ is therefore another win-equivalent statement, not a
weaker harmonic-return principle. In particular the premise already rules
out a divergent orbit with nonsummable positive carry reciprocals.

## Coupling the phase before taking absolute values

Let $Q=2^n$, $e_Q(y)=\exp(2\pi i y/Q)$ and $d=3^{-1}\pmod Q$.
For $z\ge0$ define

$$
\mathcal J_n(\xi,z)=\sum_{0\le r<Q}
 f_n(r)e^{-zS_n(r)}e_Q(-\xi r),\qquad \mathcal J_0=1.
$$

Prepending a zero changes $S$ to $2S$; prepending a one changes it to
$(1+2S)/3$. The inverse odd source is $d(2r-1)$ modulo $Q$.
Consequently

$$
\mathcal J_n(\xi,z)=b\mathcal J_{n-1}(\xi,2z)
 +a e_Q(d\xi)e^{-z/3}\mathcal J_{n-1}(d\xi,2z/3).          \tag{F}
$$

Frequency arguments on a child are reduced modulo its conductor.
With $c=e_Q(d\xi)$, the two mixed branches have the same child
$(d\xi,4z/3)$ and joint coefficient

$$
ab\left(ce^{-z/3}+c^2e^{-2z/3}\right).
$$

The two pure terms have coefficients $b^2$ and
$a^2e_Q((d+2d^2)\xi)e^{-5z/9}$ at children
$(\xi,4z)$ and $(d^2\xi,4z/9)$, respectively. Even at $c=-1$ the
mixed terms do not cancel perfectly when $z>0$; their unequal carry
weights cannot be dropped.

For an original positive interval or selected subset
$I\subset\{1,\ldots,Q-1\}$, retain its literal kernel

$$
\mathcal D_I(\xi,z)=\sum_{m\in I}e^{-zm}e_Q(-\xi m).
$$

Finite Fourier inversion gives

$$
\sum_{m\in I}f_n(m)e^{-z\theta_n(m)}
 =\frac1Q\sum_{\xi\bmod Q}\overline{\mathcal D_I(\xi,z)}
                                  \mathcal J_n(\xi,z).
$$

Integrating in $z$ gives $\sum_{m\in I}h_n(m)$; all sums are finite and
all positive-source exponential rates are positive. This is an exact
source coupling, not an exchange for a fresh complete-residue population.
An interval already separated into selected pieces keeps those pieces and
their individual kernels. The earlier correction $Np_H-\mu_0$ and
terminal-cut terms are not removed by the change of coordinates.

An absolute-frequency integral still fails. For the all-odd residue
$r=Q-1$,

$$
f_n(r)=a^n,\quad S_n(r)=1-(2/3)^n,\quad
\theta_n(r)=Q-(2/3)^n.
$$

Choose any fixed $m_0\in I$. Translating the nonnegative kernel so its
$m_0$ atom lies at $Q-1$ leaves every Fourier magnitude unchanged.
Triangle inequality then forces the integrated absolute majorant to be
at least

$$
\frac{a^n}{m_0+1-(2/3)^n}\longrightarrow\infty.
$$

The actual unshifted all-odd reciprocal weight is
$a^n/[Q-(2/3)^n]\to0$. This refutes the translation-invariant absolute
norm, not the signed pairing on a fixed $I$. The allowable source-dependent
constant does not repair that particular norm because $m_0$ was fixed.

## Harmonic repair and its exact remaining pole

The [[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_proof|transport proof]]
gives the finite defect $\Delta_n$ and its completed value $d_n$ with
$|d_n-\Delta_n|\le2\kappa^n/3$. Its scalar finite lift boundary is at
most $[3a/(a+b)]\kappa^n$. Thus both boundaries are explicitly paid.

A local triple cannot supply $\Delta_n\le0$: already

$$
2h_1(5)-h_1(4)-h_1(6)=\frac{b(9\cdot3^{1/4}-10)}{24}>0.
$$

The last sign follows by fourth powers. It does not refute the aggregate
defect, whose exact tests give $\Delta_n<0$ for $1\le n\le12$.
The repair keeps the aggregate sign under the full modular hierarchy.

The initial datum is $D_0(r,q)=1/r-[\log q+U(r/q)]/q$ on nonzero
states. Its smooth nonnegative part contracts at an explicitly bounded
rate $O((n+1)\kappa^n)$. The positive pole part returns exactly to

$$
(K^n(1/r))(2,3)=
\sum_{\substack{1\le m<3\cdot2^n\\m\equiv2\ (3)}}h_n(m).
$$

Controlling only the smooth part therefore leaves an ordinary source trace
unpaid. This is not an independent proof of arithmetic sampling.

## Finite residue correction and the higher-pole repair

Consider a global supersolution with fixed $M\ge1$ and strictly positive
finite profile $\psi$,

$$
W(r,q)=\frac{\psi(r\bmod M)}r+O(\log q/q),
$$

uniformly for $1\le r<q$, with $q$ a power of three. It cannot satisfy
$KW\le W$ on every state. Fix $A=6M-1$, so $A$ is odd and
$T(A)=9M-1\equiv A\pmod M$, and let $q\to\infty$ through powers of
three. The odd leading term has ratio

$$
\gamma\frac{A}{T(A)}=a\frac{A}{A+1/3}\ge\frac{15a}{16}>1;
\qquad 3\cdot15^4>2\cdot16^4.
$$

The even child has size comparable to $q$, so its leading term and all
allowed regular corrections tend to zero. A positive deficit remains.
This proves a failure of this global finite-residue class, including
signed corrections of the specified order. It does not exclude estimates
restricted to actual root descendants, conductor-dependent singular terms,
or nonlocal relations between several states.

The repaired pole $r^{-5/4}$ does have the explicit supersolution
$r^{-5/4}+7q^{-5/4}$, proved in L7778. Its Hölder upgrade to $1/r$ only
gives the growing factor $(\beta+\gamma)^{n/5}$. The missing numerator
$r^{1/4}$ is unbounded on a hypothetical divergent orbit. Nor does summing
the positive odd-branch loss prove extinction: along an ordinary path
the weighted potential equals $\theta_n^{-5/4}$, which may retain a
positive limit on a hypothetical divergent orbit under the consumed
carry bound. This is an unclosed implication, not a divergent example.

## Controls and exact finite evidence

For $3x-1$ the residue selection is $1$ modulo three and the reference
factor is still $\kappa$. The required cycle $5,7,10$ gives

$$
\theta_{3k}(5)=5(8/9)^k,\qquad
h_{3k}(5)=(9/8)^{5k/4}/5\longrightarrow\infty.
$$

The higher-pole proof uses the positive shift $r+1/3$. It fails for the
minus shift $r-1/3$; the positive cycle branch gives
$K_-^{3k}(r^{-5/4})(5,9)\ge(9/8)^{5k/4}/5^{5/4}$.

For $5x+1$ the odd selection is $3$ modulo five and the lower-pole
reference becomes

$$
\kappa_5=\frac{2^{-1/4}+(5/2)^{1/4}}2>1
$$

by AM--GM. Hence neither its harmonic regular part nor its lift boundary
decays by this comparison. The higher-pole supersolution works for every
odd positive multiplier at least three, since
$K(q^{-5/4})=2^{-1/4}q^{-5/4}$ still holds. It detects the positive
carry sign, not the three-map's fair drift. No infinite five-map orbit is
assumed, and stable finite decimal values of its realizer prove no limit.

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared executable evidence]]
includes the following declared finite coverage.

- Exact canonical lifts through depth twelve, including the zero-tail
  term; four rational coefficients in $\mathbb Q[3^{1/4}]$ for the pole
  identity and finite residue signs. The local triple is exactly positive.
- Root signs $w_n<0$ for $0\le n\le12$, certified without a special-function
  evaluator. Truncate $d_n$ to 32 canonical lifts, use the analytic tail
  $2\kappa^n/(3\cdot32)$, enclose $3^{1/4}$ strictly between
  $1316074012952492/10^{15}$ and $1316074012952493/10^{15}$, and propagate
  outward rational intervals through (11). The code verifies the fourth
  powers and uses fixed-point denominator $10^{20}$. It regenerates every
  exact endpoint; cached decimal output is not evidence.
- Fourier diagnostics at every frequency through depth eight and
  $z=0,2^{-n},1/4,1$, retaining fixed blocks $j=4,5$ and $I_{16}$ whenever
  contained in the conductor. Sparse diagnostics use depths 22,40,55.
  The hierarchy is numerically cross-checked at $q=3,9,27$ through depth
  twelve. Floating roundoff is not a proof of any inequality.
- Fixed blocks $j=4,5$ and $I_{16}$ at horizons 22,40,55,120; sources
  27 and 31 at 22,55,120; source 63728127 at 100,375,800; all-odd moving
  sources at 10,22,55; and the minus-cycle branch through 100 periods.
  These retain the same original sources at their specified horizons.

At depth twelve the rational enclosure for the normalized value $w_{12}/b^{12}$
lies within $[-5.792,-3.896]$. The raw value $w_{12}$ has diagnostic value
approximately $-0.598292329$; since $b^{12}=1/8$, the corresponding normalized
diagnostic is approximately $-4.786338632$.
The positive pole is approximately $1.623722455$ and its higher-pole moment
approximately $0.593266902$. These values do not imply decay at untested
depths. The finite sign is a first test of GAP R, not its solution.

## Next analytic test

Retain the actual signed datum $D_0$ and the negative feedback, and seek a
relation among its modular descendants that bounds $K^nD_0$ at the root.
The tested finite-residue obstruction requires any singular corrector of
that type to depend on more than a fixed residue class; restricting to
root-reachable states is also outside its hypotheses. Any proposed inequality
must pay the local $4,5,6$ triple, preserve the exact progression identity,
and fail on the minus-cycle branch. The available higher-pole bound can be
used only with a new estimate paying the unbounded $r^{1/4}$ factor.
The exact signed root inequality remains credible after its first tests,
but no all-horizon norm, new external premise, or claimed strict separation
from the original target is supplied here.

## Scale-dependent continuation

The [[research/spine_potential/fixed_source_phase_discrepancy/laplace_residue|Laplace residue argument]]
keeps the scale variable instead of integrating it into a single pole.
It derives the exact hierarchy with feedback, a high-scale sign, and the
remaining exit contribution. Its universal integrated hinge comparison
is refuted at depth sixteen. The
[[research/spine_potential/fixed_source_phase_discrepancy/coalesced_transport|endpoint-max repair]]
retains a different nonlinear transport and a paid original-source comparison.
Its [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|ordered-window bound]]
remains open. The scalar root bound above is neither established nor
replaced by an equivalent easier condition.
