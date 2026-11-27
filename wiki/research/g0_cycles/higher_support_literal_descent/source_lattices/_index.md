---
name: research/g0_cycles/higher_support_literal_descent/source_lattices
desc: "Actual-source quotients and weighted positive folds give exact literal examples; the full local image lattice still needs a uniform changed ordinary target."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T01:13:25Z
---

# research/g0_cycles/higher_support_literal_descent/source_lattices

[[research/g0_cycles/higher_support_literal_descent/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps|complete_laps]]: Complete-lap carries repair canonical height labels; modal coefficient obstructions can be repaired by one exchange or by actual affine locality.

[[research/g0_cycles/higher_support_literal_descent/source_lattices/conductor_scope|conductor_scope]]: Affine reach is equivalent to conductor containment, but polynomial powers, rational slope ranges and shared cyclotomic primes require separate scope.

[[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/_index|evidence/]]: Exact source-lattice arithmetic, literal folds, complete-lap repairs, positive rounding and native scope controls.

***

The target is L526. The
[[research/g0_cycles/higher_support_literal_descent/_index|least-source proof sketch]]
requires a changed nontrivial positive ordinary literal cycle of lower
rank than one fixed primitive source. The rank is (primitive odd
period, maximum). The uniform supplier is open. All intermediate
proofs and finite results on this page are author-recorded; no
independent review or whole-cycle proof is claimed.

The [[research/g0_cycles/higher_support_literal_descent/source_traces/_index|source-trace and native projection alternative]]
forms candidate numerators from actual phases before decoding, avoiding
balanced-cut and multiplicity restrictions in its projection branch.
Its retained rational first test closes after full conductor cancellation;
ordinary decoder nonemptiness and rank remain open.

The conditional consumers remain
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|joint projection, which proves the actual source identities and literal closure]],
and [[theory/g0_cycles/L2545_small_carry_ordinary_descent/_index|the carry-span-nine theorem, which gives ordinary maximum descent after a changed target is supplied]].
The [[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_index|direct correction-below-twelve criterion]]
also gives ordinary descent without a carry-span bound.
These results do not select that target. The source-lattice construction
below retains both full conductor admission and every target equation.

## Same-count descent remains available

For a positive exponent word w of counts (K,A), use prefixes S_j and

    D=2^A-m^K,
    N_w=sum_(j=0)^(K-1) m^(K-1-j)*2^S_j.

The native literal cycle has x_0=b*N_w/D. Every rotation supplies
one actual phase. Here m>=3 is odd and b is odd and nonzero. The
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|mechanical-word formula]]
gives gcd(N_w,abs(D))=1 for a mechanical word at coprime counts.
A unit congruence N_v=u*N_w modulo D preserves this gcd. Hence a
rule preserving the gcd cannot take every unbalanced rational word
at such counts monotonically to a balanced word. This does not
exclude a changed lower-maximum word within an unbalanced gcd class,
or an ordinary-conditioned descent rule.

For m=3,b=1, take w=11311213 and v=12121222. Then

    D=1631, N_w=12649, N_v=13349=81*N_w-620*D.

The multiplier 81 is a unit modulo D. Both literal cycles have
conductor 233 and primitive period eight, but their maxima are
4741/233 and 4201/233. Even the initial actual source relation is
y_0=81*x_0-620. Coprime counts therefore do not force a change of
counts in a lower-rank construction.

The ordinary native 5x+1 control also admits a same-count relation:
word 115 gives (13,33,83), whereas 133 gives (17,43,27). Their
maximum decreases at fixed counts (3,7). With alpha^3=2 and
beta=4*alpha-5,

    P_115=1+alpha/8+alpha^2/4,
    P_133=1+alpha/2+alpha^2/4,
    (P_133-P_115)/beta=4+25*alpha/8+5*alpha^2/2.

This is a simultaneous three-term relation. It is a control on the
method, not a positive 3x+1 example.

## The actual-source quotient and the raw-fold failure

Put d=gcd(K,A), k=K/d, a=A/d, alpha^k=2, and beta=alpha^a-m.
For nonzero forcing b define in Q(alpha)

    P_w=sum_(j=0)^(K-1) alpha^(k*S_j-a*j),
    Q_w=(1/b)*sum_(j=0)^(K-1) x_j*alpha^(k*S_j-a*j).

Then beta*Q_w=P_w. Indeed, shift the alpha^a term one phase:
its coefficient at index j is
(2^w_j*x_(j+1)-m*x_j)/b=1. The cyclic seam holds because
k*A-a*K=0. This identity uses all actual phases of one literal
source, including their forcing.

When d=1, the exponents have distinct residues modulo k. For unit
forcing, Q_w lies in Z[1/2][alpha] exactly when every actual phase
is ordinary: its basis coefficients are individual phases times
dyadic units, and those phases have odd reduced denominators.
When d>1, each coefficient combines d actual phases; integrality of
their sums does not imply integrality of each summand.

On w=(1^12,2,3,7), alpha^5=2 and beta=2*alpha^3-3. Directly,

    P_w=73/64+(37/128)*alpha+(73/128)*alpha^2
        +(5/32)*alpha^3+(73/256)*alpha^4,
    Q_w=15539/832+(27349/1664)*alpha+(23783/1664)*alpha^2
        +(2579/208)*alpha^3+(36149/3328)*alpha^4.

The denominators of Q_w are powers of two times 13. Thus the
weighted actual-phase sums cancel 186793 from the source conductor
2428309. But the coefficient odd cores of P_w are (73,37,73,5,73).
No global rational scaling turns these five coefficients into single
powers of two. Carrying binary digits within a residue does not
change its odd core, and a source rotation only permutes the cores
up to powers of two. The raw fold fails at word decoding after
arithmetic cancellation. It gives neither of the previously exhibited
period-five targets 11123 and 13121.

An exact sufficient raw-fold rule is available. If a positive reduced
word v satisfies P_w=g*2^s*alpha^r*P_v, with integer g coprime to
D0=2^a-m^k, then D divides b*N_w implies D0 divides b*N_v.
Reduce the identity modulo beta: the monomial factor is a unit,
and coprime reduced counts identify this quotient with Z/abs(D0).
The positive letters, including the seam, give literal closure.
The common core and positive decoding are missing inputs, not
automatic consequences of source ordinarity. Nonunit g can still
give an ordinary target; then actual divisibility must be checked.

For the ordinary offset-59 word 121213, the reduced fold has
coefficients (3/2,1,3/4) and cores (3,1,3), so it too fails decoding.
Tripling the displayed coprime ordinary control words gives three
times their original polynomial and normalizes to the same primitive
cycle. Repeating the source is never counted as rank descent.

## Why a single beta monomial fails

Assume K>1, gcd(K,A)=1 and m odd. A nonzero monomial multiple of
beta changes two adjacent prefix positions j-1,j. If both the old
and new coefficients are single positive dyadic powers, reverse the
move if necessary so that position j decreases by a factor 2^h
and position j-1 increases by 2^t, with h,t positive integers.
For the source edge exponent e between them, coefficient comparison
gives

    m*(2^t-1)=2^(e-h)*(2^h-1).

Both parenthesized factors and m are odd, so e=h. The new incident
exponent is e-h-t=-t<0. Thus a single such move cannot connect
two legal positive words. This does not prohibit simultaneous
multi-term changes, as the 115-to-133 relation demonstrates.

The failure is not the absence of formal power digits. For alpha^3=2,

    P_412=1+alpha+2*alpha^2,
    (4*alpha-5)*(3*alpha^2/8)=3-15*alpha^2/8,
    P_after=4+alpha+alpha^2/8.

After normalization by four, this decodes to (-2,5,4): all formal
coefficients are powers of two, but one literal edge is illegal.

## A weighted positive fold

For d>1 choose k nonnegative coefficients b_r and set

    B_(r+l*k)=2^(a*l)*b_r, 0<=r<k, 0<=l<d,
    F_(j,r)=sum_(l=0)^(d-1) 2^(a*l+S(j-r-l*k)), 0<=j,r<k.

The full windows Z_j=sum_t B_t*2^S(j-t) satisfy
Z_(j+k)=2^a*Z_j. Reindex l by one; the wrapped term agrees because
S(i+K)=S(i)+A and A=d*a. Hence a k-periodic carry pattern c and
a target v=u^d reduce all K window equations to

    F*b=(m^c_j*2^H(j-c_j))_(j=0)^(k-1).

The resulting label permutation modulo k extends to one modulo K.
The matrix F is multiplication by a nonzero folded polynomial in
Q[T]/(T^k-2^(-a)). This is a field: every root has 2-adic valuation
-a/k, so a rational monic factor of degree r has constant-term
valuation -a*r/k, an integer; coprimality forces k to divide r.
Thus F is invertible even when the original full-count matrix is
singular. At d=1 it is the original source matrix.

For the retained fifteen-phase word, a fully positive solution is

    u=12122, v=u^3, c=(0,4,1,0,0)^3,
    den=72589770787,
    b=(36608065310,38643295240,66346078048,
       276634475840,2299052856192)/den,
    B_(r+5*l)=256^l*b_r.

All fifteen coefficients are positive and den is coprime to 2428309.
The target repeats (319,485,367,557,421)/13, with primitive period
five and maximum 557/13. The original source has primitive period
fifteen and maximum 2188171493/2428309. The crossing correction
repeats (9/32,-74/81,0,1/2,3/8). Every actual phase identity and
affine incident equation closes. The construction repairs the raw
fold on this rational source; it supplies no ordinary-source coverage.

## The full local image lattice

Write F^(-1)=R/Q with R integral and Q a positive integer. Choose
s>=0 so that z_j=2^s*m^c_j*2^H(j-c_j) is integral. Define

    Q_D=product_(p divides D) p^v_p(Q).

Then b=R*z/(Q*2^s) is nonnegative with reduced denominators coprime
to D exactly when

    R*z>=0 componentwise,
    R*z=0 modulo Q_D componentwise.

This follows directly by cancelling each prime-power denominator.
It retains every prime power, not only the distinguished scalar
congruence. Clearing denominators gives an integer filter whose
smooth window core is coprime to D. Coefficient locality is a
sufficient condition for the actual joint locality in L2542; it is
not a necessary condition for all literal projections. In singular
unreduced cases keep the full equation system instead of inverting it.

The finite constructor takes only source data, enumerates positive
target words at the admitted counts, tests actual conductor and
original rank, then tries canonical label permutations. That is a
source-based algorithm, but its enumeration exposes the missing
nonemptiness theorem instead of proving it.

At counts (8,13), there are 99 target necklaces, fourteen changed
ones of compatible conductor and exactly one of lower rank, the
cycle represented by 12121222. All eight rootings and all 8!
canonical label permutations give 322560 pairs and exactly eight
nonnegative local certificates. One is

    c=(5,7,4,4,3,0,6,3),
    B=(83/7936,1437/7936,507/3968,12483/992,
       177/62,1731/124,6957/31,6412/31).

All eight close on the known lower-maximum rational target. With canonical
carries, ordering labels by ascending or descending actual phase ranks fails:
all sixteen resulting pairs have a negative coefficient. Freeing the
permutation repairs this test. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/complete_laps|complete-lap construction]]
also repairs it while retaining height labels, and separates additional
coefficient-locality obstructions from actual affine admission. None of
these constructions gives a uniform label or target-existence law.

## Native controls and remaining link

| Source | Target necklaces | Changed compatible | Lower compatible | Outcome |
| --- | ---: | ---: | ---: | --- |
| 3x-1 through 5 | 1 | 0 | 0 | No candidate. |
| 3x-1 through 17 | 30 | 0 | 0 | No candidate. |
| 5x+1 through 13 | 5 | 1 | 1 | Eighteen local nonnegative pairs, to the cycle through 17. |
| 5x+1 through 17 | 5 | 1 | 0 | No lower same-count candidate. |
| 5x+1 through 1 | 2 | 0 | 0 | No candidate. |
| Offset 59, word 121213 | 22 | 5 | 0 | No lower same-count candidate. |
| Offset 59, reduced fold (3,5) | 2 | 0 | 0 | No ordinary folded target. |

Negative 3x+1 controls through -5 and -17 have exactly the
sign-conjugate outcomes with absolute rank. The 5x+1 cycle through
17 still admits a cross-count descent to its period-two cycle;
failure at the same counts does not exclude that operation. No
even-even restriction removes the coprime controls.

The open input is simultaneous actual conductor admission, positive
windows and bijective labels, with a changed positive
target and original-rank descent, for every least hypothetical
ordinary positive unit-forcing 3x+1 source. Span at most nine supplies
rank via L2545 after admission; a direct E<12 bound supplies it via
L2552 at arbitrary span. Coefficient locality is a sufficient subfamily,
not a necessary condition for the complete construction. The
[[theory/g0_cycles/L2553_positive_lap_rounding/_index|positive-lap rounding theorem]]
supplies positive representations under its strict matrix inequality,
conditional on actual admission. A reduced-period admitted fold already
lowers primitive period. The complete ordinary-conditioned supplier is equivalent
to L526 by leastness and vacuity, not a certified weaker keystone.

The raw fold, single monomial move and canonical source-height labeling
fail at the precise conditions above. Their weighted, full-label or
complete-lap repairs pass the stated first tests. None of these finite
failures is an obstruction to the full ordinary supplier. The next
mathematical input would be an existence or label-exchange argument
using the actual-source quotient and all local image equations at
once. No such argument is established here. The
[[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/_index|exact executable evidence]]
retains every stated witness and finite search scope.
