---
name: theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_proof
desc: "Nilpotent reset endpoints and exact finite-period equality transfers."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_proof

Write C(n)=n/2 for even n and (3n+1)/2 for odd n, and
L(n)=floor(log2 n). All states use the actual leading initialization s.
The zero map is G0(z)=Fz+c. In the finite-period cases the odd map is
G1(z)=z+v; the nilpotent argument allows any odd map.

## 1. Nilpotent F

If F^d=0, the affine map G0^d is constant. Choose k with
3^k=1 modulo 2^d and with (log2(3)-1)k>d+2. Then

    x=2^d(2^k-1) ->^(d even steps, k odd steps) y=3^k-1.

Both endpoints end in d zero digits, so their states are the same reset
value. But L(y)>L(x), contradicting W weakness. The argument works for
any odd map and any readout R(z) in W=L+R(z), provided it is finite at the
reset value. It uses no assertion that those finite segments concatenate.
For d=2 one exact witness is 1020 ->^10 6560, with length gain 3.
The exact tail checker retained with L8283 reconstructs witnesses for d=1,...,8.

## 2. Idempotent F

Suppose P=F satisfies P^2=P and write Q=I-P. For any numeral containing
at least one zero after the leading digit, let Z,O be its zero and one
counts after that digit, and t its trailing-ones count. Direct iteration gives

    P z(n)=P s+Z P c+O P v,
    Q z(n)=Q c+t Q v.

Thus (L,z) is a function of (length,popcount,trailing ones). The following
specific transfer pump rederives the required interface of L5989.

Let H=31 and, for b>=10, put

    n_b=31*2^b+9,
    y_b=837*2^(b-4)+17.

The four literal steps 9->14->7->11->17 contain three odd steps, so
C^4(n_b)=y_b. Moreover y_b and n_(b+1) have equal lengths b+6, equal
popcounts 7, and equal trailing-ones count 1. Indeed popcount(31)=
popcount(27*31)=5 and popcount(9)=popcount(17)=2. The separated low
parts have no carries. Both words contain zeros, so z(y_b)=z(n_(b+1)).

Weakness and equality therefore give W(n_b)>=W(n_(b+1)) for every b>=10.
All these values are bounded above by W(n_10). Uniform properness forces
W(n_b) to tend to infinity since L(n_b) does. This excludes every proper
readout of (L,z), in particular W=L+||z||^2.
The equality transfers change the integer; this is not a divergent orbit.

## 3. F^5=F is excluded

For F^(q+1)=F and G1(z)=z+v, every state is determined by the following
statistics of the binary word: its zero count Z; its trailing-ones count;
and, for each residue r modulo q, the count of its other ones having a
positive number of zeros to their right congruent to r. The distinguished
leading one may be included in these counts: equal Z makes its eventual
subtraction equal too. The table below includes that leading one.
The actual state expansion is

    z(n)=F^Z s + sum_(j=0)^(Z-1)F^j c + sum_(ones after the leading digit)F^(zeros to the right)v.

Equal statistics therefore give equal states for every s,c,v and every F
satisfying the stated polynomial identity, in every dimension.

For q=4 take, for every b>=16,

    n_b=15*2^b+1094,
    y_b=135*2^(b-3)+1232.

The actual low segment is 1094->547->821->1232. It has two odd steps,
so C^3(n_b)=y_b. Both y_b and n_(b+1) have bit length b+5, zero count
b-3, popcount 8 and trailing-ones count 0. Their four count coordinates
are equal, as follows:

| b modulo 4 | C0 | C1 | C2 | C3 |
| --- | --- | --- | --- | --- |
| 0 | 1 | 6 | 0 | 1 |
| 1 | 1 | 2 | 4 | 1 |
| 2 | 1 | 2 | 0 | 5 |
| 3 | 5 | 2 | 0 | 1 |

The low blocks are separated by zeros. Increasing b by four leaves all
these residue counts unchanged and adds four to both zero counts. Thus
the displayed four direct binary checks prove the equality for every
b>=16, not just for the finite replay range.

The same transfer induction as in Section 2 puts n_16,n_17,... in one
bounded-value closure, contradicting any proper readout of (L,z). This
excludes F^5=F with a translation odd map. It includes F^3=F and F^2=F,
and excludes the entire singular boundary family in L8283, with any
initialization and zero translation. The proof is valid for arbitrary
proper readouts, not only quadratic ones. No native divergent orbit follows.
