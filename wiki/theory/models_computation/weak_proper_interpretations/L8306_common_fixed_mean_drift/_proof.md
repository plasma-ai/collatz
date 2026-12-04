---
name: theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_proof
desc: "The common fixed quadratic mean has an uncancellable arithmetic defect; the orthogonal complement changes by sublinear order."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_proof

Write z=f+y in F plus F-perpendicular. On F the digit maps are
translations by a_b=P_F c_b. Set a=(a_0+a_1)/2 and d=(a_1-a_0)/2.
The hypothesis is a!=0. On a fair K-bit word,

    E||f||^2=||f(1)+Ka||^2+K||d||^2.

Its leading degree is two, with lambda=2||a||^2. The endpoint formula
from L8299's proof has no quadratic imbalance coefficient beta at order K:
that coefficient only appears at constant order for this degree-one state.
For the balanced residues B=(-19)/11 mod 2^j, with 20 dividing j,
I(B)=4 and the first j shortcut steps have 3j/4 odd branches. The source
minus target F-energy, divided by K and then sent to K=infinity, is at most

    2||a||^2 (j-(3j/4)log_2 3)+O(1),

where the constant is independent of j. This tends to minus infinity
with j. The length contribution is O_j(1) and vanishes after division by K.

It remains to check that the perpendicular component contributes o(K),
for each fixed j, to that same difference. Its average matrix
Rbar=(R_0+R_1)/2 has no eigenvalue one: equality for a fixed vector of the
average would make it common-fixed. Thus I-Rbar is invertible on this
component. Center at the mean affine fixed point mu, so the centered
translations v_0,v_1 have mean zero, and write sigma^2=||v_0||^2.

The centered fair-word mean is Rbar^K y_0, hence bounded. The sum of its
first K terms is bounded because Rbar is a contraction with no eigenvalue
one. The second-moment recursion consequently gives

    E||y_K||^2=K sigma^2+O(1)

for every fixed initial state. The same formula holds for the translation
of a uniform word starting from zero. The source with fixed suffix B has
this linear coefficient as well: its orthogonal linear part preserves
norm and its fixed translation has bounded cross term with the fair mean.

For the target Cm+d, with C,d fixed, split after K-R low bits, taking
R=O(log K). The low word is exactly uniform because C is odd. Its top
actual state has norm O_{C,d}(log K), even though it depends on the low
word. The quadratic top contribution is O((log K)^2); Cauchy-Schwarz bounds
its cross term with the low-word translation by O(sqrt(K)log K).
The low translation contributes (K-R)sigma^2+O(1). Thus the target and
source have the same K coefficient, and their difference is o(K).

Summing the two orthogonal components therefore leaves the negative fixed
component defect. Weakness on every native edge is impossible. The averaging
telescopes actual finite positive integer segments whose starts and iterates
retain their actual leading digits. The rational only chooses residues;
no unbounded orbit is inferred from this family. A control map would need
its own climbing residue and arithmetic multiplier, and bounded cycles are
not refuted by this argument.
