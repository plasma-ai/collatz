---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/terminal_boundary
desc: "A closed pure-power head subclass, actual one-odd terminal families, and the precise limits of a uniform incoming-prefix repair."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/terminal_boundary

The [original interfaces](_index.md) retain n=256Q+a, a genuine
top-bit head and a separate paid original m=(243n+c)/256. Their
unbounded normalization gives (9u+2,u) without asserting u<n.

[[theory/models_computation/relational_induction/L8278_progression_power_boundary/_index|The power-terminal theorem]]
closes every original-conditioned state u=2^b on these three
progressions. It uses the equation 3^(r+epsilon)w=2^(b+2)+1,
the exact value of v3(w), and a valuation bound to reduce the price
comparison to three finite exceptions. This is a complete subclass,
not a sampled boundary assertion.

## The next finite certificate shape

For even b>=2, put u=(2^b-1)/3. The head has the explicit
certificate O E^(b-1) to 1, but the source follows

    9u+2=3*2^b-1 --O^b--> 3^(b+1)-1.

Original provenance does not exclude this expanding departure. Let
epsilon=0 on EE and 1 on EO and let b_a=151,227,98. Set

    w=(2^(b+2)-1)/3^(r+epsilon+1), m=2^r*w-1,
    2^(b+2)=1+3^(r+epsilon+1)*(b_a+1)*2^(-r)
              modulo 3^(r+epsilon+6).

The right-hand unit is 1 modulo 3. Powers of 4 run through all
such units: lifting one ternary digit gives the unique exponent
modulo 3^(r+epsilon+5). Thus b lies in a nonempty even progression
of period 2*3^(r+epsilon+5). The congruence forces
m=b_a modulo 243. The defining equation gives a positive odd w
and the exact normalization exit, so these are actual originals,
not free mixed parameters. The checker retains r=0 EE and r=1
EE/EO calibrations for all three a values.

The simplest r=0 EE classes have

    a=159: b=278 modulo 486;
    a=239: b=40 modulo 486;
    a=103: b=466 modulo 486;
    n=(1024*2^b-1024-3c)/729.

Here m reaches 1 at clock b+2 and n reaches 3^(b+1)-1 at
clock b+10. Every source value through that clock is at least n:
each nonempty prefix of F_a EE has slope greater than one and
nonnegative carry, and the subsequent native O run strictly grows.
Thus automatic physical descent below the original price by the
selected head certificate's expiry is false on whole actual exponent
families. This does not show absence of a different paid head at that
clock or an earlier one. No convergence or nonconvergence of the
source is presumed.

## Repair and exact surviving wall

The companion v=2^(b+1)-1 reaches the same source endpoint by
O^(b+1). On the a=103 class, the incoming word OOOE at v
supplies p=(27n+3)/32<n. This closes that entire original family.
[[theory/models_computation/relational_induction/L8279_uniform_mersenne_prefix/_index|The uniform-prefix classification]]
proves that no single fixed incoming word at this companion is
integral and paid on the whole a=159 or a=239 class. Its proof
reduces every such word to at most six odd letters and length at
most nine; the remaining finite domain is exhausted exactly.

This obstruction leaves exponent subguards, words depending on the
exponent, other companion phases and other smaller originals available.
It is not a counterexample to C, nor proof that either original
family is uncovered by the full calculus. The two classes are precise
remaining test domains for a stronger source-conditioned closing rule.

The power-terminal proof shows that actual integrality and certificate
shape can force a useful original-price bound. The next shape shows
why that argument cannot be replaced by a generic head-clock rule.
The tested surviving construction changes the paid original and carries
its complete guard. Extending that mechanism to all terminal guards
and composing it with a global decreasing trace remain open.
