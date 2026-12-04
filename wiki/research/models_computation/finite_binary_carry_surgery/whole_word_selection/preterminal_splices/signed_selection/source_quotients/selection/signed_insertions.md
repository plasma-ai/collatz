---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/signed_insertions
title: "Signed whole-source insertions"
desc: "Full signed insertion certificates and source-scaled J/K counts preserve the unresolved ordinary unit selection gap."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:43:23Z
---

# Signed whole-source insertions

***

These are author-recorded arguments and exact finite checks. The target
remains L526; no universal unit selector or independent verification is claimed.
The [selection sketch](_index.md) specifies the least-maximum consumer and
the two open existence gaps. The [cofactor analysis](cofactor_selection.md)
separates the extra factor from the original full-divisor zero condition.

Let T_d(x)=(3x+d)/2 at odd integers and x/2 at even integers, with positive
odd d. For a temporal word w of type (p,k), write Q=2^p, A=3^k, D=Q-A>0,
and F_w(x)=(Ax+dS_w)/Q. A native cycle has x_i=dS_i/D. The unit premise
is D|S_i, not merely D|dS_i. Let M be its complete maximum.
The size bound M<Q used below is the qualified input from
[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]],
including its L328 interface; it also holds for its rational unit inputs
and is not itself the integrality step.
The signed proper-arc decoder and canonical seed cost are supplied by
[[theory/models_computation/L9606_signed_splice_normal_form/_index|L9606]] and
[[theory/models_computation/L9605_terminal_word_completion/_index|L9605]].
The [local evidence](evidence/_index.md) recomputes all specified fixtures.

## Signed retained runs

Let C and C' be two ordinary cycles of the same literal map T_d, with maxima
M and M'<M. Suppose source phase x and target phase y follow the same g-bit
word v, containing h odd letters. The two endpoints are integers and their
difference is 3^h*(x-y)/2^g. Hence

    2^g divides x-y.

If x=y, determinism makes the cycles identical, contradicting M'<M. Since
both starting labels lie in (0,M),

    0 < |x-y| < M,       2^g < M,       g < log2 M.       (A1)

This is an ordinary integer argument; no 2-adic-density inference is needed.
It allows negative deficits and does not require y<x at the aligned phase.
For whole-source insertion, the g's sum to np, so m insertion slots satisfy
m>np/log2 M. Consecutive slots may have g=0 and cause no problem.

For pure J the positive-deficit calculation from A5 separately proves all
phase caps: J(z)=2d+(3/4)(z-2d), and the source minimum exceeds 2d. Thus A1
applies to every accepted integral pure-J output. For general insertion words,
complete caps must be proved or checked; positive total contraction alone
is not a substitute.

### Pure J

If R pairs are inserted, the target has nk+R odd phases and logarithmic
contraction n*log(Q/A)+R*log(4/3). With target minimum Z at unit offset,

    n*log(Q/A)+R*log(4/3)
      = sum_odd log(1+1/(3z)) < (nk+R)/(3Z).

Using R>=m>np/log2 M and k/p<1/log2 3 gives

    Z < (1+(k/p)*log2 M)/(3 log(4/3)).                (A2)

The native positive-offset version multiplies the right side by d. The
formula counts displayed odd phases, so output repetitions are harmless.

If an independently warranted floor Z>=B is supplied, A2 excludes pure-J
outputs only for

    log2 M <= (B - 1/(3 log(4/3))) * 3 log(4/3) * log2 3.

There is no upper bound on all possible source maxima here. An all-height retirement of pure J does not follow from this finite-height
exclusion. No counterexample to unit cycle exclusion is being asserted.
No external numerical floor is needed for these conditional bounds.

The one-slot exclusion does survive. At a source-aligned cut its integral
criterion strips to D' dividing (4^r-3^r)*(x-2). Under x<=M<Q,

    0 < (4^r-3^r)*(x-2) < (4^r-3^r)*Q < D',
    D'=4^r*Q^n-3^r*A^n.

The stripped numerator is an integer because the source is ordinary. The
inequality M<Q instead uses the unit additive constant and L9583, and holds
for its rational unit inputs too. These two roles must not be conflated.

### General positive contraction and deletions

For inserted blocks of lengths a_s, odd counts b_s<=beta and
Lambda_s=a_s log2-b_s log3>=lambda>0, any strictly capped integral output
satisfies

    Z < d*(beta+(k/p)*log2 M)/(3 lambda).               (A3)

Indeed total added odd count is at most beta*m, total added contraction at
least lambda*m, and A1 supplies m>np/log2 M. The dependence on beta cannot
be suppressed when the insertion alphabet grows with the source. A3 is a
conditional bound on capped outputs, not a cap theorem.

For replacements deleting L source letters in n windings, let G=np-L be
the number retained in m runs. A1 gives only m>G/log2 M. If each replacement
has net contraction gain at least lambda>0 and odd-count change at most beta,
the corresponding bound, for G>0, is

    Z < d*(beta+nk*log2 M/G)/(3 lambda).               (A4)

Neither positive net contraction nor a positive retained fraction is automatic.
When one retained run has length g, g<log2 M is necessary even for a signed
replacement. The maximum-cut consumer retaining just R=0 has g=1 and escapes
that restriction. A single deletion with a much longer retained complement
does not escape it.

The generic native extension of A2 to arbitrary signed deletions is FALSE.
The exact d=13 witness in the signed-deletion section has Z=319 but the proposed right side is
108.6925929158523... . The unit-only analogue is not refuted by this native
example; what fails is extending the proof without its contraction premise.

## Full certificate for arbitrary inserted source blocks

Write F_u(z)=(A_u*z+d*S_u)/Q_u, with Q_u=2^|u| and A_u=3^ones(u).
Keep w^n and insert blocks u_s in temporal order at boundaries c_s. Repeated
c_s are allowed. Put

    H_s=(Q_s-A_s)*x_(c_s)-d*S_s,
    D'=Q^n*product_s Q_s - A^n*product_s A_s,
    C_s=2^c_s * 3^(number of source ones after c_s) * product_(t<s) Q_t
        times product_(t>s) A_t.

Then the exact edited fixed point y satisfies

    D'*(x_0-y) = N = sum_s C_s*H_s.                   (A5)

Proof: a retained bit multiplies the deficit by 3^e/2. An insertion sends
it to (A_s*delta+H_s)/Q_s. Compose these affine deficit maps and impose
closure. Multiplication by Q^n*product Q_s gives exactly A5.

For an ordinary source, all H_s are integers. The target is an ordinary
integer cycle exactly when D' divides N, provided its fixed point is
positive; integral closure forces every prescribed intermediate parity.
The full phase cap is a separate requirement. For a source arc u beginning
at x_t and ending at x_(t+a), its defect reads entirely in source labels:

    H_s=Q_s*(x_c-x_(t+a))-A_s*(x_c-x_t).              (A6)

Thus no independent phase residues are being introduced. The identity

    gcd(D,D')=gcd(D, product Q_s-product A_s)

is true but does not replace A5 with a gcd-only transmission argument.

The local exact checks checks A5 against direct affine composition on 400
specified-seed random edits, including repeated cuts, contracting and
expanding source arcs, multiple source windings, ordinary native sources,
and the rational unit 19/5 and 5/7 controls. It also checks each actual graph
witness, including its complete target divisor. These checks support the
algebra; they do not prove a universal supplier.

### The prescribed source-arc first test

The source-arc checker uses every source arc of length at most p. It builds a graph
on all lower labels at each cut, including intermediate labels of either
parity. Edges consume a literal source bit or insert a permitted source arc.
Each insertion has Q_u>A_u and F_u(x_i)<x_i; every emitted phase is checked
in (0,M). This includes arbitrary consecutive insertions and all source
windings. Source-advancing SCCs, rather than a period census, decide acceptance.
For acyclic graphs a rank decreasing on every edge is reconstructed and checked.

The near-critical subalphabet is defined exactly by

    1 < Q_u/A_u <= Q/A.

| Source | Alphabet | Vertices | Source edges | Insertion edges | Result |
| --- | --- | ---: | ---: | ---: | --- |
| d=233, 0101011011011 | near-critical arcs | 48477 | 24231 | 6432 | acyclic, rank at most 12 |
| same | all contracting arcs | 48477 | 24231 | 77095 | smaller cycle, type (107,48), E=-11 |
| same | contracting arcs with nonnegative E | 48477 | 24231 | 45317 | acyclic, rank at most 41 |
| d=235, 11100 | near-critical arcs | 9996 | 4995 | 424 | acyclic, rank at most 11 |
| same | all contracting arcs | 9996 | 4995 | 16503 | smaller cycle, type (25,11), E=-3 |
| same | contracting arcs with nonnegative E | 9996 | 4995 | 6683 | 325,605,1025,1655,2600,1300,650 |

The two negative-excess outputs do not pass the unit nonterminal shape test.
At d=233 the complete bounded native graph has only the terminal cycle and
the cycle of type (107,48) below M=6418. This independently replays L9629;
it is NOT a new obstruction. In particular, A positive-excess success test there could not distinguish repair alphabets. The source
has S=44926, D=1631 and d=233: D divides d*S but not S. Its missing unit
premise is explicit.

Post-mortem: near-critical contracting source arcs did not repair the native
hard instance, and this was already forced by the retained all-period result.
The unit-specific implication remains unknown. To escape the positive per-slot
contraction premise rather than repeat that impossible native test, the mixed-insertion section
allows signed expanding blocks and uses the d=13 witness with a known lower
positive-excess cycle as the distinguishing first test.

## Maximum-arc deletion: exact survivor and its arithmetic cost

Use the retained source at d=13:

    431,653,986,493,746,373,566,283;  w=11010101.

Replace P=110 by U=101, keeping R=10101. The target is

    485,734,367,557,842,421,638,319.

It has maximum 842<986 and minimum 319>3d. The splice certificate is

    Delta=13, J=-26, h=-2 in (-5,493/32).

The retained-start deficit is 493-557=-64, divisible by 2^5, exactly as
A1 requires. The replacement has the same length and odd count as the removed
arc, hence ZERO net contraction change. It is outside A4's lambda>0 premise.
The direct native extension of A2 would give Z<108.6926, which is false here.
This is an exact failure of the proposed universal deletion obstruction.

The native canonical U-seed is 445,674,337,512 (maximum 674), with total
exponent 12 and endpoint exponent 9. The ordinary unit U-seed is
113,170,85,128 (maximum 170), with total exponent 10 and endpoint exponent 7.
These are separate literal prefixes; they are not a normalization of the
native output. The retained carry identity is 431-13*(-17493)=2^9*445.

The simplest unit transplant of this local rewrite does NOT solve selection.
An adjacent 10-to-01 switch changes the full unit numerator by a monomial
2^j*3^h. If both old and new words of the same type are unit integral, D
must divide that monomial; gcd(D,6)=1 forces D=1. At d=13 the factor d pays
this local change. Several coupled switches can avoid the monomial argument,
but their complete signed sum modulo D must still be selected. No such
all-source choice is proved by the single-switch witness.

Post-mortem: large retained complements remain obstructed by A1, but signed
zero-net replacements survive the attempted log-minimum extension. The
unit full-divisor choice is still unproved. This survivor motivated a whole-word insertion repair that retains every source letter while allowing the
same signed contraction cancellation.

## Signed construction: J=01 with K=11 and the global cap

### Exact decoder and source-conditioned count law

The maps and defects at source phase x are

    J(z)=(3z+2d)/4,     H_J=x-2d,
    K(z)=(9z+5d)/4,     H_K=-5*(x+d).

For an actual integer output label y, J is legal exactly when

    y is even and y/2 is odd, that is y=2 mod 4,

and K exactly when y is odd and (3y+d)/2 is odd. At d=1 this is y=3 mod 4.
Every intermediate phase of K, as well as its endpoint, must be below M.
K's negative defect is allowed; all source-aligned deficits need not be
positive. This differs from the pure-J pointwise-lower construction.

If there are a copies of K and b copies of J in n windings, put R=a+b.
Then

    p'=np+2R,       k'=nk+R+a,
    E'=nE+2a>0,
    D'=Q^n*4^R-A^n*3^(R+a).                          (A7)

A5 remains the full integrality certificate, with both signs of H. The inserted
logarithmic contraction is

    b*log(4/3)+a*log(4/9).

It has no positive lower bound per slot. This is the precise reason A3 does
not control the unrestricted J/K alphabet.

There is a source-dependent exact count choice, rather than an independently
chosen convergent type. For an integer t>=1 with tp even, take

    a=tE/2,       b=t(p-k),       R=tp/2.              (A8)

Both counts are nonnegative integers. The inserted total type is (tp,tk),
and the edited type is ((n+t)p,(n+t)k). Its inserted contraction is exactly
t*log(Q/A), automatically at the source's critical scale. Taking t=2 always
works arithmetically. A8 chooses counts, NOT their locations or an integer
output. D'=Q^(n+t)-A^(n+t) remains entirely payable in A5.

In particular, the extra factor (Q^(n+t)-A^(n+t))/(Q-A) must not be silently
discarded. The successful examples below happen to be powers of shorter
target words, so that geometric factor cancels for an independently checked
reason. That observation gives no source-to-new-word implication in general.

### Complete finite placement graph

Vertices are (i,y), i modulo p and 0<y<M, excluding d and 2d. A source edge
consumes bit i when y has its parity, advances i, and checks the next value.
An insertion edge stays at i and emits J or K when both native phases and
the endpoint satisfy the same global cap. No target orbit is supplied.
A directed cycle containing a source edge consumes np source bits for some
n>=1 and decodes an ordinary smaller cycle. A7 proves positive excess, hence
nonterminality at unit offset. A5 proves the same full divisor from its labels.

Conversely, a capped J/K whole-source edit traces such a graph cycle.
Repeated insertions at one cut are allowed. A source-advancing edge in an SCC
lies on a simple directed cycle; if N is the number of vertices, a witness
has n<=floor(N/p) and displayed output length at most 2N. This is a finite
witness bound, not existence. At unit nonterminal sources N=p*(M-3).

The mixed-insertion checker constructs this graph. The optional same-density filter
keeps an SCC only if its literal output cycle has k'/p'=k/p. It does not
assume that such an SCC exists. The pointwise-lower variant is tested
separately to distinguish the signed repair.

### First test: offset 13, with a complete numerical certificate

For w=11010101 at d=13, insert in order

    (c,u)=(1,01),(5,11),(5,01),(8,01).

This is a=1,b=3, n=t=1 in A8. The graph returns

    W=1011010110110101,
    output=(485,734,367,557,842,421,638,319) repeated twice.

Thus p'=16,k'=10, D'=6487=13*499, maximum 842<986, and minimum 319.
Its least period is 8, not 16. The graph has 7864 vertices, 3095 source edges
and 2816 insertion edges. The same alphabet under the pointwise cap y<x_i
has no accepted graph cycle, on 4507 vertices. Allowing signed deficits is
therefore essential for this fixture.

The full A5 certificate is

| cut | block | H_s | C_s | C_s H_s |
| ---: | --- | ---: | ---: | ---: |
| 1 | 01 | 627 | 13122 | 8227494 |
| 5 | 11 | -1930 | 10368 | -20010240 |
| 5 | 01 | 347 | 13824 | 4796928 |
| 8 | 01 | 405 | 16384 | 6635520 |

The sum is -350298=-54*6487. Hence x_0-y=431-485=-54 is an integer.
Every phase was also replayed by the literal map. This is a parameterized
native certificate: multiply d, every source phase and every target phase
by an odd positive integer s; H and N multiply by s, and all native parities
and strict height inequalities persist. No integer s makes the offset 1.
At unit offset these two words start at 431/13 and 485/13.

### Second first test: offset 235 with the source type preserved

For w=11100, require the same output odd density as the source. The graph
selects the following placements without a supplied target:

    (2,01),(2,01),(3,01),(4,11),(4,01).

Here n=1,t=2,a=1,b=4. The word is (11010)^3, with start 1081 and least cycle

    1081,1739,2726,1363,2162.

The maximum drops from 3572 to 2726, and its minimum exceeds 3d. Its full
certificate is N=-2459980=-188*13085, where D'=13085=5*2617. All target
phases and the whole modulus are checked. Its unit rational start is 23/5,
while the source's is 19/5, so unit source integrality is still absent.
The graph uses 17845 vertices, 7016 source edges and 6280 insertion edges.
Without the density filter it also recovers the held pure-J target of minimum
365 and maximum 1790.

At the d=233 hard source the J/K graph has 83395 vertices, 32822 source edges
and 29679 insertion edges, with no source-advancing cycle. This is required
by L9629 and does not refute the unit-only supplier. The terminal unit graph
has no permitted vertices at M=2.

### Ordinary seed and whole-height costs are not waived

For a selected prefix U, its canonical ordinary seed has

    y=(2^e-S_U)/A_U>1,
    endpoint=2^(e-|U|),
    prefix_j=(A_j*2^e+A_U*S_j-A_j*S_U)/(A_U*Q_j).

For the native comparison, assume 3 does not divide d, as in all
fixtures here, and replace S by d*S. Both costs are computed by modular
lifting; enormous powers need not be materialized. The maximum is the maximum
of the displayed affine prefix expressions, not the edited cycle maximum.

| construction/cut | native total e | ordinary unit total e |
| --- | ---: | ---: |
| d=13, full 16-letter display, U=110110101101101 | 22368 | 15232 |
| d=13, least target, U=1101101 | 166 | 158 |
| d=13, original signed proper-arc splice, U=101 | 12 | 10 |
| d=235, full 15-letter display, U=11010110101101 | 1275 | 2811 |
| d=235, least target, U=1101 | 23 | 11 |

For example, the d=13 full-display ordinary prefix maximum is
(81*2^15232-7874496)/1889568, at prefix 5. For its least-target prefix it
is (81*2^158-5184)/7776, also at prefix 5. The latter still has a 151-bit
ordinary seed. The cheaper U=101 representation has been checked separately,
with its five retained source letters; it is not obtained by pretending the
long prefix was cheap.

At the maximum cut the d=13 least target pays Delta=13, J=2262, h=174 in
(1054/9,493). The d=235 least target pays Delta=5, J=3525, h=705 in
(329,1786). Every phase is included. The JSON records keep every full prefix
cost and the signed seed shift. Small edited height does not pay a large
ordinary seed or establish any unproved joint affordability requirement.

### Exact failure point and live next attack

The complete integer source supplies every x_i and H_s, but no argument here
selects positions making D' divide their correlated weighted sum while all
emitted labels stay in (0,M). A8 removes the fixed positive contraction cost;
it does not force the full divisor or an accepted SCC. Treating the H_s as
independent residues, paying only gcd(D,D'), or taking the rational fixed
point would leave exactly this gap unpaid.

The live hard statement is the ordinary UNIT version of J/K graph
nonemptiness at a least-maximum source. Its native extension is false. The
next attack should use the source integral quotient or all equations
S_i=D*x_i to force A5 and the signed height interval together, with A8 as a
concrete source-scale count choice. The question is whether the placements
can pay the geometric cofactor, not whether larger finite word panels can be
enumerated. This mechanism has two successful first tests and is not refuted
by the positive-contraction obstruction. It supplies a tested construction class, but no new global unit implication.

## Parallel zero-fiber attack: the proposed window is automatic

For any positive rational periodic word of type (p,k), set x_i=S_i/D and
X=min x_i. This does not assume D divides S. Its product gives

    log(Q/A)=sum_odd log(1+1/(3x_i)) < k/(3X).

Since log(Q/A)>D/Q, this implies

    3*min_i S_i < kQ.                                (A9)

Thus EVERY word with Q>A, k>0 has a rotation in the suggested window.
A rotation-invariant zero fiber is not pruned at the necklace level. Merely
imposing the window at a prescribed cut discards some rotations, not an
integral cycle. One must then replace the p-rotation lower bound by the
appropriate minimum-representative count; the discarded rotations cannot
be used as a contradiction.

Exact word checks in The local exact checks:

| (p,k) | words | minimum window survivors | full-D zeros |
| --- | ---: | ---: | ---: |
| (5,3) | 10 | 10 | 0 |
| (8,5) | 56 | 56 | 0 |
| (13,8) | 1287 | 1287 | 0 |
| (16,10) | 8008 | 8008 | 0 |
| (20,12) | 125970 | 125970 | 0 |

A9 proves the assertion at every positive type, so no p<=24 census is needed
to decide this proposed repair. The D<0 native 3x-1 types (3,2) and (11,7)
retain all 3 and 11 zero words in this window as well. The window therefore
does not separate those controls from the positive case.

The R1-R5 rotation identities and the fixed-modulus recurrence survive.
At the precise open step, their children still have the original full D;
there is no proved absolute bound below p-k, k, or E for one coupled child.
The sign Q>A is used in A9 but does not give the missing smallness. An
all-residue estimate or coefficient-stopping assertion is not substituted
for this authorized zero-only, L526-equivalent gap.

Post-mortem: reject the proposed window as a new pruning input. It may choose
a canonical anchor, but adds no exclusion information beyond the rational
cyclic product. No replacement zero-fiber bound has been established in this
attack. [GAP 2] is open at that absolute estimate, not a finite computation.

## Joint correction limits

The [joint arithmetic analysis](joint_corrections/_index.md) preserves the
full source-dependent numerator through additional placement repairs.
Universal affine-identity circuits cannot lower complete height, and
individually neutral insertions cannot descend under the qualified M<D
bound. Joint non-neutral arithmetic at the actual source remains outside
these barriers; its bounded integer realization is still unsupplied.
