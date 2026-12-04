---
name: theory/models_computation/unit_return_trace/L8146_strip_word_certificate/_proof
title: "Exact strip counts and a width-two limitation — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# Exact strip counts and a width-two limitation — proof

***

Use eta=1/256. For any word of walk range at most w, its minimum is
-t0 for some 0<=t0<=w, because W_0=0. Choosing
t=eta*ceil(t0/eta) puts its entire walk in [-t,w+eta-t]. Thus summing
fixed-strip counts over t=0,eta,...,w gives an upper bound U_l.

For each fixed t start f_0(0)=1. At column j use

    f_j(B)=sum_(a<B) f_(j-1)(a),
    ceil(js-w-eta+t)<=B<=floor(js+t).

All floors are exact: floor(256*j*s)=bitlength(3^(256*j))-1.
At j>0 the endpoints involving js are irrational, so ceilings are
floor+1. The retained program performs these integer recurrences and
checks U_512^mu<3^512 for every pair in the statement. Decimal growth
rates are not premises. Set K=max_(0<=t<512) U_t.

Splitting a word gives N(l+k,w)<=N(l,w)N(k,w). If l=512q+t,
then N(l,w)<=U_512^q U_t<=K U_512^(l/512); U_512>=1 in the
specified rows. This proves the all-length clause from the finite checks.

For the lower bound count only walks in [-1,1]. At j>0 their two
cumulative-sum states are floor(js),floor(js)+1. The increments of
floor(js) are 1 or 2; no two 1's are consecutive because 2s>3.
Increment 2 acts by an all-ones two-by-two matrix; increment 1 is
triangular. The latter follows a balanced vector and multiplies its
total by 3/2. Increment 2 multiplies the total by 2. The first column
is (1,1). The numbers of increments 1 and 2 are respectively
(2-s)l+O(1) and (s-1)l+O(1), giving the stated lower rate.
Its base-three logarithm is

    beta_2=4-s-3/s > 1/2,

since 3/2<s<2 and (s-3/2)(s-2)<0. Exact fixed-strip counts through
length 1024 check the matrix formula; the asymptotic conclusion uses
the proof, not numerical extrapolation.

## Conditional use and limits

Suppose P_mu(c0) means A/r-s>=c0*r^(-mu) whenever A/r>s, with c0>0.
No such explicit pair is proved here. The cycle product gives
min(x)<=r^mu/(3*c0*ln(2)). Combining the phase-count inequality with
N(l,w)<=K*lambda^l, beta=log_3(lambda), gives

    r^(1-mu*beta)
      <= K*lambda*((2^Delta-1)/(6*c0*ln(2)))^beta

for nonterminal cycles whenever Delta+delta<=w. The finite upper bound
requires mu*beta<1 and an actual c0, followed by a finite remainder check.
For h>=1025 and Delta<=7/4 one has delta<1/256: M-h<3h;
if l*<=8 use l*/h<=8/1025, and otherwise minimality gives
h>2*3^(l*-2). With ln(2)>2/3 this yields delta<8/2050<1/256.

Upper continued-fraction convergents to irrational s satisfy
0<A/r-s<1/r^2 infinitely often. The elementary convergent determinant
identity gives alternating errors of magnitude below 1/(q_n q_(n+1));
the denominators increase without bound. Hence a uniform P_mu has
mu>=2. The displayed scalar exponent test cannot succeed at width two,
where beta>1/2. This does not obstruct stronger arithmetic refinements.
