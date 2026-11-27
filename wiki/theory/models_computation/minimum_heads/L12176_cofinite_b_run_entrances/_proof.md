---
name: theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_proof
desc: "Complete argument for L12176, including admission, original prices and precise limitations."
tags: []
sources: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T17:07:35Z
---

# theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_proof

***

Use T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. Write
A_t=3^O_t/2^t, with O_t the number of odd inputs before time t,
and L(x)=lim_t T^t(x)/A_t wherever the limit is finite.

Author-recorded. Let A=110, B=101 for shortcut3x+1, r=9/8, and let C
be the infinite block code whose A-runs all have length at least5 and
whose B-runs all have length at least3, starting at an A-run boundary.
All statements refer to one positive ordinary source with its actual
infinite word. No ordinary infinite realization of a symbolic code is
asserted. E_min9, the repeated short-A cases, and H1 DOMAIN remain open.

The proof derives the C supplier explicitly. The entrances in section2
apply at actual initial A-runs of length3 and4, paying every earlier clock.

At block boundaries the source maps are(9x+5)/8 and(9x+7)/8.
Summing their positive affine increments gives
L(n)=n+5+(2/9) sum_(B at j)(8/9)^j, with j starting at zero.
Thus L(n) is finite and positive, the boundary values tend to infinity,
and so does the full source orbit. Monotonicity of normalized completion
quotients extends this boundary limit to all shortcut times.

## 1. An explicit cofinite B-run supplier

Put

    p=13041/16384,
    F(x)=p(x+5)-5=(13041x-16715)/16384.

For m>=3 define the complete bit word

    H_m = 111000111 (110)^(m-3) 111110101110010.           (1)

It has length3(m+5) and odd count2(m+5). With the convention
T_U(x)=(3^O(U)x+C(U))/2^|U|, its carry is

    C(H_m)=347409*9^m-216004*8^m
          =52164*(9^m-8^m)+5*(9^(m+5)-8^(m+5)).          (2)

Direct affine composition gives

    T_(H_m)(F(x))=F(T_(A^5 B^m)(x)).                    (3)

For clarity, the carry of A^k B^m is

    5*(9^(k+m)-8^(k+m))+2*8^k*(9^m-8^m).

Substitution proves both coefficients in (3). Formula (2) also follows
by composing the fixed nine-bit prefix, the repeated110 block and the
fixed fifteen-bit suffix, so this is an all-m identity, not a finite
extrapolation. For m=1 and2 the unique required carries are not carries
with the stated lengths and odd counts, as exact decoding verifies.

F commutes with A with output A, since F(x)+5=p(x+5). Thus a macro
A^d B^m with d>=5 uses output (110)^(d-5) H_m. At the start of an
actual A-run of length d, followed by B, v2(x+5)=3d+1. This makes F(x)
integral and positive: x+5>=2^16 and F(x)>=52159 at d>=5. The next
A-run supplies the same endpoint integrality. An incorrect prescribed
parity would create a dyadic denominator which later shortcut branches
cannot remove; hence the full heads are literal on the one integer.

The source and shadow clocks match at every complete macro, and their
boundary relation is always F. Dividing by the clock gives

    L(F(n))=p L(n).

Both boundary sequences are unbounded; ordinary deterministic positive
orbits with an unbounded subsequence diverge. Monotonicity of completion
quotients fills the possibly unbounded gaps between macro boundaries.
Since0<p<1, this excludes a global completion minimum on C. In contrast,
an initial A-run of length3 or4 has v2(n+5)=10 or13, so F(n) is not an
integer. The basic supplier cannot simply be applied there.

## 2. Complete heads for the actual short initial runs

For D in {3,4,5,6} put

    a_D=(161/256)*(9/8)^(D-3),
    J_D(x)=a_D(x+5)-6.

For D=3 and4 these are respectively

    J_3(x)=(161x-731)/256,       price161/256,
    J_4(x)=(1449x-5043)/2048,   price1449/2048.

For every m>=3 use the complete head

    K_m = 011010111 (110)^(m-3) 111110101110010.           (4)

It again has length3(m+5) and odd count2(m+5), with carry

    C(K_m)=406458*9^m-216004*8^m.                        (5)

The full coefficient identity is

    T_(K_m)(J_D(n))=F(T_(A^D B^m)(n)).                  (6)

For D=3, substitution of (5) proves (6). For the other D,
J_D=J_3 composed with A^(D-3), so the same head proves it. These
preliminary source blocks emit no extra output letters; their clocks
are retained in a_D. There is no change to the source's actual D.

If the actual word is

    A^D B^m C,   D in {3,4}, m>=3,                      (7)

then J_D(n) is a positive ordinary integer. Its binary denominator is
2^(3D-1), while v2(n+5)=3D+1. There is no native ternary guard. Simple
lower bounds are positive (638 at D=3, 5790 at D=4), and
a_D<1 makes it smaller than n. The C future supplies an integral F
endpoint in (6), forcing all of K_m's parities. The donor then follows
the ordinary F shadow of that same future.

The input clock through A^D B^m is r^(D+m); the complete head clock is
r^(m+5). Therefore the original completion price is

    p*r^(D+m)/r^(m+5) = p*r^(D-5) = a_D < 1.            (8)

In particular the unbounded m cancels exactly. This is a family for an
arbitrarily long first B-run after a short actual A-run, rather than a
late-anchor assertion whose incoming r^m factor is ignored. D=5 and6
give the same identities with prices13041/16384 and117369/131072;
those source classes are already covered by section1. D=7 would have
price above1 and does not give this descent.

There is a parallel entrance one integer higher:

    Jhat_D(x)=a_D(x+5)-5,
    T_(H_m)(Jhat_D(n))=F(T_(A^D B^m)(n)).                (8a)

For D=3,4 its donors are(161n-475)/256 and(1449n-2995)/2048,
at the same original prices. This is a direct coefficient identity. An
algebraic rewriting as F composed with a formal inverse A-map does not
make that inverse point an ordinary source; the proof uses the actual
positive integer Jhat_D(n) and its complete literal head. The two heads'
nine-bit prefixes have the same length and odd count, with carries1729
and2458, differing by3^6. Thus these two adjacent donors merge already
after their first nine steps. Both entrances are independently replayed.

## 3. Switching restriction and first repair test

A finite affine head changes a map's slope only by powers of2 and3.
The core-five supplier and this supplier, whose slope core is161, cannot
be connected by an affine identity using finite heads on a whole source
cylinder. Source-dependent selection between their initial donors remains
allowed; this restriction is not an obstruction to finite case splits.

A matching-core repair was tested as follows. At a run of exact length d
use a_d(x+5)-c with integer center c. If the next A-run has length d',
a transition across A^d B^m must output3(d'+m) letters with2(d'+m)
odd letters. Its exact required carry is

    c*9^(d'+m)-c'*8^(d'+m)
      +644*9^(d'-3)*(9^m-8^m).                         (9)

This formula pays the changing slopes and complete clocks. It depends on
the next run length and the two centers, rather than the old run length.
It is an explicit candidate mechanism for repeated short runs.

For center ranges[-32,32],[-64,64],[-128,128], the exact greatest set
closed under every input with d'=5, m=3..15 is {5,6}; this recovers
sections1 and2. For centers[-128,128], reading the input(d',m)=(3,3)
twice leaves no path from any initial center. The smaller boxes fail as
well. This is checked by propagating the entire set of states, allowing
all output choices and lookahead; an empty causal safety kernel alone
would not prove such a failure.
A separate test of910 dyadic base prices below8/9, denominators at most
1024, centers[-12,12], next d'=3,4 and m=3..8 supplies a finite word
with no path for each of the910 slopes. These are finite compiler failures, not all-affine or
all-descent obstructions. The exact scopes and rerunnable searches are
retained in `centers.py` and `slope_search.py` under the shared evidence `util/` directory.

One part of the failure is structural: for d'>=4 and3|c', the carry in
(9) is divisible by3, so cannot be a nonzero-odd-count carry. For d'=3,
the center c'=5 is likewise impossible. The allowed alternative c'=6
does not by itself provide the missing return; it fails the finite
compiler above. Repeated later short A-runs, arbitrary earlier prefixes,
and source-specific incidence are still open.

## 4. Controls and evidence

For native3x-1, all offsets and carries change sign. F becomes
p(x-5)+5 and J_D becomes a_D(x-5)+6. The positive native cycles have
L=0, so they are not excluded by a positive-L descent. For native5x+1,
rebuilding (3) from m=3 and4 forces slope

    1672979661875/9380184064 > 1,

so the same words do not give a contraction. Its short-run entrance
slope at D=3 is this slope times(8/25)^2, still above1. The checker
derives these prices using native carries.

The shared evidence checks the all-m carry coefficients, both affine
coefficients, original prices and200 complete ordinary integer histories
with lookahead. It also checks the short-run and B-run boundary failures,
the native constants, and the stated finite center and slope compilers.
Every finite compiler rejection retains a full-state dead word; a causal
safety-kernel failure alone is not treated as noncoverage.
