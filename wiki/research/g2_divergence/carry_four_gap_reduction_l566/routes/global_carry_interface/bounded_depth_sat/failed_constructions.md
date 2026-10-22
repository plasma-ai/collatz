---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions
desc: |
  Scoped post-mortems for attempted SAT forcing: the wrong pd statistic,
  block forcing, pinning, the bare telescope, two-sided congruences,
  real-error confinement, the exact phase/parity overlap boundary,
  shadow rounding, a potential neutral on P, repetitions, and the
  inverse-mass and large-defect attempts. Each records the scope of
  the failure.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/failed_constructions

These are post-mortems for constructions in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|bounded-depth
SAT sketch]], author-recorded by Plasma AI. A counterexample to a
word-level forcing assertion is not a divergent positive orbit and is
not a counterexample to SAT. A failed construction rules out only the
stated use of its inputs.

## The pd-density pinch uses the wrong statistic

The attempted composition compared syndetic pd times with a purported
upper density bound from L304 AF(ii). That bound concerns a
parity-density defect, not the frequency of pd times. The comparison
does not follow. Counting pd times more accurately cannot repair the
missing comparison. A replacement needs either an independently proved
bound on that same frequency or a consumer using the actual pd values.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|cofinal
relative-floor construction]] takes the latter direction without
claiming a contradiction.

## Fixed block forcing does not give a growing configuration

For `B=2`, write `P=110`, `Q=10`, and `Z=0`. If runs of `P` have
length at most two eventually, a prefix decomposition into `P^r Q`
or `P^r Z`, `r<=2`, gives odd proportion at most `5/8`, up to a
bounded endpoint error. Since `3^5<2^8`, NT rules this out. Thus
`PPP` occurs arbitrarily far out on a hypothetical divergent capped
orbit.

The corresponding claim for `PPPP` does not follow from the cap and
supercritical parity growth. The code words

\[
 A=PPPQ,\qquad C=PPPQPPQ
\]

have lengths 11 and 19 and odd counts 7 and 12, respectively, with
`3^7>2^11` and `3^12>2^19`. Every concatenation avoids `111` and
`PPPP`. Each code boundary is identified by the start of a run of
three `P` blocks; an optional run of two belongs to the preceding
code word. Thus the coding is injective. Every factor has uniformly
positive excess `O log_2 3-N` apart from a bounded endpoint loss:
discard at most two partial code words and sum the positive excesses
of the complete ones.

There are exponentially many coded words as a family. An individual
coded word need not have positive entropy; an aperiodic low-complexity
choice of code symbols is allowed. The witness refutes forcing of
`PPPP` from these word-level inputs only. It does not show that every
finer statistic, every longer pattern, or every actual integer-orbit
argument fails. The replacement must derive a new relation on the
integer orbit, rather than enlarge this same block census.

## Finite completions and the reach of pinning

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582's
power-of-two completion]] realizes every finite capped parity word by
a positive convergent orbit with the full cap: the added tail is
`0^k(10)^inf`, `k>=2`, and introduces no larger odd run. If the word
starts with one, the realizing value itself belongs to `S_B`;
otherwise its later odd values do. Hence a finite word alone cannot certify
that its realizing orbit diverges. This does not rule out a consumer
using the actual starting value or a condition on the infinite future.

Repeated length-`m` parity factors at distinct values have spacing at
least `2^m`. Combining this pinning with a growth ceiling gives the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape-time
complexity floor]], which is linear in `m`. Such a floor leaves both
larger-slope linear-complexity words and zero-entropy superlinear
words, as well as positive-entropy words. Calling its residual a
positive-entropy core would discard unexcluded cases. The replacement
must add information beyond that particular lower bound, not merely
rename the full residual as a new recurrence obligation.

## The bare F3 telescope does not force positional entry

The exact identity `Z_(i+1)=2Z_i+l_i-E_i` and its discounted version
have a boundary tending to zero at the stated moving horizon. But
their terms are signed: `E_i-l_i` may be small, and the scalar
Kummer bound controls an average of `t_i-1+E_i-Z_i`. An upper bound
on this difference does not bound either `E_i` or `Z_i` separately.
No implication to a return to `E=0` was obtained.

The replacement consumer
[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874]]
does address an infinite actual orbit: bounded `E` or bounded `Z`
can occur only on a set of zero upper Banach density under divergence.
This closes a consumer link if positive-density positional entry can
be forced. It supplies no such forcing. A DRS replacement must deal
with the other regime, where both quantities are large in density,
and control the cancellation explicitly.

## Two-sided congruences collapse to a longer forward cylinder

One attempt put a length-`a` common past and a length-`b` common future
around two occurrences. If the common past word has `k` odd letters,
its affine map is `F(X)=(3^k X+c)/2^a`. Let `A,B` be the two earlier
values and `X=F(A),Y=F(B)` the central values. Then

\[
 Y-X=\frac{3^k}{2^a}(B-A).
\]

Common future gives `2^b | Y-X`. The earlier values are integers and
share the common past, so the two divisibilities are exactly

\[
 2^{a+b}\mid B-A
 \quad\Longleftrightarrow\quad
 3^k2^b\mid Y-X.
\]

Moreover the normalized spacings agree:

\[
 \frac{Y-X}{3^k2^b}=\frac{B-A}{2^{a+b}}.
\]

Thus the central `3^k` spacing is the transported spacing of the
longer forward cylinder. The affine map rescales the values by the
same factor, so this construction adds no independent height saving.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision-face
ceiling lead]] records a specialized version of this collapse.
This failure is algebraic, not a failure to search enough windows.
A repair would require a genuinely additional congruence or an
independent height bound, not the transported past congruence.

## Leading-prefix thinning of the survivor set fails

The infinite consumer L874 suggested applying its leading-language
criterion directly to `S_B`, perhaps after fixing a finite parity
prefix. This is false, not merely unproved.
[[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875]]
constructs a backward chain of convergent depth-one survivors whose
leading phases are uniformly distributed. It then attaches any fixed
capped parity prefix while retaining every fixed leading prefix.
Already `S_1` therefore has all `2^(k-1)` leading words of length `k`.
The occupancy loss in value intervals is not a loss of fixed leading
prefixes among unbounded values.

The replacement must exploit a prefix length or statistic tied to
the actual value or its infinite future. The joint-prefix theorem
does not extend to prefixes growing with the size of the realizing
integer, and it does not provide a positive divergent realization.

## A bounded continuous phase correction cannot be a universal descent

A more coupled attempt is to correct logarithmic height by a bounded
potential of leading phase and parity state. The following exact
obstruction decides that attempt on the whole survivor set.

Let `K_B` be the compact space of one-sided binary words avoiding
`1^(B+1)`, with the prefix topology, and let `f` be continuous on
`K_B` times the unit circle. For a positive integer `x` whose whole
future has depth at most `B`, write `w(x)` for its full parity word,
`theta(x)={log_2 x}`, and set

\[
 V_f(x)=\log_2 x+f(w(x),\theta(x)).
\]

For every `B>=2`, there is no such `f` and finite `X` for which
`V_f(T(x))<=V_f(x)` holds for **all** these survivors with `x>=X`.
This includes every bounded finite-state parity correction continuous
in the leading phase. It is
[[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875(c)]].

To prove it, put `p=(110)^inf` and `g=log_2(9/8)>0`. For any phase
`theta`, L875 gives a sequence of convergent capped integers `n_j`
tending to infinity, with `w(n_j)->p` and `theta(n_j)->theta`:
prescribe successively longer prefixes of `p` and successively
smaller leading cylinders approaching `theta`. Its first three
steps satisfy `T^3(n_j)=(9n_j+5)/8`. All four values tend to infinity
and keep the cap. Sum the assumed descent over those three steps
and pass to the limit by continuity. Since the shifted parity word
also tends to `p`, this gives

\[
 g+f(p,\theta+g)-f(p,\theta)\le0\qquad\text{for every }\theta.
\]

Iterating this circle inequality gives
`qg+f(p,theta+qg)-f(p,theta)<=0` for every positive integer `q`.
Continuity on the compact domain makes `f` bounded, contradicting
`g>0` as `q` grows.

The failure is the universal domain and bounded correction, not a
statement that no Lyapunov argument can work. An inequality using
the global future floor at the cofinal pd bases is outside this
obstruction, as is an unbounded correction tied to the current bit
length. The next attempt must use one of those extra features; a
larger finite parity-state count leaves the same obstruction intact.

## A correction depending only on total zero count also fails

The next test allowed the correction to grow: use
`V(x)=log_2 x+G(Z(x))` for an arbitrary real function `G`. The
universal descent assertion still fails, by
[[theory/g2_divergence/L875_joint_prefix_survivor_completion/_index|L875(d)'s
explicit convergent family]]. For `E=10+54r`,

\[
 n_r=(2^E-133)/81,\qquad T^3(n_r)=m_r=(2^{E-3}-11)/9>n_r.
\]

Both have length `4+54r`, popcount `3+27r`, and zero count `1+27r`.
They lie on depth-two orbits with prefix `1101001` and endpoint
`2^(E-7)`, then converge to one. Thus the correction cancels over
the first three steps while logarithmic height increases, at
arbitrarily large positive values. The exact digit count follows
from repeated complementary 54-bit blocks, not extrapolation of
a finite search.

The failure rules out a zero-count-only universal potential, even
when it is unbounded. It leaves an estimate at the actual cofinal
pd bases with a global future floor open; these convergent controls
do not have that floor. The replacement must retain either that
global future information or the actual positions of digits,
instead of another scalar function of their total count.

## Real-shadow confinement stops at a growing error

The exact shadow `z_N+r_N=xi 3^(O(N))/2^N` has
`r_(N+1)=(3^(w_N)r_N-w_N)/2`. Its multiplier is selected by the actual
parity itinerary; the shadow is not itself a fixed-multiplier map.
The real-series expression for `r_N` is positive. Positivity, or the
lower bound `r_N>1` under a finite odd-run cap, gives no upper bound
and cannot prove or disprove confinement to a fixed interval.

The relative-floor construction and a quantitative reciprocal-mass
tail give `r_u=O_B(z_u^(alpha_B))`, `alpha_B<1`, at cofinally many
actual pd bases. This makes the relative error vanish but still
allows the additive error to grow. When the orbit grows at a positive
linear rate `g`,
[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876
supplies the orbit's own tail mass of order `1/z_u` and a bounded `r_u`
at a set of times of positive lower density]]. In the critical case
`g=0` only the sublinear bound is available.

A bounded error is still not the short-interval hypothesis that a
Mahler-type rigidity argument consumes. Such arguments need the
fractional parts of the shadow, which equal `{r_u}`, to stay in an
interval much shorter than one at every time. At `B=2`, write the real
value of the remainder as the iterated function system
`f_P(s)=(5+8s)/9`, `f_Q(s)=(1+4s)/3`, `f_Z(s)=2s` applied to the future
blocks `P=110`, `Q=10`, `Z=0`. Exactly,
`f_P^h(s)=5+(8/9)^h(s-5)`. Thus long runs of `P` approach the
shadow cycle `5,7,10` when their terminal shadows are uniformly
bounded; their fractional parts then approach zero. The real-tail
controls `f_P^3(f_Q(5))=4669/729` and
`f_P^3(f_Z(5))=6205/729` instead have fractional parts `0.404...`
and `0.511...`. These are controls for specified real tails, not
shadow values or arrangements forced on an actual divergent orbit.
In particular, boundedness at the selected L876 bases does not bound
the terminal shadow of every long `P` block. The multiplier sequence
is variable as well, so a fixed-ratio confinement theorem would need
an additional transfer argument. Reopening needs confinement on the
actual orbit using integrality, not only a better bound on `r`.

The negative cycle `-5,-7,-10`, whose parity is `P^inf`, is only a
control for where positivity matters. It is neither positive nor
divergent and does not satisfy the SAT hypotheses. Comparisons of
analytic radii and a possible lift recursion are not retained as
proved obstructions: their required growth or finiteness premises
have not been established for the full SAT class.

## Leading-prefix independence ends when the two precisions overlap

The actual configuration tracks every future odd phase by an
irrational rotation to an error that vanishes with the base's bit
length, and [[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876]]
improves the error to order `1/z_u` at linear-floor bases. The attempt
was to couple these leading digits, at a precision growing with the
bit length, to the capped low-bit itinerary. Fixed-prefix independence
does not decide this attempt in the overlapping range.

The tracking statement is derived from the floor and the reciprocal
mass tail. Its content is that `log_2 x_(i+j)` differs from
`log_2 x_i+j log_2 3-V_j` by at most the logarithm of the future
product, where `V_j` is read from the parity word. This bounds a phase
error, not equality of leading words near cylinder boundaries.
Deriving the estimate from the floor and the mass tail does not prove
that all of its possible arithmetic consequences are exhausted.

The leading digits do not touch the itinerary at disjoint precisions. The
parity at offset `j` depends only on `z_u mod 2^(j+1)`. For integers
`L>k>=1`, the integers in `[2^(L-1),2^L)` with a prescribed leading
word of length `k` form `2^(L-k)` consecutive integers, a complete
residue system modulo `2^(L-k)`. Each parity prefix of length `L-k`
is therefore realized by exactly one of them. Leading digits and the
first `L-k` parities of one integer are independent coordinates. Once
`k+m>L`, at most one integer realizes any pair of leading and parity
prefixes; most pairs fail. The interaction can therefore begin before
the parity horizon reaches `L`. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling|overlap
analysis]] proves the exact counts and gives the explicit
`L=4,k=3,m=2` boundary control. Increasing precision is not ruled out
by this independence argument.

The phase-interval test that keeps only a bound on the shadow and
discards its terminal value reduces to a geometric bound on the word's
partial sums. The linked page constructs finite integer realizers with
both overlap and that bound, then tests an integer-rounding consumer
instead. Its rounding-defect telescope is signed and has summable
weights tending to zero; it gives no unweighted bound on defects.
The periodic rational control there satisfies the cap, positive product
floor and bounded real-shadow conditions while repeatedly leaving the
integer neighborhood. It is not a positive integer orbit. These are
failures of specified tests, not a proof that all growing-precision
coupling fails. The exact remaining use of whole-orbit integrality has
not been supplied.

The parity form of the coupling fails for a counting reason. Pinning
needs two floored bases sharing a parity window longer than the bit
length of their values. In the linear case `g>0`, the upper and lower
growth estimates put the number of times with `z_t<2^m` at order
`m`; L876 supplies linearly many eligible linear-floor bases.
There is no exponential number of bases for this pigeonhole test.
But for every `0<c<gamma_B`, there are exponentially many capped words
whose every prefix has slope at least `c`. To see this for general
`B>=2`, put `P_B=1^B0`, `Q=10`, and take `k` large enough that both
`P_B^k Q` and `P_B^(k+1) Q` have mean slope above `c`. Within either
chunk the completed `P_B` blocks have slope `gamma_B`; an incomplete
odd run has larger slope, and the final `Q` is controlled by the chunk
endpoint. Thus every prefix has slope above `c`. The two equal-length
chunks obtained by concatenating these in the two different orders
can be freely concatenated and uniquely decoded, giving exponential
growth in the number of windows.

The pigeonhole argument therefore forces no repeated window beyond
the value threshold. This does not assert independence of the actual
shadows: they obey one common orbit cocycle. No estimate using that
additional relation to force the required repetition has been proved.

## A potential neutral on P only relocates the growth

An alternative is an unbounded positional potential.
At `B=2` the coordinate `e=x+5` of the block map gives a natural one.
With `lambda=log_2(9/8)/3`, put

\[
 \Psi(x)=\log_2(x+5)+\lambda\,v_2(x+5).
\]

On a block `P`, `e` becomes `9e/8` and `v_2(e)` drops by three, so `Psi`
is unchanged. On a block `Q`, where `e=2 (mod 4)`, the new value is
`3(e+2)/4`; on a block `Z`, where `e` is odd, it is `(e+5)/2`. Since
`(9/8)^7<64/27<(9/8)^8` and `(9/8)^17<8<(9/8)^18`, for all large `e`
the potential increases at a `Q` block only if the new `v_2(e)` is at
least nine, and at a `Z` block only if it is at least eighteen. These
refuel events are exactly `x=-7 (mod 2^11)` and `x=-10 (mod 2^19)`:
two-adic returns to the other two members of the negative cycle.

On a divergent orbit `Psi` tends to infinity, so the refuel gains must
outweigh the losses at all other `Q` and `Z` blocks. The potential is
the height plus a statistic of the future word: `v_2(x+5)` is three
times the length of the leading run of `P`, plus the residue that
decides the next block. Its balance is the supercritical inequality
for the word, written in other coordinates. L582 realizes every finite
capped word, including refuels followed by long runs of `P`, on
convergent survivors, and L875 makes such survivors arbitrarily large,
so `Psi` is not a universal descent either.

The attempt confirms that a potential neutral on `P` localizes all
growth at two-adic returns near the negative cycle. It provides no
bound on the frequency or size of those returns. Retrying with another
word statistic would repeat the zero-count failure. A replacement must
bound the returns themselves using integrality; these are the same
coincidences recorded by the lift recursion `u'=(3^b u+delta)/2^c`.

## Repetition arguments reduce to pinning

A proposed Diophantine repetition route seeks prefixes `UV^w` with
`w>1` at infinitely many scales. The estimate tested here is elementary
pinning. Let `V^w` mean the prefix of length `wb` of the periodic word
`V^infinity`, where `|V|=b` and `wb` is an integer. If the word from
time `a` begins with `V^w`, then `z_a` and `z_(a+b)` share a parity
prefix of length `(w-1)b` and differ, so the larger is at least
`2^((w-1)b)`.
The growth ceiling then gives
`(w-1-gamma_B)b<=gamma_B a+log_2 n+C_B`. A repetition is excluded
only when `w` exceeds `1+gamma_B(1+a/b)` by a fixed margin at
arbitrarily large scales.

This calculation supplies no theorem forcing sufficiently large
repetition exponents from a linear complexity bound. Slopes below
`1/gamma_B` are already excluded by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape-time
complexity floor]], and at the slopes it leaves open no repetition
beyond the threshold is proved here. Balanced words are excluded separately by
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346's two-step
squeeze]]. No additional estimate from the subspace theorem is
established by this calculation: it prices one repetition by elementary
pinning. This is not a theorem excluding every use of Diophantine
approximation. A proposed gain from several repetitions must show what
relation it uses beyond a transported longer cylinder, the obstacle
in the two-sided attempt above.

## Finite large defects do not decide the infinite forcing question

L874 consumes positive density of bounded zero count `Z` or bounded
carry defect `E`, and leaves the regime where both are large. The
research evidence realizes a capped, uniformly
supercritical prefix of about two thousand letters at `B=2` by an
actual integer and runs it: at every odd point, `E` and `Z` are close to
half the bit length.

The independence statement proved above applies only when the leading
and parity precisions are disjoint. It supplies no theorem that all
bulk digits remain free after they overlap, or that a forcing argument
must wait until a parity horizon beyond the bit length. A random-digit
heuristic also suggests large `E` and `Z`, but neither that heuristic
nor the finite realizer decides the infinite orbit question.

The exact post-mortem is that the signed F3 ledger and the tested
phase-interval and shadow-rounding budgets have not forced bounded
defects or contradicted the large-defect regime. No reduction has made
their remaining hard link more tractable. This is a limitation of the
arguments supplied, not a proof of equivalence between every possible
forcing theorem and SAT, and not an obstruction to all positional
methods. A new attempt must give a concrete arithmetic relation on
the same capped divergent integer orbit, with a proved consumer and
an actual method of supplying it.

## Capped inverse trees do not give uniform reciprocal-mass amplification

The next attempt uses the whole forward survivor set rather than
another word count. If a divergent capped orbit forced its attached
inverse trees to have infinite reciprocal mass, it would contradict
the finite mass of `S_B`. Every allowed predecessor of a member of
`S_B` is itself in `S_B`, so the objects would be genuine survivors.
The proposed first step was a uniform amplification of reciprocal
mass by one inverse generation. That step is false.

Write `U(x)=(3x+1)/2^(v_2(3x+1))` for the odd-point map. For odd
`y` its odd predecessors have exactly the form

\[
 x_a=\frac{2^a y-1}{3},\qquad a\ge1,
 \qquad 2^a y\equiv1\pmod3.
\]

There are none if `3|y`. If `y=1 (mod 3)` the allowed exponents
are the positive even ones; if `y=2 (mod 3)` they are the positive
odd ones. For `a>=2`, `v_2(x_a+1)=1`. At `a=1`,
`v_2(x_1+1)=v_2(y+1)+1`. Thus, when `y` belongs to `S_B`, all
of these predecessors belong to `S_B` except that `a=1` is excluded
when `v_2(y+1)=B`. This is an exact all-future membership statement:
after the initial odd point, every odd iterate lies on the known
future of `y`.

In particular, for `y=2 (mod 3)` with depth exactly `B`, the total
reciprocal mass of the capped odd predecessors is

\[
 A_B(y)=\sum_{j\ge1}\frac{3}{2^{2j+1}y-1},\qquad
 \frac1{2y}<A_B(y)<\frac1{2(y-1/8)}<\frac1y.
\]

The first bound follows by dropping the `-1` in each denominator.
For the upper bound use
`2^a y-1>=2^a(y-1/8)` for all odd `a>=3`, with strict inequality
after the first term, and sum the geometric series. The last strict
inequality holds for every `y>1/4`. A capped inverse generation can
therefore lose almost half the root's reciprocal mass.

This loss occurs at arbitrarily large actual whole-survivor values,
not only at independently chosen residues. For `k=5+9r`, `r>=0`, set

\[
 y_r=\frac{2\,4^k-5}{9},\qquad m_r=\frac{4^k-1}{3}.
\]

Since `4^9=1 (mod 27)` and `4^5=25 (mod 27)`, `y_r` is an odd
integer congruent to 2 modulo 3. Its depth is exactly two, since
`y_r+1=4(2^(2k-1)+1)/9`; and `U(y_r)=m_r`, whose depth is one and
whose next odd point is one. Consequently `y_r` belongs to `S_2`.
The first member is 227. These convergent survivors refute uniform
inverse amplification on all sufficiently large members of `S_2`.
They do not satisfy a divergent future floor and do not refute a
theorem restricted to that hypothesis.

The same bookkeeping also explains why attaching the immediate
side branches along a divergent spine is insufficient. For `y>=2`,
even the sum over all possible exponents is bounded by

\[
 \sum_{a\ge1}\frac{3}{2^a y-1}\le\frac{6}{y}.
\]

Hence the total reciprocal mass of those side branches is at most
six times the orbit's already finite reciprocal sum. Excluding the
one spine predecessor only decreases this upper bound. Larger
inverse trees might behave differently, but no lower bound on their
new disjoint mass has been supplied. Counting the same ancestor at
several future spine vertices would not create new mass.

**Post-mortem.** The intended infinite contradiction was to combine
full forward membership with mass amplification in the backward
trees. The local multiplier need not amplify, and the one-generation
attachments are automatically summable. The attempt has not converted
the future floor into a lower bound on *new disjoint* ancestral mass.
Retrying a larger unconditioned predecessor census does not supply
that missing estimate. A repair would have to use a property specific
to the divergent floored orbit and control overlap between the trees;
no such estimate is proved here. This is distinct from the
[[research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/_index|KS
mass-duplication lead]], whose counts concern Haar tubes and which
also keeps its counting-to-weight transfer explicit. No theorem from
that lead is consumed.

## The critical case does not disappear from reciprocal summability

The attempted critical-case step was to deduce positive logarithmic
growth rate from the cap, future-floor estimates and finite reciprocal
mass. This would transfer the critical case to L876's linear-floor
configuration. Those word and real-growth conditions do not imply
positive rate.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|greedy
band construction]] gives a precise control; only its elementary
depth-`{1,2}`, unit-gap band is used here, not its general FLOOR
import. In block coordinates put `P=110`, `Q=10`, with product gains
`9/8` and `3/4`. Starting with `R_0=1`, use `P` at block `j` when
`R_j<(j+2)^2`, and use `Q` otherwise. If
`a=log_2(9/8)`, `b=log_2(4/3)` and `F_j=log_2 R_j`, the first
crossing of the target occurs at `j=74`. Exact certificates are

\[
 9^{73}<8^{73}75^2,\qquad 9^{74}>8^{74}76^2,
 \qquad 8\cdot77^2<9\cdot76^2.
\]

The first-crossing assertion also uses that
`j a-2log_2(j+2)` is a convex function of real `j`: its maximum on
`[0,73]` is at an endpoint, and both endpoint values are negative.
After the crossing the target increments are positive and less than
`a`. If the error is negative, a `P` step adds `a` and subtracts
the target increment; if it is nonnegative, a `Q` step subtracts
`b` and that increment. Since `a+b=log_2(3/2)<1`, induction gives

\[
 |F_j-2\log_2(j+2)|<1\qquad(j\ge74).
\]

Consequently `R_j` lies between `(j+2)^2/2` and `2(j+2)^2`, while
the elapsed shortcut time lies between `2j` and `3j`. Interior
values of the product differ by bounded factors. Thus its logarithmic
rate is zero, its product tends to infinity, and `sum_t 1/R_t` is
finite. The word has depth ceiling two. Its positive affine
realizations `z_t=R_t(n+S_t)` grow quadratically for every real
`n>0`, have cofinal future minima, and have convergent real correction
series. They are not asserted to be integer orbits with the prescribed
parities.

**Post-mortem.** Summability rules out too much time at small values,
but it does not upgrade polynomial growth to exponential growth.
The exact band demonstrates that failure on the same capped clock,
with cofinal future floors at the real level. The remaining critical
step must use the integrality of the one entire orbit, not infer
positive rate from these estimates. A better summability constant or
a longer replay of this control cannot establish that implication.
This does not refute exclusion of the critical integer-orbit case.

## A direct comparison of the two completions gives only positivity

Another candidate would identify the real and two-adic values of the
same series and use their opposite signs. Let `n>0` be an odd base
of a hypothetical capped divergent orbit. Write `e_j` for its `j`th
odd offset, with `e_0=0`, `x_j=z_(e_j)`, and

\[
 S_j=\sum_{h<j}\frac{2^{e_h}}{3^{h+1}}=\frac{C_j}{3^j},
 \qquad 3^j n+C_j=2^{e_j}x_j.
\]

The real sums increase to the positive shadow `r_0`, whereas their
two-adic limit is `-n`. Eventual periodicity would identify the two
sums as one rational number by a geometric-series calculation, but
neither a finite cap nor the floor proves eventual periodicity.

The attempted denominator comparison takes the integer
`3^j n+C_j`, divisible by `2^(e_j)`, and tries to put it below that
divisor. Its actual bound is exactly

\[
 2^{e_j}\le3^j(n+S_j)
 \quad\Longleftrightarrow\quad x_j\ge1.
\]

In fact `3^j/2^(e_j)` tends to infinity on this orbit, so the
divisibility and the bounded real value of `S_j` are compatible with
an arbitrarily large quotient. A future minimum only replaces
`x_j>=1` by a larger positive lower bound; it does not reverse this
comparison. This failure occurs both at positive logarithmic rate
and in the critical case where the product grows subexponentially.

**Post-mortem.** The rational denominator and the two-adic congruence
contain exactly the positive endpoint already present in the affine
formula. They give no contradiction in the direction required by
NT. Equating limits in two completions would require a further
rationality or periodicity theorem, not another manipulation of
these same partial sums. No such theorem is proved or imported here.
The route remains an unresolved arithmetic route, not a proved
impossibility and not a claimed easier replacement for SAT.
