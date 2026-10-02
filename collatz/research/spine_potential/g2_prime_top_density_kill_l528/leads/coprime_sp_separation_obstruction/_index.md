---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/coprime_sp_separation_obstruction
desc: |
  Coprime integer Padé pairs for one aperiodic Thue–Morse source meet
  SP's exact degree, order, and cubic norm bounds at unbounded indices,
  have nonzero denominators and 2-adic remainders, but their SR2 real
  separation ratios tend to zero. The denominators are also units at
  1 modulo 115. This refutes automatic real separation from
  coprimality; choosing good pairs remains open. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-09-09T01:47:48Z
updated: 2026-09-09T01:47:48Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/coprime_sp_separation_obstruction

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

***

**Proved limitation, author-recorded tier 0.** Coprimality does not make the
real separation inequality SR2 automatic, even on the exact feasible set of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|Lemma SP and Criterion SR]].
The construction below uses one fixed aperiodic source and unbounded indices.
It strengthens the scope of that lead's NF obstruction: the resulting pairs
have no common polynomial factor and meet SP's original bounds at the same
index. It does not refute an existential selection of good pairs, Criterion
SR itself, or the whole-class exclusion target.

No seed identity or unproved Collatz premise is needed for this polynomial
counterexample. Its relation to positive integer realizers uses only the
conditional criteria at their carrying pages' tier-0 standing. No positive
integer realizer is constructed, and no new germ exclusion is asserted.

## The statement and the candidate mechanism it refutes

Let `t_n` be the parity of the number of 1-bits of `n`, and put

    F(z) = sum_(n>=0) (-1)^(t_n) z^n,
    alpha = 128/243,    S_r = (2r+1)(2r+2)(4r+3).

For a nonzero integer polynomial `Q`, define its SR2 ratio by

    R_r(Q) = 251 |Q(alpha)| / (18 ||Q||_1 alpha^(3r+1)),

using real evaluation. SR2 is exactly `R_r(Q)>1`.

> **Theorem CS (coprime separation counterexample).** For every `m>=5`,
> write `L=2^m` and `r=5L-1`. The explicit integer polynomials `P_m,Q_m`
> below satisfy
>
>     deg P_m <= 2r-1,     deg Q_m <= 2r,
>     Q_m F - P_m = O(z^(3r+1)),
>     ||P_m||_1 + ||Q_m||_1 <= S_r,
>     gcd_(Q[z])(P_m,Q_m) = 1,     Q_m(alpha)>0,
>     0 < R_r(Q_m) < (2510/18) 2^(14-L) < 1.
>
> The formal remainder has exact order `15L`, and its 2-adic evaluation
> has exact valuation `105L+1`, so it is nonzero. Moreover
> `gcd(Q_m(1),115)=1`. For every `m>=9` the stronger denominator coefficient
> bound `||Q_m||_infinity <= 4r+3` from SP's pigeonhole construction also
> holds.

Thus the following specified candidate implication is false: for every
aperiodic source, all sufficiently late coprime SP pairs with nonzero
denominator value satisfy SR2. Even adding remainder nonvanishing does not
repair it. The theorem does not say that every pair is bad at these indices,
or that a coprime pair satisfying SR2 cannot be selected infinitely often.

## Two fixed Padé pairs

Use coefficients in ascending powers, equivalently the following polynomials:

    p_1 = -1 + z^2 + z^3 + z^4 - z^6 - 2z^7,
    q_1 = -1 - z - z^2 + z^5 + z^6 + z^7,
    p_2 =  1 - z - z^2 + z^3 - z^4 + z^5 + z^6 - z^7,
    q_2 =  1 + z^8.

Direct coefficient multiplication, using `a_n=(-1)^(t_n)`, gives

    q_1 F - p_1 = 2z^15 + O(z^16),
    q_2 F - p_2 = O(z^16),
    p_1 q_2 - p_2 q_1 = -2z^15.                              (CS1)

These are finite polynomial identities and coefficient checks; the driver
recomputes them from the binary definition. Their norms are respectively
`||p_1||_1=7`, `||q_1||_1=6`, `||p_2||_1=8`, `||q_2||_1=2`, and
`q_1(1)=0`, `q_2(1)=2`.

The binary recurrence gives, formally,

    F(z) = (1-z) F(z^2) = A_m(z) F(z^L),
    A_m(z) = product_(j=0)^(m-1) (1-z^(2^j)),
    deg A_m = L-1,    ||A_m||_1=L.                            (CS2)

Consequently the pairs `A_m p_i(z^L), q_i(z^L)` both have remainder order
at least `15L`. Their determinant is `-2 A_m z^(15L)`. This gives two
different rational approximants with tightly controlled common zeros.

## Small real values with controlled parity

Write `ell(z)=243z-128`. For every `h>=0` construct an integer polynomial
`G_h=sum_(k=0)^h g_k z^k` such that

    G_h(alpha)=243^(-h),    G_h = 1 (mod 2),
    |g_k|<271,    ||G_h||_1 <= 271(h+1).                     (CS3)

Here `G_h=1 (mod 2)` is a polynomial congruence: the constant coefficient
is odd and all other coefficients are even. For `h=0`, use `G_0=1`.
For `h>=1`, start with integer residual `b=1`. For `k=h,h-1,...,1`, choose
the unique even representative `g_k` in `[-242,242]` of
`b (128^k)^(-1) modulo 243`, and replace `b` by `(b-g_k 128^k)/243`.
Finally set `g_0=b`. This proves

    1 = sum_(k=0)^h g_k 128^k 243^(h-k).

Reduction modulo 2 gives odd `g_0`. Also
`|g_0| <= 243^(-h)+242 alpha/(1-alpha)<271`, proving (CS3).
This is NF's bounded-coefficient construction with the even representatives
chosen to supply the additional polynomial congruence.

Set `H_h=G_h+2ell`. Then

    H_h(alpha)=G_h(alpha),    H_h=1 (mod 2),
    gcd_(Q[z])(G_h,H_h)=1,
    ||H_h||_1 <= 271(h+1)+742.                               (CS4)

Indeed a common factor would divide `ell`, but `G_h(alpha)!=0`.
Neither `G_h` nor `H_h` has a cyclotomic factor: a monic integer
cyclotomic divisor would reduce to a nonconstant divisor of the constant
polynomial 1 modulo 2.

## Construction and proof of CS

Put `h=2L-2`, abbreviate `G=G_h`, `H=H_h`, and define

    P_m = A_m [G p_1(z^L) + 2H p_2(z^L)],
    Q_m =       G q_1(z^L) + 2H q_2(z^L).                   (CS5)

**Degree and order.** The degrees are at most `10L-3` and `10L-2`, as
claimed. By (CS1)–(CS2), the remainder's first term is
`2G(0) z^(15L)`, with no contribution from the second pair at that order.
Since `G(0)` is odd, this coefficient has valuation 1. All later
coefficients are integers, so at `alpha` the leading term has valuation
`7*15L+1`, strictly below every later term's valuation, which is at least
`7(15L+1)`. This proves exact order and 2-adic nonvanishing. In particular
the order exceeds `3r+1=15L-2`.

**Norm.** The triangle inequality, (CS3)–(CS4), and the four fixed norms give

    ||P_m||_1+||Q_m||_1
      <= 271(2L-1)(23L+10)+1484(8L+2)
       = 12466L^2+11059L+258
      <= 32726L^2.                                         (CS6)

For `L>=32`,
`S_r=(10L-1)(10L)(20L-1)>=1710L^3>32726L^2`.
The coefficientwise bound
`||Q_m||_infinity <= 10*271+4*371*2=5678` follows by writing
`Q_m=G(q_1+2q_2)(z^L)+4ell q_2(z^L)`.
For `L>=512`, this is at most `20L-1=4r+3`.

**Coprimality.** The constant term `Q_m(0)=G(0)-512` is odd, so 0 is not a
common root. A root `zeta` of `A_m` has `zeta^L=1`, whence
`Q_m(zeta)=4H(zeta)!=0` by (CS4). At any remaining common root, (CS1)
applied to the two linear combinations in (CS5) forces both `G` and `H`
to vanish, because the determinant `-2z^(15L)` is nonzero there.
This contradicts (CS4). Thus `P_m,Q_m` are coprime over `Q[z]`.

**Real value.** Since both factors take the same value at `alpha`,

    Q_m(alpha) = 243^(-h) B(alpha^L),
    B(u) = q_1(u)+2q_2(u)
         = 1-u-u^2+u^5+u^6+u^7+2u^8.

For `0<=u<=alpha`, `B(u)>=1-alpha-alpha^2=11561/59049>0`, whereas
`|B(u)|<=10`. Since a nonzero integer polynomial has norm at least 1,

    R_r(Q_m)
      <= (2510/18) 128^2 (243^13/128^15)^L
       < (2510/18) 2^(14-L),                                (CS7)

where `243<256` gives `243^13/128^15<1/2`. The last bound is below 1 at
`L=32` and decreases thereafter. It also tends to zero.

**The modular witness survives.** Clearing (CS3)'s denominator and reducing
modulo 115 gives `128^h G_h(1)=1 (mod 115)`. Hence `G_h(1)` is a unit
modulo 115, as is `H_h(1)=G_h(1)+230`. Formula (CS5) gives
`Q_m(1)=4H_h(1)`, also a unit. This completes the proof. ∎

The same forms therefore meet
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|the sum-modulus criterion SM]]
while failing SR2. This recovers an exclusion already recorded for the
Thue–Morse orbit; it is a comparison of selection mechanisms, not a new
subclass exclusion.

## Scope of the source class and the remaining attack

The source `t` is not eventually periodic. If it had eventual period `p`,
then, for every sufficiently large integer `n`,
`a_(2^n-p)=a_(2^n)=-1`. But binary complementation gives
`a_(2^n-p)=(-1)^n a_(p-1)`, a contradiction as `n` changes parity.

Its pair-balanced germ lies outside QP and TW. Every three consecutive
Thue–Morse bits contain a complementary even–odd pair, so neither symbol
has gaps exceeding 3. Neither symbol set can therefore be eventually a
quadratic progression, whose gaps diverge. For TW, an occurrence of a PB4
prefix at an even block position would require its first eight source
bits `10110111` in `t`, impossible because of `111`. At an odd block
position, even two complete balanced pairs would force three consecutive
equal source bits. Thus the germ contains no PB4 window of length
`J_1=16`, and no longer TP window. This establishes nonmembership in TW
directly, without using its drift threshold.

This is a limitation inside the aperiodic pair-balanced class.
It is independent of the sign in the orbit recurrence and does not purport
to exclude a twin cycle. The twin code `(110)^infinity` is outside the
class. Deleting the deposit does not change this polynomial construction,
but it removes the seed identity needed to use SR or SM for an orbit
exclusion. No drift-only exclusion is drawn, and no cylinder count or
class-wide virtual-height estimate is used.

The whole-class target remains open. A surviving real-place approach must
select quantitatively separated pairs; merely demanding coprimality,
nonzero denominator value, nonzero remainder, and SP's exact bounds cannot
supply that selection. The modular approach instead needs short witnesses
with `115` not dividing `Q(1)`, or a short set spanning the full kernel at
suitable untrapped levels. Neither requirement is proved for every source.

## Evidence

The deterministic stdlib driver
`../steady_drift_return_residual/evidence/coprime_sp_separation.py` is run by
the steady-drift lead's `evidence/main.py`. It checks (CS1), the binary
identity (CS2), the even-residue construction and its perturbation control,
and expanded pairs at specified finite values of `m`. It verifies exact
degree, norm, formal order, 2-adic remainder valuation, real value, modular
witness, and coprimality certificates, together with the integer constants
used in the all-`m` proof. Its documentation pins the range and runtime.
Finite checks corroborate the construction; the unbounded conclusion is
the proof above. All standing is author-recorded tier 0.
