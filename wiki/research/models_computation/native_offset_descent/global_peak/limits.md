---
name: research/models_computation/native_offset_descent/global_peak/limits
title: "Limits of local carries and bounded word partners"
desc: "Exact carry escape, rational floor obstructions, one-state denominator loss and the native-state repair, with every scope separated from ordinary-source coverage."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T06:46:00Z
---

# Limits of local carries and bounded word partners

***

These failures concern particular steps in a cycle-descent construction.
They do not refute exclusion of ordinary nonterminal cycles. The
[[research/models_computation/native_offset_descent/global_peak/evidence/_index|exact evidence]]
retains the words, native paths and complete charges used below.

## Word partners describe returns but do not supply them

Let a and b be positive words of the same type $(n,E)$, with numerators
$N_a,N_b$ and $D=2^E-3^n>0$. At their chosen cuts, an affine relation
$y=(\lambda x+d)/2^w$ is equivalent to

$$
2^wN_b=\lambda N_a+dD.
$$

For integer $\lambda,d,w$ with $w\geq0$, the condition
$\gcd(\lambda,D)=1$ gives $D\mid N_a$ if and only if $D\mid N_b$.
Without that condition, the backward divisibility implication has not
been justified. For a target of type $(n',E')$ the identity instead is

$$
2^wD N_b=(2^{E'}-3^{n'})(\lambda N_a+dD).
$$

These are identities for supplied word pairs, not existence theorems. A
bounded census of odd slopes and offsets omits even slopes, larger
offsets, and cut-state changes. In particular the successful P/Q cut has
even slope two, and the R/Q repair changes both state and edge type.
Neither sampled density nor finite absence proves an asymptotic scarcity
law or an obstruction to all source-dependent constructors.

There are exact finite controls for the generalized native map
$x\mapsto(3x+k)/2^{v_2(3x+k)}$:

| k | Least label | Greatest label | $(n,E)$ |
|---|---|---|---|
| 61 | 235 | 33257 | $(41,66)$ |
| 251 | 1445 | 319051 | $(50,80)$ |
| 283 | 821 | 23291 | $(45,73)$ |

The words in `evidence/assets/additive_controls.json` give their entire
cycles. In each case the finite functional graph through the displayed
greatest label contains exactly one cycle with minimum greater than k,
minimum coprime to k, and $3^n<2^E<4^n$. Thus it is least-height
within that normalized class. At every phase it has no distinct same-type
partner for odd slopes through 15 and offsets of absolute value at most
127 after binary normalization. These are finite statements about
$3x+k$, not a $3x+1$ coverage theorem, and not statements about
all cycles outside the stated normalization.

## A controlled prefix can leave its height bound

The synchronized carry equations for $y=(x+d)/2^w$ are

$$
w'=w+b-a,\qquad d'=(3d+2^w-1)/2^a.
$$

The [[theory/models_computation/L9686_compressed_native_carry_prefix/_index|compressed ascent-prefix bound]]
does not extend automatically to all later phases. The following are exact
ordinary integer paths, starting at $x=335$ and $y=(x+3)/2=169$:

| Path | Odd labels, including the endpoint | Native exponents |
|---|---|---|
| Source | $335,503,755,1133,425,319,479,719,1079$ | $(1,1,1,3,2,1,1,1)$ |
| Target | $169,127,191,287,431,647,971,1457,1093$ | $(2,1,1,1,1,1,1,2)$ |

Their complete prefix maxima are 3400 and 4372. Every source label
exceeds nine. The endpoint state is $(w,d)=(0,14)$; intermediate
states can have negative w and fractional d even with ordinary paths.
This refutes the local continuation of the inherited height bound.
It does not bound the maximum of a closed source cycle: a later source
peak could be larger. The global-peak constructors supply exactly that
additional information on their covered languages.

## Fixed cylinder floors do not restore integrality

For a native prefix of total A let r be its odd residue in
$[1,2^{A+1})$. An ordinary nonterminal input must be at least r when
$r>1$, and at least $1+2^{A+1}$ when $r=1$. Such real inequalities
are necessary but not sufficient for integrality.

The explicit binary word in `evidence/assets/binary_guard.txt` has
$(n,E)=(306,485)$, 127 ones and 179 twos. Its rational cycle has reduced
denominator $D=2^{485}-3^{306}>1$ and minimum in $[10591,10592)$.
Every phase passes every cylinder-floor inequality through seven edges.
The first failing length ranges from eight to nineteen, depending on the
phase. Thus the witness is explicitly nonintegral.

At all phases, for odd $1\leq\lambda\leq15$ and $|d|\leq127$,
normalize $\lambda N+dD>0$ by its exact power of two. None of the
623322 positive candidates outside the original cycle decodes to a
same-type word. This rules out the specified bounded-partner predicate
under the seven-edge-floor relaxation. It does not rule out unbounded
source-dependent congruences, even slopes or a different type.

The stronger height obstruction is
[[theory/models_computation/L9688_unbounded_partner_height_increase/_index|L9688's analytic rational family]].
Its minima tend to infinity and it eventually passes every fixed-prefix
floor, but W/G-to-P/Q increases the whole maximum. Already pure W and P
have minima $251/13$ and $211/13$, both above nine, and whole maxima
$2008/13$ and $3376/13$. The opposite direction is the valid global
descent of L9687.

## A one-state denominator obstruction and its repair

For $R=(1,2,2)$ and $Q=(1,1,2,2,1,2,2)$ the affine map

$$
h(u)=\frac{68u-23}{63}
$$

satisfies $F_Rh=hF_R$ and $F_Ch=hF_Q$, where
$C=(1,2,1,2,1,2,2)$. Its rational global peak is below the R/Q source
peak. An ordinary R/Q cut is 1 modulo 9. Both source block maps fix
6 modulo 7, so closure forces the cut to be 6 modulo 7 when
$7\nmid D$. In that domain h is a positive odd integer cut and the
positive endpoint argument gives a native target.

With p R blocks and q Q blocks,
$7\mid D$ exactly when $p+3q\equiv0\pmod6$. This exceptional
case cannot be removed by simply asserting the same residue. The rational
word $R^3Q^7$ has $v_7(D)=1$, its chosen numerator is divisible by
$7^2$, and its reduced source denominator is $D/7$. Its cut is 0
modulo 7, every label exceeds 215, and the h target has reduced denominator
D. This is a failure of the proposed residue inference on the rational
relaxation, not an ordinary countercycle.

Removing seven from the cut by using $h_7(u)=(14u-23)/9$ fixes R
but prevents every matching-type $Q^j$ return. Indeed the fixed point
$-3443/139$ of $F_Q$ is sent to $-5711/139$. Its native signed
trajectory has seven steps before entering a fourteen-step cycle and
never returns to its starting value. The exact distinct numerator path
and its closing edge are retained in the checker. If a positive target
word had the required $Q^j$ affine identity, its fixed point would be
$-5711/139$. Since that point has odd numerator and denominator, the
word would have to give its native periodic itinerary, contradicting
this nonreturn. Thus this particular one-state repair fails for every
positive j.

The [[theory/models_computation/L9689_binary_native_state_descent/_index|two-state construction]]
removes this obstruction for the entire R/Q language. It uses incoming
congruences modulo 243 and outgoing cylinders, has no denominator seven,
and allows edge lengths to differ by telescoping potentials. It is not
confined to $7\nmid D$. The next missing input is a cover selection
theorem for arbitrary ordinary sources, not the resonance exception.

## Residual peeling remains conditional

For a proposed target of length n and exponent sum $E'$, let $y_j$ be
the native target labels and $B_j$ the used exponent total. Starting from
$(2^{E'}-3^n)y_0$, the residual numerator after j successful peels is

$$
R_j=2^{E'-B_j}y_0-3^{n-j}y_j.
$$

This follows by subtracting the next leading power of three and using
the native step equation. A positive remaining tail of length $r=n-j$
has numerator at least $3^r-2^r$, and would give

$$
y_j\leq\frac{2^{E'-B_j}}{3^r}y_0-1+(2/3)^r.
$$

To force $y_j<X$, the needed input is
$R_j>2^{E'-B_j}y_0-3^rX$. No invariant here proves this through
all peels, guarantees positivity of the remaining exponent, or makes the
last residual equal one. Integral starting numerators alone supply none
of those missing conditions. Source-dependent native states and a global
height envelope are a demonstrated repair on the P/Q and R/Q domains;
general source coverage remains open.
