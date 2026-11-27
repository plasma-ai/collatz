---
name: theory/models_computation/pair_trace/L10419_harmonic_current_transport/_proof
desc: "Exact full marked primitive, ideal fair isometry and signed carry correction."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# theory/models_computation/pair_trace/L10419_harmonic_current_transport/_proof

***

Use the state maps E, O, harmonic L and marked means of L7795. Write sigma_(n,k)(w)=binom(h(w),k)/[binom(n,k)2^(n-k)] and eta_(n,k)=sigma_(n,k+1)-sigma_(n,k). The binomial tails in A and V are Pr(Bin(n,1/7)>k).

There is an exact grouping of the complete marked difference.
It incorporates the full marked
difference before taking a primitive; in particular it does not leave
the first-position boundary to be bounded separately.

At depth n put R=3^(n+1). A terminal state with odd count h has the same
phase at the positive integer endpoint

    t=3^(n-h)r,       t/R=r/3^(h+1).

No phase is averaged or rounded. The fine residues and wraps of every
original exchange survive in t. Distinct prefix/suffix pairs producing
the same endpoint are added with their full multiplicity.

The common endpoint alone also retains h: all reached r are units modulo
three, so h=n-v_3(t). This gives an exact sparse arithmetic recurrence.
At level n, put d=3^v_3(t), e=t mod 2, and R'=3R. The two endpoints are

    t_E=3(t+R e)/2,
    t_O=[3t+d+3R(1-e)]/2.                            (4.0)

Add the full old multiplicity to each child. Start from t=2,R=3.
This is an exact integer recurrence, not independent ternary sampling.
It makes the next analytic question a valuation-weighted current on one
common grid without forgetting any fine offset.

For 0<=k<n define

    D_(n,k)=(n-k)binom(n,k)2^(n-k),
    mu_(n,k)(t)=sum_(words ending at t)
                     binom(h,k)(2h-n-k).               (4.1)

The two finite identities

    sum_t mu_(n,k)(t)=0,
    sum_words binom(h,k)(2h-n-k)(h+1)=D_(n,k)/2

give the exact marked difference

    d_(n,k)=-log3/2+(1/D_(n,k))sum_t mu_(n,k)(t)L(t/R). (4.2)

Proof: subtract the word probabilities
binom(h,k+1)/[binom(n,k+1)2^(n-k-1)] and
binom(h,k)/[binom(n,k)2^(n-k)]. Their difference is (4.1)/D.
The mass is zero because both are probability measures. Their expected
odd counts are (n+k+1)/2 and (n+k)/2, which proves the second identity
and the signed -log3/2 term. The subtraction includes the complete first-position contribution.

In particular the signed logarithmic boundary is now explicit. This is
not permission to discard the first-position boundary from L7797.
The all-even word, and all exchanges with an all-even suffix, are included
with their actual nonzero endpoint and their coefficient in (4.1).

Let P_(n,k)(x) be the cumulative mass of mu_(n,k) at t/R, and put

    K(x)=-L'(x)=sum_(j>=0)1/(x+j)^2,
    N(mu)=integral_0^1 P_mu(x)_+ K(x) dx,
    A_n=sum_(k<n) tau_(n,k)
             [-log3/2+N(mu_(n,k))/D_(n,k)]_+.          (4.3)

These integrals are finite: there are no endpoints at zero. Finite summation by parts gives, at every depth,

    V_n <= A_n.                                      (4.4)

The ordered primitive is an exact construction, not an all-depth bound.

## Fair transport

For a finite zero-mass signed measure on phases in (0,1), let B split each
atom at alpha equally between alpha/2 and (alpha+1)/2. Its cumulative
primitive is P(2x)/2 on the lower half and P(2x-1)/2 on the upper half.
The defining series gives exactly

    K(y/2)+K((y+1)/2)=4K(y).

Consequently

    N(B mu)=N(mu).                                   (5.1)

This is an exact one-sided harmonic transport identity after all signed
endpoint cancellation. It is not the failed wordwise L2 energy.

The actual fair two-child map J=(E+O)/2 differs from B only by shifting
the ideal odd child's phase to the right by 1/(6q). At (r,q), that ideal
phase is alpha/2 if r is odd, and (alpha+1)/2 if r is even. Let

    Delta(r,q)=L(alpha_O^0)-L(alpha_O^0+1/(6q))>0.

It is precisely L7795's positive loss. For a signed state measure mu,
its cumulative change from B to J is

    -(1/2)sum_(r,q) mu(r,q) 1_[alpha_O^0,alpha_O)(x).

Taking a positive part only after this equality, then using (5.1), proves
the full two-child inequality

    N(J mu) <= N(mu)+(1/2)sum_(r,q) mu_-(r,q)Delta(r,q). (5.2)

This theorem retains varying conductors and the original integer
endpoints. Exact cumulative checks test it at all intermediate event
locations for all mu_(n,k), n<=8 (9611 checks). The proof is general;
the checks only falsify implementation mistakes.

## Verification

Author-recorded proof, without independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The evidence record]] distinguishes the exact finite checks from the analytic deductions.
