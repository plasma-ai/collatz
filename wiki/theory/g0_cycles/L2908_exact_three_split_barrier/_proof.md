---
name: theory/g0_cycles/L2908_exact_three_split_barrier/_proof
desc: "A contracting de Bruijn token word defeats every exact-three split, while its entire token family has an elementary integer interval exclusion."
tags: []
sources: []
created: 2026-10-26T13:47:01Z
updated: 2026-10-26T13:47:01Z
---

# theory/g0_cycles/L2908_exact_three_split_barrier/_proof

***

All concatenations are chronological. The full maps are those on the card;
a letter A contributes (v,a)=(12,17), and B contributes (10,16).
Put F=AB^20 and G=AB^21.

## The literal word and its conductor

Use the binary de Bruijn word of order 13 obtained by concatenating the binary
Lyndon words whose lengths divide 13, in lexicographic order. The retained
program specifies the recursive generator, and the complete output is held
in `evidence/assets/word.txt`. The finite check proves there are 8192 tokens,
4096 of each kind, and every cyclic 13-token window is distinct.

Expand the two tokens. The macro word has 176128 phases and

    v=1777664,  a=2826240,  D=2^a-3^v>2^(a-1).

These are exact integer comparisons. Distinct token windows make the token
word primitive. Any period of the expanded word preserves its A positions
and successive B runs, hence would induce a token period. Thus the expanded
cyclic A/B word is primitive as well.

## Every actual split has a large core

Let Y_i=C_i/D be the rational phase values, with C_i the integer full
numerator at that rotation. For a split from phase i to phase j,

    kappa(P,Q)=D*(Y_j-Y_i)=C_j-C_i.

The [[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_proof|common-context identities]]
are

    v2(C_j-C_i)=5+a(common future),
    v3(C_j-C_i)=2+v(common past).

They depend only on the A/B maps. In particular each difference is nonzero;
primitivity makes each common context finite, and the first mismatches have
exact valuations five and two respectively.

The concatenated common past and future contains at most 13 A letters.
Otherwise it contains 13 complete B runs between successive A letters,
giving two equal cyclic 13-token windows. Every run has at most 21 B
letters, so the common context contains at most 21*14 B letters. Its
physical odd count is at most 12*13+10*21*14=3096. Since
a(H)<=8v(H)/5 and 3^5<2^8, the full removed factor satisfies

    2^[5+a(common future)]*3^[2+v(common past)]
      < 2^[(8*3096+41)/5] < 2^4962.

The exact phase-enclosure calculation gives every distinct pair a gap
at least 2^-17. It uses scale S=2^512. An interval [l/S,u/S] is propagated
under (pY+c)/2^e to

    [floor((p*l+c*S)/2^e)/S,
     ceil((p*u+c*S)/2^e)/S].

Iterate from zero to enclose the affine constant tau of the whole word.
With r_l=floor(S*3^v/2^a), r_u=r_l+1<S and
tau in [t_l/S,t_u/S], the fixed point has integer interval endpoints

    floor(t_l*S/(S-r_l)),  ceil(t_u*S/(S-r_u)).

Propagate this interval around all 176128 phases. Sorting their lower
endpoints, the checker proves each next lower endpoint exceeds the previous
upper endpoint by at least 2^(512-17). This proves separation for every
pair without enumerating quadratic many full numerators. The rounding is
directed with integers; no floating or cached output supplies the premise.

Consequently every full 2/3-free core satisfies

    K > 2^(2826239-17-4962)=2^2821260.

The exact power 3^1777664 has 2817531 binary digits. Thus K>3^v and
every split fails 3^(2v)>720^2*K^2*v^30, even if its polynomial factor
is removed. This is a counterexample to a universal split supplier, not to
the sufficient certificate for a pair which actually passes it.

## An unconditional repair for the entire token family

Both F and G are affine maps with slope strictly between zero and one and
positive forcing. Their fixed points f and g satisfy

    18<g<19<20<f<21,

as checked by exact numerator/denominator comparisons. Neither fixes 19.
A composition of increasing strict affine contractions has fixed point
between the smallest and largest of their individual fixed points: writing
each map as x -> lambda*x+(1-lambda)*c makes the composition's fixed
point a convex combination of the c values with positive weights. The same
holds for every cyclic rotation. Hence every seed phase of any nonempty
cyclic F/G word lies in (18,21).

An integer fixed point makes all intermediate macro phases integers.
Indeed at a prefix/suffix cut closure reads
s*(pY+c)+b*q=q*r*Y. The denominator q is a power of two and s is odd,
so q divides pY+c. Each macro map also has odd numerator multiplier and
odd forcing, with even denominator. An integral input/output step therefore
has odd input. Every seed phase would consequently be the sole odd integer
19 in (18,21). Neither F nor G sends 19 to itself, a contradiction.

Thus every word in this contracting-token family is nonintegral, including
the complete all-splits counterword. This elementary repair has no logarithm
premise and no bound on token count or order.

## The separate initial-cell tail also survives

The first half of the 8192 tokens ends at macro phase 87674. Cutting there
gives seed odd counts (884932,892732) and a 2823861-bit core, with removed
valuations (1353,646). Direct calculation gives K<D and nondivisibility of
the whole numerator by D. At V=v+884932, the stronger delayed-tail check
using K<2^a is

    2^(47V+48v-60a) > (720^2*V^30)^30.

The left exponent is 40895484, whereas the right side has 19780 binary
digits. This verifies the second repair of
[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|L2906]]
for this actual pair. Its recursive-family conclusion retains L2906's
qualified L328 premise. The direct interval exclusion above does not.

## Scope and post-mortem

Retaining the exact power of three removes the exponent relaxation in the
coarse certificate, but a far conductor can still be exponentially larger
than 3^v. Distinct short contexts prevent every cut from removing that gap.
The stronger supplier therefore fails as an unrestricted assertion too.

This witness is far from the equal-power boundary. It does not decide the
near-cell version of exact-three selection. Its bounded fixed-point interval
also supplies a genuine integer-sensitive repair, outside a bound depending
only on word length and cut core. Arbitrary run profiles do not share that
small interval. Near-cell selection, interval covers for further token
families, a valid reduction to shorter seeds, and original-source coverage
remain open. No whole-cycle exclusion is inferred.

The general cut identity accepts the positive 3x-1 cycles through 5 and 17,
the 5x+1 cycles through 13 and 17, and the negative 3x+1 cycles through
-1,-5,-17. Their maps do not have this token family's fixed points in
(18,21); the repair does not assign that interval to the controls.
