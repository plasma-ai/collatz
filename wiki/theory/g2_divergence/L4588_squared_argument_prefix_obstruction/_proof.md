---
name: theory/g2_divergence/L4588_squared_argument_prefix_obstruction/_proof
title: "Proof: Squared-argument valuation and the complete prefix-square repair"
desc: "An omitted cross term fixes the naive lift at bounded precision; its exact source-preserving repair is the ordinary prefix square."
tags: []
sources: []
created: 2026-10-28T17:42:27Z
updated: 2026-10-28T17:42:27Z
---

# Proof: Squared-argument valuation and the complete prefix-square repair

***

Let p be odd, q=2^a with integer a>=1, p>q, D=p-q, and let an integer history satisfy

    q y_(i+1)=p y_i-Ds_i, s_i in {0,1},
    B_N=D sum_(i<N) s_i p^(N-1-i)q^i,
    L_N(Y)=p^N Y-B_N,
    B2_N=(p^2-q^2)sum_(i<N)s_i p^(2(N-1-i))q^(2i),
    R_N(Y)=p^(2N)Y^2-B2_N.

L_N(y0)=q^N y_N is the ordinary prefix. For an infinite binary tape,
write A(X)=sum_(i>=0)s_i X^i. The extra value actually
introduced by the squared argument is

    eta=(1-r^2)A(r^2), r=q/p.

It is not known to equal y0^2, or to be an ordinary integer at all.
Substitution eta=y0^2 gives the concrete candidate R_N. The formulas below make this substitution and its missing cross term explicit.

### The omitted cross term: false precision claim

Squaring the legal recurrence gives exactly

    R_N(y0)=q^(2N)y_N^2
      +2pD sum_(i<N)s_i(y_i-1)p^(2(N-1-i))q^(2i).       (1)

Suppose the prefix starts 0^j 1^ell 0, ell>=1. At the end of that
one-run y_(j+ell)-1 is odd, and the one branches give
v2(y_j-1)=a ell. The run's summands in (1) have valuations

    1+2a j+a ell+a(i-j), j<=i<j+ell.

The first is uniquely smallest. Earlier summands vanish, and all later
summands and the endpoint term have greater valuation once
N>=j+ell+1. Consequently

    v2(R_N(y0))=2a j+a ell+1, N>=j+ell+1.              (2)

This is a bounded precision, not twice the prefix precision. An infinite
growing binary integer path cannot be eventually all zeros or all ones:
that would make y_t or y_t-1 divisible by every q-power. Thus the first
finite one-run obstruction applies to the hypothetical infinite binary
instance too. It defeats this substitution, not GE_bin.

At p=243,q=128, the complete original substitution y=(115z+172)/36
gives the coefficient vector (constant first)

    (172^2 p^(2N)-36^2 B2_N,
     2*115*172 p^(2N),115^2 p^(2N)).

Its leading coefficient is odd, so full content is odd. Formula (2)
becomes the exact primitive valuation 14j+7ell+5. Fixed forty-letter
original lifts give precision 12 for 10..., 26 for 010..., 33 for
0110..., and 47 for 00110..., at every tested later prefix. The claimed
14N+4 precision is false on these actual finite original histories.

### Repair 1: price the cross term

Pull every y_i in (1) back to the same source and put

    C_N(Y)=sum_(i<N)s_i(p^iY-B_i-q^i)p^(2(N-1-i))q^i.

As an exact identity of integer polynomials,

    R_N(Y)-2pD C_N(Y)=L_N(Y)^2.                         (3)

It follows by telescoping the squared recurrence. Coefficient comparison
independently verifies it in every tested original history. The repair
retains the source but supplies exactly the ordinary-prefix square.

All content is paid. If the complete linear pair is (A,B) with content
g, the square's content is g^2. For primitive heights H1,H2,

    H1^2<=H2<=2H1^2.

Both actual valuation and consistently certified precision double.
The square's surplus therefore lies in [2S_linear-1,2S_linear]. There
is no new positive delta. Its correct integer consumer is

    2^nu <= H2(1+z0+z0^2).

A linear deficit ceiling log2(z0+1) does not apply to a
quadratic polynomial. Linearizing at the fixed z0 pays that source in
the new coefficients; it does not remove this cost.

### Repair 2: keep the extra value independent

This avoids the false substitution but produces a relation in y0 and
eta, not a known ordinary integer at y0. The exact open input is an
additional rational/integer relation between eta and y0 with paid
height, or independent control of the cross-digit series. Eliminating
the cross term using only the alphabet identity returns (3).
Coefficientwise multiplication is not multiplicative evaluation.

For ordinary prefix powers the same content calculation gives
L_N(Y)^d. Its content is g^d and primitive height is between H1^d
and 2^d H1^d, while the consumer ceiling grows with degree too.
This is a scoped statement about prefix powers, not arbitrary nonlinear
auxiliary constructions or a no-go theorem for HP.

### Tests and controls

The evidence module `util/two_evaluation.py` under the linked evidence
entry point recomputes exact coefficients, full gcds, nonzero values,
guaranteed and actual precision, primitive heights and diagnostic logarithms.
Its optional JSON output is disposable and is never read as a premise.
Seven retained twenty-letter conductor-107 fixtures and seven
forty-letter extensions are checked. Each source is fixed throughout
its test, and its literal shortcut macro sequence is verified. The
extended fixtures have different sources from the twenty-letter ones;
none supplies an infinite fixed original source.

The mixed forty-letter examples with unchanged trailing content have
about 36.99 additional certified deficit bits from N=20 to 40 after
the repair. This is not a uniform loss theorem: the all-zero finite
word has large odd content and different behavior, while (3) and the
primitive-square bounds still hold exactly. Its source cannot continue
the zero word indefinitely.

Controls include the full-digit ceiling seed-four zero line for p=243
and p=3125, the fixed full-digit seed-four orbit, the growing binary
denominator-two orbit p=3,q=2,y0=27, shortcut 3x-1 cycles at positive
seeds 5 and 17, and a 5x+1 orbit. The denominator-two candidate has
valuation two after its first one-run, an explicit legal binary
counterexample to free doubled precision. Every completed square obeys
its full degree-dependent integer consumer. Cycles lack DIV; no
quinary divergence is inferred from finite sampling.

Post-mortem: the missing cross term was the unpaid arithmetic input.
Paying it gives a prefix square, and retaining eta independently leaves
a relation to prove. These two repairs do not settle the general
nonlinear supplier. The selected-source supplier and auxiliary-polynomial nonvanishing remain
open, as described in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/auxiliary_methods|the auxiliary-method account]].
