---
name: theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_proof
desc: "Exact quotient forcing, fixed-word correction and the uniform ordinary-prefix counterfamily."
tags: []
sources: []
created: 2026-10-27T23:52:00Z
updated: 2026-10-28T00:08:26Z
---

# theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_proof

[[theory/g0_cycles/L2937_ordinary_ternary_prefix_obstruction/_index|Claim]]

Let an ordinary odd source satisfy 2^{e_i}x_{i+1}=3x_i+1. If a
preceding row is present, x_i is congruent to (-1)^{e_{i-1}} modulo
three. Hence

    c_i=2(-1)^{e_{i-1}},     y_i=(x_i+c_i)/3

is an odd integer, positive and smaller than x_i when x_i>1. Its exact
equation is

    2^{e_i}y_{i+1}
      =3y_i+(1+2(-2)^{e_i}-6(-1)^{e_{i-1}})/3.

This is generally a changed-forcing equation. For binary exponents, put
s_i=1 when e_i=2 and s_i=0 when e_i=1. The forcing becomes
1+4(s_i-s_{i-1}). Its cyclic mean is one, but that fact does not make
each row literal positive unit forcing.

There are two precise failures of simple correction. A periodic solution
of 2^{e_i}z_{i+1}=3z_i+1 for a fixed cyclic word is unique: a difference
of two solutions satisfies 2^A d_0=3^K d_0, and 2^A is not 3^K.
Thus correcting y periodically to unit forcing while keeping that word
recovers x, giving no different cycle.

Alternatively let u_i=(x_i-(2s_{i-1}-1))/6. These are integers and

    2^{1+s_i}u_{i+1}=3u_i+s_{i-1}-s_i.

Keeping these endpoints while choosing a different positive exponent f_i
for unit forcing requires

    (2^{f_i}-2^{e_i})u_{i+1}=1-s_{i-1}+s_i.

If all u_i>=3, a nonzero left side has magnitude at least six, whereas
the right side lies in {0,1,2}. Equality forces f_i=e_i and
s_{i-1}=1,s_i=0 at every row, impossible cyclically. This only rules
out the stated unchanged-endpoint repair; changed endpoints and timing
remain available.

## A uniform ordinary counterfamily to the prefix guard

Fix n>=1 and define b,t,Y,X as in the statement. The identity

    a^3+1=(a+1)(a^2-a+1)

and a=-1 modulo three imply v_3(a^2-a+1)=1. Starting from
v_3(2+1)=1 and iterating gives v_3(2^{3^n}+1)=n+1.
Consequently t is an integer prime to three, and is odd.

For 0<=k<=n set

    Y_k=3^k 2^{n+1-k}t-1.

For k<n the numerator 3Y_k+1 has exact valuation one and its odd
quotient is Y_{k+1}. At k=n,

    Y_n=(2^b-1)/3,

so its next numerator is exactly 2^b. This proves the target word
(1^n,b), with endpoint one.

Set X_k=3Y_k+2 for 0<=k<=n. Direct substitution gives exact source
valuation one for k<n, and X_n=2^b+1. For 0<=r<=n define

    X_{n+r}=3^r 2^{b-2r}+1.

The bound b>=2n+2 shows that each of the n displayed tail steps has
exact valuation two. The initial n source steps increase strictly;
the following n decrease strictly. It therefore suffices to compare
the last state with X. Multiplying this difference by 3^n gives

    3^n(X_{2n}-X)
      =2^{b-2n}(9^n-8^n)+2*3^n-2^{n+1}>0.

Both summands on the right are positive for n>=1. Every later state
in the whole 2n-step prefix is therefore above X. For k<=n,
X_k=3Y_k+2, so the unique integral quotient with correction in
{-2,0,2} is (X_k-2)/3=Y_k. All these quotients reach one.

For any fixed number of initial cuts and any fixed required length of
a strict source-minimum guard, choose n large enough. The same family
meets both demands and every selected depth-one quotient reaches one.
For example (X,Y)=(11,3),(455,151),(79536431,26512143) occur for
n=1,2,3 respectively.

## Scope, controls and the remaining selection

These are actual positive integer paths with exact native valuations,
not rational words or density assertions. They are open paths. The proof
does not assert that X lies on a nontrivial cycle, nor does it refute a
selector using the entire ordinary cyclic conductor, restored counts,
other quotient depths or different normalizations.

## Synchronized finite diagnostics

For x=p/q with q prime to six and d>=1, there is a unique even r with
abs(r)<3^d and p+rq=0 modulo 3^d. The quotient (x+r)/3^d is odd on
the same rational lattice and retains its complete reduced denominator q.
If its positive orbit at a minimum cut closes after the source's K odd
steps with the source's A<2K divisions, it is a smaller nontrivial cycle.
The ordinary source condition is essential for an ordinary target.

The retained finite checks run all cuts and d=1,2,3 on each of the
S1,S2,V7 words displayed in the L2936 research account. Each gives 174
positive seeds, with no return after K=58 steps and no division total
A=92 at that time. The nine-letter word (3,2,1,1,1,1,4,1,1) has two
seeds with its correct total but no endpoint return; the eight-letter
word (1,1,1,1,2,3,1,3) has four such seeds and likewise no return.
These are rational controls and finite clock tests, not all-period or
ordinary-source obstructions. Every exact input is embedded in the
evidence, including the three longer words.

There is a successful rational example: source (1,2,1,2,1,3) at cut
281/59 has quotient 133/59 and target (1^5,5), with counts (6,10).
Both correction signs must remain available. At (K,A)=(12,20), source
(1^7,2,8,1^3) and target (1^7,4,1,1,2,5) satisfy

    3*rho_target=rho_source-2*(2^20-3^12).

The exact check establishes this literal same-count identity. A bounded
small-cell absence of negative corrections cannot exclude this sign.

## Native controls and cyclic repair

The changed-forcing identity is used only as an identity. Its zero mean
is never used to exclude a cycle. The evidence retains the positive
3x-1 cycles through 5 and 17, their negative 3x+1 reflections, the
negative fixed point -1, the positive 5x+1 cycles through 13 and 17,
and the positive 3x+1 fixed odd point 1. All use their own forcing and
multiplier. Nothing here excludes any of those controls.

The repair is to construct a complete target with its own closure,
nontriviality and original primitive rank, as the conditional return
identities of L2936 do. Whether an arbitrary nontrivial ordinary source
selects such a target remains open.
