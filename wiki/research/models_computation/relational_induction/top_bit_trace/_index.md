---
name: research/models_computation/relational_induction/top_bit_trace
desc: "A complete finite native-run checker with an original top-bit head; its terminal budget remains open after exact recharge and scheduling tests."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:07:31Z
---

# research/models_computation/relational_induction/top_bit_trace

[[research/models_computation/relational_induction/_index|..]]

[[research/models_computation/relational_induction/top_bit_trace/evidence/_index|evidence/]]: Rerunnable exact top-bit identities, complete finite B2 domains, full original-source fixtures, native controls and post-prefix rank counterexamples.

[[research/models_computation/relational_induction/top_bit_trace/failures|failures]]: Exact counterexamples to fixed catalogues, rescheduled head clocks, reset prices, fixed-center ranks and remaining-head scalar ranks.

[[research/models_computation/relational_induction/top_bit_trace/word_carries|word_carries]]: Exact word saturation expressed through the complete original head terminal equation, with the unproved cross-word charge isolated.

***

The target is convergence of every positive integer under the shortcut
Collatz map T. This construction keeps the actual original source n and
the smaller head obtained by deleting its top bit. The tested sufficient
closure B2 remains open. Its source-only transitions and finite countdown
are fully defined; the missing input is successful terminal coverage.

## Original-input reduction

For odd n>1 put b=floor(log2 n), h=n-2^b, and
S_n=[1,n) union Orb(h). Let H consist of the odd n with no descent
below n through clock b. The proved
[[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|top-bit reduction]]
gives the following entire sketch.

1. **Proved:** outer strong induction makes every actual h<n converge.
   Entry of the source into S_n closes the current call. Universal such
   entry is equivalent to convergence, not a weaker open premise.
2. **Proved:** the source and head share their first b native letters;
   at clock b they are y+3^k,y with 0<y<3^k. The full original
   prefix, price and independent later clocks remain part of the state.
3. **Proved:** outside H, the prefix pays. Head-one calls close by
   3->5->8->4->2 or the native OE descent of 2^b+1, b>=2.
   On the remaining calls, b<sigma(h)<=tau(h), where sigma is first
   descent and tau is first arrival in {1,2}.
4. **Proved:** every odd x>1 has a finite complete native run O^a E^e,
   with a=v2(x+1), u=(x+1)/2^a, e=v2(3^a*u-1), ending at
   R(x)=(3^a*u-1)/2^e. Check every point inside it for payment.
5. **Proved:** allow two source runs per step of the original finite
   head certificate. At most 2t runs are permitted for t=tau(h).
   The budget strictly decreases, and each run has finite O/E
   countdowns. Successful leaves are sound. Exhaustion of the budget
   with no payment returns an unpaid obligation.
6. **[GAP B2]:** prove that this obligation is never unpaid for the
   actual originals in H. This is
   [[theory/models_computation/relational_induction/L8266_original_head_two_run_bound/_index|the original-head two-run bound]].
   It would prove convergence together with the preceding steps. Its
   converse and its relationship to any strictly weaker keystone are
   unknown. An implication to another recognized open problem is none
   known here.

The hard step is a boundary inequality, not fairness of an unspecified
source-only search. A finite terminating checker or a closed search graph
does not establish that inequality.

## Exact failures and surviving interface

At n=27,h=11 the source first descends in run 15 while the original
head clock is nine. One run per head step fails. Two runs with a generic
smaller head fail at (27,5). Re-taking the head after two runs gives
57>27 and invalidates the induction price. Compressing the original
head clock to its unconsumed suffix, its first descent, or its run count
also fails. The [failure record](failures.md) states each missing input
and its counterexample.

[[theory/models_computation/relational_induction/L8265_postprefix_center_recharge/_index|The post-prefix family]]
puts arbitrary centered-valuation recharge after the genuine common
prefix, while preserving the original n,h. Four finite members have
complete head certificates and no merger in the displayed source prefix.
They refute both the sum and the maximum of two fixed center valuations
as global ranks. Scalar closeness to the remaining head orbit also fails.

The [word-carry interface](word_carries.md) expresses each local
repetition allowance using the entire original head terminal equation.
It preserves every source carry and both clocks. A bound charging
successive changes of word against that same original certificate is
unproved. This remains a live sufficient route; another sound
asynchronous paid composition is also possible.

## Original-paid compositions beyond the budget proposal

[[research/models_computation/relational_induction/original_price_clauses/_index|The original-price clause construction]]
retains unbounded native escape mergers, an exact fixed-core price
region and a full-provenance Mersenne price gap. Its helper is proved
smaller than the original before any induction call. These clauses
supply successful leaves beyond fixed incoming languages; their full
coverage and global trace remain open. The same account refutes payment
locality and decreasing inverse-head certificate depth, without treating
either failure as a refutation of the actual original-conditioned domain.

## Finite evidence and its scope

The [evidence specification](evidence/_index.md) preserves all required
integer inputs and replay algorithms, without scratch dependencies.

| Complete finite domain | Result |
| --- | --- |
| Odd n<2^24 | 367697 hard calls n>3; all physically descend within 2*tau(h) runs; largest observed ratio is 15/9 at 27. |
| Eligible exponents b(h)<b<sigma(h), odd h<2^20 | 415473 children, up to 183 source bits; all pass. All are hard in this finite domain; no converse theorem is inferred. |
| Every head first-arrival certificate of length <=60 | 6890 eligible source children; all pass. The complete last inverse level contains 28067940 integers. |
| E3, E11, GE_bin | 22 exact finite inputs per family pass the base, prefix or run-budget test. |
| Full native older refill words and post-prefix recharges | Three retained source histories and four new exact originals pass; all head clocks refer to their true top-bit heads. |

The older refill sources retain their complete r,t guards and carry;
their earlier companion (8n+27)/9 is distinct from the top-bit head.
The earlier interface remains in
[[research/models_computation/relational_induction/head_certificate/_index|the general original-head construction]].
No finite table proves B2 or convergence.

## All three ordinary-integer exclusions remain open

The residual targets are absence of any one positive integer with an
infinite native word in each of

    GE_bin = {1101110,1110110}^omega,
    E3     = {110,101}^omega,
    E11    = {11110111000,11110110100}^omega.

Their block affine data are respectively (243;287,251;128),
(9;5,7;8), and (2187;2363,2491;2048), meaning maps (Ax+C)/D.
All have A>D and C>0, so an ordinary positive infinite survivor
would diverge. A full proof here would exclude all three. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors|binary-block decoder supplies the GE_bin interface]].

At finite depth their survivor sets are nested nonempty sets of positive
integers. Their least elements are nondecreasing; absence of an infinite
ordinary survivor is equivalent to these minima tending to infinity.
If bounded, the integer minima stabilize and their common value survives
all depths. No all-depth bound is known here. Periodic tails can be
excluded by the displacement identity, but this does not exclude a
nonperiodic survivor. No equality between real and 2-adic series limits
or Z-number converse is assumed. The older E3/E11 head (n+1)/2 retains
its separate n=3,h=2 base-terminal exception; the top-bit head there is 1.

## Integrality and controls

Every original, head, substitution and native guard is an ordinary
integer. The original price never changes. Finiteness of valuations
supplies a local run, and a real finite head certificate supplies a
budget; neither object is replaced by a profinite limit or a density.
For 3x-1, the sources 5 and 17 have head 1 and disjoint cycles.
For 5x+1, the sources 5 and 17 likewise have head 1 and fail; the
pair (13,5) lies in the same noncanonical cycle and has no inductively
valid head certificate. The head-one OE closing guard used for 3x+1
fails for both controls. All current claims are author-recorded;
there is no proof or refutation of the target.
