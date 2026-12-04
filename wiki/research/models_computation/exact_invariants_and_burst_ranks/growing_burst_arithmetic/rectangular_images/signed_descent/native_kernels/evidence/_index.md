---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence
title: "Exact finite native-kernel evidence"
desc: "Exact native kernels and lifts, Padé source prices, binary Toeplitz height witnesses and finite useful-row tests."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# Exact finite native-kernel evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/main.py|main.py]]: ...

***

The evidence is a deterministic author replay of finite inputs. It
checks all 33 native arbitrary-conductor banks, nineteen nested banks
on four unchanged originals, four fully lifted coefficient-height
repairs, three exact rational dual projections, four larger retained
signed rows and the actual positive cycle controls. It proves no
infinite-orbit exclusion, asymptotic slope or optimum over all words.
The digit-series module also checks forty-six Padé banks, all 4672
binary words in three small dimensions, five recurrence-kernel height
witnesses and the retained shared-value counterexample.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/main.py
```

Dependencies are the repository Python environment and python-flint,
set to one thread. Arithmetic uses Python integers, Fraction, and
exact FLINT integer/rational matrices. All obligations remain active
under Python -O through the shared Checker; logarithms only summarize
sizes. Exact rational comparisons distinguish a strict source ceiling
from a rounded equality. The script writes disposable records under
output/ and exits nonzero on any failed obligation. The full domain
normally takes a few minutes, dominated by the largest nested bank.

## Declared inputs

The arbitrary-conductor banks use noncontracting burst prefixes of
27, 703, 2^61-1 and 2^127-1 at available lengths J in {8,12,20,32},
with t=floor(J/3) and floor(J/2). Primitive short chains at r=4,8,32
are reconstructed with both the original 86-step acquisition and the
78-step companion clock, then use available lengths J in {8,12,20}.
These are 33 banks in total. Full intermediate valuations and the
primitive short-chain gcd guard are checked.

The nested banks keep each original fixed and use J=8,12,16 for 27;
J=8,12,20,24 for 703; and J=12,24,32,48,64,96 for each Mersenne
source, always with t=floor(J/3). Later prefixes can descend below
the original; their minimum is recorded, and they are not presented
as noncontracting evidence. The four coefficient-height repairs use
(n_0,J)=(27,12),(703,12),(2^61-1,32),(2^127-1,32).

The calibration countertests include words 00 and 010, the polynomial
(2-z)^5 on the all-zero ten-digit word, unscaled pseudo-sources at
t=2,8,64, and least native realizers at J=8,12,14. The latter use
exact rational projectors and the complete primitive integer kernel.
The four retained signed rows in assets/signed_rows.json have lengths
60,96,128,200. They were selected by deterministic finite bit-flip
search; verification replays the exact words and rows rather than
rerunning discovery. Only the displayed rows and their certificates
are asserted, not search optimality or completeness.

The literal cycle controls use 3x-1 at sources 5 and 17, and 5x+1 at
sources 13 and 17. Every multiplier and signed affine constant is
reconstructed, with zero full return defect. No finite quinary trace
is interpreted as divergence.

The digit-series banks use two length-80 binary words from Python's
Random(8177), the length-80 Thue-Morse prefix and the alternating 01
prefix, at N in {8,12,20,30,40} and theta in {1/5,1/2}, with
M=ceil((1+theta)N). Six more banks use the least native realizers at
J=8,12,14 and N=floor(J/(1+theta)), without extending their words.
Each bank has an exactly checked separating basis row before source
payment; none of these six native banks has an affordable tested basis
row. The integer identity and Q^M divisibility are checked on every
native row. A conditionally executed zero check is not represented as
an attained affordable witness.

The exhaustive word domains are (N,M)=(4,6),(6,9),(8,12), with
64,512,4096 words. The claim is a separating returned basis row for
each of those finite words, not optimality or a theorem for larger N.
The Toeplitz obstruction uses t=8,16,32,64,128, N=5(t+1) and
M=6(t+1). Its complete three-dimensional recurrence kernel and its
embedding in the larger Toeplitz matrix are checked exactly. The
height theorem itself has a separate algebraic-norm proof.

The cross-value counterexample uses the literal word 011010011001
and the two coefficient rows displayed in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/separation|separation argument]].
It verifies the native source, the Padé constraints, the two nonzero
evaluations, their source-zero values, and the exact nonzero determinant
vanishing at 128/243. The remaining digit-series controls are the
all-zero N=2,M=6 rank counterexample, the formal 0111... forcing
endpoint, and periods 0,1,01,001 with nonpositive rational sources.
Seven additional full-conductor replays use J=12 and t=floor(J/3)
at 27,703, the two Mersenne originals and the three short-chain
originals above, with complete l1 image costs and retained lifts.

## Mathematical relation to the claims

L8191-L8194 have separate exact proofs. These finite checks
exercise their hypotheses and the failure cases of proposed stronger
inferences. Full HNF transformations certify each integer kernel and
image; LLL changes preserve its integer span. Every source-zero and
useful image row retains its integer lift. The fixed 2^60 embedding
used only for exploratory calibration row selection is not claimed
to return a complete basis. The remaining cofinal useful-height
estimate is explicitly open on the owning argument.

`assets/README.md` and `util/README.md` describe the files in those
folders.
