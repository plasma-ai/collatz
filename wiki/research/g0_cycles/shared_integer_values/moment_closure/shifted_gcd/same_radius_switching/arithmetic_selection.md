---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/arithmetic_selection
title: "Fixed-offset arithmetic and the selection gap"
desc: "The exact divisor split, feasible discrepancy profiles and full-prime controls separate proved arithmetic from the missing ordinary-source selector."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T18:20:58Z
---

# Fixed-offset arithmetic and the selection gap

***

Use a=3^266, b=2^422 and C=K/5 from the
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|ordinary-source sketch]].
The target is D not dividing CS for every positive-closing binary word.
Neither a uniform lower bound on every rational denominator nor a
statement about all formal graph edges is substituted for it.

## Exact divisor classes and their local limits

[[theory/g0_cycles/shifted_gcd/L11913_actual_offset_divisor_split/_index|L11913 gives the exact split]]:
D divides CS if and only if d0=D/gcd(D,S) divides C. The certified
squarefree C has five prime factors and 32 positive divisors. Excluding
d0=d for every one of those divisors is equivalent to the target.
On gcd(D,C)=1 the problem becomes D not dividing S. Keeping only that
restricted offset-one case does not cover words with d0=1 and gcd(D,C)>1.
Whether the unrestricted offset-one exclusion implies the target is unknown;
its native coast embedding is retained in
[[theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_index|L11912]].

At p=6216499, two is primitive and 3=2^645707 modulo p. Thus

\[
p\mid D\quad\Longleftrightarrow\quad
2304304m+5570792n=0\pmod{6216498}.
\]

There is no such count pair with 1<=m<=40 and 0<=n<=m; that domain
cannot test numerator cancellation. The positive-closing counts
(m,n)=(2376,1557) do provide a test. For the complete words
U=A^819 B^1557 and V=A^818 B A B^1556, exact arithmetic gives

\[
D\bmod p^2=26294162047262,
\quad S_U\bmod p=5963909,
\quad S_V\bmod p=1310784.
\]

Both numerators are nonzero modulo p, but v_p(D)=1 and v_p(C)=1.
The offset already pays that prime. Rejecting a word just because
p divides D and p does not divide S is false here. The correct
rejection predicate is v_p(S)+v_p(C)<v_p(D).

The repair by complete prime powers also has a precise limit.
[[theory/g0_cycles/shifted_gcd/L11915_fixed_prime_filter_control/_index|L11915 supplies one complete primitive word A^E B^E]]
passing the full valuation conditions at all five primes dividing C:
v_p(D)=v_p(S)=2 at every one. Its phase after the A block is below
317C<2^422, so it is nonordinary. This refutes only sufficiency of
those fixed-prime filters. The word fails the ordinary high-source
condition and is not an actual source countercycle.

## Feasible profiles before norm estimates

For coprime counts m,n, normalize the discrepancies f_i=n*i-m*b_i
to have minimum zero. Writing their exponents as rho+m*k(rho)
is equivalent to the exact binary feasibility constraint

\[
k((\rho+n)\bmod m)-k(\rho)\in
\begin{cases}\{0,-1\},&\rho+n<m,\\
\{0,1\},&\rho+n\ge m.
\end{cases}
\]

The [[theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_index|complete classification in L11914]]
retains the selected residue tau modulo the full D, with
tau^n=b/a and tau^m=3/2. The gcd of D with S equals its gcd with
F(tau), where F is the sum of the discrepancy monomials.
Extend k(m)=-1 and count the nonzero adjacent changes of k.

- One jump gives the balanced word and gcd(D,S)=1.
- Two jumps cannot come from a binary word.
- Three jumps mean k is one on a single interval [h,ell) and zero
  elsewhere, with 1<=h<ell<=min(n,m-n). The full gcd divides the
  nonzero resultant Res(2X^m-3,1-X^h+X^ell), of absolute value <5^m.

The last clause excludes this class because
[[theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_index|L11923 proves D>C*5^m]]
using Rhin's published measure through L328. The profile argument itself
remains conditional on that denominator input. The general selected-gcd
problem and noncoprime-count components are not covered.

The evidence checks 66,126 coprime-count binary words through length 16,
933,614 interval profiles through length 60, 293 reconstructed
positive-closing three-jump words through length 40 and 47 exact
resultants through length 17. These finite tests support the formulas;
the proof, rather than enumeration, supplies their universal scope.

## Three failed extensions and their repairs

**A crude norm bound does not force large discrepancy.** A proposed
bound D<=C*m^m*3^f_max is vacuous once m>2^3125: already
m^m>2^(423m)>=Q>D. It cannot imply the proposed positive height
floor in that range. A useful norm estimate must retain actual
cancellation or the gcd with the selected residue, instead of this
termwise bound. No global lower bound on cancellation is proved here.

**Large range does not force a large individual jump.** For n=2r,
m=4r+1 and w=A^(2r+1) B^(2r), the normalized levels are

\[
k(0)=0,\qquad
k(\rho)=\begin{cases}
\rho,&1\le\rho\le r,\\
2r-\rho,&r<\rho\le2r,\\
\rho-(2r+1),&2r+1\le\rho\le3r,\\
4r-\rho,&3r<\rho\le4r.
\end{cases}
\]

This follows by listing the ascending multiples 2r*i and descending
multiples (2r+1)*j of its chronological discrepancies. Including
k(m)=-1, every jump is zero or plus or minus one, while max k=r
and the discrepancy range is 2r(2r+1). Exact tests use
n=2,4,10,100,1000. These are rational words with low minima;
they refute the range-to-jump inference, not an ordinary-source-specific
estimate with further hypotheses. A replacement must use more than range.

**Primitive words need not have coprime counts.** The primitive word
000011 has (m,n)=(6,2). Reducing the counts to (3,1) forces tau=b/a,
but 2*tau^3-3 is nonzero modulo its full 2534-bit D. The scalar
selected-residue formula cannot be extended by simply dividing the counts.
A factor decomposition must keep every component and its multiplicities.

Termwise dominance at every complex conjugate is also unproved. The
balanced case has exact norm 2^(1-m), illustrating why large positive
real terms alone do not control cancellation at complex places. This
does not refute a separately stated high-excursion estimate. The open
arithmetic input is a bound on the actual selected gcd for feasible
profiles under the ordinary-source conditions, with noncoprime counts
included.

## The retained-source certificate

Let U,V be distinct equal-count words with the same positive D and
unchanged complete context modulus M. A sufficient condition to rule out
ordinary U is

\[
0<C|S_U-S_V|<M\gcd(D,CS_V).
\]

Indeed, if z_U is integer and V has reduced phase p_V/q_V, the
nonzero quantity q_V*z_U-p_V is an integer multiple of M, whereas
its absolute value is C*abs(S_U-S_V)/gcd(D,CS_V). The exact endpoint
formula in [[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910]]
retains both neighboring obligations and the unit
C*H/gcd(D,C*H) under that ordinary-source hypothesis.

Heuristics treating this gcd as random do not prove an estimate after
conditioning on U being ordinary. Conversely, integrality of that unit
does not prove every possible selector impossible. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/reference_selection|minimum-reference analysis]]
settles one specific continuation rule at changed offsets and retains an
actual-C bound for localized edits. A theorem selecting a paid reference
from every actual ordinary itinerary remains unknown. The
[[theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_index|all-phase difference repair]]
is also live: it can pay a difference even when the two heights themselves
are unaffordable, but its universal ordinary-source supplier is missing.

All statements here are author-recorded. The positive-three unit
3-2=1 is essential to the balanced and interchange formulas; replacing
three by five adds a factor three. Native 3x-1 and 5x+1 cycles are
retained as controls, and no nonexistence statement is transferred to them.
