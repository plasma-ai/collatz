---
name: research/record_depth_duality/annular_cycles/source_descent
desc: |
  Shortened native rank certificates, exact quotient carries, and counterexamples to halving, rounded division and uniform diagonal lifetime.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# research/record_depth_duality/annular_cycles/source_descent

***

This is an author-recorded analysis of native source descent, not a
logarithmic lifetime proof. The maps and complete native masks come from
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]].
The confined rank argument retains its source qualifications in
[[research/record_depth_duality/annular_cycles/return_rank|the return-rank account]].
All code paths below are relative to the shared
[[research/record_depth_duality/evidence/_index|evidence owner]].


Keep the native partial increasing maps

    U: 9z' = 8z + eta, eta in {-2,-1,0,1,2};
    V: 27z' = 32z + delta,
       delta in {-14,-11,-10,-8,-7,-6,-5,-4,-3,-2,-1,0,
                  1,2,3,4,5,6,7,8,10,11,14}.

Keep the true phase t in[1,4/3), choosing V below9/8 and U otherwise.
For a confined source set S={3,...,M}, D(w) records original entering
integers, together with their actual endpoint images, after the whole word w.
It is not a newly chosen least residue at a return.

## A proportional-loss shortcut is false

The strongest cheap repair of the one-state rank lemma would make one of
the two first-return extensions lose at least half the surviving sources.
This is false even for native maps and an actual phase cylinder.

At M=24 and w=U, the original domain is

    D(U) = {7,8,9,10,11,16,17,18,19,20}.

The two left returns are U and UV. Their extended words are UU and UVU,
with domains

    D(UU)  = {8,9,10,11,18,19,20},
    D(UVU) = {7,8,9,16,17,18,19}.

Both retain7 of10 states. This refutes the factor1/2 proposal, not every
possible proportional estimate. Even a bound on the number of rank drops
would still require a price for the lengths of the successive return words.
`util/return_halving.py` reconstructs the exact domains and returns.

## A correct repair: stop at the first actual loss

Let r be a return for which D(rw) is properly contained in D(w). Since rw
begins with w, some prefix v of rw extending w already has a smaller domain.
Choose the shortest such prefix among the two return options. Then

    w is a prefix of v,  D(v) is a proper subset of D(w),
    and the original phase cylinder is narrowed, not restarted.

This proves that the finite rank construction can stop before completing r.
The return-word theorem can be applied again to v. A variant prefers the
first prefix that halves the domain, but falls back to a strict loss when
neither return halves it. The half-rank counterexample makes the fallback essential.

Exact first tests keep the same source boxes and every confinement/native
guard. Both versions compare each propagated domain with fresh literal
iteration from the original sources.

| M | first-loss dead-factor length | half-target/fallback dead-factor length |
|---|---:|---:|
|24|56|56|
|96|56|56|
|384|56|46|
|1536|61|46|

For M=1536 the second construction has (prefix length, original rank)

    (0,1534),(1,850),(2,470),(4,224),(6,108),(8,45),
    (11,14),(13,6),(18,2),(24,1),(46,0).

The last original source is18. The offered full first return has length127,
but the actual failure occurs after22 additional letters. This explains a
large part of the full-return157-letter certificate's overhead. It does not
explain a uniform source-dependent bound for such22-letter waits.

These are **dead factors**, not statements that all phases die by their
displayed length. To exclude all confined paths, uniform recurrence still
has to bring that factor to the trajectory. Nor does a confined certificate
by itself exclude a trajectory escaping its box. `util/return_shortening.py` reconstructs the full words, rational phase cells, ranks,
return lengths and original sources.

**Post-mortem.** Prefix shortening removes needless waiting introduced by
the construction. It is a valid implementation/theorem refinement, not a
rate theorem or progress commensurate with closing RET. The next arithmetic
question must price the actual plateaus and final recurrence, rather than
charging the length of a return which the last source never finishes.

## Source division with exact carries

Source descent tries to make one long native path produce a shorter-source
native path at scale roughly z/3. This would offer induction on the original
integer, rather than a class count. The initial rule fails, and the exact
repair below retains a concrete object for further attack.

## Rounded source division is false

Even allowing a core remainder r in{-2,-1,0,1,2}, a source z cannot always
be written z=3q+r so that the quotient follows the same native U/V word.
The native step U(9)=8 has only q=3 at its entrance, but U(3) is undefined.
Changing the remainder at the output cannot fix an undefined input guard.

Enlarging the remainder window is not automatically a repair. For scale3
and |r|<=8, the genuine two-letter path

    76 --V--> 90 --U--> 80

has no compatible native quotient path. Scale2 and scale4 also fail in the
small exact tests. `util/quotient_carries.py` contains
the searches and witnesses. This refutes those finite-window proposals;
it does not refute every division construction.

## The exact carry interface is proved

Use the unique balanced digit r in{-1,0,1} in z=3q+r. Write a native step
as Qz'=pz+eta, with (p,Q)=(8,9) or(32,27). If z'=3q'+r', then exactly

    Qq' = pq + gamma,
    3 gamma = p r + eta - Q r'.

Retaining r,r' and eta makes this bidirectionally equivalent to the native
integer edge. The original entering q and r are fixed by the original z;
they cannot be reselected at each temporal boundary. Translation by3Q
at the source verifies that enumeration modulo3Q is complete.

The complete one-level projected digit sets are

    U: {-6,-5,-3,-2,-1,0,1,2,3,5,6},
    V: every integer from -23 through23.

They are not the native digit sets. In particular, forgetting the residue
edges allows the false common coarse fixed point q=3: use gamma=3 at U
and gamma=-15 at V. Each digit genuinely occurs in a projected native edge,
but they cannot be concatenated arbitrarily.

With the carries retained, a constant q=3 means z lies in{8,9,10}.
The only edges which remain in that fibre are

    8 --V--> 10 --U--> 9 --U--> 8.

Its longest true-phase word has six successful returns:

    9 --U--> 8 --V--> 10 --U--> 9 --U--> 8 --V--> 10 --U--> 9.

All exact rational phase factors of length7 fail to stay in the fibre.
The periodic cycle is allowed locally; it cannot be the infinite irrational
driver. This is a small complete test of carry consistency, not an
all-source lifetime bound. The projected-digit tests exhaust all27 and81
input residue classes; the fibre test exhausts all factors through length7.

There is also a limited genuine descent statement. If a whole native path
has one fixed residue r modulo3, represented by a fixed r in{-2,...,2},
then q_n=(z_n-r)/3 follows native maps wherever defined. Its new U digit
is(eta-r)/3 in{-1,0,1}; its V digit is(delta+5r)/3 in[-8,8], a subset of
the native V digits. Ordinary integrality of the original path supplies
these congruences. This statement says nothing about the cost of changing r.

**Remaining failure point.** The exact division array admits changing
digits and changing coarse quotients. No bound prices their total history,
or the number of carry rows needed to sustain a true-phase path. Treating
each row as another native trajectory is false because its digit alphabet
has enlarged. The native finite-speed envelope only bounds the required
digit width by O(log(z_0+n)); it supplies no lower bound on that width.
An effective temporal-versus-width inequality could yield RET, but is not
proved and is not claimed strictly weaker than RET. The practical new
operation is finite carry-state elimination while retaining both real
return words, illustrated by elimination of the false q=3 core.

**Post-mortem and next exact test.** Do not retry rounded division or an
independent enlarged-digit relaxation. A credible same-frame continuation
is to compose the exact carry-labelled relations for both returns on the
original source domain, allowing the VUU cycle, and test whether their
compatible mixed histories force an extra ternary row. The one-row
construction and its false-positive control have been first-tested here;
the missing mixed-history estimate remains an open input, not a result.

## Counting and diagonal alternatives

## The counting estimate has a limited scope

For a fixed U/V word, with u U's and v V's, ternary lifting gives
C=5^u 23^v residue classes modulo Q=3^(2u+3v). Hence the elementary
interval estimate is at most MC/Q+C. At balanced frequencies its optimized
power is about M^0.844. That shows this particular absolute error bound
does not eliminate a final ordinary source.

The stronger claims that this proves *no counting method* can work,
and that every Fourier error is bounded below by the square-root class
count, are false. Parseval is a norm identity, not a lower bound on a
specified interval's signed discrepancy. Already the native U classes
S={0,1,2,7,8} modulo9 and I={3} give intersection0 and discrepancy5/9,
less than sqrt(5); the full period has discrepancy0. A phase-sensitive
Fourier argument is not ruled out. The asserted universal Riesz-product
ceiling has therefore not been established. No new Fourier estimate is
claimed here, and RET is not proved equivalent to a standard Collatz
stopping-time assertion.

## A uniformly bounded diagonal lifetime is false

The F_m path does start at its own specified minimum m. That is useful
scope, but it does not make the lifetime uniformly bounded in m.

For any prescribed n>=1, set m=2*3^n. Along the first n letters of the
anchored critical word, all pre-step values are divisible by3. Thus every
native B correction is zero, every A guard holds, and

    d_j = m * 2^s_j / 3^j,  s_j=ceil(j log2(3)),  0<=j<=n.

These values lie in[m,2m), and the pure cutoff chooses exactly the native
F_m branch. This is an ordinary positive even diagonal source surviving n
steps. The family gives a logarithmic lower scale, and refutes only an
absolute lifetime bound. It leaves an O(log m) upper bound, all-window CUT
and the prescribed-source problem open. Exact first tests use n=1,2,5,10,
20,40; these are specified family members, not a larger census.

There is also no automatic identification of diagonal F_m lifetime with
H(M): the latter is the unrestricted induced gap operator over sources
3..M. Comparing the two requires the retained triple/window bridge.
