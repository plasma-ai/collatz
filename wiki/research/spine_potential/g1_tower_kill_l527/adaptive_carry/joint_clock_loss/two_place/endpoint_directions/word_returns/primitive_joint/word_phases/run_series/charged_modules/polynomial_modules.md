---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/polynomial_modules
desc: "Exact-ratio annihilation loses the source; defect masks and fully repriced integer combinations give finite gains with an unresolved cofinal supplier."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/polynomial_modules

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

Let r_j>=1 be the consecutive odd-run lengths of a toll-one (TO) word, sigma_j=sum_(h<=j)r_h, and M the one original bank. For its normalized kernel,

    v_j(M)=(3^sigma_j M+tau_j)/2^sigma_j,
    tau_j=3^r_j tau_(j-1)+2^(j+sigma_j-r_0),
    v_j=(3/2)^r_j v_(j-1)+2^(j-r_0), v_(-1)=M.

An invertible rational row/column operation depending on the word but
not M changes its determinant by a nonzero rational scalar only. After
clearing denominators and dividing the full coefficient gcd, the
primitive polynomial is unchanged up to sign. This can expose content,
but cannot improve its already exact primitive margin.

An entrywise exact-ratio operation instead gives

    v_j-(3/2)^r_j v_(j-1)=2^(j-r_0).

It removes M. The consecutive Hankel matrix on the right has rank one;
a second difference with multiplier 2 annihilates it. On complete raw
words the difference is 2^(N_(j-1)-S_j)A_(j-1), still source-independent,
even when its Hankel rank exceeds one. This is the precise lost input.

### Defect extraction

For r_j=b_j+e_j, b_j=d+j, e_j in {0,1}, q=3/2,

    v_(j+1)-q^b_(j+1)v_j-2^(j+1-r_0)
      =q^b_(j+1)(q^e_(j+1)-1)v_j.

This extracts e=1. Using b_(j+1)+1 instead extracts e=0 with the
opposite sign. The nonzero factor is q^b_(j+1)/2; in a Hankel section
it factors by row and column, and is removed by full primitive reduction.
For a row phase assignment eta, the new determinant is

    D_eta(M)=det[1_(e_(i+j+1)=eta_i) v_(i+j)(M)].          (10)

It is not a row operation on the old matrix. Row multilinearity recovers
the original raw determinant by summing over all masks, but their separate
primitive contents differ. Every original prefix letter is inside v,
including positions at which a matrix entry is set to zero.

For other schedules the same explicit parity mask still defines a valid
source polynomial; only the annihilator interpretation above requires
binary ladder errors. Square-root words are not claimed to be ladders.

Clear row i by 2^sigma_(i+n-1), interpolate exactly, and divide the
complete coefficient gcd to obtain P_eta. The full source modulus is
K=N_(2n-1)+1, through the final kernel value and its prescribed next
depth; its least positive odd residue rho is computed by elimination.
Recompute exactly

    nu(P)=min_k v2(Delta^k[P(rho+2^K t)] at t=0),
    H(P)=sum absolute coefficients.

If P(M)!=0 and e=degree(P)>0, integrality gives

    log2 M >= [nu(P)-log2 H(P)]/e.                        (11)

The finite nonvanishing test requires a nonzero constant term and one
sign for every nonzero coefficient of P(rho+Z). This proves nonvanishing
on the entire positive source class, since M>=rho. Coefficient positivity
of P itself is recorded separately. A one-sign test without the constant
term condition is never accepted.

The first isolated-mask test has 868 rows: all masks at n=3,4,5,6,
and four specified masks at n=8 on seven schedules. Typical irregular
isolated margins remain negative. The common-divisor construction below is a further repair.

## Common-divisor combinations

For one source class, include the primitive masked polynomials and the
unmasked polynomial. Let V=max_b nu(P_b), and construct

    M_V=span_Z{2^(V-nu(P_b))P_b}.                         (12)

Every element is divisible by 2^V on the SAME source class. Compute an
integer basis by Hermite normal form, reduce by LLL, and test basis
vectors and pairwise sums/differences. Each output is divided by its
full coefficient gcd, then nu and H are recomputed from scratch.
The original V is NOT kept for free after primitive reduction.
Integer transformation identities are checked where retained; every
candidate's divisor is independently recomputed by Newton coefficients.
LLL is only a selector, with no approximation guarantee used in (11).

The initial n=6 module improves the Thue--Morse error margin from
-4.319 to 38.448 bits per degree and the square-root margin from
-2.622 to 26.524. The stronger test retains ALL 2^n masks at n=8,10:

| schedule | n | original margin/degree | module margin/degree |
|---|---:|---:|---:|
| ladder + Thue--Morse error | 8 | -12.631 | 61.710 |
| ladder + Thue--Morse error | 10 | -24.189 | 79.186 |
| ladder + irrational mechanical error | 8 | -7.532 | 57.902 |
| ladder + irrational mechanical error | 10 | -21.605 | 81.477 |
| 4+floor(sqrt(j)) | 8 | -5.769 | 27.135 |
| 4+floor(sqrt(j)) | 10 | -11.984 | 37.968 |
| fixed increments {0,2} | 8 | -9.774 | 50.646 |
| fixed increments {0,2} | 10 | -20.691 | 67.653 |

All eight selected outputs have the source-class nonvanishing certificate.
The mechanical error uses integer square roots of 2j^2, not rounded
irrational arithmetic. The n=8 Thue--Morse pool also contains an
all-positive-coefficient certificate with margin 51.477. At n=10 the
tested basis/pair pool finds no such stronger certificate for the first
three schedules; this does not prove their positive cones empty.

These tests defeat an extrapolation from the negative margin of one
determinant to all fully paid combinations of its phase components.
They do not prove a limiting estimate or an infinite integer realizer.
The eight least source residues have 110 to 295 bits; every bound is
below the actual finite source size.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/source_lattices|The exact ambient lattice and endpoint-only comparison]] show why these finite gains do not constitute a new actual-word estimate. In particular, the endpoint-only linear control exceeds all eight displayed nonlinear module bounds. The structural repair in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/structural_valuation|the joint-clock valuation construction]] keeps a word-dependent bound before choosing primitive outputs.
