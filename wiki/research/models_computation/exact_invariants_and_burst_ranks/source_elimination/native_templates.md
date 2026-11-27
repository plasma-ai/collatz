---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_templates
title: "Native template payment and selection limits"
desc: "Two guarded payments and complete unbounded template tests retain an open original-priced actual-cut merger selector."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T11:50:14Z
---

# Native template payment and selection limits

***

## Target and exact supplier gap

Use the shortcut map T(n)=n/2 for even n and (3n+1)/2 for odd n. A canonical
rank is a positive even integer R not divisible by 3, with physical head R-1.

1. **[GAP 1: proved, canonical representation.]** Write an odd input as
   n+1=2^i 3^v w, i>=1, gcd(w,6)=1. The canonical head
   h=2^(i+v)w-1 has, for 0<=t<=v,
   T^t(h)=3^t 2^(i+v-t)w-1. Every indicated step before t=v is odd,
   and T^v(h)=n. Strip the initial even steps of an arbitrary positive input.
   Thus convergence of all canonical heads suffices.

2. **[GAP 2: proved, induction consumer.]** Suppose every canonical R>2 has
   a canonical Q<R and finite t,l>=0 with

       T^t(R-1)=T^l(Q-1).                              (S)

   Strong induction on R, with base R=2, makes the common future reach 1.
   The comparison is against the original R, including when the meeting
   value or an intermediate companion is larger than R.

3. **[GAP 3: open, universal supplier.]** Construct (S) for every R. This
   is **equivalent to C**, since C supplies Q=2 and common future 1. It is
   not a strictly weaker keystone. The tools acting on this equivalent
   form are full native endpoint compilation, source-conditioned exponent
   lifting, coordinated suffix changes and the finite price certificates
   below. They do not give the required affordable selector.

   The cut quantifier is existential. For R=4, the first cut 5 has no
   smaller canonical incoming donor at any donor clock, whereas the fourth
   cut 2 does. Failure at a prescribed cut is not evidence against C.

4. **[GAP 4: proved at its exact interface, native decoding.]** At shifted
   state H=x+1 the inverse letters are

       E(H)=2H-1,      O(H)=2H/3.

   Starting with (u,beta,d)=(1,0,1), E sends these coefficients to
   (2u,2beta+d,d), and O to (2u,2beta,3d). Hence a word W gives
   F_W(H)=(uH-beta)/d, u=2^length(W), d=3^o(W). Every O divisor is
   retained. A denominator 3 cannot disappear under a subsequent E or O,
   so final integrality implies all the preceding O integrality conditions.
   Starting from a positive integer, native E/O steps stay positive.
   Still check final evenness, 3-freeness, both clocks and Q<R.

   L11642 supplies a complete bounded-excess compiler, not an unbounded
   selector. L12272 supplies full two-E-block admission and canonical
   representatives, not their affordable height. The monotone-lift
   certificates below decide particular unbounded template languages only.

5. **[GAP 5: partially proved, paying domains.]** Previously retained guarded
   payments keep their exact domains. L12273's entire at-most-three-E tail
   class pays only through its stated valuation guard. The two guards
   below pay additional domains outside that guard, with literal source
   clock 4 and donor clock 13 plus canonical normalization. Their
   complement remains open. The unchanged hard source is outside these
   guards and is paid after its exit by
   [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433]].

6. **[GAP 6: conditional consumer, missing supplier.]** A covered continuation
   must consume the same companion's certified finite remaining clock, or
   switch to a strictly cheaper already covered companion. A lexicographic
   rank/remaining-clock descent then terminates. A native companion by
   itself supplies neither coverage nor a fresh clock. The retained
   R28/R1820 failure blocks resetting this clock without a new certificate.
   No such reset or uniform covered continuation was constructed here.

7. **[GAP 7: open, adaptive assembly.]** Every unpaid original must eventually
   satisfy (S), consume a justified covered clock, or make a cheaper covered
   switch. L12274 rules out covering the entire ordinary family at every
   prescribed O depth with a fixed E credit. It does not rule out stopping
   paid branches and continuing only on their complement. The missing
   statement is that no one ordinary original remains in that complement
   forever. Neither finite ternary digits of a source parameter nor a
   shrinking family of residue classes proves this. The exact failure of
   the proposed recursive repairs is recorded below.

8. **[GAP 8: separate open block duties, not a completion of (S).]** The bare
   positive ordinary survivor exclusions for codes
   {1101110,1110110}, {110,101}, and {11110111000,11110110100} remain open.
   Ordinary acquisition, signed price, nonzero compression and global coverage
   remain separate obligations. Fixed-series arithmetic results do not acquire an arbitrary actual tape. Even these three exclusions together have not been shown here to
   imply the full supplier. None of the reported restricted arithmetic results closes it.

The controls R4 and T^23(31)=T^26(27)=167 were replayed. The latter pays
Q=28 for R=32 but is lost by imposing maximal O normalization everywhere.
Construction therefore retains partial O runs; canonical normalization is
safe only when it is explicitly appended to an already cheaper even donor.

## Unchanged source and exact price

The fixed source and family are those of the retained `late_boundary` asset:

    D=3^23=94143178827, C0=452462283127,
    N(j)=181549864782+188286357654*j, A=2N/3+2,
    j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    n=(2^(N+36)-C0)/D, R=n+1, 2^(N-3)<R<2^N,
    H0=2^(N+2)-4, y=3^A-10.

These are ordinary positive integer sources. The actual word
W0=(OOE)^10 EOOO takes n to H0-1 in 34 steps, and
W0(OOE)^(N/3)OO takes n to y in N+36 steps. The intervening forward
segment has length N+2. For any inverse word W at H0, with coefficients
(u,beta,d), the original price is exactly

    dD(R-Q)=2^N L+K,
    L=d*2^36-4D*u,
    K=d*(D-C0)+D*(4u+beta).                         (1)

A finite word is compared using (1), after bounding K before taking a
nonzero leading sign. L=0 retains K. The literal meeting clocks at H0 are
34 and length(W); extending both to y gives N+36 and N+2+length(W).
No huge value 2^N or 3^A is materialized. Modular powers retain the entire
source divisor D as well as each new O divisor.

The complete no-payer results for at most 64 boundary O letters,
and for their stated small-excess classes through actual cut 1024, do not extend to all incoming words. The constructions here instead
allow unbounded parameters in specified inverse languages.


## Native half-endpoint repair and its absorbing state

L12273's native coordinated identity is

    EE O^r -> O E O^(r-1),
    F_new(H)=F_old(H)/2,       3^r | 4H-3.

It escapes the disjoint-swap valuation objection. It does not automatically
halve a complete donor. If an original return U(EE O^r)S ends at R, X is
the gadget endpoint, and S has coefficients (u,beta,d), then

    F_S(X/2)=(R-beta/d)/2.                          (2)

In particular d|beta is necessary for retaining S. For a replacement S'
with coefficients (u',beta',d'), put Gamma=2u beta'-u'beta. Then

    Q=(u'd R-Gamma)/(2u d'),
    0<Q<R iff (u'd-2u d')R < Gamma < u'd R.         (3)

These identities were rederived and checked over exact fractions. The
inequality is not replaced by its congruence, and the native divisors remain.

The complete original inverse return is

    O^3 EE O^2 (EOO)^9.

The suffix S=(EOO)^9 has u=8^9, d=9^9,
beta=4(9^9-8^9), so d does not divide beta. Its gadget endpoint is
X=(9/8)^9(R+4)-4. The half is above R, since 9^9>2*8^9, and is 1 modulo
3 on the whole source family. E preserves that residue, so all later
native words there are E-only and increase the value. This closes the
entire subtree after the completed half operation, not just the frozen
suffix. It does not close an edit made before that state.

The concrete partial entry before absorption is native O^4 E:

    B=(2^(N+7)-209)/81.

Exactly B>2R, because

    D(B-2R)=(2^7*3^19-2^37)2^N
             -209*3^19-2(D-C0),

and both displayed coefficients are positive. Also B<2^(N+1), B=24 mod27,
and R>91 on both retained inputs. The following repairs start there and
pay against this same R.


## Paying guards and complete template limits

[[theory/models_computation/source_elimination/L12339_four_even_payment_guards/_index|L12339 supplies two literal strict-price mergers at actual cut four]],
with guards 729 dividing 64R-43 or 8R-5. On the source family these
are exactly j=7 or 156 modulo 243, outside the earlier j25 modulo27
guard. The fixed original satisfies neither guard. The full proof keeps
all native divisions and permits canonical normalization only after a
strictly cheaper positive even endpoint is obtained.

[[theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_index|L12340 excludes the nine specified single-center languages, the two switched-center orders, and all four center pairs with inner E runs of length one or two]].
Every entrance exponent, cycle repetition count and final O normalization
is quantified. The finite certificates use proved bounds on paying
parameters and monotone least-exponent lifts, rather than an arbitrary
word-depth cutoff. These are exclusions at the specified entry B; no
arbitrary changing-center word is excluded.

[[theory/models_computation/source_elimination/L12341_positive_center_preimage_limit/_index|L12341 excludes every E^(2a) O (EO)^v O^w at the actual first cut]],
for all a>=1 and v,w>=0 on each of the two retained originals. At j156,
the same language contains the second paying guard. Thus the failure is
source-specific, not a prohibition on positive-center preimages.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/center_retuning|inner-retuning argument keeps its amplified constant, proves a global bound on total E work, and isolates the unresolved joint selector]].
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_templates|whole-excursion test changes the actual cut and then tests a relational common-future merger]].
These attempts escape different hypotheses of the preceding failures;
none supplies the universal merger in GAP 3.
The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|two-track exit-coalescence account]]
pays both retained originals by power-head mergers after the exit, beyond
these languages and cuts. The universal merger remains open there too.

## A recursive use of the paying guard

From 2R let z=v3(4R-1), Qz=(4R-1)(2/3)^z. If Qz=2 modulo3,
put w=v3(2Qz-1). The next native E O^w endpoint is

    Qzw=[2^(z+w+3)R-2^(z+w+1)-2^w*3^z]/3^(z+w).

For z+w>=6 it is positive and cheaper than R. At j7, z=w=3;
at the fixed original z=w=1. Minimal EO continuation there gives

    Qk=2+2^(2k+1)(R-1)/3^k,

always above R. At k=3 its residue is 1, so native continuation is E-only.
The guard therefore does not recursively cover its own complement.
The exact remaining construction must change the joint native target or
supply another actual common-future merger with its original price.

## Controls and use of ordinary integrality

For 3x-1 and 5x+1 the shifted odd inverses are (2H+2)/3 and
(2H+2)/5. For the half-endpoint identity, new minus half old is 1
in 3x-1, and (1-(2/5)^r)/3 in 5x+1. It is zero only in the stated
3x+1 formula. Exact fractional checks and all four complete control
cycles are replayed. Admission and induction alone force no control cycle
to terminate.

The positive ordinary input is used in finite v3 normalization, strict
rank induction, nonzero admission integers and their size bounds, binary
height and literal clocks. It cannot be replaced by a 2-adic path,
a rational shadow, a new CRT source or a density of successful words.
The distinct retained zero-carry and nonzero-carry seed payments remain
valid on their guards; there is no universal nonzero-carry premise.

## Evidence and exact next interface

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_templates/_index|The executable evidence recomputes the native guards, all parameter cutoffs, exact original prices, and control fixtures]].
All claims are author-recorded tier 0. No independent verification,
strictly weaker keystone, pillar or Collatz conclusion is claimed.

The unbounded joint-selection gap is selection across S,k,l in the
inner-retuning equation, or a native common-future funnel whose donor
guard accommodates the actual binary reserve. Finite least-root escape
inside a fixed target does not control a changed target. The full
supplier is C-equivalent; the available tool acting on it is the native
endpoint compiler together with source-conditioned lifting and exact
original prices. There is no supplied affordable-domain theorem.
