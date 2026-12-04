---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut
desc: "Fixed finite cuts and explicit endpoint window banks leave the signed estimate on the unpaid sources open."
tags: []
sources: []
created: 2026-10-28T21:47:53Z
updated: 2026-10-29T08:34:38Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/arithmetic_boundary|arithmetic_boundary]]: Exact unpaid-region balance, original-source interfaces and pole-clock repairs retain an open signed arithmetic supplier.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/carry_rows|carry_rows]]: Structured Thue exclusion and charged quotient transport isolate the nonzero signed-row supplier.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|evidence/]]: Exact fixed-cut, bank, original-source, terminal-entry and switched-pole checks, with controls.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|ordered_cones/]]: Positive ordered cones and exact source saturation reach a unit value; the strict signed-current supplier remains open.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|periodic_planes/]]: Determinant planes and complete source transitions give conditional class criteria; the full fixed-cut payment remains open.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/phase_restrictions|phase_restrictions]]: Exact shadow phases and conditional fixed-ratio embeddings isolate the missing same-integer fractional restriction.

***

The target is L529, exclusion of divergent ordinary positive shortcut orbits.
For $x_n(j)=T^n(j)$, $\lambda_n(j)=3^{o_n(j)}/2^n$ and
$\theta_n(j)=x_n(j)/\lambda_n(j)$, use the complete positive-source law

$$
A_n(z)=\sum_{\substack{j>0\\j\equiv2\pmod3}}
\lambda_n(j)^{1/4}\mathbf1_{\theta_n(j)\le z}.
$$

Only $j\le z$ can occur. In particular a fixed finite cut gives a fixed finite
population and a mask that can only lose sources. All sources and terminal
phases are actual ordinary integers, fixed across time.

[[theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_index|L10706 proves that boundedness of this mass at every fixed cut is equivalent to L529]],
using the reciprocal compression of L6000. This avoids asking for the extra
moving-cut statement at bounded anchors, whose cutoffs tend to infinity.
It does not prove the fixed-cut bound or make its hardest link strictly weaker
than the target.

The complete argument is as follows. An unbounded integer orbit never repeats;
L6000 gives a finite limiting center $Z$ and $\lambda_n\to\infty$. Its own
atom would then make $A_n(Z)\to\infty$. Thus the missing assertion

$$
\text{[GAP 1]}\qquad \sup_n A_n(z)<\infty
\quad\hbox{for every fixed finite }z
$$

would exclude every divergent source. Every noncanonical source reaches a
canonical first odd output after $v_2(m)+1$ steps, with its actual time and
weight change retained. Boundedness and eventual extinction of each fixed-cut
mass are equivalent here; neither assertion is supplied by the finite tests.

## Signed current and the explicit paid regions

With $a=(3/2)^{1/4}$, $b=2^{-1/4}$, $\kappa=(a+b)/2$ and $d=(a-b)/2$,
let $E_n,O_n$ be old even and odd masses and $X_n$ the exiting old odd mass.
Then

$$
A_H(z)=\kappa^H A_0(z)+
\sum_{n<H}\kappa^{H-1-n}\bigl[d(O_n-E_n)-aX_n\bigr].             \tag{1}
$$

There is no entering mass at a fixed cut. This does not remove the entering
mass or query-dilation term from the different moving-cut identity of L10703.
The summands in (1) do not have a favorable pointwise sign: at $z=44,n=6$
the complete mask has zero exits and excess polynomial $c^4(c-1)^2>0$.
The second retained zero-exit example is $z=50,n=11$.

[[theory/models_computation/pair_trace/L10707_mandatory_even_window_bank/_index|L10707 constructs an actual nonnegative bank on explicit endpoint-dependent regions]].
For $r(x)=v_2(x+1)$ and the integer $V(x)$ after that odd run and its next
even step, put

$$
\phi_0(x)=1,\qquad
\phi_{K+1}(x)=1+(2/3)^{r(x)}(2\phi_K(V(x))-1).
$$

For each fixed $K$, $1\le\phi_K\le2^K$, and
$\rho_{K,n}=(x_n+\phi_K(x_n))/\lambda_n$ is nondecreasing.
If $g_{K,n}=\rho_{K,n}-z>0$, then
$Q_{K,n}=2^{K/4}g_{K,n}^{-1/4}$ dominates the surviving atom and decreases
until exit. This is a source/window construction, not the excluded scalar
class $\Psi(q)+Kq/r^{5/4}$.

The finite masks at $(z,n)=(44,6),(50,11)$ admit these certificates with
at most 16 and 22 mandatory even inputs, respectively. The deposits are
explicit rational fourth powers. This is not a bound on the window length
or deposits for other sources. Increasing $K$ without a termination proof
does not produce a universal certificate.

The exact remaining difficulty follows from

$$
\phi_K(j)=1+\sum_{\substack{k<\tau_K\\x_k\ {\rm even}}}\lambda_k^{-1}
=\theta_{\tau_K}(j)-j+\lambda_{\tau_K}^{-1}.                   \tag{2}
$$

Here $\tau_K$ is just after the $K$-th even input. Under a hypothetical
divergent orbit, $\phi_K(j)\uparrow Z-j$. At every $z\ge Z$ the banks remain
inactive, at every later time as well. Thus the missing input is a signed
arithmetic estimate on the remaining sources $\rho_{K,n}\le z$; the bounded
endpoint shifts alone cannot pay them. The original joint moving-mask
construction and its signed time inequality remain open.

For moving $z_n$, the bank gap changes by
$\Delta g_{K,n}=\Delta\rho_{K,n}-\Delta z_n$. At the required anchor 2 at time 21
example, companion 41 enters while its $K=0$ gap changes from positive to
negative. The anchor's own $K=0$ bank is exactly its weight. These facts
prevent importing fixed-cut monotonicity without its query-motion debit.

## Singleton scope and finite centers

L6000 already excludes a nonsummable reciprocal-carry case on an unbounded
orbit. It is not a separate unexplored case. For every ordinary positive
source the injection bound gives

$$
\frac{x_n}{3^{o_n}}\le \frac{m}{2^n}+2^{-o_n}-3^{-o_n}\longrightarrow0.
$$

The limit uses infinitely many odd inputs. Therefore eventually
$\theta_n(m)<2^n$ and all members of its moving mask are distinct least
positive residues modulo $2^n$. Each singleton has flat Walsh coefficients.
Taking absolute values first costs a Wiener norm at least $(3/2)^{n/4}$.
This refutes that absolute payment, not ordered signed or time-dependent
estimates. For example the fixed source 2 has weights
$w_{2k}=(3/4)^{k/4}$ and $w_{2k+1}=2^{-1/4}(3/4)^{k/4}$ despite flat
singleton magnitudes.

If any canonical divergent source exists, one has least finite limiting
center $Z$: the candidate sources below any one center are a finite set.
Bounded sources have infinite limiting center, so none has center below $Z$.
At this anchor the moving mask eventually contains only a subset of the
finite tie set of sources with limiting center $Z$. This is an exact
eventual finite-set reduction, with no bounded-source remainder. It bounds
included tied companions only. Positivity of the mask is not an impossibility
theorem for proving its signed recurrence estimate.

## Controls, interfaces and remaining alternatives

The original interval $I_{16}=\{17,\ldots,32\}$ has first odd outputs at most 47.
For 27 and 31 they are 41 and 47, with canonical depth $H-1$ and
$\theta_H=(2/3)\theta_{H-1}$; the original weights are retained.
Checks at $H=400,2000$ of single-source identities are not complete large-cut
companion enumerations.

The translated all-odd sources $2^H-1$ have slack 1 at cut $2^H$ through
their first $H$ odd inputs. Their bank deposits have fourth power $(3/2)^H$,
before the general $2^K$ domination factor. They test forbidden uniformity,
not one infinite positive source. The minus cycle 5,7,10 fails the
positive-center bank identity, and its homogeneous weight grows.
For $5x+1$, $\kappa_5>1$ removes the fair-reference decay without an assumed
divergent orbit.

The GE_bin blocks 1101110/1110110 have common multiplier 243/128 and center
bound $m+287/115$. The two additional block families have bounds $m+7$ and
$m+2491/139$. The open supplier would exclude each by its own growing atom.
The bank construction itself does not exclude them: a hypothetical infinite
ordinary block source lies in its unpaid finite-center region.
[[theory/models_computation/pair_trace/L10708_generalized_z_block_embedding/_index|The explicit generalized-Z embeddings give precise conditional implications]]
for the latter two families.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/phase_restrictions|The shadow-phase attempt]]
retains a different possible input: a same-integer restriction on the ordered
shadow fractions, stronger than relative smallness. Its short-band and
fixed-ratio repairs are tested but do not prove that input. The uniform root
density L10700 and credited triangular time supplier L10695 also remain open.
The value of the present constructions is their exact domain and failure
point; no all-depth link to L529 has been discharged.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/arithmetic_boundary|The arithmetic boundary argument]]
retains the complete original-source and terminal balances, proves the
least-center finite-tie reduction L10709, and refutes the precise local
slack-feature extension L10711. Its pole-clock repair keeps every switch and
terminal height. L10710 pays growing repetitions and excludes the specified
Thue–Morse switching tapes in all three block families; the general useful
signed-relation input and arbitrary switching remain open.


The [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/carry_rows|signed carry-row argument]]
constructs the phase-weighted integer matrix, locates the zero-value
obstruction, and retains both quotient boundaries. L10712 proves the
restricted shifted two-word Thue exclusion; L10713 repairs singular windows
with their precise inner frame; L10714 proves charged row and column
transport. A source-dependent signed price for the nonzero quotient direction
remains the open input to the full fixed-cut supplier.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|Positive ordered source cones give nonvanishing and a bounded real center while isolating the primitive arithmetic price]].
L10715 proves that conditional construction. L10716 solves the sharp
odd-denominator source lattice, L10718 prices single-cycle content by actual
backward agreement, and L10717 reaches a unit divisibility value below the
center on the three conditional native families. The normalized price tends
to one from above. No strict gain for the full current or arbitrary-switching
exclusion follows from these results.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/periodic_planes/_index|The periodic-plane argument preserves an elementary determinant criterion and complete source transitions]].
L10719 excludes a connected unbounded family of certified planes;
L10720 gives a finite period cutoff on each plane and prices a transition
through one shared point. L10721 identifies dense prefix normals with
the periodic-source forms, including their full common content and
within-block departure phases. Bounded real variation does not pay the
homogeneous current. The missing supplier must either connect the planes
or control their signed source-phase transitions with every endpoint and
source weight retained. The separate algebraic-centre route is explicitly
conditional on algebraicity, quantitative tails and an external theorem.
