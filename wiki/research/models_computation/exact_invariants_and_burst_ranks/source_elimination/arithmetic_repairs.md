---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/arithmetic_repairs
title: "Arithmetic repairs of source words"
desc: "Composable local offsets repair nonintegrality but encounter an unpaid-delay bound, frozen-prefix congruences and a rational clock obstruction."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Arithmetic repairs of source words

The target is termination of every positive integer under the shortcut map
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. The construction uses
literal mergers with a smaller canonical source, while retaining the rank
of the unchanged original. This is an editable whole-target argument;
every unproved supplier is marked below.

## The complete consumer and its open supplier

Write R=2^i w with i>=1 and gcd(w,6)=1. The canonical odd head R-1
has endpoint shift U=3^i w in a=n+1. Put
kappa(a)=2^v3(a) a/3^v3(a). Let P be the first actual return on canonical
endpoints and c its even-step cost, either 1 or 2. At X=2^i w the full
inverse children are

    B(X)=kappa(2X-1), cost 1, when X=2 mod3;
    S_j(X)=kappa(2^(i-j+2)3^j w-2), cost 2, 0<=j<i.

The [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|faithful parent]]
and [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|complete child grammar]]
give the exact finite minimum

    M_d(X)=min(X, min_(Q,c in Child(X),c<=d) M_(d-c)(Q)).

For A_k=P^k(R), D_k=sum_(j<k)c(A_j), the desired supplier is

    for each R>2, some finite k,b>=0 has M_(D_k+b)(A_k)<R.  (G)

1. [GAP 1 closed.] The canonical normalization, full inverse grammar and
   every finite M_d are exact on positive integers. The larger twin and
   noncanonical siblings are retained.
2. [GAP 2 closed as a consumer.] A literal merger with a smaller rank
   proves termination by strong induction on R, with base 2. The original
   need not descend before the side source meets it. Every positive integer
   reaches its canonical fiber endpoint, so the induction covers the target.
3. [GAP 3 open.] Force (G) for each prescribed original. This is equivalent
   to Collatz, not a strictly weaker keystone. The acting tool is an exact
   arithmetic transition carrying the actual word, alternative prefix, full
   rank comparison, native binary guard, and legal suffix cuts.
4. [GAP 4 conditional on GAP 3.] Apply the induction. No uniform norm of
   all source corrections is needed. The separate source-mass construction
   has a valid finite-stage consumer, but its extinction remains the same
   unresolved original-source supplier.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
records complete subtree exclusions at 304 and 11548, the inverse-only
failure at 128, noninterval constant supports and absence of a uniform
finite meeting horizon. These exact obstructions remain in force.

## A transition with the complete original-input debt

Use shifted letters E(a)=(a+1)/2 and O(a)=3a/2. An actual word and a
formal alternative of common length j have odd counts p,q and constants
C,C'. Put delta=q-p and Delta=C'-C. Their candidate original input is

    U'=(3^p U-Delta)/3^q.                                (1)

Appending actual/alternative letters updates the mismatch exactly:

    E/E: Delta'=Delta;
    O/O: Delta'=3Delta;
    E/O: Delta'=3Delta+2C-2^j, delta'=delta+1;
    O/E: Delta'=Delta-2C+2^j, delta'=delta-1.              (2)

At every admitted endpoint, positivity, integrality, native parity and the
full normalized Q<R are required. A temporarily nonintegral (1) is not
discarded just for that reason: later cancellation can repair it. On the
other hand, congruence solvability after freely changing the actual word
does not construct a certificate for the prescribed U.

[[theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_index|L5288]]
provides a tractable operation on (2). For even a>=2 replace
O E^a O^r EE by EO E^(a-1) O^r EO. With prefix j,p,C and
c_a=(2^(a+2)-1)/3 the offset is D=2C+2^j c_a and
U'=(3^(i+p)w-D)/3^(p+1). The following run length r has no effect
on that original-input offset. The parameter c_(2k) permutes each
ternary residue ring, but the actual run length is not freely selectable.

For n disjoint positive edits the total offset is

    D_total=sum_l 3^(p_n-p_l+n-l)D_l,
    U'=(3^p_n U-D_total)/3^(p_n+n).                       (3)

If tau=v3(D_total)<i+p_n, put h=i+p_n-tau and d=D_total/3^tau.
Native canonical endpoint admission requires tau>=p_n+n+1 and
3^h w>d; its full rank ratio is (3^h-d/w)/2^(h+n). Extra cancellation
at tau>=i+p_n is handled separately in L5288, not dropped.

Two individually nonintegral edits really can repair one another: the
prefix EOOEEOEE followed by the second gadget of E length 1264 gives
D_total=1284+256c_a. Exact native originals at i=3,4 have joint
rank Q<R/4. This validates a compositional tool. The all-reserve family
3^(i+3)|D_total already has an actual forward rank below R, so it
does not solve any remaining case of (G).

## Three failed closures and their repairs

**Shallow single-run lifting.**
[[theory/models_computation/source_elimination/L5289_single_gadget_delay_bound/_index|L5289]]
proves that for i>=6 a paying single endpoint gadget with
C<=3^(i+p-2)/4 is already forward-paid at the end of O E^a.
If it pays before any ordinary canonical forward payment, the prefix
must contain more than 2^i/37 E letters. This is a cost theorem for
one complete gadget. Longer prefixes, simultaneous edits and cuts remain.
The exact failure of the shallow route is the necessary size of its
positive affine correction, not mere lack of examples.

**Disjoint signed cancellation.** With normalized debt
s=(C'-C)/3^p, a positive edit sends s to 3s+D/3^p and a negative
edit sends it to (s-D/3^p)/3. Zero final debt with positive odd-count
excess would recover a pure smaller endpoint.
[[theory/models_computation/source_elimination/L5290_disjoint_repair_prefix_obstruction/_index|L5290]]
shows that equal final constants sharing j initial letters require
2^j | 3^delta-1. Freezing the first whole positive gadget after E
prevents any equal-constant continuation; the same holds after EO.
For a word starting EO the two remaining delta=2 cases EOE and EOO
have numerator valuations 4 and 5, below the frozen prefix length.
Thus this architecture cannot supply the desired half or quarter
completion. The repair is to let edits overlap before the first block
is frozen, or change the final constant or the meeting clock. The
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|known quarter-source pair]]
does overlap outside the obstruction's hypotheses.

**Rational denominator descent.**
[[theory/models_computation/source_elimination/L5291_rational_shadow_integer_entry/_index|L5291]]
proves that each positive reduced m/3^k enters a positive integer after
exactly k O letters. This does not keep its proposed merger clock or
guarantee a positive physical integer at entry. In particular 1/9 and
the rank-8 endpoint 27 reach opposite phases of the terminal two-cycle.
A successful use still needs a coupling to the original trajectory and
a rank bound at integer entry. The inverse-cut construction instead
retains the actual meeting and avoids assuming such a coupling.

## Legal cuts and prefix feasibility

Reverse an alternative from its actual integer meeting using
Ebar(a)=2a-1 and Obar(a)=2a/3 only when 3 divides a. Any positive
legal suffix gives a literal incoming state. Normalizing that state's
physical odd part gives a co-orbit source, but may look beyond the
chosen clock if its halving run is not contained in the retained suffix.
Fixed-clock claims must replay that normalization through the meeting.

The local gadget with odd a gives a rational c_a, yet can have a useful
legal suffix. Write 3x-2=2^(a+1)z and z+1=2^r u. Its first illegal
inverse cut is A=(z+1)/2. For r>=2 this is the already known local
half-source merger; for r=1 normalization gives the next ordinary
parent. These facts do not compare that local source to the original R.
The retained cuts at R=224,896,928 have normalized ranks 160,808,496.
At R=18560 the first even-a candidate instead has shift 105701 and
rank 26426>R. That cut fails to pay; later cuts remain possible.

There is a safe whole-continuation test for a fixed alternative prefix.
For prefix length L, odd count o and constant B, an endpoint
U_Q=3^t q of rank Q=2^t q<R must have

    q=-B*3^(-o-t) mod2^L,
    q positive odd, 3 not dividing q, 2^t q<R.             (4)

For each 1<=t<log2 R the least positive residue, with one addition of
2^L if it is divisible by 3, is the least possible q, provided the
residue is odd. If none pays, no extension of that prefix can yield a
smaller endpoint. This test does not prune legal suffix cuts. Every
U_Q is less than Q^2<R^2, so when L>=2 ceil(log2 R) its binary
residue identifies at most one possible endpoint. That endpoint's later
letters are forced. This proves uniqueness after a long fixed prefix,
not existence of a successful prefix or an eventual meeting.

## Remaining link and controls

[GAP 3 remains open.] A sequence of exact updates still needs a forced
hit or a well-founded decrease on each original's complete unpaid
continuation. Neither v3(Delta), its sign, the current run length, nor
the current rank supplies one. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|interacting-word and paired-return construction]]
tests the overlap and unequal-clock repairs against this same consumer.

The subtraction in (1), real positivity and positive integer rank are
essential. For 3x-1 the shift has E(a)=(a-1)/2, reversing the gadget
offset. For 5x+1 the shift a=3n+1 has native lattice a=1 mod3 and
different gadget constants. All four known nontrivial control cycles
survive literal replay. Formal word algebra, a rational shadow or a
positive-density family alone cannot establish (G) for one positive
integer. No external theorem is used as an unproved premise here.
