---
name: theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_proof
desc: "Exact residue-block averaging and distinct native source-endpoint incidences give the conditional stopping bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_proof

***

Fix the constant C in the hypothesis. By
[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_index|L9025]],
there are live words W of length 4r with N=2r, o=3r odd letters,
lambda_W=(27/16)^r, and max(R_W,O_W)<=B lambda_W for one finite B.
Put D=(8/5)^N. By
[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_index|L9024]],
the full conditional Haar mean G(c) of incoming live WORDS, including
the empty word, is at most F(32o)+483/17 for every endpoint class c.
First use just D>C max(R_W,O_W), which holds for all sufficiently large
r. Let c_r be the least positive endpoint of W. The positive inverse
argument below gives 0<c_r<3^(3r)=X and makes W an actual word from a
positive original. The global supplier therefore forces A(c_r)>=D/C.
L9024 gives H_J(c_r)<=F(J)<=(J+1)^3. Set

    J=floor((D/(16C))^(1/3)).

For sufficiently large r, J>=1, (J+1)^3<=8J^3<=D/(2C), and
J>=D^(1/3)/(2(16C)^(1/3)). At least D/(2C) distinct ancestors of c_r
thus have no incoming live word with at most J odd letters. Each
supplies a longer actual live word from some positive n<c_r<X;
in particular sigma(n)>J. At X=27^r one has

    D=(8/5)^(2r)=X^kappa,       kappa=2 log(8/5)/(3 log(3)).

Take d=1/(2(16C)^(1/3)). This proves the exceptional-population
statement without a Haar limit or an integer-tail interchange. The
number of distinct originals in these populations tends to infinity,
even if some stopping times are infinite. With min(infinity,t)=t,

    X^(-1) sum_(1<=n<X) min(sigma(n),d X^(kappa/3))^8
      >= d^8/(2C) X^(11 kappa/3-1).

The exponent is positive because (8/5)^22>3^9, an exact integer
inequality after clearing denominators. This is not a contradiction:
no bounded eighth ordinary-integer moment is proved here. It concerns
ordinary integer sampling, not the finite moments of a Haar law.

For the second conclusion, exponential growth versus the cubic
conditional mean permits one fixed nonempty W satisfying

    D > C max(R_W,O_W),       D >= 2C G(c_W).

These payments have the same value at every realization of W. Their
definition keeps the actual affine carries and all interval choices.
Neither a least representative in place of the original nor a truncated
payment is substituted.

Write F_W(x)=(P x+B_W)/Q, P=3^o, Q=2^u, and let c be the least positive
endpoint residue B_W Q^(-1) modulo P. It lies in {1,...,P-1}. An admitted
inverse word from a positive endpoint stays positive: even inversion
doubles, and admitted odd inversion (2z-1)/3 requires z=2 modulo three
and hence z>=2. Its predecessor at c is therefore positive, and the
affine identity shows that it is the least source r_W in {1,...,Q-1}.
For each K>=0 consider the actual originals r_W+Qt and their endpoints

    S_K={c+3^o t: 0<=t<3^K},       s<3^(o+K)=X.

Let M=o+K. For any incoming live word V with h<=M odd letters, admission
is one endpoint class modulo 3^h. Exactly 3^K pi_c(V) members of S_K
are admitted, where pi_c(V) is its conditional Haar probability. For
h<o it is zero or one; for h>=o it is zero or 3^(o-h). Consequently the
average of H_M on S_K equals its conditional Haar mean and is at most
G(c). This includes the empty word. The number of distinct shallow
ancestor-endpoint pairs is at most the word count; repeated appearances
of one ancestor are never declared distinct.

The global hypothesis and D>C max(R_W,O_W) force A(s)>=D/C at EVERY
s in S_K. Thus at least

    3^K (D/C-G(c)) >= 3^K D/(2C)

distinct ancestor-endpoint pairs (n,s) have no incoming live word with
h<=M odd letters. Each has an actual live word with h>M. Positive
native carry gives 0<n<s<X. Its first L=M+1 steps are live, so n lies
in a live parity residue modulo 2^L.

Let b=483/250. The number of such residues is less than b^L. Indeed,
terminal liveness 3^h>2^L and the binomial identity give

    #live words of length L
      <= sum_(3^h>2^L) binom(L,h)
      <= ((sqrt(3)+1)/sqrt(2))^L < b^L.

The second inequality multiplies each eligible term by
3^(h/2)/2^(L/2)>1; it does not assume independent parities of actual
integer orbits. There is exactly one source residue for each parity
word. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Each residue contains at most X/2^L+1 positive n<X. Hence the
number of available originals is at most

    b^(M+1) ((3/2)^M/2+1) <= 2b (3b/2)^M.

Pigeonhole now gives one n<X belonging to at least

    E_K = D (500/483)^K / (4b C (3b/2)^o)

different deep pairs. Their endpoints are different integers on the
same deterministic orbit of n, all visited before its coefficient dip.
They give at least E_K distinct positive times, so sigma(n)>E_K.
With gamma=log(500/483)/log(3), choose
c_*=D/[4b C (3b/2)^o 3^(o gamma)] to obtain E_K=c_*X^gamma.
All constants and the word W are fixed while K tends to infinity.

No finiteness hypothesis for sigma is needed for this conclusion. If
all sigma(n) are finite, finitely many fixed originals cannot supply
the unbounded number of visits, so infinitely many distinct originals
must occur. Without that premise one survivor might supply these
particular fixed-W block witnesses. This qualification does not weaken
the first argument's independently growing number of distinct originals.
The argument proves no upper bound contradicting E_K and therefore
does not refute the assumed supplier.

The strict inequality n<s used the positive native +1 carry. It need
not hold for positive native 3x-1; its positive fixed point already
shows why a finiteness premise cannot be silently imported. Under
native five the terminal-live word count has exponential rate two,
so the corresponding residue-count gain is 5/((5/2)*2)=1. It yields
no positive exponent by this argument. The paired code is not the
separate required language {1101110,1110110}; its arbitrary positive
integer admission remains open.
