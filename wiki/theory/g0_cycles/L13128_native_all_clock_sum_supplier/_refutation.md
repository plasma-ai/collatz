---
name: theory/g0_cycles/L13128_native_all_clock_sum_supplier/_refutation
desc: "A floor-qualified native word defeats every all-clock sum-of-increments certificate."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L13128_native_all_clock_sum_supplier/_refutation

***

Write C(w)=sum_(t=0)^(K-1) 3^(K-1-t)2^P_t, where P_t is the literal
prefix clock. Since C_i is odd, B_i is even and every displayed numerator
N is odd and nonzero. Its coefficient norm is at most five. Ordinary
admission D|C_i implies D|N and core6(N)>=D. This valid consumer does
not imply the native supplier stated on the card.

## Exact counterexample and exhaustive decision

The literal input is `wiki/research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/assets/dip_11.json`.
It is a sampled count-preserving word with clocks in {1,2,3}; the input
itself, not its discovery procedure, is the witness. Exact reconstruction gives

    K=15601, A=24727, g=1, floor(min C_i/D)=376867,
    counts of clocks 1,2,3: 6590,8896,115.

Coprime K,A imply primitivity; odd K precludes an actual equal half.
The full scan covers all 121703401 pairs i<=j, every k and both signs,
including repeated phases. It produces 6590 candidates. Every candidate
has i=j=k, sigma=-1 and a_i=1, and is exactly N=D, since
2B_i-C_i=D at a clock-one phase. There is no strict numerator.

The [[research/g0_cycles/nonaffine_words/source_selection/scans|candidate reduction]] applies without a bound on the valuation: exact integer floors give
an error below three in N/D. At the first differing ternary digit p,
strictness requires floor distance at most 3^p+3. The trie enumerates
that interval; residues equal modulo 3^39 are emitted unconditionally.
Python computes every full integer N and strips its complete valuation.
Checked input floors have 71 bits, below the implementation's 120-bit
limit. The program fails on incomplete output. Small cubic comparisons
and a separate integer-floor audit of the lowest 1000 phases (1001000000
tuples) also give no strict tuple; the latter is supplementary, not the
basis for completeness on all phases.

## Scope and repairs

This word even passes the sufficient repeated-window filter. Integer
inequalities in the replay certify 51<Omega<52 and
28<log2(K/(3 Lambda))<29, where Lambda=A log 2-K log 3 and Omega
includes the cyclic seam. The sufficient length in L11688 lies in
[65,132]; all length-32 factors are already distinct. This does not
exclude other two-sided or actual-value window certificates.

The same word has 40 strict pair certificates, in two exact unit-transport
classes of sizes 18 and 22. It therefore does not defeat the combined
pair and increment strategy. Signed increments B_i-B_j+sigma C_k give
five strict tuples, including (i,j,k,sigma)=(2493,5107,12900,1), v3=7
and core6(N)/D approximately 0.6188210661. The pair-free L11685 input
also has 15 strict signed tuples. Those are successful repairs of the
specified first tests, not a universal selection theorem.

For binary clocks, the signed family contains transported pair witnesses:
if a_i=2,a_j=1 then B_i-B_j+C_(i+1)=(C_i-C_j)/2; if a_i=1,a_j=2,
then B_i-B_j-C_(j+1)=(C_i-C_j)/2. Equal clocks transport a pair by a
unit of Z[1/6]. Two distinct rotations of a primitive binary word must
reach a first unequal clock; at that pair the difference has v2=1.
This explains inherited signed hits and does not prove additional overlap.

The counterexample is native, with forcing D, rather than ordinary.
It refutes exactly the stated native supplier. Ordinary-only selection,
height-matched adaptive cells and L526 remain open. The replay retains
the 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and 17,
and L11675's native G=5 example with its original forcing.
