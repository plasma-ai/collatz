---
name: theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block
desc: |
  Forget the order of one block of shortcut parities and keep
  its count. One threshold governs recovery of an earlier site.
  Another governs the joint law of the count and exact state.
  Integer and rational starts sharing a word can have independent
  limiting component labels.
tags: []
sources: []
id: L14376
statement: |
  Assume the finite-place rational Subspace Theorem. Use shortcut
  T, departure bits w, counts J_t before t and meeting component
  C allowing unequal times. Let P be the state at the first
  minimum of 2^(t/128) T^t x, pi its limiting law on uniform
  integers and mu=C_*pi. Let X be uniform through 2^r, r to
  infinity. Write theta=log_2 3, gamma=1-theta/2, d=floor(ur),
  s=floor(vr), 0<=u<gamma v, 0<v<=1 fixed, n=r+e with e>=0,
  b=n-s. O retains w on [0,d),[s,n) and the count on [d,s).
  O* does the same on fair bits. If limsup e/r<(1-gamma)v,
  (C(X),O) tends in total variation to the product of the
  limiting component law mu and the law of O*. Given total k
  in O*, draw Y uniformly through floor(3^k/2^e), fallback 1.
  Under the same limsup bound, for t>=n the distance between
  (O,J_t,T^t X) and
  (O*,k+J_(t-n)(Y),T^(t-n)Y) tends to 0 above and 1 below
  t-n=(1-gamma)b/gamma with any fixed positive margin times r,
  even omitting the final count. If liminf e/r>(1-gamma)v the
  suffix determines T^s X with probability tending to one and
  the distance from mu times the actual observation law tends
  to 1 minus the sum of squared component masses.
  At e=0 shuffling that block or independently refreshing each
  departure bit with fixed positive probability gives limiting
  joint component law mu times mu. For a shuffle at t>=5r
  the two count and state pairs with O have vanishing distance
  from independent model continuations given k, with O*.
  Every fixed range of Walsh degrees has vanishing mass for
  centered component indicators. Suffix representatives at
  finitely many distinct limiting fractions below one starting
  at zero have independent limiting labels jointly with independent
  binomial block counts. The empirical component law on any fixed
  interval of fractions of positive length converges on each set
  in L^2, including the test T^(r^2)>2 for components missing one.
  For z_a the positive representative of 3^a X mod 2^r divided
  by 3^a, C(X) separates jointly from J_r and all trajectories
  of z_a from floor(epsilon r/2) on for epsilon r<=a<=
  (1-epsilon)r/theta, fixed 0<epsilon<1/(1+theta). Any fixed
  list starting at zero with distinct limiting fractions below
  1/2 gives independent mu labels jointly independent of J_r
  and an optional label at A/r tending to 1/2. For that last
  label the tilted head after A odd departures has mean
  conditional distance o(1) from pi or P_*nu according as
  J_(r-L)+L/2-A is nonnegative or negative, given the first
  r-L bits, for sqrt(r)+|A-r/2|=o(L), L=o(r), with nu the
  odd integer law 2f from L13786. If (r-2A)/sqrt(r) tends to t,
  the last component has limiting law Phi(t) mu +
  (1-Phi(t)) C_*nu with Phi the standard normal distribution
  function. The joint state and count thresholds survive changing
  T on a fixed set of size at most U^o(1) through U in both experiments,
  even for two maps with identical parities but cycling and
  escaping behavior on the same start. Such maps can retain any
  fixed number of initial T bits on every input and have positive
  lower limiting mean of w_i+w_(i+1)-1 over X and i<K, r=o(K).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13786, L13794, L13795]
created: 2026-12-23T00:44:47Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14376_thresholds_for_one_unordered_parity_block/_proof|_proof]]: Forget the initial progression at the end of the unordered
block. Average over its reverse gaps while retaining their
duration. A second progression comparison gives the state
threshold. Recover the rational starts from a fair suffix
and handle the last denominator by rounding on a finer grid.

***

**How many later parities can one reveal after forgetting the
order of a block? Below one threshold the eventual component
separates from the observation. A second threshold gives the
time needed to reproduce the exact state and odd count.**

## Statement

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
Write $w_i(x)$ for the parity of $T^i x$ and $J_t(x)$ for the
sum of the first $t$ bits, starting at date zero. Two positive
integers have the same component $C$ if their paths meet,
possibly at different dates. Let $P(x)$ be the state at the
first minimum of $2^{j/128}T^j x$ over $j\ge0$. For uniform
positive integers through a growing bound, the law of $P$
tends in total variation to $\pi$ by L13778. Write
$\mu=C_*\pi$ for the resulting component law.

Assume the finite-place rational Subspace Theorem as in L13794.
Take $X$ uniform on $1,\ldots,2^r$ and let $r\to\infty$. Set
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 d=\lfloor ur\rfloor,\quad s=\lfloor vr\rfloor,\quad
 n=r+e,\quad b=n-s ,
$$
with fixed $0<v\le1$, $0\le u<\gamma v$ and a possibly varying
integer $e\ge0$. Retain
$$
 O=(w_{[0,d)},J_s-J_d,w_{[s,n)}).
$$
Use the same observation $O^*$ on independent fair bits.
Write $d_{\rm TV}$ for total variation distance with maximum one.

### The component

If $\limsup e/r<(1-\gamma)v$, then
$$
 d_{\rm TV}\big(\mathcal L(C(X),O),
                  \mu\otimes\mathcal L(O^*)\big)\to0.          \tag{1}
$$
If $\liminf e/r>(1-\gamma)v$, the last $b$ bits recover
$T^s X$ with probability tending to one. In this case
$$
 d_{\rm TV}\big(\mathcal L(C(X),O),
              \mu\otimes\mathcal L(O)\big)\to 1-\sum_c\mu(c)^2.
                                                               \tag{2}
$$
The second comparison uses the actual observation marginal
and its limit may be zero.

### The state and count at a common date

Suppose $\limsup e/r<(1-\gamma)v$. Given $O^*$ read its total
$k$ and sample $Y$ uniformly from $1$ through
$\lfloor 3^k/2^e\rfloor$ independently of everything else given
$k$. Use $Y=1$ for an empty range. For $t\ge n$ let $\Delta_t$
be the total variation distance between
$$
 (O,J_t(X),T^t X)\qquad\text{and}\qquad
 (O^*,k+J_{t-n}(Y),T^{t-n}Y).
$$
For every fixed $\eta>0$, uniformly in $t$,
$$
 \begin{aligned}
 t-n\ge (1-\gamma)b/\gamma+\eta r&\quad\Longrightarrow\quad
                     \Delta_t\to0,\\
 t-n\le (1-\gamma)b/\gamma-\eta r&\quad\Longrightarrow\quad
                     \Delta_t\to1 .
 \end{aligned}                                                 \tag{3}
$$
Both limits also hold keeping only the observation and the
state. The second range is empty when $b=o(r)$.

### Changing the word

Take $e=0$. Every $r$-bit word has a unique positive integer
representative through $2^r$. Shuffle the bits in $[d,s)$
uniformly, or refresh each of the $r$ bits independently with
fixed probability $\epsilon\in(0,1]$ using a fair replacement.
For either operation the two component labels converge jointly
in total variation to $\mu\otimes\mu$. The probability of
meeting tends to $\sum_c\mu(c)^2$. For a shuffle and $t\ge5r$,
the two state and count pairs together with $O$ are within
$o(1)$ in total variation of the model in (3) with two
independent continuations given the same total. On the fair
word cube the centered indicator of any union of components
has $o(1)$ squared Walsh mass through each fixed degree.

Let $x_j$ be the positive representative of $w_{[j,r)}$
through $2^{r-j}$. At finitely many cuts
$0=j_0<j_1<\cdots<j_m<j_{m+1}=r$ with distinct limiting
fractions, the labels $C(x_{j_i})$ for $i\le m$ and the
successive block counts have joint law within $o(1)$ in total
variation of independent $\mu$ labels and independent fair
binomial counts of the respective lengths. For any union $A$
of components,
$$
 \frac1r\sum_{j<r}{\bf1}_{C(x_j)\in A}\to\mu(A)
                         \quad\text{in }L^2.                  \tag{4}
$$
This holds also after restriction and normalization on any
fixed interval of cut fractions of positive length. For
components missing one, the test $T^{r^2}x_j>2$ gives the same
limit.

### Rational starts with the same first word

Use parity at two for positive rationals of odd denominator.
Define
$$
 N_a=1+((3^a X-1)\bmod 2^r),\qquad z_a=N_a/3^a
 \qquad(a=0,1,\ldots).
$$
All have the same first $r$ parities as $X$. Each odd departure
removes one displayed factor of three until the site is an
integer. Call the eventual integer component $C_a$.

For fixed $0<\epsilon<1/(1+\theta)$ let
$I_r=[\epsilon r,(1-\epsilon)r/\theta]\cap\mathbb Z$.
Then
$$
 d_{\rm TV}\big(\mathcal L(C_0,J_r,(C_a)_{a\in I_r}),
      \mu\otimes\mathcal L(J_r,(C_a)_{a\in I_r})\big)\to0.     \tag{5}
$$
This holds even with the whole trajectories from date
$\lfloor\epsilon r/2\rfloor$ onward in place of the labels in
$I_r$. For a fixed list $a_0=0$, $a_i/r\to\alpha_i$ with
$0=\alpha_0<\cdots<\alpha_m<1/2$, and optionally $A/r\to1/2$,
$$
 \mathcal L(C_{a_0},\ldots,C_{a_m},J_r,C_A)
      =\mu^{\otimes(m+1)}\otimes\mathcal L(J_r,C_A)
          +o_{\rm TV}(1).                                      \tag{6}
$$
Omit $C_A$ on both sides if absent.

Let $H$ be the date just after $A$ odd departures from $z_A$.
Choose an integer $L=o(r)$ with $\sqrt r+|A-r/2|=o(L)$. Given
the first $r-L$ bits $\mathcal F$, put $B=J_{r-L}+L/2-A$.
Use the density $f$ of the real series
$\sum_{i\ge1}3^{i-1}2^{-L_i}$ for independent positive gaps
of mass $2^{-g}$ with partial sums $L_i$. Write
$\nu(z)=2f(z)$ on positive odd integers as in L13786. Then
$$
 \begin{aligned}
 \Lambda&=\begin{cases}
        \pi & B\ge0,\\
        P_*\nu & B<0,
        \end{cases}\\
 \mathbb E\,d_{\rm TV}\big(\mathcal L(P(T^H z_A)\mid\mathcal F),
                              \Lambda\big)&\to0 .
 \end{aligned}                                                 \tag{7}
$$
If $(r-2A)/\sqrt r\to t$ in the extended reals, the limiting
law of $C_A$ is $\Phi(t)\mu+(1-\Phi(t))C_*\nu$, where $\Phi$
is the standard normal distribution function.

## What it says

In (1) the observer keeps the exact number of odd departures
in the unordered block. The final word can extend past the
original $r$ fair bits. The cost in extra steps in (3) depends
on the length of this final word. In (5) and (6) the change
of denominator allows different starting values even though
the entire first word agrees.

## What it does not give

Neither boundary in (1) to (3) is decided here. These are
averaged distances. There is no uniform conditional conclusion
for an individual word, no mutual independence throughout
$I_r$ and no identification of the two component weights in
(7). A product law leaves the common mean undetermined.

In fact (3) survives replacing $T$ throughout both experiments
by any fixed map on positive integers differing from $T$ on
only $U^{o(1)}$ or fewer inputs through $U$. The model still
uses fair initial bits. Two such maps can have identical parity
sequences at every start, agree with $T$ through any prescribed
fixed initial precision, and yet cycle and escape respectively
from a common input. Both can have strictly positive lower
limiting mean of $w_i+w_{i+1}-1$ over $X$ and $0\le i<K$
when $r=o(K)$. This control concerns (3) alone.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13844_conditioning_on_initial_parities/_index|L13844]]
bounds entropy loss after revealing earlier parities.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
compares progressions for translated inputs.
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]]
and [[theory/models_computation/tao_power_rate/L14140_limiting_walsh_sample_of_a_mark/_index|L14140]]
study ordinary input digits. Here the bits are departures.
Combining the duration estimate of L13756 with two applications
of L13794 keeps the prefix, a count and the final word in a
single total variation comparison. This comparison with earlier
work covers the claim ledger and the cited proofs on parity
conditioning, digit changes and progressions.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and
argument come from working notes on parity observations and
rational starts. Separate Astra readers independent of the
writers of those notes and the author of this card checked the
two thresholds, the iteration at a stopping time and the
rounding with the last count prescribed. The author derived
the claims under the stated assumptions, including a direct
reduction of the final grid calculation to L13786.

**Dependency roles.** The proof uses the following results at
tier 0 without rederiving them.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), E2]]
makes the upper ternary digits uniform while retaining the
duration.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
supplies the limiting integer head law.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the real density and odd grid limit.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
supplies progression comparison, the small set bound in
Section 8 of its proof and invariance on mixed progressions.
It imports the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with fixed forms and dimension at infinity, two and three
for these moduli. The theorem controls frequency separation in
the progression estimates used on both sides of (3), in (1)
and in the deductions from them. The library checked the
statement against the page image and imports the classical
theorem. The resulting limits have no effective rate here.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
is used only for the positive mean of the two modified maps.

## How to verify

Read [the proof](_proof.md). Check the duration weight before
conditioning on the hidden count. Compare the modulus
$3^{m+\lfloor\sqrt r\rfloor}$ for the upper estimate with
$3^m$ for separation, where $m$ counts the final ones.
In (6) perform induction on the fresh suffix before selecting
successful reconstructions. In (7) check both the rounding
at an integer boundary and the grid masses after removing
leading halvings. No numerical search is needed.

## Roadmap

The comparison reduces a late observation to another integer
continuation. An estimate controlling the component of that
continuation itself would be needed to deduce convergence.
