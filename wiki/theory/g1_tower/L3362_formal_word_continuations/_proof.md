---
name: theory/g1_tower/L3362_formal_word_continuations/_proof
desc: "Full-envelope H1 continuation above chart four and an exact equivalence between uniform cylinder exclusion and positive-orbit convergence."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3362_formal_word_continuations/_proof

Let a be odd and eta in {1,-1}. The shortcut map sends odd x to
(a*x+eta)/2 and even x to x/2. In the chart R=(a-2)x+eta, a
formal parity word acts by aR/2 at a one and (R+eta)/2 at a zero.
Let d_t be its finite remaining run of ones at time t. The full real
envelope is R_t>=2^d_t, including R_t>=1 at even times. A time t is
present-dominated when phi(t)=3d_t-2t is at least every future score.
Tending H1 means the depths at these times tend to infinity.

At odd ordinal m, let e_m be the following even gap (e_0 is the
initial gap), J_m=sum_(i<=m)e_i and J_-1=0. Retain

    f_m=eta*2^J_(m-1)*(2^e_m-1),
    S_m=sum_(i<=m) f_i*(2/a)^i,
    V_m=R_(m+J_m), Y=R_0.

Then Y+S_m=2^(m+J_m)*V_m/a^m. All formulas retain f_0 and
the complete original prefix. Both kinds of step recur in the words
considered below. Their compatible dyadic chart bank is beta=-f(2/a).
An arbitrary real initial Y need not equal beta.

Let C_Y denote precisely the tending-H1 words satisfying the full real
envelope from this fixed Y, with a=3 and eta=1 unless stated otherwise.


The constructions below retain genuine word sources and the entire original
real bank. They do not assert that their later words are the parities of
those positive integers. The first disagreements are computed exactly.

### Positive three: a complete continuation criterion

A block 1^d followed by one zero maps the real chart by

    R -> lambda_d R+1/2, lambda_d=3^d/2^(d+1).

If 1<=R<4, the envelope allows at most one initial odd step. A zero gives
(R+1)/2<4; a complete one-odd run gives 3R/4+1/2<4. Further zeros
decrease a state at least one. Thus all later run starts stay below four
and have depth at most one; intermediate states stay below six. There is
no tending-H1 continuation.

Conversely, from a boundary R>=4 attach

    (1^2 0)^8 (1^3 0)^8 (1^4 0)^8 ... .             (1)

For d>=2, lambda_d>=9/8 and (9/8)^8>2. Each stage at least doubles its
starting state: R>=2^d becomes R>=2^(d+1). Every full real envelope holds.
Run-start scores 3d-2t strictly decrease, also at a stage transition whose
difference is 3-2(d+1)<0. All run starts are pd. A pd time j steps into
a run obeys 5j<=2d+2 by comparison with the next start; its remaining depth
is at least (3d-2)/5. Thus depths at pd times tend to infinity. This is an
infinite H1 proof, not merely unbounded depth or a finite pd test.

The suffix attaches after any finite admissible prefix ending in an even
step with resulting R>=4. The even ending matters: otherwise it could
lengthen the last old odd run and invalidate its envelope. Every prefix
coefficient, cost, root and already determined depth remains present.

### Uniform cylinder exclusion is a different obligation

For integer Y=x_0+1>=2, let C_Y be the full formal H1/envelope class defined above, and beta(w) its compatible dyadic chart bank. Then

    exists E such that beta(w) != Y mod 2^E for every w in C_Y
    iff the actual orbit of x_0 reaches 1 or 2.                    (2)

For the forward implication by contrapositive, suppose the positive orbit
never reaches 1 or 2. Every chart state is at least four. Even steps recur:
an eventually all-odd positive orbit would have a state equal to -1 modulo
every power of two, hence equal to -1. After any prescribed E, choose an
actual prefix ending in zero and attach (1). It lies in C_Y and shares
the first E parities, hence beta(w)=Y modulo 2^E.

Conversely, reaching 1 or 2 at time T gives real chart state below four.
A word sharing that prefix cannot continue with H1, by the trap just
proved, even if T is inside a prospective odd run. Finite parity-cylinder
uniqueness therefore gives (2). Empty classes at the smallest banks
cause no exception.

The pointwise assertion beta(w)!=Y for each w in C_Y is instead exactly
absence of an actual H1 orbit at that bank. It need not provide a uniform
E over C_Y. Topologically the assertions exclude Y from the bank set and
from its closure, respectively. A certificate cutoff bounded only by Y
therefore implies full convergence at that bank, not merely the H1
exclusion. No claim of logical strictness or independently verified
weaker-keystone status is made; the implications in (2) are proved here.

This does not refute a pointwise cofinal supplier with word-dependent
cutoffs. It prevents a uniform cutoff from entering its proof unnoticed.

### Signed and five controls with arbitrarily delayed pinning

For 3x-1 the positive cycle beginning at 17 has word C=11110111000 and
returns after eleven steps. At original chart Y=16 use C^r followed by
(1). Its prefix ends in zero and returns to R=16. Signed blocks act by
lambda_d R-1/2. The first stage has
Phi_2^8(16)=4+(9/8)^8*12>32. For d>=3,R>=2^d, each block grows R by at
least 13/8. Thus all stages satisfy the full envelope and the same H1 proof.

The suffix starts 110, whereas the actual cycle starts 111. The first
parity disagreement with integer 17 is exactly

    s=11r+2, hence v2(beta(w)-16)=11r+2.             (3)

Every direct Gamma_e certificate with e<=s still faces the actual integer
ceiling, regardless of its rational lift. This is arbitrarily late pinning
at one fixed bank. It holds with a uniform signed source-price bound:
S_t is nonincreasing and the positive chart gives Y+S_t>0, so
|Y|+sum|f_i(2/3)^i|<32 at every finite cutoff.

For 5x+1 use the cycle 1,3,8,4,2,1, word C=11000 and admissible chart
Y=4=1 modulo 3. C^r followed by (1) satisfies the full envelope and H1;
the five blocks expand faster than the three-positive ones. The first
mismatch is s=5r+3. No price bound uniform in r is asserted for this control.

Each control word has finite mismatch. Neither is an actual integer H1
orbit, nor a counterexample to the pointwise cofinal supplier. They refute
the sign-free uniform-delay inference even when the signed example keeps
a bounded real source price.

The positive-three finite tests use actual seed 27 prefixes ending at
times 23,40,63. Their full-envelope extensions first disagree at 24,40,63.
They test the construction where it applies, not arbitrarily long
extensions of this convergent seed.



## Verification standing

Author-recorded. The infinite deductions use the written argument; finite checks do not prove the remaining H1 supplier. No external unexamined result is used as a premise.
