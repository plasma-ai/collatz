---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_boundary
title: "Late boundary endpoints and joint cut selection"
desc: "Signed-shadow backtracking and exact endpoint compilation isolate the missing original-priced cut-and-carry supplier."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T11:50:14Z
---

# Late boundary endpoints and joint cut selection

***

The target remains convergence of every ordinary positive integer under
shortcut 3x+1. A canonical rank R is even, positive and 3-free, with head
R-1. The useful construction is a merger with a smaller canonical head,
with both clocks and the price always measured from the same original.

## Complete argument and the missing construction

1. **[GAP 1 proved: representation.]** For odd n write
   n+1=2^i*3^v*w, i>=1 and gcd(w,6)=1. The canonical head
   2^(i+v)*w-1 reaches n in v odd steps. Initial even steps can be
   stripped. Thus convergence of canonical heads suffices for the target.
2. **[GAP 2 proved: consumer.]** If each canonical R>2 has a canonical
   Q<R and finite clocks t,l with T^t(R-1)=T^l(Q-1), strong induction
   on R from head 1 proves convergence of all positive integers.
3. **[GAP 3 open: supplier.]** Construct that merger for every R.
   Conversely convergence gives the choice Q=2 and a common future 1,
   so this full supplier is equivalent to Collatz, not a weaker keystone.
   The tool is the exact incoming-word decoder coupled to selection of
   an actual source cut and its full signed carry.
4. **[GAP 4 proved: decoder.]** Use E(H)=2H-1 and O(H)=2H/3, the
   latter only with the whole divisor. For coefficients (u,b,d), E sends
   them to (2u,2b+d,d), and O to (2u,2b,3d). The endpoint is
   (uH-b)/d. Keep every partial O run, positivity, evenness, 3-freeness,
   both head clocks and the strict original price Q<R.
5. **[GAP 5 partial: terminal guards.]** The guarded long-donor
   certificates pay their full stated cylinders. They do not supply
   all-input guard occurrence. [[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_index|L11115 supplies a complete paying long-donor calibration]].
6. **[GAP 6 conditional: covered waiting.]** A covered companion has a
   finite remaining hitting clock. Continuing it consumes that clock;
   switching to a strictly smaller covered companion decreases the
   lexicographic pair of rank and remaining clock. Coverage and such
   switches on the other branches remain open. Resetting an exhausted
   clock after selecting another companion is not justified.
7. **[GAP 7 open: assembly.]** Every actual original must pay, continue
   covered waiting or make a cheaper covered switch. The bounded decoder
   below supplies a finite decision at a chosen cut and excess, not the
   selection rule needed to assemble the whole argument.
8. **[GAP 8 open: restricted survivors.]** Ordinary positive infinite
   words in each of {1101110,1110110}, {110,101} and
   {11110111000,11110110100} remain to be excluded. Finite surviving
   lifts and 2-adic cylinders do not establish ordinary survival or
   exclusion. [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|The block-survivor account records their distinct exact obligations]].

## A fixed hard input and what the reduction changes

Let D=3^23, C0=452462283127, N=181549864782+188286357654*j and
A=2N/3+2, with n=(2^(N+36)-C0)/D and R=n+1. The fixed value is

    j=1459496671757834122103436258709470307111638647474261862182822545006511862668855.

The source is an ordinary positive integer; its complete entrance reaches
y=3^A-10 at head clock N+36, and 2^(N-3)<R<2^N. All negative
computations here retain this one j and its actual unit. The separate j=25
payer is calibration only.
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 pays this original]]
with the power head 2^(A+63) at post-exit cut 1165, beyond the cuts
s<=1024 treated below. The exclusions below therefore do not make it an
unpaid source.

[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_index|L11641 supplies an all-sign backtracking obstruction]].
At any actual cut s<=1024, write T^s(y)+1=(3^(A+a_s)+B_s)/2^s.
Any originally affordable inverse word with at most
A+a_s+floor(A/200) odd letters must begin by reversing the entire actual
s-letter prefix. The sign of B_s is not a loophole: B_s first becomes
positive at 473. A positive integer shadow gives an all-word lower price;
negative shadows have a comparable bound away from the critical cycle.
All even counts and partial O runs are included.

Zero carry would give a sufficient construction: after clearing the cut's
dyadic denominator, H=3^F would yield canonical Q=2^F<R. Its deciding
test fails on these cuts. For any residual word with last E at position j,
v2(b)=ell-j<ell, so a nonzero integer shadow cannot become zero even
past its ordinary reserve. The complete 8196-template panel, including
center 1, has only the original critical center 10 at shift 0. This closes
the zero-carry repair at the stated cuts, not every later construction.

[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642 supplies the complete finite first-departure decoder]].
At odd excess e the enormous critical wait reduces to O(e) departure
roots and O(e) remaining letters. For transient ordinary anchors 14 and 20,
distinctness yields a bounded endpoint set. If m=9 or20 is the respective
ancestor minimum, then after p odd and q even inverse letters,

    a-1 <= (a0-1)*2^(p+q)*K(m,q)/3^p,
    K(m,q)=product_(b=m)^(m+q-1) (2b-1)/(2b-2),
    K(m,q)^2 <= (2m+2q-3)/(2m-3).

Every possible endpoint at the f-th O can therefore be tested by its
unique ordinary forward path. Beyond that boundary the shadow is no
longer required to be an ordinary integer. The remaining search uses the
full actual ternary unit and exact signed original price.

| Excess | Roots | Ordinary endpoint tests | Eligible endpoints | Carry states | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| 12 | 119 | 507 | 6 | 78 | No payer |
| 24 | 285 | 125195 | 481 | 3574 | No payer |
| 32 | 395 | 4372898 | 9280 | 67224 | No payer |

These are complete finite decisions on the fixed input, recomputed by the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/_index|shared exact evidence]].
Combining L11641 and L11642 gives **no canonical payer at any actual cut
0<=s<=1024 with total inverse odd count at most A+a_s+32**. The
comparison remains against R. This is not divergence, unbounded excess
exclusion or an all-cut result.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/boundary_repairs|scoped repair account]] also retains the complete short-phase closure,
the one-E-block lift failure and the all-E exclusion for at most 64 O
letters at the boundary H0. The latter covers one subtree, not every
first departure at excess 64.

## Repairs, failure scope and next operation

A static once-only low-state correction and a prefix-dependent ancestry
correction are valid necessary bounds. The latter resolves its small
ordinary paths at M=128 and passes 8573 exact split checks. Some strict
improvements occur on branches already dead modulo 3, so they do not
constitute new carry constructions. The endpoint bound avoids depending
on that finite small-state table.

A bounded beam with all partial odd choices recovers the j=25 payer,
but finds none in its fixed-input boundary and first-exit searches.
That truncation is heuristic: its no-hit output excludes nothing. The
best boundary coefficient found is the exact reverse entrance returning
R, which is equality rather than payment. The candidate generator is
retained separately from the complete evidence.

A chosen early cut need not admit any smaller canonical donor even when
its source converges. At canonical R=4, head 3 has T(3)=5. The only
smaller canonical rank is 2, whose head 1 stays in {1,2}, so it never
reaches 5. At the later cut T^4(3)=2 a merger exists. This does not refute
a special fixed-cut assertion about the large original; it refutes
inferring that assertion merely from the unrestricted target.

The next construction must select **both** an actual cut and an ordinary
endpoint whose nonzero full carry pays R, or prove strict decrease of an
original-priced covered waiting quantity. Its first test must retain the
rank-four early-cut example, the exact large original and the known
paying guard. A replacement CRT source, free ternary tail, zero remainder
or reset clock cannot supply that missing implication. No joint selection
rule is established here.

## Integrality, controls and standing

Integrality enters in one fixed positive original, its forced parity word,
whole divisors, integer shadows only through reserve, distinct transient
ordinary ancestors and a final Q<R. Density, rational words and 2-adic
realizers do not supply these properties. The critical 3x-1 cycle is kept
as an exception; the 17-cycle survives the estimates. The 5x+1 inverse
identities differ. All four full known control cycles are replayed.

The results are author-recorded. The elementary infinite bounds and the
finite computational exclusions have different warrants; neither implies
an independent tier, a weaker keystone or a whole-target proof.
