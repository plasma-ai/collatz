---
name: theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/focused_bound
desc: "Focused independent refutation attempt on the explicit positive logarithm bound, including denominator clearing and the elementary lcm estimate."
tags: []
sources: []
created: 2026-10-27T00:18:02Z
updated: 2026-10-27T00:24:05Z
---

# theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/focused_bound

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/_index|..]]

[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/focused_bound/check_bound.py|check_bound.py]]: ...

***

## Question and finding

For integers n,c with n >= 2^65536, 0 < c < n/2, and natural logarithms, does
the supplied argument establish

    Lambda = c log(4/3) - n log(9/8) > 0
      ==> Lambda > (37/42) exp(-12288) n^(-14/3)?

**Focused finding: refutation failed.** The exact denominator clearing,
positive residue, uniform integral bounds, elementary lcm estimate and signed
integer transfer withstand the attacks below. Their composition gives the
displayed exponent, constant and threshold under precisely these hypotheses.
This is an assessment of the supplied proof, not merely an inspection of the
statement or agreement with author-produced output. It asserts no verification
tier, grade, whole-claim acceptance, or conclusion about a cycle theorem.

The deciding test was to reconstruct the two common-coefficient logarithmic
forms, then try to break their sign transfer or the quantitative estimates
needed to choose P uniformly. No counterexample, missing mathematical premise,
or unsupported uniform step was found within this scope.

## Subject and independence

Examination UTC date/time: **2026-10-27T00:25:48Z**. The extraction was prepared
on 2026-10-26. Reviewer role: independent refuter in a fresh, isolated context;
disclosed model: **gpt-6-astra**. The reviewer did not participate in authorship
or receive the author's working context, prior verdicts, or other assessments.

The mathematical read set consisted of exactly the five supplied extraction
files and their adjacent selection manifest. The five files are retained under
`wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/assets/focused_bound_subject/`.
The source-to-snapshot mapping and cut selections are retained in that folder's
`source_map.json`. The precise sources named by the supplied manifest are:

| Snapshot file | Source path and selection |
| --- | --- |
| `statement.md` | `wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index.md`, statement field only; the manifest states that no Conventions or Scope paragraph exists. |
| `_proof.md` | `wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/_proof.md`, whole file. |
| `lcm.md` | `wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/lcm.md`, whole file. |
| `author_main.py` | `wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/main.py`, whole file except original lines 97–105, replaced by `# [cut]`. |
| `author_lcm.py` | `wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/lcm.py`, whole file. |

All five supplied files were read in full. The retained copies are unchanged
from those inputs. The unextracted claim card, source proof files outside the
extraction, other mathematical corpus pages, communications, and external
sources were not consulted. No mathematical content was extracted from Git.
The additional reading was limited to the commissioned operating instructions,
repository authoring and verification rules, required skills, and operational
command help. No excluded mathematical exposure was observed.

Both authored Python files were inspected as text only. Neither was executed,
imported, or used as a library. The independent checker was written from the
mathematical formulas and run from a standalone scratch directory with `-E -S`.
It checks the import path before importing its arithmetic utilities, allowing
only its own directory and the interpreter's standard-library paths. It imports
no repository module. The checker and all its numerical inputs are retained in
[check_bound.py](check_bound.py); the inputs are explicit rational constants in
that file. Its logarithm implementation uses a different series from the
authored checkers and no term-by-term fixed-point rounding.

Specifically, after binary normalization to 1<=r<=2, it uses
t=1-1/r and the first 96 terms of log r=sum_(j>=1) t^j/j. The omitted
positive tail is at most t^97/(97(1-t)); all operations are rational.
The supplied atanh-series tail is also valid. In its rounded implementation,
each of the 90 floor-rounded terms loses less than 2^(-160); adding
90*2^(-160) and the geometric tail gives a valid upper endpoint. Multiplication
by a negative binary exponent requires, and the authored code performs, the
endpoint reversal. No floating-point display is used to decide an inequality.

The assumptions are ordinary integer arithmetic, real logarithm and exponential
laws, elementary differentiation and integration, prime factorization, and the
Cauchy coefficient estimate for a rational function on a pole-free contour.
The lcm estimate is checked below rather than assumed. No external effective
logarithm theorem or other numbered corpus claim is consumed. Neither the
standing of the source card nor the behavior of an excluded consumer was read
or assessed.

## Denominators and the shared positive coefficient

Write P=2048m with m a positive integer. Then the exponents are
(1014m,1024m,1034m), all even, with sum 3P/2. The numerator has degree 3P;
the denominator has degree 2P+2 and leading coefficient -1. Integer polynomial
division therefore gives an integer polynomial part V of degree at most P-2.
Reflection x -> 70-x pairs the principal parts with the same A_l when the
second local coordinate is 70-x. This gives the displayed partial fractions
without inserting an extra sign at the second pole. Expanding (70-x)^(-P-1)
at zero reproduces equation (3) of the frozen proof.

The main denominator attack was to track linear and quadratic selections
separately, including the degree unused by a coefficient of the reciprocal
denominator. For a prime p among 2,3,5,7, let gamma=v_p(70), beta=v_p(840),
and alpha_i=v_p(c_i). A numerator monomial selects s_i linear factors and t_i
quadratic factors from R_i^r_i. Its degree is j=sum(s_i+2t_i). Its valuation is
at least

    sum_i [alpha_i r_i + (gamma-alpha_i)s_i - alpha_i t_i].

For its contribution to A_l/840^(l-1), set k=P+1-l and j<=k. Subtracting the
denominator valuations gives the lower bound

```text
sum_i alpha_i r_i - (gamma+beta)P - gamma
  + (beta-gamma)(k-j)
  + sum_i [(beta+gamma-alpha_i)s_i + (2beta-alpha_i)t_i].
```

Every term after the first line is nonnegative for each of the four prime
rows. This follows directly from beta>=gamma and alpha_i<=beta+gamma<=2beta.
It handles arbitrary P and every contributing monomial; it does not rely on
observed cancellation or on a finite coefficient sample. The first-line
bounds are, in prime order,

    -527P/1024-1,  -5P/1024,  10P/1024-1,  -1.

Thus 70Q clears the denominator of A_l/840^(l-1) for every l. There are no
other primes in A_l's denominator. The endpoints and complements
28,30,35,40,42 divide 840. For l>=2 the antiderivative introduces l-1<=P,
cleared by D_P; the polynomial integral introduces denominators at most P-1.
This accounts also for primes not dividing 840 that enter through integration.

The l=1 antiderivative is A_1 log(x/(70-x)). Its endpoint ratios are exactly
4/3 and 9/8. Consequently M I_1=B_1+a log(4/3) and
M I_2=B_2+a log(9/8) with B_1,B_2,a integers and the *same* a=M A_1.

The second attack was the residue's sign, which is not supplied by positivity
of the real integrals alone. Substitution x=70t/(1+t), including its Jacobian,
gives

    F_P(x) dx = 70^(-2P-1) t^(-P-1)
      prod_i [c_i +(2c_i-4900)t+c_i t^2]^r_i (1+t)^(-P) dt.

This rederives equation (4). Each quadratic and (1+t)^(-P) has coefficient
sign (-1)^degree. All contributions to degree P therefore have the same
positive sign because P is even. The product of the numerator constant term
and the denominator's degree-P term is nonzero. Hence A_1>0 and a>0.

As diagnostics, the checker also proves the full polynomial partial-fraction
identity, transformed-residue identity and integer rational integral parts for
P=4,8,12 with exponents (2,2,2), (2,4,6), (4,6,8), respectively. These are
small generalized constructions, not instances of the prescribed weight vector.
They test signs and identities; the valuation proof above and the alternating
coefficient argument provide the uniform justification at the actual weights.

## Circle and real-integral estimates

On |x|=25 the squared root distances are
625+alpha^2-50alpha z, where z=cos(theta). For every numerator root
28<=alpha<=42, the comparison with the denominator root 70 reduces to

    (70-alpha)(70alpha-625)>0.

All compared denominators are positive. The derivative of log|F_P| is
strictly less than 25(1-2P) times the positive fraction belonging to root 70:
there are 3P numerator roots and P+1 denominator roots contributing to that
derivative. It is negative. The maximum is therefore at x=-25, and the
circle encloses only the pole at zero. The Cauchy estimate gives

    A_1 <= 25|F_P(-25)| = exp(P f_-)/95.

The factor 1/95, the powers of 25 and 95, and the absolute value are all
necessary and are correctly present. Once the lcm estimate holds,
M<70 exp(dP). The independent logarithm enclosures give

    d < 1482091431249/10^12 < 1483/1000,
    f_- < 4500011256740/10^12 < 4501/1000,
    d+f_- < 5982102687989/10^12 < 6.

Together with 70/95<1, these establish 0<a<exp(6P).

For the real integrals, z=(x-35)^2 puts the numerator roots at 0,25,49 and
x(70-x)=1225-z. The even exponents give
F_P(x)=exp(P f(z))/(1225-z) between the endpoints. On each of (0,25) and
(25,49),

```text
f''(z) = -w1/(z-49)^2 - w2/(z-25)^2 - w3/z^2
          + 1/(1225-z)^2 < 0.
```

Indeed w3/49^2>1/1176^2. All endpoint limits of f are minus infinity, so
each interval has exactly one maximum. Direct rational substitution confirms
the signs of f' at both ends of each bracket in equation (7). The concave
tangent at the left bracket endpoint is an upper bound at the maximizer.
Independent upper bounds obtained this way are

    max_(0<z<25) f(z) < -2770172119998/10^12 < -277/100,
    max_(25<z<49) f(z) < -2769094147196/10^12 < -2769/1000.

At the lower-bound subinterval endpoints x=1031/25 and x=165/4, respectively,
the checker obtains

    f((x-35)^2) > -2769108844688/10^12 > -6923/2500,
    f((x-35)^2) > -2769110010876/10^12 > -6923/2500.

Concavity places f above the endpoint chord on the whole intervening
z-interval. Its x-preimage is exactly the stated interval of length 1/100;
no change-of-variable Jacobian is omitted, since the integral is still in x.
The extreme denominators are 1200 for I_1, 1176 for I_2's upper bound,
and the safe upper bound 1225 for its lower bound. This reproduces all three
inequalities in equation (9), including their factors 1/240, 1/588 and
1/122500.

The ratio estimate has exponent 277/100-6923/2500=1/1250 and prefactor
240/122500=12/6125. At P>=10000, e^8>2^8 and 24*2^8=6144>6125 prove
I_2/I_1>1/2. The upper estimate gives

    M I_2 < (5/42) exp(-643P/500) < (5/42) exp(-9P/7),

because 2769/1000-1483/1000=643/500 and
643/500-9/7=1/3500>0. These strict margins remove a possible endpoint loss
in the integer transfer.

## The auxiliary lcm bound, including floors and thresholds

The strongest quantitative attack was against the uniform lcm tail: a missed
floor error here would affect every large P. The supplied kernel h has period
30, all its breakpoints are integers, and checking its 30 cells gives exactly
the listed zero/one values. In particular h=1 on [1,6), with h(6)=0.
Legendre's factorial valuation identity, with
floor(floor(x/d)/p^a)=floor(x/(d p^a)), gives the supplied finite sum for B(x).
Every prime power in (x/6,x] contributes once and the others nonnegatively.
Thus psi(x)<=B(x)+psi(x/6), including the boundary x/6 correctly.

For m=floor y>=1, integral comparison gives the stated interval between
F(m)+1 and F(m)+1+log m for log m!. Since F'(t)=log t,
0<=F(y)-F(m)<=log y for y>=1. This implies the supplied error estimate
|log floor(y)!-F(y)|<=log(y+1)+1. On 0<=y<1 the error is y-y log y,
increasing from 0 to 1, so the same estimate holds there. Substitution into
B cancels the x log x and x terms and leaves exactly c*x and five errors
bounded by log(x+1)+1.

For k=floor(log x/log6), iteration includes j=0,...,k and leaves
psi(x/6^(k+1))=0. The main geometric sum is strictly below (6/5)c*x.
Summing the decreasing errors gives equation (6). With a=log6,
b=log2+1, t=log x/a and theta=t-k, replacing k by t changes its factor by

    theta*(b-a/2+a*theta/2) >= 0.

Here 2b-a=2-log(3/2)>0. This checks the floor replacement, not just its
integer samples. For the normalized error E(x)/x, write u=log x+a and
v=(log x)/2+b. At x>=6, u>2 and v>1, and

    x(uv)'-uv = v+u/2-uv < 1-u/2 < 0.

Thus the claimed monotone tail is valid. The positive-series logarithm bounds
also certify the supplied upper bounds for log2, log3 and log5, hence
(6/5)c<138203/125000. The exact threshold comparisons have positive margins

    28/25 - 138203/125000 - 1703/(8*16384)
      = 2832673/2048000000 > 0,
    111/100 - 138203/125000 - 5249/(20*65536)
      = 1520971/4096000000 > 0.

The powers N^2<6^11 and N^4<6^25, and the bounds on 8log2+1 and 9log2+1,
check exactly. Therefore both advertised lcm tails follow for all integers in
their stated ranges. Only the 28/25 tail is needed in the logarithm proof.
The checker's direct factorial/lcm comparisons through n=160 are additional
diagnostics, not the justification for either infinite tail.

## Integer transfer, scope and remaining limits

Choose P=2048 ceil((7/9)log(n)/2048). The lower guard log2>2/3 gives

    P >= (7/9)log n > (7/9)*65536*(2/3) > 32768.

Hence P satisfies every earlier threshold and parity condition. Ceiling
rounding gives the strict upper bound P<(7/9)log n+2048 even when its argument
is an integer. From c/n<1/2<I_2/I_1 and c>0,

    -n M I_2 < epsilon=M(c I_1-n I_2) < 0.

Moreover n exp(-9P/7)<=1, so |epsilon|<5/42. The two integral identities
give epsilon=J+a Lambda with J=cB_1-nB_2 integral. Since a Lambda>0,
J=epsilon-a Lambda<0, and therefore J<=-1. This uses a sign, not an
unproved nonvanishing assertion. It yields

    a Lambda = epsilon-J > 37/42,
    Lambda > (37/42) exp(-6P)
           > (37/42) exp(-12288) n^(-14/3).

The constructed integer's nonzeroness is thus proved before using its distance
from zero. Integrality is needed in the exponent construction, polynomial and
antiderivative clearing, and finally n,c in J. Rational n,c would not support
the last unit-spacing step. No orbit integrality premise is present or needed.

The precise coefficient sector is

    log(9/8)/log(4/3) < c/n < 1/2,

with n and c positive integers and the stated lower bound on n. This is a
positive one-sided statement. The same reasoning has not been asserted for
negative Lambda, arbitrary coefficients, a control map, or a whole-cycle
exclusion. The integrality/sign argument and all uniform estimates were
checked; finite numerical sampling of (n,c) was not used in place of them.

The authored code's mathematical formulas and rounding scheme were inspected,
but its repository harness and execution behavior were not independently
audited. The independent checker establishes the finite guards it lists. Its
successful execution does not by itself formalize the continuous inequalities,
the p-adic argument, or the infinite-parameter deduction; their verification is
the mathematical reasoning recorded above. No Lean construction or further
refutation pass is part of this assessment.

## Reproduction

The standalone checker requires Python 3.9 or later and only its standard
library. From the repository root, copy it to an empty scratch directory and
run it there:

```sh
check_dir=$(mktemp -d)
cp wiki/theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/verify/focused_bound/check_bound.py "$check_dir/"
cd "$check_dir"
python3 -E -S check_bound.py
```

The full check is deterministic and takes seconds on an ordinary workstation.
It prints outward rational enclosures, exact lcm margins, the three diagnostic
algebra cases, and a final PASS line, with exit status zero. A failed guard
raises an exception and exits nonzero, including under `-O`. All arithmetic used
to decide the guards is exact integer or rational arithmetic; no displayed
decimal approximation is an input. The assessment's run passed all listed
checks. Cached output is not required to reproduce them.
