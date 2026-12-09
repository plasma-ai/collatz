---
name: research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices
desc: |
  Whole-L527 sketch with arbitrary-tape weighted clocks, a nonperiodic lattice construction, and the exact short-residue supply gap.
tags: []
sources: []
created: 2026-10-26T12:10:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/evidence/_index|evidence/]]: Exact finite checks and retained Hermite and primitive-polynomial certificates for L3165 to L3168.

***

## Target, conventions, and standing

The target is L527 for T(x)=(3x+1)/2 at odd positive integers and x/2 at
even integers. Let a_t=v2(T^t(s)+1), B_t=3a_t-2t. A time t is
present-dominated (pd) when B_t=max_(u>=t) B_u. H1 means that for every V,
all sufficiently late pd times have a_t>V. Depths tend to infinity; mere
unboundedness is never substituted.

L527 remains open. The results here are author-derived constructions and
finite author checks, not independent review. L3165--L3167 have tier 0 standing;
L3168 is open. The nonperiodic word in L3166 is a formal H1 word with a compatible
dyadic bank; no positive integer realizer is asserted. No argument turns
varying finite realizers or a real series value into that one integer.

Fix one initial anchor, write its state as s=2^d_0 M-1 with M>0 odd, and
keep this SAME M through every later bank and every original-prefix cost.
The seed-seven fixture is Delta(s)=9(s-7)/4096; its admissible root is s=7
and its first bank is M=1. A nonzero polynomial can still have that positive
integer root unless evaluation or a derivative supplies a valid root test.

The hardest complete supplier [GAP 1] is equivalent to L527 on the
integer-H1 slice, not a strictly weaker keystone. This is the elementary
integer-ceiling/vacuity comparison, without an independently confirmed K claim.
The concrete tools on the equivalent form are the original-bank congruence
lattice with its root retained, and the primitive weighted-bank polynomial
families with exact values and jets in L3165--L3167. U and the fixed-tape
suppliers have no established converse from L527.

## The whole argument, held links and every remaining failure point

1. Suppose a positive integer orbit satisfies H1. L577 (tier 0) gives
   recurrent pd anchors and clearances tending to infinity. L601 supplies
   the integer-slice implication H1=>divergence: repetition makes the orbit
   eventually periodic, which cannot have tending pd depths; a sequence of
   distinct positive integers tends to infinity. Thus excluding positive
   integer H1 orbits proves exactly L527.

2. At consecutive sufficiently late pd anchors c_i, set d_i=a_(c_i),
   e_i=c_i+d_i, G_i=c_(i+1)-e_i. L1453 gives

       Q_i=3d_(i+1)-2G_i>0,
       sum_(i=1..k)d_i>(2/5)(e_k-e_0).

   This is mass at pd EXIT endpoints. It supplies neither all-times mass
   nor tending depth at every intervening run. All later constructions must
   include shallow bursts or carry their entire original-prefix price.

3. Exact elimination on a selected anchor chain gives

       2^K m_k=3^D M+sum_i 3^alpha_i 2^beta_i A_i,

   with positive odd word-derived tolls A_i. L1452, on Evertse's published
   fixed-term theorem, excludes its concentrated schedules at
   p=log_3(3/2)<3/8. The external theorem remains at its recorded published
   premise; its dimension-dependent constant is not replaced by a uniform
   one. L1454 retains diffuse bounded-increment words, including the new
   formal tape of L3166. No arithmetic exclusion follows just from their
   positional description.

4. L1455 completes the growing carry-image index calculation after rank
   two and excludes rank one on an integer H1 orbit. This work is finished.
   Rank and bounded index do not furnish two affordable directions, and a
   single direction can vanish at the actual positive bank.

5. [GAP 1: equivalent complete supplier.] Every residual positive-integer
   H1 tape must supply cofinal valid lower bounds on the same M tending to
   infinity. L1451 validates either two independent forms, or a single form
   whose positive root is inadmissible. For a degree-d nonzero evaluated
   integer polynomial P with divisibility 2^V, the closing inequality is

       2^V<=|P(M)|<=M^d||P||_1.

   Hence unbounded (V-log2||P||_1)/d contradicts fixed M. Conversely, if
   L527 holds there are no integer H1 tapes on which this complete supplier
   can fail. The exact unsupplied step is useful primitive HEIGHT together
   with valid nonvanishing or root escape. The new universal clock argument
   supplies nonvanishing and jets but leaves that height requirement open.

6. [GAP 2: actual-chain linear loss U.] The alternative asks that for every
   epsilon>0 there are A(epsilon),B(epsilon), uniform over actual integer
   chains, such that

       K-log2 M-sum_i log2 A_i-epsilon log2(2^K m_k)
          <=A(epsilon)k+B(epsilon).

   The implication U=>L527 is held, without an extra supplier. Fix epsilon
   1/100 and a depth threshold s large enough that A/s<1/100. Begin at a
   fixed late anchor, select all subsequent runs of depth >=s up to a late
   pd exit, and let N be the elapsed exit time, F their depth sum and k
   their number. Then F>(2/5)N and k<=N/s. With alpha=log2 3<8/5,
   the L1452/L1453 calculation gives

       alpha F-(alpha-1)N
          <=epsilon*alpha*(N+d_0)+(1+epsilon)log2 M+A k+B.

   The left side exceeds N/25; the variable right side is less than
   (2/125+1/100)N, and its other terms are fixed. Letting N grow is a
   contradiction. The exact failure point is a uniform actual-chain loss
   estimate. Known fixed-dimension constants and solution COUNTS supply no
   such height loss. U's converse would need an extraction from unbounded
   losses on varying finite realizers to one infinite integer orbit; that
   compactness step is still missing.

7. [GAP 3: actual primitive gain.] L1459-L1463 distinguish the content of
   coefficient rows from evaluated endpoint gcds. Finite legal realizers
   can attain absent or full gain on the same word. L3161 rules out all
   contiguous correction partitions with the original leading term kept
   isolated. L3100-L3102 retain signed cancellation and complete restart
   costs; no cofinal useful original-bank image is supplied. The exact remaining step is an arithmetic gain in the primitive
   original-bank image after paying the complete prefix.

8. [GAP 4: original h=3 margin L1467.] L3050's resonant divisor is
   quadratic; L3051-L3052 give root-specific and Fourier-support facts, not
   the needed all-prime cubic surplus. L1466's negative estimate is not an
   upper bound on the actual margin. The comparison remains

       L527 => h=3 integer exclusion <= h=3 irrationality <= L1467.

   Neither implication between L1467 itself and L527 is established.
   The nonperiodic calculations concern different determinants and
   do not refute L1467.

9. [GAP 5: arbitrary-H1 selection.] Periodic Fourier structure cannot be
   assumed on every orbit-selected tape. L3162 already provides arbitrary
   convex sampled-tail nonvanishing. L3165 supplies
   nonlinear nonvanishing, degree n under a coefficient-clock hypothesis,
   and a full original-prefix Taylor bound on ANY reset tape. What remains
   missing is a family whose fully primitive size is useful. The explicit
   binary H1 tape of L3166 prevents transfer of a cubic 3-content claim for
   the natural bank family. Convex reweighting repairs exact nonvanishing
   but leaves a quantified all-prime content deficit. This is the precise
   point where the attempted transfer stops; it is not a ban on arbitrary
   sampling, shifts, or all Hankel constructions.

10. [GAP 6: compression and growing dimension.] L3160's fixed-description
    compression does not cover all H1: h=3 retains at least a third of
    its depth cost outside literal repeats. L3170 rules out the tested
    binary pole sweeps at full primitive cost. Selective splitting remains
    open at its explicit dimension-dependent loss, for example
    E_n(epsilon)=o(n^2), and at all-H1 occurrence. No matched growing-dimension estimate is supplied here. A solution-count
    theorem does not provide the needed height loss.

11. [GAP 7: normalized affine cofactor surplus.] L3163 closes the
    ordinary norm on its particular h=3 affine family. Its margin is

        log2 R_n-(alpha/3)n^3-(4alpha-9/2)n^2+O(n).

    Positive primitive norm forces limsup log2 R_n/n^3<=alpha/3; usefulness
    requires equality at cubic order and a sufficient quadratic residual.
    Its exact neighbor-divisor bound reduces one possible obstruction to
    the growth of C_m, but C_7=2059 already rejects plain coprimality.
    The mixed-phase family has a separate quadratic content requirement.
    No all-order missing rate is supplied by the new word construction.

12. [GAP 8: fixed-h=3 aligned squarefree escape.] L3000's volume saving
    and L3001's quadratic first-jet loss remain conditional inputs.
    L3164 supplies two short vectors conditional on cofinal full rank and
    a bounded squarefree pencil conditional on squarefree common gcd.
    Cofinal rank and arithmetic escape from a common repeated factor are
    not proved. The full-rank repeated-root countermodel prevents deriving
    escape from volume and jets alone. The squarefreeness here is in Q[X],
    not squarefreeness of integer values or reduction at every prime. No statement about squarefree integer values is used.

The final contradiction in links 5 or 6 is proved conditionally. No universal
supplier has been inserted into it. The following constructions address arbitrary-tape interfaces and
nonperiodic height, with their exact failure points.



## Nonperiodic construction and its exact endpoint

[[theory/g1_tower/L3165_weighted_convex_clock/_index|L3165 removes periodicity from exact value and Hasse-jet divisibility]]. The original-bank coefficient clock remains fully priced. When both W and W-T are strictly convex, the fully primitive precision is exactly nT_(n-1), independently of the artificial clock's curvature.

[[theory/g1_tower/L3166_binary_h1_content_norm/_index|L3166 supplies a deterministic nonperiodic formal H1 tape]] with depths d_j=4j+5+b_j and gaps one. The natural bank Hankel determinant has exact 3-content exponent 4(n-2)^2+5(n-2), not a cubic exponent. Its explicit quadratic reweightings have zero 3-content at every order. The complete norm and full primitive normalization leave a cubic deficit, offset only by uncontrolled odd content.

**[GAP 9: all-prime content.]** For the quadratic family with r>=2, a useful margin requires the actual odd content C to compensate [(r+8log2(3/2))/3]n^3+O_r(n^2). No rate for primes at least 5 is established. Arbitrary strictly convex coefficient clocks have deficit at least [(8/3)log2 3-11/6]n^3+O(n^2), with all odd content included. This cost cannot be repaired just by increasing curvature. It does not rule out adaptive sampling or different combinations. At n=4,r=2 even the constant, linear, and leading coefficients have gcd 5 while the full primitive coefficient gcd is one; favored-coefficient shortcuts are false.

**[GAP 10: short family at the original-prefix jet price.]** Finite quadratic-weight ensembles have independent short vectors with constant gcd at the tested orders, but their derivative-adjusted margins are negative. This is not a successive-minimum certificate or an all-order obstruction. The missing input is a cofinal height and root-escape theorem for the actual family, not another artificial increase in raw valuation.

[[theory/g1_tower/L3167_odd_entry_term_lattice/_index|L3167 gives a different family by independent odd entry multipliers]]. Its integer span lies between T_n and 2^n T_n, so interpolation loses no odd index and changes value and norm by the same power of two. The term lattice has full rank and exact three-primary index for every unit-gap strictly increasing depth tape. On the binary tape, two exact finite bases and a homogeneous-polynomial induction exclude every other odd prime at all subsequent orders. A sparse recursion keeps the same odd index. Its two-primary index can be larger; it is not identified with the full term lattice.

The full family has gcd one at every order, but that fact does not imply root escape in its short part. Actual constant-bank cycles for 3x+1, 3x-1 and 5x+1 give full-family gcd one and a common root at bank one for every genuinely short returned vector. The repair checks residue classes in the short part itself. Primitive polynomials with no common root modulo 3 cannot all vanish at any integer M. Their exact same-bank lower bounds therefore give

    log2 M >= min_i [nT_(n-1)-v2(content Q_i)-log2||P_i||_1]/n.

**[GAP 11: cofinal access to short residue classes.]**
[[theory/g1_tower/L3168_short_residue_covering_supply/_index|L3168 states this missing supply for the explicit sparse binary-tape lattice]]. Finite witnesses through n=14 have the required residue coverage. The n=14 pair has conservative value margins at least 2846 bits before division by n. There is no cofinal height estimate. The exact next input is a quantitative bound for short vectors in the needed residue classes of this actual recursive lattice, or a dual obstruction showing failure forces an excluded original-bank condition. Ordinary volume bounds allow all small vectors to remain in a residue-kernel sublattice and do not supply this input.

This proves rank and odd-index facts and corrects a false escape inference;
it does not solve the fixed-tape supply assertion. Even a proof of L3168 would
still leave the arbitrary-H1 selector [GAP 5]. The complete supplier [GAP 1]
is target-equivalent, while U, L1467 and the new fixed-tape assertion retain
their separate logical scopes and no strict-weakness certification.

## Controls, finite evidence, and what would reopen the route

Every certificate belongs to the same original bank. The seed-seven fixture
retains Delta(s)=9(s-7)/4096 and its admissible seed root. Cyclic controls retain
the integer ceiling; the 5x+1 state filter is kept. A dyadic bank for the binary
tape is neither an integer orbit nor a limit argument producing one.

[[research/spine_potential/g1_tower_kill_l527/nonperiodic_lattices/evidence/_index|The exact evidence]] recomputes the formal tapes, determinant polynomials, content, full norms, Hermite transformations and finite base indices. It checks the retained primitive witnesses for membership in the freshly generated lattices, height, and residue coverage. It also retains shallow H1 bursts, irregular gaps, actual seeds 7 and 13, and the three cyclic controls. Reported finite heights are bit-length upper bounds. No finite reduction is called a proof of successive minima or cofinal supply.

The natural-content failure is reopened by an all-prime argument or a different
family. The failed full-family root inference is replaced by the explicit
short-residue condition, whose first test is positive. The remaining problem
is quantitative coset access, together with all-H1 coverage; the independent
actual-chain loss and signed carry suppliers remain open alternatives.


## Complementary interfaces and their scope

[[theory/g1_tower/L3180_equal_clock_horizon/_index|L3180 bounds the nominal horizon of equal-clock windows]] on strictly increasing bounded-increment ramps. Extra actual valuation and three-primary primitive content remain outside that bound. [[theory/g1_tower/L3280_automatic_tail_hankel_valuation/_index|L3280 supplies a separate raw automatic-tail valuation calibration]] on specified power-of-two windows, with no primitive-height or arbitrary-sampling conclusion.

For the separate h=3 aligned lattice,
[[theory/g1_tower/L3281_three_phase_higher_jets/_index|L3281 supplies all-order Hasse lower bounds through partial Fourier packets]]. Its concave bounding profile does not assert concavity of the exact losses. Forced multiplicity at a hypothetical integer root remains compatible with the unresolved short-vector arithmetic; the extra jets do not alone supply root escape.

The [[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|complete-chain residue argument]] retains a whole-target alternative outside the determinant construction. L3230 rules out finite-window forced lifts after stabilization, L3231 isolates proper-subsum valuations, L3232 and L3235 separate positive grouping and positional surplus from missing arithmetic height, and L3233--L3234 delimit the natural linear functional closures. These results leave the same finite integer M essential. None of the functional obstructions proves arithmetic exclusion of an isolated theta value or rules out a new nonlinear construction.

[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|L3380 supplies an explicit substitution-block budget with the full rational starting height]]. It supports [[theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_index|L3381's exclusion of one slow cube-free formal H1 word]], beyond literal-repeat methods. Arbitrary-H1 occurrence of such blocks remains open. On the separate h=3 q-difference family, [[theory/g1_tower/L3382_fixed_auxiliary_shift_obstruction/_index|L3382 proves an all-prime primitive obstruction for one fixed auxiliary under growing shifts]]. A growing auxiliary image escapes its hypotheses and has useful finite certificates; its all-order invariant factors and useful short directions are still missing in the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|actual-chain loss argument]].


The positive-carry route has a separate integer input:
[[theory/g1_tower/L3181_weighted_carry_ceiling/_index|L3181 bounds the carry form using distinct positive integer states]]. Its weighted polynomial height remains open. [[theory/g1_tower/L3182_coordinate_lift_parity/_index|L3182 refutes minimum-bit inheritance by primitive coordinate axes]], without showing those axes are useless; their full primitive margins can be better. [[theory/g1_tower/L3183_growing_phase_pullback/_index|L3183 retains the complete growing-phase cancellation and original-prefix content]]. These inputs leave the specific content-aware module-exchange estimate open.

[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 supplies a positive cubic primitive margin for the different mixed-grid phase-ramp determinant]]. It proves irrationality of that compatible bank at author standing, with both offset signs. It closes that fixed-schedule route, while L1467's one-point polynomial and arbitrary-H1 selection remain separate questions.

## The full unweighted lattice on the binary calibration

Let U_n be the integer span of the unweighted products
product_i L_(i+pi(i)). On the binary tape, T is strictly increasing and
strictly convex, with T_0=0. Hence
[[theory/g1_tower/L3337_unweighted_term_jet_index/_index|L3337 determines its exact dyadic localization]]:

    Q^[k](rho) is divisible by 2^w_k,
    w_k=(n-k)T_(n-k-1) for k<n, w_n=0,
    I_n=sum_(r=1..n) rT_(r-1).

Each weighted generator in L3167 differs from its unweighted product by
a power of two. At every odd prime this is a unit, so their local spans
agree. L3167 therefore gives the ternary index B_n=sum rS_(r-1) and
excludes all other odd prime indices. For n>=4 the two author-level inputs
give the complete covolume

    det U_n=2^I_n 3^B_n.

More explicitly, U_n is the integer lattice of degree-at-most-n polynomials
satisfying both the displayed dyadic jet conditions and

    3^(kS_(k-1)) divides [X^k]Q for 1<=k<=n.

The constant coefficient has no ternary restriction. The inclusion follows
from the two proofs. Translation by rho is a unit triangular matrix over
Z_2, so the jet conditions have index 2^I_n. The ternary conditions have
index 3^B_n. They are finite congruence conditions at coprime moduli; the
Chinese remainder theorem makes their simultaneous index the product.
Equality of index proves the reverse inclusion. This is an immediate
composition of the retained author-level lemmas, not an independent review.

Let D_n denote the integer lattice defined by the dyadic jet conditions alone,
and put b_n=nS_(n-1), the largest ternary coefficient exponent. The description
above gives the stronger explicit comparison

    U_n subset D_n,       3^b_n D_n subset U_n.

Indeed multiplication by the odd integer 3^b_n preserves every dyadic jet
condition and enforces every ternary coefficient condition. If Q is nonzero
in D_n and Q'=3^b_n Q, their primitive integer normalizations agree and
v2(content Q')=v2(content Q). Thus the same primitive polynomial, with the
same certified dyadic value and jet bounds after content removal, is available
from U_n. No bound on the size of the odd scalar is needed for this conclusion:
it cancels from both ordinary height and full integer content.

This comparison removes the ternary restriction from that primitive-size
problem, but supplies no nonvanishing argument. The pure dyadic module can
still have every sufficiently short vector vanish at an integer compatible
bank, as in L3337's control. A quantitative bound in a residue class that
forces a nonzero value, followed by arbitrary-H1 selection, remains missing.
