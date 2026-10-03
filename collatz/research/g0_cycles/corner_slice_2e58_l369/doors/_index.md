---
name: research/g0_cycles/corner_slice_2e58_l369/doors
desc: |
  Open extensions of L369: complete coverage at 2^60 and exclusion
  through the closing ceiling. The exact finite-band firing implication,
  bounded-start threshold supplement, Haar versus finite-count distinction,
  and endpoint-based census specify what the two extensions still need.
tags: []
sources: []
created: 2026-07-23T18:04:40Z
updated: 2026-09-17T07:36:54Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors

[[research/g0_cycles/corner_slice_2e58_l369/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|full_window/]]: Open full-window program: 563389222690813436909 first-order
candidates up to the conditional closing endpoint, whose height above
the cell floor lies between 2^72 and 2^73. L718 counts exact depth-two
certificate firing in one finite band; L719 supplies a bounded-start
threshold. Complete coverage, the residual, and a justified cost at
full-window scale remain open.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|rung_2e60/]]: Door (open): extend the corner-cell exclusion from 2^58 to 2^60.
The census is certified (47,934,314,122 candidates), but the
reported gap has no retained exact endpoints or checked remainder
coverage. Completion needs those records or certificates for the
portion beyond L369. The retained finite products cover the 2^50,
2^54 and 2^55 slices, all inside L369's held 2^58 interval; the
whole-rung census ratio is not a measured runtime.

***

The 2^60 rung needs complete certificate coverage. The larger window also
needs a justified way to exclude its residual; its relevance to m = 92
retains the window theorems' stated hypotheses.
Read the linked door summaries with the distinctions established below:
the closing ceiling is an absolute x-coordinate, a census ratio does not
measure the remaining scan time, and a Haar pass mass requires a separate
finite endpoint count.

## Exact firing before density

The
[[research/g0_cycles/corner_slice_2e58_l369/_index|program composition]]
uses the rational floor `F=(3^K-2^K)/Delta`, `N=3^K-2^K`, `q=2/3`, and
`b_r=floor(F(1+q^r))`. In band `(b_(r+1),b_r]`, a first-order candidate
satisfies `x=-1 mod 2^(r+1)`. Use the notation of
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620's
repaired, author-recorded statement]]: crossings `(j_i,delta_i)`,
`D_i=sum_(t<=i) delta_t`, `E_i=j_i-r`, and

    alpha_nu = sum_(i<=nu) 2^D_(i-1) (2^delta_i-1) q^E_i,
    beta_nu = 2^D_nu-1,
    P_nu = sum_(i<=nu) 2^D_(i-1) (2^delta_i-1) G(j_i),
    G(j) = 2^j 3^(K-j)-2^K.

Here `D_0=0`. For a hypothesized cycle at the cell, L2 and L369 give the
excess `R(x)=Delta*x-N=S(w)-N`. Band membership gives `R(x)<=N*q^r`.
Grouping the nonnegative terms of the crossing expansion, for a proper
crossing prefix `j_nu<K`, gives `P_nu<=R(x)`. Direct expansion yields

    P_nu-N*q^r
      = 2^K ((3/2)^(K-r)(alpha_nu-1)-(beta_nu-q^r)).

The sufficient threshold event is

    H_nu = {(3/2)^(K-r) >= (2^D_nu-1)3^E_nu}.

For `1<=r<K`, H_nu itself implies `j_nu<K`: otherwise
`E_nu>=K-r`, while `beta_nu>=1` makes its right side exceed
`(3/2)^(K-r)`. Thus the prefix used in the implication is legal.
If `alpha_nu>1`, its denominator divides `3^E_nu`, and consequently
`alpha_nu-1>=3^(-E_nu)`. On H_nu this gives

    (3/2)^(K-r)(alpha_nu-1) >= beta_nu > beta_nu-q^r,
    P_nu > N*q^r >= R(x) >= P_nu,

a contradiction. This is the precise finite-band implication of L620(B).
The event `{alpha_nu>1} intersect H_nu` is one specified sufficient rule;
it is not the collection of every possible DIP or BUDGET exclusion.

Under L620(C)'s provisional Haar law put

    sigma_nu = Pr(alpha_nu<=1),
    tau_nu = Pr(alpha_nu<=1 or H_nu fails).

Then

    tau_nu-sigma_nu = Pr(alpha_nu>1 and H_nu fails) >= 0.

This rule's Haar firing mass is `1-tau_nu`; `1-sigma_nu` is only its
alpha-test upper bound. Crossing depth does not bound E_nu or D_nu over
the full Haar phase space. For actual window integers, the alpha-only test
described by the
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|full_window
door]] is justified by the following bounded-start proof whenever its
position condition holds, in particular through crossing depth 85. This
additional argument supplies the finite-domain simplification; repaired
L620(B) alone does not dispense with H_nu. The Haar interpretation still
uses `1-tau_nu`, and a finite-band fraction still needs exact endpoint
counts. No unqualified identification of these quantities is justified.

## A bounded-start supplement

[[theory/g0_cycles/L719_bounded_start_position_threshold/_index|L719
retains the following position threshold and its conditional consequences]]
with an elementary author-recorded proof. Suppose `1<=r<=200`, x is a positive odd first-order
candidate with `x<2^75`, and `nu>=1`. Then H_nu holds at every actual
crossing position satisfying

    6 j_nu + 150 <= K-r.

No cycle hypothesis is needed. This position condition holds uniformly
for `1<=nu<=85`; the depth bound is a corollary, not a limit on the
position-form implication. The size bound includes all integers in these
bands: `b_1=18725002818488368762169<2^75`.

To prove this, let y_j be the actual odd orbit, with total exponent c_j
through j odd steps. Each step satisfies

    y_(j+1)+1 <= (3/2)(y_j+1),
    2^a_(j+1) y_(j+1) = 3y_j+1 <= 4y_j.

Since `y_j>=1` and `x+1<=2^75`, iteration gives

    y_j+1 <= (3/2)^j 2^75,
    2^c_j y_j <= 4^j x < 2^(2j+75),
    c_j-j < j+75.

At a crossing, `D_nu=c_(j_nu)-j_nu<j_nu+75` and
`E_nu=j_nu-r<=j_nu`. Consequently the position condition gives

    (2^D_nu-1)3^E_nu < 2^(3 j_nu+75)
      <= 2^((K-r)/2) < (3/2)^(K-r),

where the last inequality uses `2<(3/2)^2`. This proves H_nu, including
at equality in the position condition, and hence makes the prefix proper.
In this domain `P_nu>N*q^r` is equivalent to `alpha_nu>1`: the reverse
direction follows from the displacement identity and `beta_nu-q^r>0`.
Neither direction asserts that the alpha test finds every exclusion, or
that every candidate passes it.

To obtain the uniform depth corollary, use the ones-run bound.
The ones-run identity gives `j_1=v_2(x+1)<=75` and, after a crossing,
`j_(i+1)=j_i+v_2(y_(j_i)+1)`. From `3^5<2^8` it follows that
`v_2(y_j+1)<=75+3j/5`; hence

    j_nu <= U_nu := 125((8/5)^nu-1).

At depth 85 the exact rational computation gives

    J = ceil(U_85) = 27996809277222552507,
    6J+150 = 167980855663335315192
           < K-200 = 205632218873398596056.

Thus all crossings through depth 85 satisfy the position condition.
Deeper cuts can use that condition directly, with a bound on their actual
crossing positions.

For example, suppose a phase residue cylinder modulo `2^ell` fixes the
entire profile: g, all delta_i with `i<=nu`, and all h_i with `i<nu`.
Under L620(C), that
profile event has mass `2^(-E_nu-D_nu)`. Since it contains the cylinder
of mass `2^-ell`, `E_nu+D_nu<=ell`, hence `j_nu<=r+ell`.
This gives a sufficient finite-domain position bound conditional on that
provisional law and the stated cylinder property. At `r=20`, an actual
such cylinder with `ell<=644` has `j_nu<=664` and satisfies the guard
because `6*664+150=4134<K-20`, irrespective of whether nu exceeds 85.
The door's estimated
`ell` near 644 at depth near 147 does not itself exhibit a family with
this uniform modulus bound: its measured per-crossing description cost
does not prove the required cylinder property or a maximum position.

The distinction between sigma and tau can also be numerically small
without disappearing. Conditional on L620(C), both D_nu and E_nu are sums
of nu independent geometric variables with masses `Pr(k)=2^-k`, `k>=1`.
Thus their `(3/2)` moments equal `3^nu`. Put `M=K-r` and `t=floor(M/8)`.
Failure of H_nu forces `D_nu+2E_nu>M/2`, hence `D_nu>M/4` or
`E_nu>M/8`. Markov's inequality and `(2/3)^2<1/2` give

    0 <= tau_nu-sigma_nu <= Pr(H_nu fails)
      <= 2*3^nu*(2/3)^t
      < 2^(1+2nu-floor(t/2)) < 2^(-10^18)

for the same `r<=200`, `nu<=85`. This is a bound on a Haar probability,
using a provisional phase law. It does not control endpoint errors in a
finite interval and is not a replacement for that calculation.

## What a finite-cylinder count must supply

For a finite, disjoint family of passing phase cylinders, write the x
residue of cylinder c as `a_c mod M_c`, and prove its forced crossing
profile and sufficient threshold. Its exact count in `(l,u]` is
`floor((u-a_c)/M_c)-floor((l-a_c)/M_c)`. Sum these counts, with no overlaps,
to obtain an actual number of excluded integers. A cylinder with
`M_c>u-l` can still contain one integer; such cylinders cannot be thrown
away because of their modulus.

For comparison with Haar measure, write `x=2^(r+1)v-1`. The band gives
a consecutive interval of exactly N_r integer phases v. A cylinder of
phase modulus m_c has count differing from `N_r/m_c` by less than one.
Thus a disjoint family of C residue cylinders has total discrepancy at most
C from its Haar prediction. An infinite passing event needs a finite
truncation and a treatment of the omitted cylinders. Small omitted Haar
mass alone need not bound the number of omitted integers in this particular
finite interval.

The
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/two_crossing_band_kill|forty-cylinder
worked instance]] records a finite r=20 count of 171,492,287,507 exclusions
among 537,027,836,109 first-order candidates, with periodic phase density
`327/1024`. Its explicit `K-r>=13` rational margins supply the exclusion
argument. They must not be discarded merely by citing the old universal
alpha-only sentence. The separate bounded-start argument above is another
way to justify sufficient firing for actual integers in its smaller domain.
The instance's finite ratio and its periodic density are distinct numbers.
Their discrepancy is explicit:

    171492287507 - (327/1024)*537027836109 = -475/1024.

The finite count can be replayed without inspecting those candidate orbits.
For each of its allowed triples `(g,d,h)`, the phase cylinder is

    v = 2^g (3^(r+1+g))^(-1) (1+2^d(2^h-1)) mod 2^(g+d+h+1),

where the inverse is taken modulo `2^(d+h+1)` before multiplication by
`2^g`. This congruence forces the exact valuations g, d and h. Distinct
triples give disjoint cylinders. The ten triples in the four rows refine
to the recorded forty cylinders; counting either representation gives the
same finite total and periodic density. The replay below uses the ten
triples and also checks the four worst-case rational margins.

The displayed `1-sigma_2=0.842783351673594...` from L620 is a Haar alpha
pass mass, not an established finite r=20 kill fraction; consequently an
unqualified comparison with what depth two "actually kills" is unwarranted.
Because alpha increases with crossing depth, the additional Haar alpha-pass
mass at depth two is `sigma_1-sigma_2`. The periodic comparison relevant to
the worked family's first-test survivors is therefore
`(327/1024)/(sigma_1-sigma_2)`. It is a comparison of phase masses, not a
finite-band coverage percentage.

A passing family can exclude part of a band above L369's slice. Excluding
the entire band requires an empty residual or further sound certificates
covering it. A uniform positive surviving fraction, if proved with finite
endpoint errors controlled, preserves the order of census growth. Haar
probabilities or measured description costs alone do not prove such a
finite-count premise or rule out every class-tree algorithm.

## Height, population, and remaining scale

[[theory/g0_cycles/L230_w92_closing_price/_index|L230's exact closing
ceiling]] is the absolute integer `X*=17233559145553948757361`, not a
height above F. Its role in closing m = 92 carries L230's stated
C2/C7/C8 and L183 hypotheses. At this endpoint,

    5998557454460927500059 < X*-F < 5998557454460927500060,
    2^72 < X*-F < 2^73.

Thus a description of `2^73.9` as the height above the rational cell floor
confuses the absolute ceiling with the residual height. Using this exact
endpoint, rather than a truncated closing-price ratio, the band and
zero-run censuses both give

    #{first-order candidates in (F,X*]} = 563389222690813436909,
    #{odd integers in (F,X*]} = 2999278727230463750030.

These are counts, with no orbit scan. The candidate-count ratio to L369's
1,042,488,102 candidates lies strictly between `5*10^11` and `6*10^11`.
That is the sense in which there is a large enumeration gap. It is not a
height ratio or a measured runtime multiplier. Likewise the finite ratio
`47934314122/1042488102` at the `2^60` rung is one actual census ratio;
the power-law scale `4^(log_(3/2) 3)` discussed in L620 is not an exact
ratio at every finite rung. The band law has integer endpoints and a
discrete band position that cannot be suppressed in an exact count.

The following arithmetic replay can be saved as `corner_replay.py` and run
with `uv run --no-sync python corner_replay.py` from the repository root.
It rebuilds the floor sandwich and band edges and checks the numeric
inputs to these comparisons. It performs counts and threshold checks,
not a kill scan.

```python
import importlib.util
from fractions import Fraction

path = "collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/util/corner_kernel.py"
spec = importlib.util.spec_from_file_location("corner_kernel", path)
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)
lo, hi, _, _ = ck.t_sandwich()
edges = ck.certified_edges(lo, hi, 200, 84)
f = lo >> 400
for z in range(1, 201):
    den = 3**z * (2**90 + 1)
    num = lo * (den + 2**(z + 90))
    if -(-num // (den * 2**400)) != edges[z] + 1:
        raise ArithmeticError("keep threshold / band mismatch")
top = 17233559145553948757361
count, odd = ck.band_census(edges, f, top, 200)
zcount, _ = ck.zrun_census(lo, f, top)
if count != zcount or count != 563389222690813436909:
    raise ArithmeticError("candidate count mismatch")
if odd != (top-f)//2 or odd != 2999278727230463750030:
    raise ArithmeticError("odd-integer partition mismatch")
if not (2**72 < top-f-1 < top-f < 2**73):
    raise ArithmeticError("height bracket mismatch")
u = 125 * (Fraction(8, 5)**85 - 1)
j = -(-u.numerator // u.denominator)
if j != 27996809277222552507 or 6*j+150 >= ck.K-200:
    raise ArithmeticError("bounded-start threshold margin failed")
if ((ck.K-200)//8)//2 - 171 <= 10**18:
    raise ArithmeticError("Haar tail exponent margin failed")
# Replay the existing forty-cylinder example through its ten coarser cylinders.
band_lo, band_hi = edges[21], edges[20]
population = (band_hi+1)//2**21 - (band_lo+1)//2**21
excluded, density = 0, Fraction(0)
for g, d, hmax in [(0, 1, 3), (1, 1, 1), (2, 2, 5), (3, 2, 1)]:
    for h in range(1, hmax+1):
        phase_mod = 2**(g+d+h+1)
        phase = (2**g * pow(3**(21+g), -1, 2**(d+h+1))
                 * (1+2**d*(2**h-1))) % phase_mod
        residue, modulus = 2**21*phase-1, 2**21*phase_mod
        excluded += (band_hi-residue)//modulus - (band_lo-residue)//modulus
        density += Fraction(1, phase_mod)
    q = Fraction(2, 3)
    alpha = (2**d-1)*q**(g+1) + 2**d*q**(g+1+hmax)
    if Fraction(3, 2)**13*(alpha-1) <= 2**(d+1)-1:
        raise ArithmeticError("worked-family threshold margin failed")
if (excluded, population, density) != (171492287507, 537027836109, Fraction(327, 1024)):
    raise ArithmeticError("worked-family count mismatch")
if excluded-density*population != Fraction(-475, 1024):
    raise ArithmeticError("worked-family endpoint discrepancy mismatch")
print(count, odd, j)
```

The open obligations remain a complete `2^60` coverage certificate; a
finite-cylinder passing count and treatment of its residual for any claimed
band exclusion; and a mechanism with justified scope and cost for the
remaining window. Two examiner reports have read L620's repaired whole
statement — the focused L620(B) assessment as of 2026-09-12T01:20:11Z and
the whole-statement examination as of 2026-09-12T05:41:45Z, both retained
under L620's `evidence/verify/` — and neither is an accepted grade; L620
stays tier 0. None of these obligations is discharged by the product
identity's kernel encoding or by a Haar pass probability.
