---
name: research/models_computation/source_sensitive_nonvanishing/repetition_prices
title: "Repetition prices and finite collision rates"
desc: "A fixed positive source pays repeated blocks; bounded-run de Bruijn histories refute an unconditional finite rate without refuting a source-conditioned estimate."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:23:06Z
---

# Repetition prices and finite collision rates

***

[[theory/models_computation/L10917_unconditional_native_collision_rate/_index|L10917 refutes the finite rate]].

For y_j=115t_j-9 and epsilon_j=9-d_j,

    q y_(j+1)=p y_j+R epsilon_j.

If equal length-m factors start at i<j and both endpoints exist, subtracting
the two m-step identities gives

    q^m(y_(j+m)-y_(i+m))=p^m(y_j-y_i).

Hence q^m divides y_j-y_i. Positivity, strict growth, and the same fixed
source imply

    0<q^m<=y_j-y_i<lambda^j(y_0+1),
    7m < ell*j+log2(y_0+1).                         (D)

The complexity lower bound liminf p_e(m)/m>=7/ell
follows by pigeonhole: if p_e(m)<=cm infinitely often, among the
first floor(cm)+1 factors two agree with j<=cm, contradicting (D) when
c<7/ell. The two-sided valuation statement holds in its stated
boundary scope: v2=7L only when the first unequal future symbol exists,
and v3=5S only when the first unequal past symbol exists. Otherwise these
are lower bounds. The cancellation of the extra past price uses
5log2(3)-ell=7 exactly.

The qualitative assertion that every infinite native source has a
collision violating (D) is equivalent, by contradiction and vacuity, to
native GE exclusion. It is not shown equivalent to an absolute common
clock floor or to CSU-log. A theorem conditioned on a small original
source could escape the finite counterfamily below, but none is supplied.

### A quantitative collision repair is false, including at run cap two

The frozen FCS-rate proposal asks for an absolute C0 such that every finite
complete-root native word contains an equal-factor pair satisfying

    7m-ell*j >= (2-ell)B-1.05r-C0.                 (FCS-rate)

If true, (D) and y_0+1=115s-8<115s would prove the required T1 source-height
slope, with additive cost C0+log2(115). It is a real sufficient repair of
CS's missing rate, but it is FALSE.

For every h, take a binary de Bruijn cycle of order h, linearized by
appending its first h-1 symbols. Every h-factor is distinct. Encode its
symbols by 0->01 and 1->10. The resulting word has

    B=2(2^h+h-1), runs at most 2.

It has no repeated factor of length 2h+2. Equal-position-parity repetitions
would repeat an h-factor in the original de Bruijn word. Opposite-parity
repetitions of that length force a constant run of length at least h+1 in
that word, also impossible because it repeats an h-factor. Thus every
repeated factor has m<=2h+1, so its leverage is at most 7(2h+1).

Realize this whole finite word from one positive native root as follows.
Compute its exact residue s0 modulo q^B, with deposits d=9-epsilon. If it
has an incoming predecessor, add multiples of q^B until it does not. This
terminates: modulo p at most two residues have predecessors, and q^B is a
unit modulo p. Every forward digit and positive endpoint is unchanged as
a residue constraint. Therefore the B-letter word is genuinely a complete
inverse-root history at its endpoint, not a truncated history with an
unpaid earlier root. All native shortcut guards were replayed in the test.

The exact inequality p^40<2^317 gives ell<37/40. Since r<=B-1,

    (2-ell)B-1.05r > B/40+21/20.

This tends exponentially in h, while 7(2h+1) is linear. No absolute C0 in
FCS-rate exists. The roots vary with h, as is allowed when refuting a
universal finite-root claim. This constructs NO infinite ordinary source.

Exact tested bounded-run instances:

| h | B | r | root bits | collision leverage <= | target minus that upper bound > | R_* |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 526 | 397 | 3680 | 119 | 29.6 | 353101 |
| 12 | 8214 | 6165 | 57496 | 175 | 2181.8 | 5513764 |
| 14 | 32794 | 24601 | 229558 | 203 | 9219.5 | 22012852 |

The rational margins are respectively 1184/40, 87272/40 and 368780/40.
They are exact lower bounds, not floating-point certificates.
These roots are large and their clocks are positive. They do not refute
T1, CSU-log, or a repetition theorem conditioned on a root small relative
to B and r. The surviving quantitative supplier would have to use exactly
that low-root-height regime; finite-word grammar and run cap do not give it.
This is the relevant post-mortem for the CS reformulation.


For the two-sided identities, expand the future recurrence modulo 2 powers:
the first unequal future symbol contributes a unit times 2^(7L), and every
later term has higher valuation. Expanding backwards at 3 gives a first
unequal past term of valuation 5S; the original-source terms have valuation
at least 5i>5S when S<i. At a finite boundary there is no unequal term,
so only divisibility follows. Combining 2^(7L)3^(5S) with the positive
difference bound pays exactly the total matching length, since
5log2(3)-ell=7. It gives no better early-repetition threshold.

All statements are author-recorded. Run the evidence entry point with
`--part collision_rates` for the three exact complete-root counterexamples
and `--part shadow_identities` for finite two-sided valuation checks.
No finite evidence proves an infinite-source statement. The positive
difference argument fails on a cyclic return of either native control
map; no control cycle is excluded by this word argument. The complete
cycles and quinary normalizations remain in the [evidence index](evidence/_index.md).
