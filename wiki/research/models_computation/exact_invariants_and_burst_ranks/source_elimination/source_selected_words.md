---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words
title: "Source-selected inverse words with an unchanged original price"
desc: "Growing guarded payments and ordinary-anchor obstructions isolate the missing joint selection of an actual meeting and a cheaper native donor."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T23:28:55Z
---

# Source-selected inverse words with an unchanged original price

***

The target is convergence of every positive integer under the shortcut
3x+1 map. Keep one canonical original rank R, every partial inverse
branch, and the actual head clocks of the source and donor. A growing
word can escape a fixed-word obstruction, but its divisibility guard
must hold for the prescribed source. Choosing another source in a
favorable residue class does not supply that implication.

## Whole argument and remaining supplier

The eight-step argument in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|the native transport sketch]] retains the following standing.

1. **[GAP 1 closed: representation.]** Canonical ranks are positive
   even integers R with 3 not dividing R. For odd n, write
   n+1=3^v*a with 3 not dividing a. Then the canonical head
   2^v*a-1 reaches n after v native odd steps. Initial even divisions
   reduce any positive starting value to this representation.
2. **[GAP 2 closed: consumer.]** Under convergence of every canonical
   Q<R, a literal merger T^t(R-1)=T^s(Q-1) pays R. Strong induction
   from R=2 would prove the target if this supplier held for every R.
3. **[GAP 3 open: source selection.]** Supply such a native merger
   for each R>2. Equivalently, using
   [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273's complete parent dynamics]] and
   [[theory/models_computation/source_elimination/L5274_complete_rank_minimum_grammar/_index|L5274's full incoming minimum]], find finite k,b with
   M_(D_k+b)(P^k(R))<R, where D_k is the accumulated parent cost.
   This unrestricted statement is equivalent to Collatz: convergence
   supplies rank 2, and step 2 supplies the converse. Equivalence does
   not prevent a proof of the supplier. The proposed tool is joint
   selection of an actual forward cut and an incoming signed-carry word.
4. **[GAP 4 closed as decoder.]** For H=x+1 use E:H->2H-1 and
   O:H->2H/3 when 3 divides H. Keep every partial O run. With
   H=(p*n+c)/d, an E^b O^s block gives

       p'=2^(b+s)*p,
       c'=2^s*(2^b*c-(2^b-1)*d), d'=3^s*d.

   Check whole divisibility, positivity, the canonical endpoint and
   Q<R. This is a complete decoder, not an existence proof.
5. **[GAP 5 partial: leaves.]** The retained terminal guards and
   native waiting families pay their specified inputs. Fixed terminal
   odd-count bounds do not cover arbitrary terminal words.
   [[theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_index|The guarded long-donor identity]]
   supplies another proper leaf, including odd coefficients and full
   original entrances. It does not force its guard on every input.
6. **[GAP 6 conditional: waiting clock.]** A covered preterminal
   companion has a finite remaining first-hit clock. Continuing it
   consumes that clock; a switch must lower its covered rank.
   A completed Q<R merger may use a larger rank than the active
   companion, but does not reset the exhausted waiting clock.
7. **[GAP 7 open: original-price transport.]** At every actual cut,
   pay, continue a covered preterminal chart, or make a justified
   cheaper covered switch. The guarded constructions below do not
   force one of these alternatives on every prescribed original.
8. **[GAP 8 open: ordinary binary survivor.]** Exclude an ordinary
   positive integer with code in {1101110,1110110}^omega. The exact
   [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|GE_bin residue recurrence]] is a distinct necessary test.
   No least-lift divergence or all-height exclusion follows here.
   Two further open necessary targets exclude ordinary positive codes
   in {110,101}^omega and {11110111000,11110110100}^omega.
   Each full block has a positive additive term and multiplier 9/8
   or 2187/2048, respectively, so an infinite positive path diverges.
   This construction supplies no such exclusion; no unexamined
   bridge to a different arithmetic problem is used as a premise.

No strictly weaker keystone is asserted. No separate published-source implication is established by this
argument beyond the displayed equivalence with Collatz. Additional
arithmetic bridges require their own exact conventions and proofs;
none is consumed here.

## Actual source and tested word selection

The source family is

    N=181549864782+188286357654*j, j>=0,
    n=(2^36*2^N-452462283127)/3^23, R=n+1, A=2N/3+2.

Every n is an ordinary positive odd multiple of 3. The native word
(OOE)^10 EOOO has length 34 and ends at shifted H0=4*2^N-4.
Modulo 3^r, the actual n values run bijectively over the multiples
of 3 as j runs modulo 3^(r-1). That gives guarded families; it
does not change the digits of a fixed j.

A complete bounded inverse search at H0 with at most 12 E letters
has 1820 states and no payment. With at most 20 E letters it has
588464 states, 83699 raw paying cylinders and 47316 prefix-minimal
cylinders, with exact ternary Haar mass 531046/4782969. Its odd cap
60 never binds; maximum odd depth is 39. This is finite coverage
data, not an ordinary-orbit or density theorem. The first payment
Q=(64R-16)/81 at j=25 mod27 recovers the existing recursive guard.

The three author-recorded propositions have precise separate scopes:

- [[theory/models_computation/source_elimination/L10812_positive_anchor_inverse_reserve/_index|L10812 proves the all-word reserve bound o>=25+v3(n) at H0]],
  without an inverse-E budget. Hence no finite paying-word catalogue
  at this cut covers the progression.
- [[theory/models_computation/source_elimination/L10813_growing_guarded_native_payments/_index|L10813 constructs positive-cycle, signed-suffix and three contrary-unit families]].
  Every coarse valuation k has infinitely many actual paying source
  cylinders, but the prescribed source need not lie in one.
- [[theory/models_computation/source_elimination/L10814_ordinary_anchor_cost_and_crt/_index|L10814 proves unbounded bridge cost at fixed (k,t), late CRT payments and an explicit coverage complement]].
  The ordinary-anchor reserve is invisible to the coarse state.
  Advancing the meeting pays some arbitrarily hard local cases but
  does not force the late guard on every original.

All three remain tier 0. Their shared evidence is
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_selected/_index|the exact source-selected replay]].

## Why the greedy rule is incomplete

At a productive canonical rank H=2 mod3, a tested policy considers
b in {1,3,5}, follows E^b by its maximal O run, discards unpaid
residue-1 endpoints and chooses the least leading ratio. The signed
state and unchanged R are retained. Each of the five fixed inputs
j=0,j=8,paid_j,eoe_j,ee_j survives 128 policy steps without payment.
Their minimum visited leading ratios are respectively 2048/243,
8/3,32/3,1024/27,256/243. These are finite policy runs only.

An exact defect prevents treating that policy as a complete search.
The EE input has a known native paying word whose inverse prefix
EOEOOO ends at H=(128*n+72)/81 with v3(H)=1. Its next letter is E,
despite one more O being legal. Maximal normalization discards this
branch and its payer Q=(131072*n-11808)/177147. Normalizing an
already paid positive rank is safe; pruning an unpaid search this
way is false. The complete decoder retains every
1<=s<=v3(E^b(H)), with b=0 also allowed where native.

## Exact guard complement and later payment

For any K>=6 take the ordinary source cylinder

    n=27+3^K mod3^(K+1), j=1 mod2^222.

The moduli in j are coprime, so this describes infinitely many
ordinary positive sources. They have k=v3(n)=3 and
t=v3(4^k*(n/3^k)+1)=0. The positive-cycle pump has no final odd
run. The backtracking t=0 family has actual run length 2 and leading
ratio 4096/243>1. The t=1 and t=3 guarded words do not apply.
Odd j also avoids the two late guards j=0 mod2^222 and
j=8 mod2^532. Thus this explicit union of early and late suppliers
does not cover the source family. No claim excludes all other donors.

There are also actual sources with the same arbitrarily large
ordinary-anchor reserve K and j=0 mod2^222. They pay at source
head clock N+262 against canonical Q=2^(A-3)<R at donor head
clock A+223. These inputs are already inside a retained late guard;
their significance is that an early inverse-cost obstruction does
not require payment at that same cut.

The entire j=1 mod2^222 contrary family nevertheless pays by a
different 180-letter terminal certificate. Its whole native guard is
j=1 mod2^176, its canonical donor is Q=2^(A-9)<R, and its head
clocks are N+216 and A+171. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|full late-donor argument]]
proves this implication and a separate 61-letter certificate on
j=0 mod2^57. Thus failure of the stated guard union supplies no
unpaid instance for the unrestricted selector.

The next construction must jointly select an actual later cut and
a native incoming word beyond these proper guards. It must retain
partial runs, the full signed carry, ordinary-anchor reserves beyond
(k,t), and the unchanged original price. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/moving_cut_reserves|complete moving-cut partition]]
bounds every new early sibling at its stated reserve; it does not
exclude later words. The late-donor account supplies exact finite
native-tail originals outside the tested long banks and
[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_index|the all-canonical short-clock restriction]].
Those finite obstructions are not infinite ordinary survivors.
A larger fixed guard list or an inverse-E bound in (k,t) alone does
not supply the missing selection theorem.

The post-mortem is therefore specific: growing words repair the
fixed-catalogue restriction; signed words and three contrary-unit
families repair particular pump failures; a greedy rule loses a
known payer; a coarse-state budget misses unbounded ordinary-anchor
depth; and later cuts pay the entire stated contrary family while
leaving the unrestricted guard-complement problem open. The missing
input is an originally affordable merger or a justified covered
continuation for the same fixed input.

All arguments fix one positive original when applying a certificate.
Whole integer divisors, native parity, positive canonical donors and
the strict original price enter explicitly. The 3x-1 bridge changes
to donor 2n-1; the analogous 5x+1 words require nonintegral
translation 47/125. The late source OO entry also fails for both
control maps. Their stipulated positive cycles are replayed and
no generic positive-map convergence conclusion is drawn.
