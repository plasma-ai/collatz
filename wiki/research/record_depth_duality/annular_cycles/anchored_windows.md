---
name: research/record_depth_duality/annular_cycles/anchored_windows
desc: |
  An exact signed-cut supplier for anchored annular termination, complete
  finite native cylinders, zero-growth plateaus and first-disagreement
  normal forms. Its all-scale original-input estimate remains open.
tags: []
sources: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# research/record_depth_duality/annular_cycles/anchored_windows

***

Use A(d)=2d/3 on 3Z and B(d)=floor((4d+1)/3). For an even
minimum m, F_m chooses B below 3m/2 and guarded A above. The
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|balanced-cycle order theorem]]
places a nonconstant primitive circularly balanced cycle of period p>1
in [m,2m), with its own even minimum m. Consequently proving that
the F_m path **from m** dies for every even m>=4 suffices to exclude
such cycles above the small exceptions. This is a sufficient route to
L7967, not an equivalence with it, all-annulus acyclicity or L529.
The B fixed point 1 and the F_2 cycle 2,3 are separate.

Put L=log2(3), s_0=0, s_j=ceil(jL) for j>=1,
c_j=s_(j+1)-s_j and r_j=2^s_j/3^j. Write A for exponent 1,
B for exponent 2. The anchored driver c begins BBABA.
[[theory/models_computation/L7968_anchored_cut_windows/_index|L7968]]
proves an exact exceptional window for the code to disagree with F_m:

    3^j d_j=2^s_j m+N_j,
    |N_j|<=E_j,
    h_j=2E_j/|2^(s_j+1)-3^(j+1)|,
    m<=h_j<360(j+1)^(143/10).

The last bound uses L328 under its source qualification. The exact
inequality does not. The all-index signed-cut statement is open:
for every native prefix from an even m>=4 with m<=h_j, the sign
of (2^(s_j+1)-3^(j+1))m+2N_j must give the pure cut, retaining
the A assignment at equality. Full agreement would force an infinite
anchored path to have the irrational nonperiodic code c in a finite
deterministic annulus, a contradiction.

## Exact source cylinders and finite coverage

The [[theory/models_computation/L7968_anchored_cut_windows/_proof|cylinder construction]]
retains each original class m=rho+3^j h and its actual image
v+2^s_j h. It prunes only when no even member at least 4 lies
below the declared original-input ceiling. This gives a complete
census through 4,000,000,000 with at most 531441 simultaneous rows.
It is cross-checked against direct iteration through 20000 at every
length through 18. The resulting least even survivors L_c(k) include:

| k | L_c(k) |
|---|---:|
| 1,2 | 4 |
| 5 | 32 |
| 12 | 532 |
| 19 | 2492 |
| 20 | 14518 |
| 24 | 17010 |
| 25 | 102700 |
| 31 | 458406 |
| 32 through 36 | 9452106 |
| 37,38 | 50154108 |
| 39 through 60 | 68132050 |

There is no survivor at length 61 below the declared ceiling. This
last fact is a lower bound, not an exact value of L_c(61). Whenever
a survivor is found, it is the global minimum since all smaller even
inputs are covered. The witness 68132050 has states
d_41=68917534, d_53=135979857, d_60=127337333, then fails A.
Thus a strictly positive charge at every consecutive convergent scale
is false: L_c(41)=L_c(53). No eventual or cumulative growth law is
refuted by this plateau.

For all even m>=4, cut agreement holds at indices 0<=j<200. The
rational windows cover every parameter; the only surviving window
candidates are m=8,12 at j=4, and both give the correct cut.
The [[research/record_depth_duality/evidence/_index|checker]]
recomputes the thresholds and these two native paths. This certificate
does not establish the all-index statement.

There is also a convergent-interval supplier. If q,q_next are consecutive
denominators, L7968's rigidity says that m>=2q^2 forces code
agreement for every k<q. Exclusion of a native c-prefix of length
q-1 for every even m in [2q^2,2q_next^2), at every sufficiently
late scale, plus the finite base check, would terminate every anchored
path. The prefix census certifies these intervals for
q=41,53,306,665,15601, and direct iteration excludes the base m<3362.
The uniform family of interval exclusions remains open.

An eventual floor L_c(j)>360(j+1)^(143/10), together with all
remaining initial signed-cut checks, is another sufficient input.
Neither density of the native classes nor their number proves that
floor for the prescribed small source.

## First wrong-cut normal forms

Suppose index j is the first disagreement. The correction satisfies
|d_j-m r_j|<2j/3.

If c_j=B but the true cut selects a successful A, then
d_j>=3m/2 and 3 divides d_j. Since m is even,

    d_j=3m/2+3h,  0<=h<2j/9,
    F_m(d_j)=m+2h.

If the A guard fails, the anchored path dies immediately. If c_j=A
but the true cut selects B, then

    d_j=3m/2-r,  1<=r<2j/3,
    F_m(d_j)=2m-B(r),  B(r)<8j/9+1/3.

The identity in the second line uses that B is odd on integers and
the cut 3m/2 is an integral multiple of three. These formulas locate
a return close to a boundary. They do not prove a descent independent
of m. In particular h=0 may describe an actual return to m; it
cannot be discarded as a contradiction.

## Why a small pair gap is insufficient

[[theory/models_computation/L7969_common_cut_pair_survival/_index|L7969]]
constructs arbitrarily long finite pairs that share the original cut
and every native guard while their separation stays in {2,3}. The
source can be arbitrarily large. Therefore the boundary normal forms
cannot be followed by a universal lifetime bound depending only on the
new pair gap. This does not refute the cut route: its distinguishing
constraint is the original window m<=h_j.

The tested replacement is the
[[research/record_depth_duality/annular_cycles/relative_paths|three-point relation]]
composed through the
[[research/record_depth_duality/annular_cycles/characteristic_composition|correct characteristic blocks]].
The unresolved step is a size-dependent bound strong enough to exclude
native prefixes from the original exceptional window at all scales.
Individual block cycles and zero lifts must be allowed. A uniform
three-point logarithmic lifetime would supply the generic gap bound;
even an effective anchored bound C M^eta with 0<eta<10/143
would reduce this cut question to finitely many initial checks. The
conditional implication and its remaining finite obligation are stated
on the three-point page. Long returns, wide-path coverage and FAST
remain separate gaps.
