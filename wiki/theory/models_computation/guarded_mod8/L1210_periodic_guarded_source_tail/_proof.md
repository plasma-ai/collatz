---
name: theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_proof
desc: "Prescribed words in rational periods and a polynomial source bound by component itineraries."
tags: []
sources: []
created: 2026-10-24T17:40:00Z
updated: 2026-10-24T17:40:00Z
---

# theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_proof

Use the notation and exact endpoint family of the
[[theory/models_computation/guarded_mod8/L1210_periodic_guarded_source_tail/_index|claim statement]]. The proof consumes only
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 Section D for finite-word occurrence]] and
[[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_index|L1209 for the carry and bridge estimates]].
Write U=10110110 and W=10110110110 throughout this page.

## Periodic construction and source estimate

The all-W residue need not contain a general lower automaton's killing
word. Its periodic digit pattern cannot be assumed typical for every
automaton. The following construction repairs that limitation.

**Periodic-word lemma.** Using the author-recorded fixed-window
arithmetic input of L1201 Section D, for every fixed binary word e, and
every fixed initial U/W block prefix, there exists an expanding U/W
block word beta extending that prefix whose negative affine fixed point
has e in its purely periodic binary digits (read most to least significant).

Write a block map as lambda_i n+b_i. For independent U,W blocks with
probabilities 3/10,7/10,

    rho=E(lambda_i^(-1))=10624/10935 < 1.

If a concatenation has multiplier Lambda and offset b, then

    S=b/Lambda = sum_i (b_i/lambda_i)
                           product_(j<i) lambda_j^(-1).

Its expectation is uniformly bounded by
E(b_i/lambda_i)/(1-rho). A fixed initial prefix changes this bound only
by a fixed finite constant. With probability tending to one Lambda>=2;
on a fixed positive-probability event S is bounded. On their intersection
the negative fixed point x_*=-S/(1-Lambda^(-1)) has bounded real magnitude.

Write x_*=-P/D with P,D>0 and odd D, and let q_i/D be its successive
binary carry states. They obey x_(i+1)=(x_i-bit_i)/2. After a bounded
number of digits, depending only on the real magnitude bound, x_i lies
in (-2,0). The next zero digit puts it in (-1,0). The integer carry
states {-D,...,-1} are then invariant, and their digit transition is a
bijection. The digits from that point are purely periodic.

L1201 D supplies, with probability tending to one, an occurrence of
0 reverse(e) well beyond that bounded initial position in the low-to-high
digits of the finite Terras residue. Those finite digits agree with x_*,
because the fixed point -gamma/(3^a-2^m) equals the Terras residue modulo
2^m. The occurrence therefore puts reverse(e) in the pure period. This
proves the assertion with the order of choices made explicit: choose
the real bound first, then a sufficiently long finite block word.

Fix such a beta and use sigma=beta^k. Its Terras suffix is a truncation
of one fixed rational periodic word. Occurrences of e now have a bounded
gap, independent of k. This replaces an unproved tail bound on the
nonuniform bottom interval by a deliberately chosen periodic interval.

**Source-tail consequence.** Let Y be any fixed nonnegative natural
weighted automaton. Assume every component that no word kills has
uniformly bounded internal products. Choose e killing every other
component (concatenate one killing word per component). Use the beta
just constructed, and force any output word of length C log(m), for
any fixed C, in the same interior free interval. There is a fixed exponent
p, depending on Y but not on C, for which

    Y(x0) <= K m^p

holds with conditional probability tending to one.

To see this, in each uniform source piece every e-free interval has
length <=G=c_e log(m) outside a vanishing exceptional set. A disjoint
packet union bound proves this with c_e fixed; the bridge has length
O(log m) and nearly uniform marginal by (CT), so the same bound works
there for every fixed C. The periodic bottom interval has bounded
e-free gaps. The finitely many joins increase G only by a fixed factor
and an additive constant. No independence between pieces is needed.

A contributing weighted path visits each support SCC at most once.
Its sojourn in a killed component cannot contain e and has length O(G).
Each such internal product is bounded by (D M)^(O(G)), where D is the
matrix dimension and M>=1 bounds letter entries. The other internal
products are bounded by hypothesis. There are finitely many component
itineraries and O(ell^D) choices of crossing positions. Summing gives
the displayed polynomial bound. The exponent is fixed before selecting
the output forcing coefficient C; enlarging C does not enlarge the
packet-gap constant c_e.

This supplies a weighted source estimate for the stated bounded-survivor
class and chosen periodic parity families. It does not put a heavy
accepted path at x1.
A repeatable internal product of weight >=2 supplies a heavy factor, but
its entrance and exit must survive the actual endpoint configuration.
That support obligation remains separate and open. In the Z example
every zero run contributes regardless of its surrounding word, so the
obligation was automatic and L1209 completes that special test.

The fixed coefficient K may depend on C, while p need not. For clarity,
choose G=c_e log(m) so that a union bound over O(m) starting positions
gives a vanishing probability of an e-free G-interval. The bridge has
only O(C log m) positions and a marginal whose total-variation error
tends to zero for every fixed C, so the same c_e works as m tends to
infinity. Constants at the finitely many joins and in the period can
be absorbed into K. When there are no killed components the component
decomposition alone already gives a deterministic polynomial bound.

## Exact witnesses and scope

The evidence asset
`wiki/research/models_computation/guarded_mod8_termination/evidence/assets/heavy_windows.json`
contains two block words for e=0000000000 and e=0100110101010001.
Both have m=413 and a=262. The checker recomputes their fixed-point
fractions and verifies that the carry state at the indicated occurrence
lies in [-D,-1], which certifies that the occurrence is in the pure period.
It does not infer periodicity by scanning a finite prefix.

This construction uses rational congruences only to select finite positive
numerals. It does not treat the negative rational fixed point as a positive
orbit, and no cyclic control is certified. The argument is author-recorded;
the two exact instances do not independently establish the universal lemma.
