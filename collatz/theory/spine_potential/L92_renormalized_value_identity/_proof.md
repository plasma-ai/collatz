---
name: theory/spine_potential/L92_renormalized_value_identity/_proof
desc: |
  Proof of L92 (renormalized value identity): one-block algebra and
  telescoping for the identities, band inversion for the linear
  window, parity for the cycle-drift consequence.
tags: []
sources: []
created: 2026-07-23T12:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L92_renormalized_value_identity/_proof

***

Conventions as on the [claim page](_index.md): Syr_{a,b}(n) =
(an + b)/2^{v(n)} on odd n with a, b odd and v(n) = v2(an + b); along an
orbit, v_j is the j-th block valuation, e_p = v_0 + ... + v_{p-1}
(e_0 = 0), R_j = a^j/2^{e_j}, y_j = x_j/R_j. Every comparison below is
between exact rationals (integer cross-multiplication); no real-number
estimate is used anywhere.

**(i) Additive identity.** One block: x_{j+1} = (a x_j + b)/2^{v_j} and
e_{j+1} = e_j + v_j, so

    y_{j+1} = x_{j+1} 2^{e_{j+1}} / a^{j+1}
            = (a x_j + b) 2^{e_j} / a^{j+1}
            = x_j 2^{e_j}/a^j + (b/a) 2^{e_j}/a^j
            = y_j + (b/a) R_j^{-1}.

Telescoping from y_0 = x_0 gives y_p = x_0 + (b/a) sum_{j<p} R_j^{-1}.
QED.

**(i') Product identity.** One block: 2^{v_j} x_{j+1} = a x_j + b =
a x_j (1 + b/(a x_j)). Multiplying over j < p, the left side collects
2^{e_p} x_p and the right side a^p x_0 prod_{j<p} (1 + b/(a x_j)). QED.
Both identities hold for every odd block map; nothing beyond one-block
algebra is used.

**(ii) Level-W linear growth ((a,b) = (3,1), x_0 > 0).** Since x_0 > 0
forces every x_j > 0, and R_j > 0 by construction, every summand in (i)
is positive. Marginality gives 6^{-W} <= R_j <= 6^{W} for each j <= p;
taking reciprocals swaps the ends of the symmetric band, so R_j^{-1}
lies in the same band, the sum of p such terms lies in
[p 6^{-W}, p 6^{W}], and (b/a) = 1/3 scales it; adding x_0 gives the
y_p pinch. For x_p: the hypothesis includes j = p, so R_p is itself in
the band, and x_p = R_p y_p with y_p >= x_0 + p 6^{-W}/3 > 0 multiplies
the two-sided y_p bound into the display. QED.

**(iii) Budget corollary.** For each j < p, (ii) applied at j gives
y_j >= x_0 + j 6^{-W}/3, so x_j = R_j y_j >= 6^{-W}(x_0 + j 6^{-W}/3)
> 0 and 1/x_j is bounded by the reciprocal, term by term. QED.

**Consequence: marginal forever forces linear divergence.** If the
orbit is level-W marginal for every p, (ii)'s lower bound reads
x_p >= 6^{-W}(x_0 + p 6^{-W}/3) -> infinity linearly in p, and the
upper bound caps the rate at linear as well. Nothing more is claimed:
the rate is exactly linear, both directions bounded, constants
explicit in (W, x_0).

**Consequence: no cycle stays banded.** On a periodic orbit the
valuation word is periodic; over one period of P blocks with sigma
halvings, R_{j+P} = R_j * a^P/2^sigma. Since a is odd, a^P is odd;
since sigma >= P >= 1, 2^sigma is even; so the drift factor differs
from 1 and R_{kP} moves geometrically, leaving any fixed band. (For
(3,1) this is the impossibility of 3^P = 2^sigma; the parity argument
makes it word-generic across odd block maps.) QED.

## Remarks

1. **What a certificate must absorb.** The additive channel -- the
   summands (b/a) R_j^{-1} of (i) -- is exactly the per-odd-step
   quantity a marginal-regime potential must absorb; (ii) makes the
   accumulation two-sided linear on any banded prefix. This is the
   exact form of "no divergent orbit stays in the box": the box is the
   band, and staying in it forever is divergence at linear rate.
2. **Valuation budget.** Combining (i') with (iii): the product
   prod_{j<p} (1 + 1/(3 x_j)) equals 2^{e_p} x_p/(3^p x_0) exactly, and
   on a marginal prefix each factor is bounded through the (iii) ramp,
   so e_p is pinned to p log2(3) + log2(x_0/x_p) up to a
   logarithmically growing correction -- every finite instance an
   integer comparison. The episode-indexed form (how many deep shadow
   entries fit inside the budget) is deliberately not claimed here; it
   is the business of the lock-in claim (L112) and its budget
   corollary.
3. **Hypothesis strength.** The band hypothesis of (ii) constrains
   prefix ratios only. Under the stronger hypothesis that ALL windows
   (every j..k segment ratio, not just prefixes) lie in the level-W
   band, the linear-term constants improve by exactly the factor 6^W
   (6^{2W}/3 tightens to 6^W/3 in the x_p bounds). On generic orbits
   the minimal integer W for the two hypotheses differs (empirically by
   about a factor of two); on the marginal stratum they coincide. This
   page's claims stay in prefix form; a consumer wanting the sharper
   constants must assume the all-window hypothesis explicitly -- see
   the [all-window door](../../../research/spine_potential/renormalized_value_identity_l92/doors/all_window_sharpening/_index.md).
4. **Equality cases.** There is no boundary subtlety to exploit: (i)
   and (i') are identities (equality always), and (ii) composes
   interval memberships with no rounding, so equality in (ii) occurs
   exactly when every R_j sits on the same band edge -- possible only
   at p = 0 for irrational band edges and probed exhaustively by the
   evidence sweep for rational ones.
