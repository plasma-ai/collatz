---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/phase_constraints
desc: "Ordinary source divisibility dominates the tested resonance bills; exact joint phases and repetition certificates leave source-dependent coverage open."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/phase_constraints

***

All arguments here are author-recorded. Put r=9/8 and alpha=log2(r).
For a binary word w of length t define

    P_w=sum_(i<t) epsilon_i 8^i 9^(t-1-i),
    c_w=-P_w*9^(-t) modulo 8^t,       0<=c_w<8^t,
    rho(w)=c_w if c_w>0, and 8^t otherwise.

The ordinary source cylinder is g congruent to c_w modulo 8^t; its least
positive member is rho(w). Reducing final integrality modulo every earlier
power of eight proves all prefix guards. Thus any lower bound valid on the
entire positive cylinder is at most rho(w). This observation does not limit
certificates with genuinely additional hypotheses.

At a position u on the same input,

    g_u=r^u(g+a_u),       a_u=P_(prefix)/9^u in [0,1).

A floor B at that position pulls back as r^(-u)B-a_u. The negative
correction cannot be discarded or changed between comparisons.

## Resonance with its original phase paid

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/ancestry_levels/resonant_pumps|resonant native construction]]
uses an input P 0^n S, with |P|=s and S=0001111111110011.
For its resonant prefixes the position v immediately after P satisfies

    8^(n+3) divides g_v,
    g_v congruent to 5*2^(n-4) modulo 9^s.

The second condition comes from the original prefix congruence
P_P congruent to (9^s+5*4^s)2^(s+n-4) modulo 9^s, multiplied by
8^(-s). Negative exponents of two in modular formulas mean inverses.
This condition is asserted for those resonant prefixes, not arbitrary P.

Write g_v=8^(n+3)m with m>=1. Combining the two conditions gives

    2^(2n+13)m congruent to 5 modulo 9^s.

For n>=0 the positive integer on the left exceeds five. Hence its
difference from five is at least 9^s, and

    g_v >= 2^(n-4)(9^s+5).

For every s>=1 this strictly exceeds the resonant ancestry floor at v,
2^(n-4)(5+2(9/4)^s). Pulling back both by the same affine formula
preserves the dominance. The ternary precision costs the s original
prefix macros; it is not an independently chosen CRT restriction.

The literal witness P=111001, s=6, n=4352 has 4374 native macros.
Its least positive original source has 13122 binary digits, whereas
its ancestry floor has 4356. The evidence reconstructs that source and
replays every input guard. The full alternative native output and its
8767-step clock are retained in the resonance owner's evidence.

The same distinction matters for its twelve compressed placements. At
v_s=ceil((n_s+3)/alpha), with 5*2^n_s congruent to -16 modulo 9^s,
the ordinary zero-run bill at the root is already at least

    2^(3(n_s+3)-alpha*v_s)-1
       > 2^(2(n_s+3)-alpha)-1.

Exact rational logarithm intervals certify these placements. Along the
constructed infinite formal code these bills are unbounded without using
the extra ancestry amplification. The counterexample to a capital envelope
paying only 2^n remains valid, but this formal code is already excluded as
one positive source by ordinary 8^n divisibility. A theorem covering other
actual source tapes is still needed.

## Joint phases and growing precision

At a midpoint with past P and future F of length j, its value h obeys

    h congruent to P_P*8^(-j) modulo 9^j,
    h congruent to c_F modulo 8^j.

Different past words have different ternary residues: the last differing
digit has strictly smaller nine-adic order than the remaining terms.
Different future words have different dyadic residues by their first
differing digit. A positive source for PF realizes each pair. Increasing
that source by 8^(2j) increases h by 72^j, so all sufficiently large
positive lifts of the same midpoint class occur. There are exactly 4^j
joint states, with only the language's own exclusions when 000 is forbidden.

The complete finite check gives, for j=1,2,3,4, respectively,

    full pairs:   4,16,64,256;
    no-000 pairs: 4,13,44,149.

Thus fixed precision without a source-size restriction cannot yield a
missing-pair invariant. Even after the initial source digit budget,
every one of those no-000 pairs occurs in the finite census below.

Growing precision retains more information but does not add an independent
budget. For a length-t prefix put

    x_t=P_t*8^(-t) modulo 9^t,       0<=x_t<9^t.

Then exactly

    x_t=(9^t c_t+P_t)/8^t.

The right side is an integer and is in [0,9^t): use c_t<=8^t-1 and
0<=P_t<9^t. For a fixed ordinary source g with 8^t>g, c_t=g and
x_t=g_t. A bound excluding its short initial source interval is therefore
the original cylinder-location problem. No such growing-precision bound
is proved here.

## Complete finite avoiding-source test

The enumeration retains zero least residues as prefixes; they may lift to
positive sources later. It distinguishes sources by g, and tests whether
the entire maximal native tape avoids 000. Among positive g<2^60 with
at least 23 native macros, exactly 2600 pass; 1209 start with digit zero.
The unique longest is

    g=984228754703373248,
    word=0011110100101010111111100111,       length 28.

Among positive g<2^40 with a full no-000 tape and
8^(L(g)-5)>=g, the complete list is

    208527960696: 0100100101110111101;
    234593955783: 100100101110111101;
    133372944327: 100111001110111100;
      2131747776: 0011001101111110.

In the 2600-source census all allowed joint pairs through j=4 occur at
positions k>=ceil(log8(g)), with the full j-letter past and future
available. Requiring additionally 8^(L(g)-5)>=g still gives all pairs
through j=3 and 141 of 149 at j=4. The missing eight in that smaller
sample are all realized in the wider sample, not forbidden states.

Completeness follows by lifting every cylinder in the height range and
keeping its zero prefix. At reporting depth 23, 8^23>2^60, so every
surviving source is its own unique least representative. For the excess
condition, any qualifying length has 8^t>g for the same reason. The
full native tape is then replayed to its actual failed guard. These are
finite observations, not candidates certified to survive indefinitely.

## Repetition supplies only partial coverage

A factor of length t appearing at u<v has two distinct entrances with
g_v congruent to g_u modulo 8^t. Positive native sources strictly increase,
so g_v-g_u>=8^t. Since g_v=r^v(g+a_v)<r^v(g+1),

    g>2^(3t-alpha*v)-1.

This includes overlapping factors. Thus unbounded values of 3t-alpha*v
exclude a formal tape from one fixed positive source. A suffix in which
every prefix factor of length t recurs by Kt+O(1), with K<3/alpha,
satisfies this criterion. Such an occurrence hypothesis has not been
proved for all positive integer tapes.

Indeed it is false for all formal tapes. In fair independent bits the
probability that the length-t words at u<v agree is 2^(-t), including
overlaps: the t equality constraints form chains and are independent.
A union bound over the v earlier starts gives a convergent sum of
v*2^(-(M+alpha*v)/3). Its tail tends to zero as M tends to infinity,
so the supremum of the repetition exponent is finite almost surely.
This does not decide whether any such formal tape belongs to an ordinary
integer. The remaining input is source-sensitive coverage, not a universal
symbolic recurrence theorem.
