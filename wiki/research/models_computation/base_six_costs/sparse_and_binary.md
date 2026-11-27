---
name: research/models_computation/base_six_costs/sparse_and_binary
title: "Sparse matrix boundaries and binary halving normalization"
desc: "Positive products, weighted tracks and three bounded cones fail; binary normalization solves halving but leaves coupled odd and two-block payment open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:09:44Z
---

# Sparse matrix boundaries and binary halving normalization

The [universal matrix construction](registers.md) needs a natural-valued
readout h satisfying h(n)>=h(Tn)+[n odd] on every ordinary unit n>1.
Together with the mod3 flag and a numerical last coordinate, this is
sufficient for convergence. Without the matrix restriction such a
natural-valued payment is equivalent to convergence: under convergence,
the number of odd steps remaining to one is a payment. Necessity is
unknown only for the finite matrix and finite cone certificate.

## Which matrix classes are excluded

[[theory/models_computation/L9494_positive_word_product_obstruction/_index|L9494]]
excludes a strictly positive product of any nonempty digit word, in
every mixed radix 2^a*3^c with a,c>=1. Its lower bound keeps only
segments between adjacent cells both containing a positive separator.
Each term is a bounded-window observable; a gap spanning an unbounded
run of missing separators is not. This local construction transfers
through the exact arithmetic-progression digit count without asserting
independence of different windows.

[[theory/models_computation/L9495_irreducible_weighted_track_obstruction/_index|L9495]]
separately excludes strongly connected deterministic weighted tracks:
one positive matrix entry per column, permitting zero rows. Minimum
and maximum path costs control an incoming state correlated with its
digits. A positive stationary mean contradicts the literal odd-chain
length gain; zero mean makes every integer weight one and the output
bounded. This does not handle general branching or reducible systems.

An unrestricted structural reduction is false.
[[theory/models_computation/L9499_sparse_growth_countermodels/_index|L9499]]
has a strongly connected zero-row family with no zero or positive word
product. It also gives the proper readout length+2^r, where r is a
terminal 1-run, with zero typical log growth but exponential values on
canonical all-one words. It fails 14->7. These examples refute the
unconditioned classification inputs; they do not refute a replacement
that uses universal payment.

## Reset construction and its finite boundaries

[[theory/models_computation/L9496_reset_and_binary_affine_duals/_index|L9496]]
gives three exact positive-cone exclusions. The first covers independent
base-six single-letter resets with every integer growth g>=1 by a
seven-edge polynomial dual. More growth cannot repair that family.

Adjacent-digit guards escape that seven-edge dual. Two exact positive
combinations fit their retained source sets, including a long odd path,
but fail new literal edges at 82->41 and 83->125. A separate 46-edge
dual excludes the entire specified adjacent-guard family with g in
{2,3}. Its failure at g=4 is a scope boundary, not a successful payer.

These failures show why fitting one long expanding path is insufficient:
the same comparison must pay all even and odd source-target pairs under
their correlated canonical guards. None of the fits has a universal
cone certificate.

## An all-input repair for the even edges

Use a binary readout f on odd-part numerals and set

    H(n)=f(oddpart(n)).

Discarding the initial low zeros is finite control, so a nonnegative
integer matrix reader for f gives one for H. It satisfies H(2n)=H(n)
for every positive integer. The numerical final coordinate pays
halving, and the remaining requirement is

    f(n)>=f(oddpart(3n+1))+1

for every odd unit n>1. This changes the radix and the state structure;
the mixed-radix properness and positive-product exclusions do not
automatically transfer.

The bounded first construction has two affine registers, initialized at
(1,0), with six binary coefficients per digit in {0,1}, and outputs
either coordinate. Positive sums of all 8192 outputs, odd-part length
and a constant are excluded by L9496's 65-edge dual. Thus even payment
is genuinely solved in this construction, while odd payment still
fails throughout the tested generating cone.

The same dual has a positive column for

    digit 0: x'=0, y'=2*x+1;
    digit 1: x'=2*y, y'=2*x+y.

This bound-two matrix fails 7->11, so it is not a payer. It establishes
only that the bound-one certificate cannot be extended silently.
More general coupled binary matrices with correlated arithmetic cones
remain unclassified. A larger successful sample still owes initial
membership, every guarded cone image, and every terminal inequality.

## A necessary two-block test

[[theory/models_computation/L9497_binary_block_integer_exclusion/_index|GE_bin]]
asks whether a positive ordinary integer can have its whole parity
tape in {1101110,1110110}. Both blocks have five odd inputs and
multiplier 243/128. After one block the orbit lies in the unit domain.
Universal payment would drop by at least five per subsequent block,
excluding such an infinite orbit. That universal premise is still open.

The complete block maps are (243n+287)/128 and (243n+251)/128,
with source residues 91 and 39 modulo 128. Eventual periodicity is
excluded by ordinary integer divisibility. Arbitrarily long positive
finite lifts and negative real shadows do not exclude an aperiodic
infinite positive source.

For each individual block, nu2(115n+c) drops by seven and is a binary
finite-matrix readout with affine carry control.
[[theory/models_computation/L9498_paired_block_valuation_resets/_index|L9498]]
shows the switching gap exactly: the active valuation changes from
nine to a new valuation of arbitrary height at the other centre.
Two literal block edges exclude every nonnegative combination of the
two valuations, their maximum and minimum, binary length and a constant.

The surviving construction must pay these switches while retaining
whole-source arithmetic correlations. The open target is an actual
coupled readout and its finite cone certificate, either on the complete
shortcut relation or on the two literal block domains as a smaller
construction test. A proof that the block target is strictly weaker
than convergence is not claimed.

The [guarded block interface](binary_block_interface.md) gives an exact
ordinary-integer coordinate, complete canonical products, regular exit gates
and five further scoped reader-cone exclusions. General branching payment
and its terminal cones remain open.

## Other unresolved interfaces

The mixed-radix positive-product argument does not prove its proposed
binary or ternary extensions: structured boundary blocks and terminal
vector growth are not yet controlled. A bounded-leading lexicographic
tuple also needs uniform control of lower-coordinate resets on the
selected zero-drop segments; scalar averages do not supply it.
Ambient undecidability is not an impossibility theorem for an individual
finite certificate.

The asynchronous rank (oddpart(n),nu2(n)) pays every halving edge but
fails 7->11. It does not exclude arbitrary asynchronous comparisons.
All these results concern literal ordinary integer sources. Native
3n-1 and 5n+1 cycles defeat complete all-edge well-foundedness; the
5n+1 map does not preserve the mod3-unit flag. All retained results
have author standing, and the general coupled payment remains open.
