---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/failed_suppliers
title: "Failed suppliers and retained arithmetic repairs"
desc: "Exact reference, minimum-only, count and deletion counterexamples preserve the distinctions needed by an ordinary-source repair."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# Failed suppliers and retained arithmetic repairs

***

Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.

Use the complete context definitions in
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]]. Put
\(R_0=256/((ab)^3(ab-4))\) and \(B_0=(3Kb/(2a))R_0\).
These are explicit comparison constants here, not an imported logarithm
theorem. The qualitative source-conditioned target and its live repair are
on the [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|main sketch]].

Each failure below refutes only the named supplier. None refutes the
ordinary-cycle target. The short-square payment used below is
[[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_index|proved in L11909]]. All assertions have author standing.

## An arbitrary compatible reference has no small real defect

The assertion that (zeta^1-zeta')/M' is uniformly small for arbitrary
compatible references is false. The following
complete changed-K zero edge gives an exact countertest to the general
reference assertion, using the actual slopes.

Use the AB carry-zero control with the following explicit construction:

    P=3a^2, Q=2b^2, D=Q-P, S=b(3a+2b), M=2PQ,
    K'=-2^422*M*S^(-1) mod D,

with its positive odd representative below 2D. It has the physical
zero-to-zero edge (1,0,1)->(0,1,0), appended A. Replace the old periodic
reference by the compatible word

    V = 0,1,1,0^12000,1^12000,

and take V'=(1,0,0), the new wrap reference. V predicts B at the first
unspecified input, so this is a switch relative to V as well.

The reference V is positive-closing: using alpha<4/5,beta<6/5 its
multiplier is below (24/25)^12000*(144/125)<1. Its final 12000 B maps
give zeta_V>K'*beta^11999. Since beta>9/8 and (9/8)^6>2,

    zeta_V > K'*2^1999.

The new reference obeys 0<zeta_V'<20K'. Therefore

    (T_A(zeta_V)-zeta_V')/M'
       > ((3/4)K'*2^1999-20K')/M' > 2^1000.

The last inequality and the actual zero-edge equality are checked exactly
in the retained exact replay without materializing the long reference's
numerator. This does not change K in the target or supply an actual-K
counteredge. It shows why the formula alone gives no small real defect.
For any fixed context the same insertion of a long expanding tail and
compensating contracting section makes compatible reference values
unbounded while preserving that finite context. An edge-restricted bound
must therefore restrict the reference or prove a bound for its choice.

Best repair: retain the full defect in (2.2); use a short specified
reference and prove its size estimate when paying for it. The next section
does this. The overgeneral small-defect step is **false**; an appropriate
bounded-reference estimate is **open outside its proved domains**.
## High complexity does not force a long square at the minimum

The compressed construction below uses the actual K and a complete
positive rational word. Its enormous counts are stored as ordinary decimal
integers in `evidence/assets/arithmetic_witnesses.json`, not left to a numerical heuristic.
They have m of 3615 bits and n of 3614 bits, satisfy all six count
congruences in the count constraints below, and obey the stated exact bound B0 divided by
2^40. In particular its logarithmic closing error is below 2^-3175.

Put z=m-n and R=5. Let H be the concatenation, in lexicographic order,
of all 20-bit label words, encoding labels by

    0 -> BBA,  1 -> BBBA.

It has H_A=20*2^20 zeros, H_B=5*20*2^19 ones and length 73400320.
Set

    N3 = n-2z-R+2-H_B+2H_A,
    N2 = z-1-H_A-N3,
    J = 16*(|H|+1) = 1174405136.

The exact counts satisfy N3>J and N2>0. Define the complete cyclic word

    B^5 A (B^3 A)^J H (B^3 A)^(N3-J) (B^2 A)^N2.   (F1)

It has precisely (m,n). The unique B-run of length five makes it
primitive. Its initial phase is its unique rational minimum:

* B^3 A has multiplier lambda_+ with lambda_+^16>2;
* B^2 A has multiplier lambda_- with 1/2<lambda_-<1 and
  lambda_-^128<1/2;
* the initial buffer protects H, because each individual logarithmic
  decline is less than one and J/16>|H|;
* the terminal contracting blocks approach the full multiplier from
  above, and the full multiplier exceeds lambda_-.

Thus every proper prefix multiplier exceeds one; its positive affine
intercept makes every later phase strictly larger than the first.

At this minimum the only proper initial square roots (length t<m) have
lengths one and two.
Roots of lengths three through five are checked directly in B^5 A;
every longer proper initial square would repeat the unique marker B^5 A
at a different cyclic phase. The whole word can of course repeat itself;
that reference is excluded by the indispensable hypothesis t<m.

Nevertheless p_w(80)>=2^20>3334*80: the 20-label words occur in H, and
their encodings are prefix-free, so distinct label words determine
distinct physical 80-letter factors. Both the density constraint and the
retained necessary high-complexity condition therefore hold. The minimum
exceeds 2^3404 since Z_min>K/(1-P/Q)>K/error_upper. It is not a small-floor
control. These facts refute the proposed combinatorial inference to a
long square **at the minimum** from those stated inputs. They do not refute
ordinary cycle exclusion or full phasewise packing.

## The all-phase payment rejects that control

This repair is more than a suggestion. Every proper prefix multiplier
of (F1) exceeds one, so S/Q<=m. The directed logarithm enclosure gives
positive error_lower and

    Z_min < 3*K*m/error_lower < 2^7022.

The elementary bounds ln2>2/3 and 1-exp(-x)>x/2 for 0<x<1 suffice.
No Rhin input is needed for this bound on the particular control.

At the start of the last twelve BBA blocks, inverse transport gives

    Z < lambda_-^(-12) Z_min < 2^(7022+12).

There is a square with root V=(BBA)^6, t=18. Also 18K<2^(7022+12).
If this phase were ordinary, the bound of L11909 would require

    Z+18K > 2^(422+421*18)=2^8000,

whereas transport gives Z+18K<2^7035. Contradiction. Hence (F1) is
unconditionally nonordinary; it is a complete rational control, not a
candidate countercycle. This retains the complete future and uses one
phase of the same closed word, not independently lifted inputs.

This defeats minimum-only selection from the stated inputs. All-phase
height selection is a genuine repair of this particular control, but
L11907 supplies a different complete counterfamily to that repair.
Ordinary-source selection and difference-based selection remain open.

## Exact content and count constraints

For a hypothetical mixed ordinary cycle, the common dyadic content is b,
and the common triadic content is one. Its content away from two and
three divides K: if a prime power l^e, l!=2,3, divides every phase, the
adjacent affine equation forces l^e|K. Thus

    gcd_i Z_i = b*g,  g|K.

Dividing the phases by g changes the offset to delta=K/g and leaves
both exact valuations unchanged. The new cycle has content one away
from two and three. Conversely, multiplying a cycle with offset delta|K
by K/delta gives an actual-K cycle. Calling the unstripped gcd one here
would be wrong, since every phase is divisible by b.

The six displayed factors of K are distinct primes; the exact replay
retains and verifies recursive exact primality certificates. Therefore
there are 64 possible delta. If l|delta, primitivity away from two and
three forces l|D. Otherwise Z_i=delta*S_i/D would be l-divisible at
every phase, a contradiction. This is necessary; it is not sufficient,
and it does not dispose of delta=1.

Put R=3/2 modulo l. The exact tests certify alpha=R^c and ord_l R=h.
Hence l|D is equivalent to c*m+n=0 mod h:

| l | c | h |
|---:|---:|---:|
| 5 | 0 | 2 |
| 6216499 | 2957807 | 3108249 |
| 31742239 | 6409790 | 10580746 |
| 524456430503 | 65181273403 | 262228215251 |
| 6408421865359068799 | 6301610982021222884 | 6408421865359068798 |
| 467988568282604820990373 | 129131311012696368265394 | 467988568282604820990372 |

Let L be the lcm of the last column. It has 218 bits. Counts m,n
both divisible by L satisfy even the conjunction for all six primes.
If p/q is an upper convergent to log2(3), set

    E=156*L*p, T=156*L*q,
    m=(E-T)/156, n=(422T-266E)/156.

For sufficiently close upper convergents, 0<n<m and
0<E-T log2(3) tends to zero. Thus all six homogeneous count
conditions are compatible with arbitrarily small positive closing
error and arbitrarily large period. Count gcd does not force a word
to repeat: (F1) is primitive with these exact counts.

**Exact retained count witness.** the 7000-bit directed logarithm construction supplies
the retained 3615-bit m, meeting the exact bound B0 divided by 2^40. All modular conditions are verified by exact
powering. This is not an ordinary closure certificate. The full
conditions on S and every prime outside K remain, and no prime-power
multiplicity of the complete D is dropped from the target.

Failure point of the count-only supplier: it cannot contradict the
necessary density, even in its strongest six-prime conjunction.
That supplier is **false** as an automatic incompatibility claim.
An argument using the full ordered word and full divisor remains
**open**, not refuted by this test.
For the ordinary branch Y=Z/5, apply the same content argument to K0;
only its five prime divisors are needed. The stronger six-prime table is
retained to show that even its conjunction does not contradict the
closing error. The primitive-offset case delta=1 is not removed.

The retained primality witnesses use the complete factorization of p-1:
a base a with a^(p-1)=1 mod p and
 gcd(a^((p-1)/q)-1,p)=1 for each prime q dividing p-1 forces every
prime divisor of p to be 1 modulo p-1, hence p is prime. The certificates
recurse to 2. Exact order checks then prove each table row.

## The stronger small-offset supplier

The proposed uniform lower bound on the least dyadic representative
of every length-L allowed word remains **open for the actual K**. No
digit-mixing theorem was proved. It is stronger than needed to exclude
cycles. A fixed positive ordinary cycle would violate any such lower
bound tending to infinity under repetition.

Large s0=422 alone cannot supply it. With the same a,b and changed
K'=b-a there is the ordinary fixed point Z=b at every radius. The
checker replays radii 0,1,3,4. This defeats every growing prefix lower
bound for that changed constant at exactly the actual exponents.
The actual small K, not just the large exponent, must enter.

A concrete possible repair is the following stronger denominator bound.
For a positive-closing binary word define its least possible positive
integer offset

    d0(w)=D/gcd(D,S).

Then actual ordinary closure requires d0(w)|K. Try proving, for the
actual a,b and mixed primitive words,

    d0(w) >= min(b-a,3a-2b) > K.                   (F2)

This would settle the binary target but is strictly stronger than
nondivisibility by K. It is an unproved candidate, not a consequence
of the adjacent identity or a renamed proved rank.

Its finite first test passes: all 1727 positive mixed words of lengths
at most ten for the actual constants, and the finite binary families
at (s0,r0)=(2,1),(5,3),(8,5),(10,6),(13,8),(16,10), with respective
maximum lengths 14,14,12,12,12,12. The checker retains the finite domains and complete word witness. None of these finite minima is promoted
to a global bound.

Two attempted suppliers were tested and failed:

1. **Odd coprime coefficients and small offset alone: false.** With
   a=209,b=256,K'=29, the exact cycle is
   291584 -> 238080 -> 291584, with valuations 8,9. Yet
   29<min(256-209,3*209-512)=47. This changes a away from a power
   of three and also lies outside the actual alpha interval. It
   refutes only that relaxed supplier, not (F2) at actual a,b.
2. **Delete one letter without increasing d0: false.** Use the actual
   AB/BA two-schedule transport at periods 3,5 , whose
   60-letter word is retained in `evidence/assets/arithmetic_witnesses.json`. Its d0 has 11831 bits.
   Every one of the 60 one-letter deletions remains positive-closing
   and has d0 of 24924 through 24928 bits. The deleted words have
   prime length 59 and are nonconstant, so are primitive. The raw
   structural factor, not a repeat of the whole word, caused the
   decrease in d0. Under the actual K all phases of the original
   word are below b, so this is not a high ordinary source. It
   defeats an unrestricted denominator induction, not one retaining
   the actual high-source condition.

Best repair still available: retain the actual 3-power coefficient,
the high ordinary phase domain, complete structural factors, and the
two integer coordinates of L11906. A payment or denominator bound
on that restricted domain has not been built. In particular, ordinary
reachability cannot be replaced by all coefficient schedules or every
graph edge. (F2) has not been refuted, but no proof mechanism that
handles arbitrary switches follows from the current finite tests.
