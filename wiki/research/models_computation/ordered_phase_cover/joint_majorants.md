---
name: research/models_computation/ordered_phase_cover/joint_majorants
desc: Native return maps, exact norm and positive CRT certificates, support-spacing repairs and the unresolved anchored multi-bit estimate.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T14:25:53Z
---

# research/models_computation/ordered_phase_cover/joint_majorants

***

## Place in the complete argument

The [[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]]
requires a universal ordinary consumer, preserving the full word,
D=2^A-3^r, every cyclic numerator and one unit input. The results here
do not provide it. They decide two proposed shortcuts and construct a
positive quantity whose uniform bound would supply the native band
count. The nonzero-filter cost, arbitrary heights, actual successor
order, noncoprime words and strict ordinary descent remain open.
All new proofs and checks have author standing only.

## Return induction keeps the unresolved forcing

Selecting the phases x_i<3h in any complete positive profile produces
an exact return object. The [[theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_index|return composition theorem]]
keeps the original conductor and gives on an arc

    2^B x_next=3^tau x+c_arc.

The offsets carry the eliminated native steps. No invertible affine
intertwining, even phase-dependent, can turn k<r return branches into
k ordinary odd steps: its product of slopes would force r=k.
This rules out that specific ordinary-descent consumer, not every
possible nonlinear construction of a smaller cycle.

In the band, let t=A-r, r/2<t<r, and induce the rotation q->q+t
modulo r on [0,t). The return time is two for q<r-t and one
otherwise. Its new rank is q+(2t-r) modulo t. If s is the starting
binary level and u=x/2^s, the return equations are

    u_next=(3u+2^(-s))/4                         for tau=1,
    u_next=(9u+2+3*2^(-s))/8                    for tau=2.

For w=2u the offsets are 2 or 1, and 10 or 7, respectively.
Ordinary source parity also depends on s. The induced rotation is
not a native smaller (r,A) word with unit offset. At fixed native
valuation depth, grouping the series by these returns regroups the
same bits, coefficients and anchor. Exact increment-set comparisons
at q=1,s_0=0 give:

| cell | binary depths | free-bit counts | direct and induced cube sizes |
| --- | --- | --- | --- |
| (17,27) | 12,20 | 3,6 | 8,64 |
| (41,65) | 12,20,28 | 4,7,10 | 16,128,1024 |
| (306,485) | 12,20,28 | 4,7,10 | 16,128,1024 |

All these comparisons have forward depth less than r, so no repeated
rank bit is independently freed. A useful induction estimate would
need new control on the correlated return offsets. Regrouping alone
has no count saving.

## Norms: valid necessary condition and exact size failure

The [[theory/models_computation/ordered_phase_cover/L11025_full_conductor_norm_divisors/_index|norm divisibility theorem]]
gives a nonzero norm divisible by the original gcd, both for band
endpoint polynomials and for general coprime rank-field jump
polynomials. Its cyclic-boundary valuation includes the extra 1 in
max(m_(r-1)+1,m_0). Omitting it fails on (1,2,2), where the odd
norm is 1 but the incorrect upper bound is 1/8.

The complete three-interval band profile
J=[7,42) union [51,93) union [135,179) at (306,485) has
floor(|R_J|/D)=611504023. It retains all 306 distinct positive
rational phases and gcd(D,C_i)=1. Thus three intervals do not
uniformly force the norm below D. In this witness D does not divide
the norm, so the actual divisor filter is stronger than its size
shortcut. No ordinary nonterminal source is exhibited.

The finite norm replay covers all 35042 subsets in 36 coprime
positive cells with 2<=r<=18, r<A<2r and t-1<=12. It finds no
full-D divisor survivor. For r>=5,t<=12 it compares all 58 pairs
(cell,p|D); the resultant relaxes the specific native root in 15.
For example:

| (r,A,p) | subsets satisfying F_J(Y)=0 mod p | subsets with R_J=0 mod p |
| --- | --- | --- |
| (13,25,19) | 108 | 589 |
| (17,27,71) | 6 | 66 |
| (14,25,5897) | 0 | 6 |
| (10,19,17) | 15 | 17 |

This compares two necessary tests at one prime; it never replaces
the source's complete D with p. Keeping the specified root recovers
the original congruence and has no new uniform consumer here.
An ideal with norm D need not be prime when D is composite.

## A positive joint certificate at the original anchor

The [[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|positive CRT majorant]]
uses the native powers Q2=2^M>B and Q3=3^n>B, one common class
c=(q,s_0), and the original phase interval [L0,H0]=[h_lo,B]. Write
W=H0-L0>0, Q=Q2 Q3 and

    delta(z)=min_ell |2z-L0-H0+2Q ell|,
    E=sum_c sum_(f,g in F_c x G_c) 2W^2/(W^2+delta(CRT(f,g))^2).

Every joined ordinary integer contributes at least one, so
|J(r,A)|<=E and a primitive ordinary source has r<=E. Exact shell
counts N_j at thresholds T_j=min(Q,2^j W) give the rational upper bound

    U=2N_0+sum_(j>=1)2W^2(N_j-N_(j-1))/(W^2+T_(j-1)^2).

The first tests use every common class, the full endpoint moduli and
the literal native coefficients, with no independent rank choices:

| (r,A) | M,n | common classes | W | U, decimal display only |
| --- | --- | --- | --- | --- |
| (17,27) | 9,6 | 26 | 248 | 3.68675390358289 |
| (41,65) | 12,8 | 46 | 2009 | 2.14688915240141 |
| (306,485) | 18,12 | 80 | 167973 | 1.13249826322109 |
| (15601,24727) | 30,19 | 128 | 481073741 | 0.03771904471041 |

The checker decides U<r and the last U<1 with exact fractions.
Every zero-scale join is empty. These cells already lie within the
known finite band range; their exclusion is a construction test,
not an extension of the range or evidence for an asymptotic trend.

The coefficient-one mean shell estimate is already false at (17,27):
N_1=3, whereas the mean expression is 1536*497/(512*729)<3.
A discrepancy term is necessary. No uniform bound for it is supplied.

The kernel avoids an unjustified Fourier shortcut. Native binary
cubes consist of odd residues, so the nonzero parity frequency equals
minus their cardinality; global square-root decay at every nonzero
frequency is false. After separating forced and marginal frequencies,
a generic square-root substitution is still insufficient to prove the
sixteenth-root count. An insufficient upper bound is not a lower bound
on the actual absolute sum and is not a theorem excluding every
frequency-dependent majorant.

## Native arithmetic separates simple pairs but not all clusters

The [[theory/models_computation/ordered_phase_cover/L11028_native_support_spacing/_index|pure-prime spacing theorem]]
shows that if a pair differs in one bit at each end, with absolute
weights u=2^p/3^i and v=3^q/2^s, then its nonzero integer displacement
d satisfies Q<=d(d/u+1)(d/v+1). For bounded nonzero real weights this
is a cubic separation bound. It uses exact prime units, which the
L11023 perturbations change.

Both relative signs, every coefficient pair, and every common class
were tested at the native depths:

| (r,A) | signed class pairs | least balanced displacement | W |
| --- | --- | --- | --- |
| (17,27) | 418 | 2688 | 248 |
| (41,65) | 1526 | 57024 | 2009 |
| (306,485) | 6594 | 293827824 | 167973 |
| (15601,24727) | 29098 | 437659449163776 | 481073741 |

No tested one-bit displacement lies in W. This is not a uniform
theorem. Even applying a B^(2/3) spacing to all pairs, which is not
justified, would yield only O(B^(1/3)) points in a B-window.

The proposed extraction of such a pair from every nontrivial native
cluster is false. Choose in each cell one common class maximizing
|F_c||G_c| and sort its full CRT product. The largest translated
window of width W in that selected class is:

| (r,A) | q,s_0 | product size | cluster size | pair Hamming distances |
| --- | --- | --- | --- | --- |
| (41,65) | 39,0 | 1024 | 2 | (3,3) |
| (306,485) | 180,0 | 32768 | 3 | (4,7),(3,6),(5,3) |
| (15601,24727) | 9127,0 | 8388608 | 2 | (6,8) |

These are maxima for the selected class, not for every class together.
For the first row, the points 1230689 and 1232491 differ by 1802,
with masks (12,10) and (7,31). Both ends share q,s_0 and their bit
positions are disjoint, so the endpoint labels extend to one J.
The translated integers are not original anchored phases and need
not satisfy full conductor divisibility. They refute that strong
translation-independent extraction, not a large-cluster theorem at
the native anchor or the proposed uniform count.

The full-support repair retains U=sum epsilon_j u_j and
V=sum eta_k v_k. Their exact denominators are I=3^(max i_j) and
T=2^(max s_k), and g=2^(min p_j)3^(min q_k) divides d. It gives

    Q <= H d(d+R_U)(d+R_V),  H=IT/g,

where R_U,R_V are sums of absolute individual weights. Exact native
pairs in the clusters have:

| (r,A) | d | H |
| --- | --- | --- |
| (41,65) | 1802 | 8957952 |
| (306,485) | 39182 | 2579890176 |
| (306,485) | 145920 | 362797056 |
| (306,485) | 106738 | 278628139008 |
| (15601,24727) | 264345088 | 4874877920083968 |

The last term of each support cannot cancel its prime denominator;
this proves the inequality but also exposes the loss from wide
supports. A uniform bound on their span has not been shown.

Cardinality alone supplies no missing structure. The even-parity
subset of a binary E-cube has 2^(E-1) elements and no coordinate
edge. Also a_j=2N^2 j+j^2, 0<=j<N, has distinct unordered pair sums:
the sum modulo 2N^2 determines i^2+j^2, then i+j, then the pair.
There are N points in O(N^3) space and no nontrivial parallelogram.
The exact E=12 and N=64 tests are retained. These generic sets are
not claimed to be native. Likewise
[[theory/models_computation/ordered_phase_cover/L11029_separate_residue_counts/_index|the separate-residue countermodel]]
refutes only the count hypotheses that discard the native units.

## Remaining input and controls

The live next input is a uniform estimate of the original-anchor,
common-class native multi-bit shell counts, strong enough for E<r
on the residual cells, or for the explicit L11024 tail bound.
Alternatively, exact full native digit completion could reject every
candidate. The first-tested kernel remains unrefuted. One-bit
separation and generic count-to-structure arguments do not provide
the needed estimate; the arbitrary-support repair leaves H unpaid.

The [[research/models_computation/ordered_phase_cover/shell_envelopes|shell-envelope refinement]]
specifies the sufficient estimate N_c,j<=8(1+P_c(T_j+1)/Q) at the
original anchor. Its conditional implication to the explicit count
is proved, but the estimate remains open. Its 16-cell first test
also refutes monotonicity of U along consecutive upper convergents.
The declining four-row table is not an induction law.

This does not resolve the separate arbitrary-height and noncoprime
consumers. No strict smaller ordinary cycle has been constructed.
No weaker-keystone classification is established by independent
review. Full Collatz implies the cycle target, which alone leaves
divergence and the additional positive block languages unresolved;
the published implication reference is retained in the main sketch.

Ordinary integrality enters when one phase equals both native least
residues in its original height interval, and when D divides C_i.
Positive 3x+1 supplies the band representation and positive unit
anchor. The exact replay also reconstructs native 3x-1 cycles through
5 and 17, 5x+1 cycles through 13 and 17, the terminal cycle,
rational 19/5 and 5/7, and both complete long proper-denominator
words. Every cyclic numerator and the full D are retained; the
long words' original gcds stay 1 and 929. No rational phase is
rounded, no prime factor replaces D, and no generic inequality
is claimed to exclude those genuine controls.
